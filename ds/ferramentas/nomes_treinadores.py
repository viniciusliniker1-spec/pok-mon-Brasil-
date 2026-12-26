# nomes_treinadores.py: nomes brasileiros para todos os treinadores e o emblema do El Progresso
import json,glob,os,re,subprocess,sys
R=os.path.dirname(os.path.abspath(__file__))+'/../'
FIXO={'Roark':'Aurora','Gardenia':'Iracema','Fantina':'Os Gêmeos','Maylene':'Dendê','Wake':'Januário','Byron':'Bento','Candice':'Jurema','Volkner':'Faísca','Aaron':'Ferrugem','Bertha':'Catarina','Flint':'Jaú','Lucian':'Dandara','Cynthia':'Iberê','Cyrus':'Valerio','Mars':'Lucrecia','Jupiter':'La Milonga','Saturn':'El Tanque','Grunt':'Capanga','Buck':'Breno','Cheryl':'Clara','Marley':'Morgana','Mira':'Mirela','Riley':'Ramiro','Cedric':'Craudin','Dawn':'Iara','Lucas':'Caíque','Palmer':'Januca','Dahlia':'Dália','Darach':'Otávio','Argenta':'Argentina','Thorton':'Tobias',
'Ava & Matt':'Nena & Tonho','Beth & Bob':'Bete & Beto','Roxy & Oli':'Rosa & Olavo','Tara & Tim':'Tainá & Tito','Al & Kay':'Alan & Kelly','Jo & Pat':'Jô & Pati','Zac & Jen':'Zeca & Jane','Emma & Lil':'Ema & Lili','Liv & Liz':'Lia & Lis','Teri & Tia':'Tati & Tica','Mike & Nat':'Maicon & Nati','Ty & Sue':'Téo & Sueli'}
FEM='''Adalgisa Alzira Anália Antônia Aparecida Aurélia Benedita Berenice Bia Bruna Cacilda Camila Carolina Cássia Cecília Cida Cíntia Clarice Cleide Clotilde Conceição Creusa Cristina Dalva Daiane Débora Deise Denise Dirce Dora Doralice Edilene Edna Elaine Eliana Elza Emília Eneida Estela Eunice Eva Fabiana Fátima Fernanda Filó Flávia Francisca Gabriela Geralda Gilda Gisele Glória Graça Heloísa Hilda Iolanda Irene Isaura Itamara Ivete Ivone Jacira Janaína Jandira Joana Josefa Joyce Juçara Jucélia Júlia Juliana Jussara Karine Kátia Keila Laís Larissa Leila Letícia Lívia Lourdes Lúcia Luana Lurdinha Luzia Madalena Magali Maiara Marcela Mariana Marilda Marilene Marinalva Marisa Marlene Marli Matilde Moema Mônica Nadir Nair Natália Nazaré Neide Neusa Nilza Noêmia Norma Odete Olga Olívia Palmira Patrícia Paula Penha Poliana Priscila Quitéria Raimunda Raíssa Regina Renata Rita Rosana Rosângela Rosilda Ruth Salete Sandra Sebastiana Selma Severina Sheila Silmara Silvana Simone Socorro Solange Sônia Soraia Sueli Suzana Taís Talita Tamires Tatiana Telma Tereza Valéria Valquíria Vanda Vanessa Vânia Vera Verônica Violeta Vitória Viviane Wanda Yasmin Zenaide Zezé Zilda Zoraide Zuleica Zulmira'''.split()
MAS='''Abelardo Adalberto Ademir Adilson Agenor Aguinaldo Airton Alaor Alberto Alceu Aldair Alencar Altair Aluísio Alvino Amadeu Amâncio Anísio Anselmo Antenor Aristides Arlindo Armando Arnaldo Astolfo Ataíde Augusto Baltazar Barnabé Belarmino Benedito Benício Benjamim Bira Boaventura Brás Bruno Caetano Caio Candinho Carlão Cássio Celso César Chico Cícero Ciro Claudemir Clóvis Cleiton Cristóvão Dagoberto Damião Danilo Davi Dário Deco Denilson Deodato Dimas Dinho Diógenes Dirceu Djalma Domingos Donizete Dorival Durval Edésio Edgar Edmilson Edson Eduardo Elias Eliseu Elói Emerson Ênio Epaminondas Erasmo Ernesto Estêvão Euclides Evaldo Everaldo Ezequiel Fabrício Fausto Felício Felipe Firmino Flávio Florêncio Francisco Fred Gaspar Genaro Genival Geraldo Germano Getúlio Gildo Gilmar Gilson Givanildo Guido Gumercindo Gustavo Hélio Henrique Heitor Hermes Hipólito Horácio Humberto Hugo Iago Igor Inácio Irineu Isaías Ítalo Ivan Ivanildo Jacó Jailson Jair Jairo Jarbas Jeferson Jeremias Jerônimo Joaquim João Joca Jorge Josué Josias Juarez Jucá Julião Juca Juliano Jurandir Juvenal Kaio Kauã Kléber Ladislau Laércio Lauro Lázaro Leandro Leôncio Leopoldo Lineu Lourival Luan Luiz Macedo Macário Maicon Malaquias Manoel Marcelo Márcio Marcos Mário Mateus Matias Maurício Mauro Maxwell Miguel Milton Moacir Moisés Nando Natalino Neco Nélson Nestor Nicanor Nilo Nilton Nivaldo Norberto Olavo Olegário Onofre Orestes Orlando Oscar Osmar Osvaldo Otacílio Otto Ozéias Pascoal Paulão Pedro Péricles Petrônio Plínio Quincas Quirino Raimundo Ramon Raul Reginaldo Reinaldo Renato Ribamar Ricardo Roberval Robson Rodrigo Rogério Romário Romeu Romualdo Ronaldo Roque Rubens Rui Sálvio Samuel Sandro Saulo Sebastião Serafim Severino Sidnei Sílvio Simão Tadeu Tarcísio Teobaldo Tião Tibúrcio Tomé Toninho Tonico Tupã Ubaldo Ubirajara Uélinton Ulisses Urbano Vagner Valdemar Valdir Valmir Vando Vicente Virgílio Vítor Wagner Waldick Wallace Wanderley Washington Wellington Wesley Wilson Xavier Yuri Zacarias Zaqueu Zeca Zito Zózimo Zuza'''.split()
FC=re.compile('FEMALE|LADY|GIRL|BEAUTY|COWGIRL|IDOL|LASS|MAID|PICNICKER|POKE_KID|REPORTER|SOCIALITE|WAITRESS')
def escolhe(nome,lista,usados):       # mesma inicial sempre que der; estável de uma rodada para outra
    s=sum(ord(c)*(i+7) for i,c in enumerate(nome)); ini=nome[0].upper(); base=lambda c:c.upper().translate(str.maketrans('ÁÂÃÉÊÍÓÔÚ','AAAEEIOOU'))
    for op in ([x for x in lista if base(x[0])==ini and x not in usados],[x for x in lista if x not in usados]):
        if op: return op[s%len(op)]
