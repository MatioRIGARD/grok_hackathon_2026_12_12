
p='_gen_final.py'; s=open(p).read()
s=s.replace("servo 180°","pas-à-pas")
s=s.replace("'butée : butées ±90°\n+ ergot dans fente 200°'","'butées mécaniques ±90°\n(ergot dans fente 200°)'")
s=s.replace("'microswitch HYP'","'microsw. HYP'").replace(",'microswitch HYP',",",'microsw.',")
open(p,'w').write(s)
