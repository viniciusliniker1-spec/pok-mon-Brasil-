# fila4.sh: continua de onde parou (256 de grade: a malha final tem 9 mil faces, a diferença não aparece)
cd /tmp/claude-0/s/032453793863/scratchpad/tri; . ve/bin/activate; V=$(cat velhos.txt); rm -f fila.fim
N=$(for f in arte/*_f.png; do n=$(basename $f _f.png); [ -f bruto/${n}_mini1.npz ] || [ -f bruto_v1/${n}_mini1.npz ] || echo $n; done | tr '\n' ' ')
python gera.py mini 256 5 1 $N > gera4.log 2>&1
mkdir -p bruto_v1; for n in $V; do [ -f bruto_v1/${n}_mini1.npz ] || { mv bruto/${n}_mini1.npz bruto_v1/; rm -f pronto/$n.npz pronto/$n.png; }; done
python alisa.py >> gera4.log 2>&1; python gera.py mini 256 5 1 $V >> gera4.log 2>&1
touch fila.fim
(cd pes; python gera.py mini 256 5 1 $(cat ordem.txt) >> ../gera4.log 2>&1; touch fila.fim)
