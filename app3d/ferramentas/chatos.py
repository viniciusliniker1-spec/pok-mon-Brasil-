# chatos.py : lista modelos finos demais (placa de papel) entre os exportados
import json
L=json.load(open('/tmp/claude-0/s/032453793863/scratchpad/app3d/app/src/modelos.json')); OK={'pipacerol','aeroara','boitacha'}
r=sorted((round((v['b'][5]-v['b'][2])/max(v['b'][3]-v['b'][0],v['a']),2),v['n']) for v in L.values()); print(len(L),'modelos; chatos:',[x for x in r if x[0]<.2 and x[1] not in OK])
