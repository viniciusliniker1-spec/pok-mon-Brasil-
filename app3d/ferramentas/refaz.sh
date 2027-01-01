cd /tmp/claude-0/s/032453793863/scratchpad/tri; V=$(ls bruto/*_mini1.npz | xargs -n1 basename | sed 's/_mini1.npz//' | tr '\n' ' '); echo "$V" > velhos.txt
while [ $(ls bruto/*_mini1.npz | wc -l) -lt 99 ] && pgrep -f "gera.py mini 320 5 1" >/dev/null; do sleep 10; done; while pgrep -f "gera.py mini 320 5 1" >/dev/null; do sleep 3; done
mkdir -p bruto_v1; for n in $V; do mv bruto/${n}_mini1.npz bruto_v1/; rm -f pronto/$n.npz pronto/$n.png; done
ve/bin/python alisa.py; . ve/bin/activate; python gera.py mini 320 5 1 $V 2>&1 | grep --line-buffered -E " mini |Error" >> gera.log
python gera.py mini 320 5 7 mandacabra fogueirim 2>&1 | grep -E " mini |Error" >> gera.log; echo fim; ls bruto/*_mini1.npz | wc -l
