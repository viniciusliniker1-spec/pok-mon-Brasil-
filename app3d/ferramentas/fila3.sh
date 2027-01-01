cd /tmp/claude-0/s/032453793863/scratchpad/tri; . ve/bin/activate
V=$(cat velhos.txt)
REFAZ=1 python gera.py mini 320 5 11 coxinhao equadim coadorzao coxinhoto boitacha > gera3.log 2>&1
N=$(for f in arte/*_f.png; do n=$(basename $f _f.png); [ -f bruto/${n}_mini1.npz ] || echo $n; done | tr '\n' ' ')
python gera.py mini 320 5 1 $N >> gera3.log 2>&1
mkdir -p bruto_v1; for n in $V; do [ -f bruto_v1/${n}_mini1.npz ] || { mv bruto/${n}_mini1.npz bruto_v1/; rm -f pronto/$n.npz pronto/$n.png; }; done
python alisa.py >> gera3.log 2>&1; python gera.py mini 320 5 1 $V brasonca >> gera3.log 2>&1
touch fila.fim
(cd pes; python gera.py mini 320 5 1 $(cat ordem.txt) >> gera3.log 2>&1; touch fila.fim)
