# gritos2.py: gritos dos Pokémon do lote 5 (mesmo sintetizador do gritos.py)
import re,wave,numpy as np
import gritos as g
from gritos import s,j,mix,eco,rep,norm,G,SR
g.R=R=np.random.RandomState(61)
def novos(): return {
 'Coxinhoto':j(s(.08,[1100,1700],'p','i',1.3),.03,s(.08,[1200,1800],'p','i',1.3),.03,mix(s(.25,[1500,900],'p','ie',1.3),s(.3,3000,'n','i',am=(40,.9),vol=.25))),
 'Coxinhao':j(s(.12,[420,620],'s','o',am=(45,.6)),.03,s(.1,[560,700],'s','o',am=(45,.6)),.02,s(.7,[640,980,900,380],'s','oaao',am=(48,.7),nz=.12,q=.6)),
 'Pastelvento':mix(s(.6,[600,2200,900],'n','u',at=.12,q=.6,vol=.7),j(.08*1.,s(.4,[900,1500,1100],'p','ea',am=(30,.5),vol=.7))),
 'Queijim':j(s(.2,[380,520,440],'t','ue',1.1),.05,s(.28,[420,300],'t','ei',1.1)),
 'Queijorro':j(s(.15,[90,60],'n','o',.6,dr=3),.02,s(.8,[120,170,150,80],'s','uai',.75,am=(14,.7),nz=.25,q=.7,dr=2.5)),
 'Coadorzao':mix(rep(lambda i:s(.05,[300+R.randint(0,260),200],'t','o',1.2),9,.05),s(.95,[260,420,300,360],'t','uo',fm=(4,1.6),at=.2,q=.6,vol=.8)),
 'Francaleia':eco(s(1.0,[150,420,330,110],'t','uoau',.7,fm=(3.5,.8),at=.15,q=.5),.13,.4,2),
 'Folhapo':rep(lambda i:s(.09,[500,760-60*i],'p','e',1.2,am=(52,.8)),3,.05),
 'Kambolha':j(rep(lambda i:s(.07,[340,460],'s','o',am=(60,.8)),4,.03),s(.5,[300,520,240],'s','oau',am=(38,.8),nz=.1)),
 'Berimico':j(rep(lambda i:s(.07,[1000+180*i,1500],'p','i',1.3),4,.025),s(.3,[1900,2300,1100],'p','ia',1.3,am=(26,.6))),
 'Galocampo':j(s(.12,[1200,1700],'t','n'),.03,s(.1,[1700,1400],'t','n'),.03,s(.55,[1500,2300,1900,1300],'t','n',fm=(14,1.6),q=.6)),
 'Camarsal':j(rep(lambda i:s(.03,1800,'n','e',vol=.8),4,.03),s(.4,[520,260,700],'p','ie',am=(70,.8),nz=.15)),
 'Guaiazul':j(s(.09,[150,80],'s','o',dr=4),.05,s(.09,[150,80],'s','o',dr=4),.05,s(.5,[230,310,160],'s','oa',.85,am=(34,.7),nz=.15,dr=3)),
 'Tuiuvento':j(rep(lambda i:s(.045,900,'n','o',vol=.9),5,.025),mix(s(.6,[480,300],'s','a',.9,am=(24,.8)),s(.7,1600,'n','u',at=.3,vol=.4))),
 'Lobiserio':eco(j(s(.2,[110,160],'s','o',.8,am=(28,.8),nz=.3),-.03,s(.95,[240,560,600,540,260],'s','uoou',.8,fm=(5,.35),at=.1,q=.45,dr=2)),.1,.35,2),
}
if __name__=='__main__':
    T={k:norm(v) for k,v in novos().items()}; D=G+'sound/direct_sound_samples/cries/'
    for k,x in T.items():
        w=wave.open(D+'br_'+k.lower()+'.wav','wb'); w.setparams((1,1,SR,0,'NONE','')); w.writeframes(np.clip(x*112+128,1,255).astype(np.uint8).tobytes()); w.close()
    rd=lambda f:open(G+f).read()
    def wr(f,t): open(G+f,'w').write(t)
    for k in T:
        t=rd('include/constants/cries.h')
        if f'CRY_{k.upper()},' in t: continue
        wr('include/constants/cries.h',t.replace('    CRY_COUNT,\n',f'    CRY_{k.upper()},\n    CRY_COUNT,\n'))
        t=rd('sound/cry_tables.inc')
        for m in('cry','cry_reverse'): i=[x.end() for x in re.finditer(rf'\t{m} Cry_\w+\n',t)][-1]; t=t[:i]+f'\t{m} Cry_{k}\n'+t[i:]
        wr('sound/cry_tables.inc',t); wr('sound/direct_sound_data.inc',rd('sound/direct_sound_data.inc').rstrip('\n')+f'\n\n\t.align 2\nCry_{k}::\n.if TESTING == FALSE\n\t.incbin "sound/direct_sound_samples/cries/br_{k.lower()}.bin"\n.endif\n')
    p='src/data/pokemon/species_info/brasil5.h'; t=rd(p); wr(p,re.sub(r'(\[SPECIES_(\w+)\](?:(?!\n\},).)*?\.cryId = )\w+,[^\n]*',lambda m:f'{m[1]}CRY_{m[2]},',t,flags=re.S)); print(len(T),'gritos')
