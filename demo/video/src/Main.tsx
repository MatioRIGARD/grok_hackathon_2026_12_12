import React, { Suspense, useMemo, useEffect } from "react";
import { AbsoluteFill, useCurrentFrame, interpolate, Easing, staticFile, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useGLTF } from "@react-three/drei";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import { assets, layerColor } from "./config";
import { loadFonts } from "./fonts";

const BG = "#07100c";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

const Background: React.FC = () => {
  const f = useCurrentFrame();
  const lines = useMemo(() => Array.from({ length: 26 }, (_, i) => {
    const y = 40 + i * 40; const x0 = (i * 137) % 400; const dx = 300 + ((i * 97) % 500);
    return "M" + x0 + " " + y + " H" + (x0 + dx) + " L" + (x0 + dx + 40) + " " + (y + 40) + " H" + (x0 + dx + 600);
  }), []);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, #12261c 0%, " + BG + " 60%, #030605 100%)" }}>
      <svg width={1920} height={1080} style={{ position: "absolute", opacity: 0.35 }}>
        {lines.map((d, i) => (
          <g key={i}>
            <path d={d} stroke="#1d3a2b" strokeWidth={2} fill="none" />
            <path d={d} stroke="#5CE1E6" strokeWidth={2.5} fill="none" strokeDasharray="60 1400" strokeDashoffset={-((f * (6 + (i % 5) * 2) + i * 210) % 1460)} style={{ filter: "drop-shadow(0 0 6px #5CE1E6)" }} />
          </g>
        ))}
      </svg>
    </AbsoluteFill>
  );
};

type L = { name: string; file: string };
const Stack: React.FC<{ layers: L[]; start: number; x: number; label: string }> = ({ layers, start, x, label }) => {
  const f = useCurrentFrame();
  const rot = interpolate(f, [0, 300], [-30, 10]);
  return (
    <div style={{ position: "absolute", left: x - 330, top: 170, width: 660, height: 660, perspective: 1800 }}>
      <div style={{ position: "absolute", inset: 0, transformStyle: "preserve-3d", transform: "rotateX(58deg) rotateZ(" + rot + "deg)" }}>
        {layers.map((l, i) => {
          const s = start + i * 14;
          const p = interpolate(f, [s, s + 22], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.4)) });
          const z = i * 34 + (1 - p) * 500;
          const c = layerColor(l.name);
          const flash = interpolate(f, [s + 18, s + 24, s + 40], [0, 1, 0], clamp);
          return (
            <div key={l.name} style={{ position: "absolute", inset: 0, transform: "translateZ(" + z + "px)", opacity: p,
              filter: "drop-shadow(0 0 " + (4 + flash * 16) + "px " + c + ")" }}>
              <div style={{ position: "absolute", inset: 0, backgroundColor: c, opacity: l.name.includes("Mask") ? 0.45 : 0.95,
                WebkitMaskImage: "url(" + staticFile(l.file) + ")", WebkitMaskSize: "contain", WebkitMaskRepeat: "no-repeat", WebkitMaskPosition: "center" }} />
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", top: 700, width: "100%", textAlign: "center", fontFamily: "SpaceGrotesk", fontSize: 34, color: "#ECE8DE", letterSpacing: 4,
        opacity: interpolate(f, [start + 10, start + 30], [0, 1], clamp) }}>{label}</div>
    </div>
  );
};

const Env: React.FC = () => {
  const { gl, scene } = useThree();
  useEffect(() => { const pm = new THREE.PMREMGenerator(gl); scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; }, [gl, scene]);
  return null;
};

const rimMat = () => new THREE.ShaderMaterial({
  uniforms: { uColor: { value: new THREE.Color("#5CE1E6") }, uI: { value: 0.9 }, uScan: { value: -10 } },
  vertexShader: "varying vec3 vN; varying vec3 vV; varying vec3 vW; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.0); vN = normalize(normalMatrix*normal); vV = -mv.xyz; vW = (modelMatrix*vec4(position,1.0)).xyz; gl_Position = projectionMatrix*mv; }",
  fragmentShader: "uniform vec3 uColor; uniform float uI; uniform float uScan; varying vec3 vN; varying vec3 vV; varying vec3 vW; void main(){ float f = pow(1.0-abs(dot(normalize(vN),normalize(vV))),3.0); float b = exp(-pow((vW.y-uScan)/0.025,2.0)); gl_FragColor = vec4(uColor*(f*uI + b*0.8), 1.0); }",
  blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, depthFunc: THREE.LessEqualDepth,
});

