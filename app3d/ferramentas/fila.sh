cd /tmp/claude-0/s/032453793863/scratchpad/tri; . ve/bin/activate; tail --pid=14638 -f /dev/null
N=$(for f in arte/*_f.png; do n=$(basename $f _f.png); [ -f bruto/${n}_mini1.npz ] || echo $n; done | tr '\n' ' '); V=$(ls bruto/*_mini1.npz | xargs -n1 basename | sed 's/_mini1.npz//' | tr '\n' ' '); echo "$V" > velhos.txt
python gera.py mini 320 5 1 $N >> gera2.log 2>&1
mkdir -p bruto_v1; for n in $V; do mv bruto/${n}_mini1.npz bruto_v1/; rm -f pronto/$n.npz pronto/$n.png; done
python alisa.py >> gera2.log 2>&1; python gera.py mini 320 5 1 $V >> gera2.log 2>&1
python gera.py mini 320 5 7 mandacabra fogueirim >> gera2.log 2>&1; touch fila.fim; ls bruto/*_mini1.npz | wc -l
