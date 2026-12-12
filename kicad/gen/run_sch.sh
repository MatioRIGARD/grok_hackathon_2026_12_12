#!/bin/bash
# Regenere schemas + ERC + exports + verification
set -e
cd /workspace/projects/orbe/kicad/gen && python3 build.py > /tmp/b.log
mkdir -p ../exports
for d in head base micring hall ledring; do cd /workspace/projects/orbe/kicad/$d
 kicad-cli sch erc --severity-all -o ../exports/erc_$d.rpt orbe_$d.kicad_sch >/dev/null 2>&1 || true
 echo "== $d $(tail -1 ../exports/erc_$d.rpt)"
 kicad-cli sch export pdf -o ../exports/schema_$d.pdf orbe_$d.kicad_sch >/dev/null 2>&1
 rm -rf ../exports/svg_$d; mkdir -p ../exports/svg_$d; kicad-cli sch export svg -o ../exports/svg_$d orbe_$d.kicad_sch >/dev/null 2>&1
 kicad-cli sch export netlist -o ../exports/netlist_$d.net orbe_$d.kicad_sch >/dev/null 2>&1
 kicad-cli sch export bom -o ../exports/bom_$d.csv --fields 'Reference,Value,Footprint,MPN,HYP,${DNP},${QUANTITY}' --labels 'Ref,Valeur,Empreinte,MPN,HYP,DNP,Qte' --group-by 'Value,Footprint,MPN,${DNP}' orbe_$d.kicad_sch >/dev/null 2>&1
done
cd /workspace/projects/orbe/kicad/gen && python3 verify_contract.py > ../exports/verification_contrat.txt 2>&1 || true
tail -1 ../exports/verification_contrat.txt
