cd /tmp/claude-0/s/032453793863/scratchpad/tri; . ve/bin/activate
T="menino brendan_rs leader_brawly aqua_leader_archie leader_roxanne lass"
(cd pes; python gera.py mini 320 5 1 $T >> gera.log 2>&1)
V=$(cat velhos.txt)
N=$(for f in arte/*_f.png; do n=$(basename $f _f.png); [ -f bruto/${n}_mini1.npz ] || echo $n; done | tr '\n' ' ')
python gera.py mini 320 5 1 $N >> gera2.log 2>&1
mkdir -p bruto_v1; for n in $V; do [ -f bruto_v1/${n}_mini1.npz ] || { mv bruto/${n}_mini1.npz bruto_v1/; rm -f pronto/$n.npz pronto/$n.png; }; done
python alisa.py >> gera2.log 2>&1; python gera.py mini 320 5 1 $V >> gera2.log 2>&1
python gera.py mini 320 5 7 mandacabra fogueirim orelhudo coadorzao >> gera2.log 2>&1; touch fila.fim
(cd pes; python gera.py mini 320 5 1 $(ls arte/*_f.png | xargs -n1 basename | sed 's/_f.png//') >> gera.log 2>&1; touch fila.fim)
ls bruto/*_mini1.npz pes/bruto/*.npz | wc -l
