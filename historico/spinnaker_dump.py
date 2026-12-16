import importlib,sys
for m in sys.argv[1:]: importlib.import_module(m)
from base_spin import R
with open('parcial_Spinnaker_relogios.txt','w') as f:
    for ref,v in R.items():
        img=v[1] or (v[3] if len(v)>3 else '')
        f.write(f"{v[0]}|{ref}|{img}|{v[2]}\n")
print(len(R))
