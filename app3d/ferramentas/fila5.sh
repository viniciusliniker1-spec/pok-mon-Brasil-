# fila5.sh: termina os 36 antigos, refaz os reprovados com outra semente e segue para os personagens
cd /tmp/claude-0/s/032453793863/scratchpad/tri; . ve/bin/activate; L=gera5.log; rm -f fila.fim
python gera.py mini 256 5 1 $(cat velhos.txt) >> $L 2>&1
mkdir -p bruto_ruim; for n in $(cat refazer.txt); do [ -f bruto_ruim/${n}_mini1.npz ] || mv bruto/${n}_mini1.npz bruto_ruim/; done
python gera.py mini 256 8 21 $(cat refazer.txt) >> $L 2>&1
touch fila.fim
(cd pes; python gera.py mini 256 5 1 $(cat ordem.txt) >> ../$L 2>&1; touch fila.fim)
