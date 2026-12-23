# lote.py NOME mapa|arquivo ...  -> imprime falas numeradas ainda não traduzidas
import sys,re,glob,json,os
B='/home/user/pokemon-brasil/'; R='/home/user/pok-mon-brasil-/textos/'
feitos=set()
for f in glob.glob(R+'*.txt'): feitos|=set(re.findall(r'^@(\S+)',open(f).read(),re.M))
nome=sys.argv[1]; vis={}; reg=[]
for m in sys.argv[2:]:
    f=B+'data/maps/'+m+'/scripts.inc'
    if not os.path.exists(f): f=B+m
    if not os.path.exists(f): print('SEM ARQUIVO',m); continue
    print('##',m); lab=None; buf=''
    def fim():
        global lab,buf
        if lab and '$' in buf and lab not in feitos:
            t=buf.rstrip('$'); t=re.sub(r'\\[nl]',' ',t).replace('\\p',' / ').replace('POKéMON','Pk').replace('{PLAYER}{KUN}','{PLAYER}')
            if t in vis: reg[vis[t]].append(lab)
            else: vis[t]=len(reg); reg.append([lab]); print(vis[t],t)
        lab=None; buf=''
    for l in open(f,encoding='utf-8'):
        a=re.match(r'([A-Za-z_0-9]+)::?',l)
        if a: fim(); lab=a.group(1); continue
        a=re.match(r'\s*\.string\s+"(.*)"',l)
        if a and lab: buf+=a.group(1)
    fim()
json.dump(reg,open('/tmp/claude-0/s/032453793863/scratchpad/lote_'+nome+'.json','w'))