def troca():
    J={}; org={}
    for f in sorted(glob.glob(R+'res/trainers/data/*.json')):
        b=os.path.relpath(f,R).replace(os.sep,'/'); J[f]=open(f).read()
    r=subprocess.run(['git','grep','-h','--full-name','-o','"name": ".*"','fe02bc64','--','res/trainers/data'],cwd=R,capture_output=True,text=True).stdout.splitlines()
    k=subprocess.run(['git','grep','-l','"name": ".*"','fe02bc64','--','res/trainers/data'],cwd=R,capture_output=True,text=True).stdout.splitlines()
    assert len(r)==len(k); org={os.path.basename(a):b[9:-1] for a,b in zip(k,r)}
    M={}; uf,um=set(),set()
    for f,t in J.items():
        n=org[os.path.basename(f)]; c=re.search(r'TRAINER_CLASS_(\w+)',t)[1]; fem=bool(FC.search(c)) and 'MALE' not in c.replace('FEMALE','')
        if n in FIXO: p=FIXO[n]
        elif n in ('-',''): p=n
        else:
            if (n,fem) not in M: M[n,fem]=escolhe(n,FEM if fem else MAS,uf if fem else um); (uf if fem else um).add(M[n,fem])
            p=M[n,fem]
        novo=re.sub(r'"name": ".*?"','"name": "%s"'%p,t,count=1)
        if novo!=t: open(f,'w').write(novo)
    json.dump({f'{a}|{"f" if b else "m"}':c for (a,b),c in sorted(M.items())},open(R+'ferramentas/nomes_treinadores.json','w'),ensure_ascii=False,indent=0)
    print(len(M),'nomes;',max((len(x) for x in M.values())),'letras no maior')
def emblema():          # "EP" inclinado, celeste e branco, no lugar do G
    import numpy as np
    from PIL import Image,ImageDraw
    from scipy import ndimage as nd
    p=R+'res/trainers/classes/.shared/enc_galactic.png'; i=Image.open(p); q=i.getpalette(); e=4; m=Image.new('L',(128*e,128*e)); d=ImageDraw.Draw(m); s=lambda x,y:((x+(64-y)*.22)*e,y*e)
    pol=lambda pts:d.polygon([s(*a) for a in pts],fill=255)
    pol([(18,14),(60,14),(56,30),(34,30),(34,54),(54,54),(50,70),(34,70),(34,98),(60,98),(56,114),(18,114)])
    pol([(66,14),(98,14),(110,26),(110,56),(98,70),(82,70),(82,114),(66,114)]); d.polygon([s(82,30),s(94,30),s(94,54),s(82,54)],fill=0)
    g=np.array(m.resize((128,128),Image.BOX))>127; o=nd.binary_dilation(g,iterations=3); z=np.zeros((128,128),'u1'); z[o]=2; faixa=np.array([9,8,6,5,4,3]); y=np.mgrid[:128,:128][0]; z[g]=faixa[np.clip((y-14)*6//101,0,5)][g]
    for k,c in {3:(41,98,148),4:(74,139,197),5:(115,180,238),6:(156,205,246),7:(180,222,255),8:(222,238,255),9:(255,255,255)}.items(): q[k*3:k*3+3]=c
    n=Image.fromarray(z,'P'); n.putpalette(q); n.save(p,bits=open(p,'rb').read(25)[24])
if __name__=='__main__': troca(); emblema()
