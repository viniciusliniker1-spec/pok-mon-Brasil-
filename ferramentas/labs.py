import re,sys
b=re.split(r'(?m)^@',open('lab_en.txt').read())[1:]
D={x.split('\n')[0]:' '.join(x.split('\n')[1:]).strip() for x in b}
G={}
for k in D:
    g='fala' if re.search(r'RecordMix|Apprentice|gText.*Apprentice|_(Lv50|OpenLv)|Bard',k) else k.split('_')[0]+'_'+(k.split('_')[1] if k.startswith(('BattleFrontier','BattlePyr','TV')) and k.count('_')>1 else '')
    G.setdefault(g,[]).append(k)
for g,l in sorted(G.items(),key=lambda x:-sum(len(D[k]) for k in x[1]))[:45]: print(sum(len(D[k]) for k in l),len(l),g,l[0])
