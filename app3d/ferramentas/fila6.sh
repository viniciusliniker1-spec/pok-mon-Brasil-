# fila6.sh: gera os personagens que faltam (pula os prontos)
cd /tmp/claude-0/s/032453793863/scratchpad/tri; . ve/bin/activate; cd pes; rm -f fila.fim
python gera.py mini 256 5 1 $(cat ordem.txt) >> ../gera6.log 2>&1; touch fila.fim
