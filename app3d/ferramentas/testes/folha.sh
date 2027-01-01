# folha.sh pares... : cada par "eu,rival" vira uma linha: parado, preparo, golpe, impacto do rival
cd /tmp/claude-0/s/032453793863/scratchpad/app3d/t; o=$1; shift; for e in "$@"; do (E=$e timeout 100 node arena.mjs z${e%,*}_ 0,0,6 0,0,59 33,0,-0.2,0.8 33,1,0.35 > z$e.log 2>&1; grep -i erro z$e.log | head -3) ; done; ../../tri/ve/bin/python - $o "$@" <<'P'
import sys; from PIL import Image
o,*E=sys.argv[1:]; W=Image.new('RGB',(480*5,270*len(E)))
for j,e in enumerate(E):
    for i in range(5):
        try: W.paste(Image.open(f"z{e.split(',')[0]}_{i}.png").resize((480,270)),(i*480,j*270))
        except Exception as x: print(x)
W.save(o+'.png')
P