const Model: React.FC<{ t: number; rotY: number; rimI: number; scan: number }> = ({ t, rotY, rimI, scan }) => {
  const ex = useGLTF(staticFile(assets.product.exploded));
  const as = useGLTF(staticFile(assets.product.assembled));
  const data = useMemo(() => {
    const scene = ex.scene.clone(true);
    const amap = new Map<string, THREE.Object3D>();
    as.scene.traverse((o) => { if (o.name) amap.set(o.name, o); });
    const pairs: { o: THREE.Object3D; p0: THREE.Vector3; p1: THREE.Vector3; q0: THREE.Quaternion; q1: THREE.Quaternion }[] = [];
    scene.traverse((o) => { const a = amap.get(o.name); if (a && o.name && o !== scene) pairs.push({ o, p0: o.position.clone(), p1: a.position.clone(), q0: o.quaternion.clone(), q1: a.quaternion.clone() }); });
    const mat = rimMat();
    const meshes: THREE.Mesh[] = [];
    scene.traverse((o) => { if ((o as THREE.Mesh).isMesh) meshes.push(o as THREE.Mesh); });
    meshes.forEach((m) => { const r = new THREE.Mesh(m.geometry, mat); r.renderOrder = 2; m.add(r); });
    scene.updateMatrixWorld(true);
    const b0 = new THREE.Box3().setFromObject(scene);
    const b1 = new THREE.Box3().setFromObject(as.scene);
    return { scene, pairs, mat, b0, b1 };
  }, [ex, as]);
  data.pairs.forEach(({ o, p0, p1, q0, q1 }) => { o.position.lerpVectors(p0, p1, t); o.quaternion.slerpQuaternions(q0, q1, t); });
  data.mat.uniforms.uI.value = rimI; data.mat.uniforms.uScan.value = scan;
  const c0 = data.b0.getCenter(new THREE.Vector3()), c1 = data.b1.getCenter(new THREE.Vector3());
  const s0 = data.b0.getSize(new THREE.Vector3()), s1 = data.b1.getSize(new THREE.Vector3());
  const c = c0.clone().lerp(c1, t); const sz = THREE.MathUtils.lerp(Math.max(s0.x, s0.y, s0.z), Math.max(s1.x, s1.y, s1.z), t);
  const k = 2.3 / sz;
  return (
    <group rotation={[0.18, rotY, 0]}>
      <group scale={k} position={[-c.x * k, -c.y * k, -c.z * k]}>
        <primitive object={data.scene} />
      </group>
    </group>
  );
};

export const Main: React.FC = () => {
  loadFonts();
  const f = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const pcbOut = interpolate(f, [255, 285], [1, 0], clamp);
  const m3d = interpolate(f, [265, 300], [0, 1], clamp);
  const t = interpolate(f, [345, 540], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const rotY = interpolate(f, [270, 720], [-0.9, 5.2]);
  const scan = interpolate(f, [520, 600], [-1.1, 1.1], clamp);
  const title = interpolate(f, [585, 625], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill style={{ backgroundColor: BG }}>
      <Background />
      {pcbOut > 0 && (
        <AbsoluteFill style={{ opacity: pcbOut, transform: "scale(" + interpolate(f, [0, 285], [0.92, 1.05]) + ")" }}>
          <Stack layers={assets.pcb.base.layers} start={15} x={560} label={assets.pcb.base.label.toUpperCase()} />
          <Stack layers={assets.pcb.head.layers} start={110} x={1360} label={assets.pcb.head.label.toUpperCase()} />
        </AbsoluteFill>
      )}
      {f >= 260 && (
        <AbsoluteFill style={{ opacity: m3d }}>
          <ThreeCanvas width={width} height={height} camera={{ fov: 30, position: [0, 0.25, 5.2] }} gl={{ antialias: true, alpha: true }}>
            <Env />
            <ambientLight intensity={0.6} />
            <directionalLight position={[3, 4, 5]} intensity={3.2} color="#fff1dc" />
            <directionalLight position={[-4, 2, -4]} intensity={2.5} color="#5CE1E6" />
            
              <Model t={t} rotY={rotY} rimI={interpolate(f, [270, 400, 600, 720], [1.2, 0.7, 0.9, 0.6])} scan={scan} />
            
          </ThreeCanvas>
        </AbsoluteFill>
      )}
      <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 90, opacity: title }}>
        <div style={{ fontFamily: "SpaceGrotesk", fontWeight: 700, fontSize: 130, color: "#ECE8DE", letterSpacing: 6, transform: "translateY(" + (1 - title) * 40 + "px)", textShadow: "0 0 30px rgba(92,225,230,0.45)" }}>Grokball</div>
        <div style={{ fontFamily: "DMMono", fontSize: 30, color: "#5CE1E6", letterSpacing: 8, marginTop: 6 }}>45 PIÈCES</div>
      </AbsoluteFill>
      <AbsoluteFill style={{ justifyContent: "flex-start", alignItems: "center", paddingTop: 70, opacity: interpolate(f, [330, 360, 520, 545], [0, 1, 1, 0], clamp) }}>
        <div style={{ fontFamily: "SpaceGrotesk", fontSize: 40, color: "#ECE8DE", letterSpacing: 10 }}>ASSEMBLAGE</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
