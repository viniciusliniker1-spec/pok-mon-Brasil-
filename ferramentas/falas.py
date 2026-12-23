import re,subprocess,glob,sys
G='/home/user/pokemon-brasil/'
def textos(f,ref='pre_sotaque'):
    t=subprocess.run(['git','-C',G,'show',f'{ref}:{f}'],capture_output=True,text=True).stdout
    for m in re.finditer(r'^(\w+)::?[^\n]*\n((?:[ \t]*\.string[^\n]*\n)+)',t,re.M):
        yield m[1],re.sub(r'\\p',' / ',re.sub(r'\\[nl]',' ',''.join(re.findall(r'\.string "(.*?)"\s*$',m[2],re.M)))).replace('$','').strip()
FORA=re.compile(r'Sign|Received|Obtained|Registered|Poster|Book|Blackboard|Computer|Magazine|Machine|Report|Diary|Letter|Notice|HandedOver|TVShow|Instructions|Menu|Cordel|Label|Shelf|Newspaper|Pamphlet|Placard|Display|Model|Orelhao|Kombi|Rede|Jangada$|Coreto|PedraGrande$|PokenavCall|Raimundo')
NARR=re.compile(r'^\{PLAYER\} |^“|^…? ?Você (recebeu|pegou|ganhou)|foi registrad|está trancad|^(Um|Uma|É um|É uma|O|A|Os|As) [a-zà-ú ]{3,40}(\.|…)$')
if __name__=='__main__':
    n=0
    for c in sys.argv[1:]:
        for f in sorted(glob.glob(G+f'data/maps/{c}/scripts.inc')):
            print('##',f.split('/')[-2])
            for l,t in textos(f[len(G):]):
                if FORA.search(l) or NARR.search(t) or re.match(r"[A-ZÀ-Ú][\w .'À-ú]{1,18}: ",t): continue
                print('@'+l.split('_Text_')[-1]+'|'+t); n+=len(t)
    print(n)
