# repinta.sh: repinta tudo que foi pintado antes do assa.py atual, 2 por vez (a fila de formas continua)
cd /tmp/claude-0/s/032453793863/scratchpad/tri
while :; do L=$(for f in pronto/*.npz; do [ "$f" -ot assa.py ] && basename $f .npz; done | grep -vxf <(ls velhos.txt >/dev/null 2>&1 && cat velhos.txt | tr ' ' '\n')); [ -z "$L" ] && break; echo $L | tr ' ' '\n' | xargs -P2 -n6 env REFAZ=1 ve/bin/python assa.py 2>&1 | grep -v Warn | cut -c1-90; break; done; echo fim
