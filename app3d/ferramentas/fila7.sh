# fila7.sh: espera a fila das pessoas e dá a segunda chance
cd /tmp/claude-0/s/032453793863/scratchpad/tri; . ve/bin/activate
while [ ! -f pes/fila.fim ]; do pgrep -f "gera.py mini" >/dev/null || sleep 60; pgrep -f "gera.py mini" >/dev/null || break; sleep 15; done
python gera2.py pes .78 expert_f irmao cycling_triathlete_f >> gera7.log 2>&1
F=""; for f in pes/arte/*_f.png; do n=$(basename $f _f.png); [ -f pes/bruto/${n}_mini1.npz ] || [ -f pes/bruto2/${n}_mini1.npz ] || F="$F $n"; done; [ -n "$F" ] && python gera2.py pes .78 $F >> gera7.log 2>&1
python gera2.py . .77 sanfolagarta uirapuro guaranolho noion pinhapio pintuvara fogueirim mangueco tuiuvento cordelirio forrobleta latexim botinho >> gera7.log 2>&1
