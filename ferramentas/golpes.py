# golpes.py [pasta]: golpes próprios dos Pokémon do Brasil, com animação, nível em que aprendem, e MTs coerentes com tipo e corpo
import re,sys,glob
R=(sys.argv[1] if len(sys.argv)>1 and __name__=='__main__' else '/home/user/pokemon-brasil').rstrip('/')+'/'
rd=lambda f:open(R+f,encoding='utf8').read()
def wr(f,t): open(R+f,'w',encoding='utf8').write(t)
def st(k,n,ch=0,eu=False): return dict(moveEffect='MOVE_EFFECT_STAT_'+('PLUS' if eu else 'MINUS'),**{k:n},**({'self':'TRUE'} if eu else {}),**({'chance':ch} if ch else {}))
def ef(e,ch=0): return dict(moveEffect='MOVE_EFFECT_'+e,**({'chance':ch} if ch else {}))
# chave: (nome, desc1, desc2, tipo, F/E/S, poder, precisão, PP, efeitos, marcas, prelúdio, animação base, {espécie: nível})
C=dict(kontakt='makesContact',som='soundMove')
M=[
('PINHAO','Chuva de Pinhão','Atira pinhões de duas a','cinco vezes seguidas.','GRASS','F',25,95,15,[],dict(strikeCount=0,multi=1),'folhas','BulletSeed',dict(PINHAPIO=18,GRALPINHA=18,GRALHUCA=18)),
('ARAUCARIA','Copa Espinhenta','Golpe com a copa da araucária','que aumenta a Defesa.','GRASS','F',90,100,10,[st('defense',1,100,True)],dict(makesContact='TRUE'),'folhas','NeedleArm',dict(GRALHUCA=42)),
('BOTE_DA_ONCA','Bote da Onça','Salta da moita e sempre','ataca primeiro.','FIGHTING','F',60,100,10,[],dict(makesContact='TRUE',priority=1,criticalHitStage=1),'folhas','NightSlash',dict(FILHONCA=18,BRASONCA=18,ONCALOR=18)),
('ESTURRO','Esturro','Rugido em brasa que pode','fazer o alvo recuar.','FIRE','F',95,100,10,[ef('FLINCH',30)],dict(soundMove='TRUE'),'voz','FlameBurst',dict(ONCALOR=42)),
('MARACATU','Maracatu Trovão','Batuque elétrico que pode','paralisar o alvo.','ELECTRIC','E',75,100,15,[ef('PARALYSIS',30)],dict(soundMove='TRUE'),'notas','Thunder',dict(MANGUECO=22,PARABOLEJO=22,MANGUEBIT=22)),
('BATIDA_DO_MANGUE','Batida do Mangue','Tambor que faz a lama subir','e reduz a Velocidade.','WATER','E',95,100,10,[st('speed',1,100)],dict(soundMove='TRUE'),'notas','MuddyWater',dict(MANGUEBIT=42)),
('PICHACAO','Pichação','Borrifa tinta tóxica. Pode','reduzir a Precisão.','POISON','F',80,100,15,[st('accuracy',1,30)],{},'faiscas','GunkShot',dict(POMBICHO=23,PICHOMBO=23)),
('ENCANTO_DO_BOTO','Encanto do Boto','Charme de festa junina que','pode confundir.','FAIRY','E',80,100,15,[ef('CONFUSION',30)],{},'coracoes','DazzlingGleam',dict(BOTINHO=23,BOTOLABIA=23)),
('URRO_FEDIDO','Urro Fedido','Urro da boca da barriga, tão','fedido que pode envenenar.','DARK','F',90,100,10,[ef('POISON',30)],dict(soundMove='TRUE'),'fumaca','HyperVoice',dict(MAPINGOR=30)),
('CEM_OLHOS','Cem Olhos','Fita o alvo com olhos de','fogo. Pode queimar.','GHOST','E',85,100,10,[ef('BURN',30)],{},'fantasma','Eruption',dict(BOITACHA=30)),
('RESSUSCITA_BOI','Ressuscita Boi','Dança do boi que renasce.','Cura metade do dano.','FAIRY','F',80,100,10,[dict(moveEffect='MOVE_EFFECT_ABSORB',**{'argument':'50'})],dict(makesContact='TRUE',healingMove='TRUE'),'notas','PlayRough',dict(BUMBRASA=30)),
('CABO_ELETRICO','Bondinho Solto','Solta o bondinho no cabo.','Pode paralisar.','ELECTRIC','F',90,95,10,[ef('PARALYSIS',20)],dict(makesContact='TRUE'),'faiscas','WildCharge',dict(BONDIM=30,BONDACU=30)),
('LINHA_DO_EQUADOR','Linha do Equador','Calor e gelo de uma vez.','Queima ou congela.','ICE','E',90,100,10,[ef('BURN',20),ef('FREEZE_OR_FROSTBITE',10)],{},'brilho','TriAttack',dict(EQUADIM=30)),
('PUXA_LATEX','Puxa-Látex','Gruda látex no alvo e','reduz a Velocidade.','POISON','E',75,100,15,[st('speed',1,100)],{},'bolhas','SludgeBomb',dict(LATEXIM=23,SERINGOR=23)),
('RODA_DE_TERERE','Roda de Tereré','Jorro de erva gelada que','cura metade do dano.','WATER','E',75,100,10,[dict(moveEffect='MOVE_EFFECT_ABSORB',**{'argument':'50'})],dict(healingMove='TRUE'),'bolhas','GigaDrain',dict(GUAMPARE=30)),
('BANHO_DE_ACAI','Banho de Açaí','Banho roxo que pode','reduzir a Def. Esp.','DARK','E',85,100,15,[st('spDef',1,30)],{},'bolhas','DarkPulse',dict(ACAITO=23,TUCACAI=23)),
('CAPIM_DOURADO','Capim-Dourado','Fios de ouro que podem','reduzir o Ataque.','STEEL','E',85,100,15,[st('attack',1,30)],{},'brilho','MagicalLeaf',dict(MANDALOURO=30)),
('MEIA_LUA','Meia-Lua','Chute giratório de capoeira','com alta chance crítica.','FIGHTING','F',85,95,15,[],dict(makesContact='TRUE',criticalHitStage=1),'notas','RollingKick',dict(GINGABAU=27)),
('VENTO_TERRAL','Vento Terral','Embala a jangada na onda.','Aumenta a Velocidade.','WATER','F',70,100,15,[st('speed',1,100,True)],dict(makesContact='TRUE'),'vento','Waterfall',dict(JANGADIM=27)),
('MOINHO_DE_SAL','Moinho de Sal','Joga sal grosso, que fere','o alvo todo turno.','ROCK','E',60,100,15,[ef('SALT_CURE')],{},'vento','PowerGem',dict(CATASSAL=30)),
('RENDA_DE_BILRO','Renda de Bilro','Prende o alvo na renda e','reduz a Velocidade.','BUG','E',75,100,15,[st('speed',1,100)],{},'teia','SilverWind',dict(BILRENDA=27)),
('MAU_OLHADO','Mau-Olhado','Espelhos que devolvem o mal.','Podem reduzir a Defesa.','STEEL','F',85,100,15,[st('defense',1,30)],{},'brilho','MirrorShot',dict(GUERRESPELHO=27)),
('BUSCAPE','Buscapé','Fogo de São João que corre','antes de todo mundo.','FIRE','E',60,100,15,[],dict(priority=1),'faiscas','FlameBurst',dict(ESTANCHAMA=23)),
('PEGADA_VIRADA','Pegada Virada','Rastro ao contrário que','pode confundir.','GRASS','F',90,100,10,[ef('CONFUSION',30)],dict(makesContact='TRUE'),'fogo','LeafBlade',dict(CURUPIRO=36)),
('CANTO_DA_IARA','Canto da Iara','Canto do fundo do rio que','pode confundir.','WATER','E',95,100,10,[ef('CONFUSION',30)],dict(soundMove='TRUE'),'notas','Surf',dict(IARAPEMA=36)),
('PE_DE_VENTO','Pé de Vento','Rodopio travesso que pode','fazer o alvo recuar.','FLYING','E',85,100,10,[ef('FLINCH',30)],{},'vento','AirSlash',dict(SACIROL=36)),
('TEPUI','Queda do Tepui','Desaba o paredão no alvo.','Pode reduzir a Defesa.','ROCK','F',100,90,10,[st('defense',1,30)],{},'pedras','RockSlide',dict(RORAIPO=36)),
('CUPIM_ACESO','Cupim Aceso','Enxame de luz que pode','reduzir a Precisão.','BUG','E',85,100,15,[st('accuracy',1,30)],{},'brilho','SignalBeam',dict(CUPILUZ=30)),
('PASSO_JURASSICO','Passo Jurássico','Pisada de Sousa que pode','fazer o alvo recuar.','DRAGON','F',85,100,10,[ef('FLINCH',20)],dict(makesContact='TRUE'),'pedras','Stomp',dict(SOUSINHO=27,SOUSAURO=27)),
('PINTURA_VIVA','Pintura Viva','Bichos rupestres atacam.','Aumentam o At. Esp.','GHOST','E',80,100,10,[st('spAtk',1,30,True)],{},'fantasma','AncientPower',dict(PINTUVARA=31)),
('MOQUECA','Moqueca Quente','Caldo fervendo que tem boa','chance de queimar.','FIRE','E',85,100,10,[ef('BURN',30)],{},'fumaca','LavaPlume',dict(PANELARO=31)),
('FRUTA_DO_LOBO','Fruta-do-Lobo','Lança a lobeira com a mente.','Pode subir o At. Esp.','PSYCHIC','E',80,100,15,[st('spAtk',1,30,True)],{},'brilho','Psychic',dict(GUARAZINHO=23,GUARAPLANO=23)),
('ET_DE_VARGINHA','Contato','Luz do terreno baldio que','pode confundir.','PSYCHIC','E',90,100,10,[ef('CONFUSION',20)],{},'brilho','AuroraBeam',dict(VARGINIX=31)),
('DE_BOA','De Boa','Fica de boa na lagoa e','recupera metade dos PS.','NORMAL','S',0,0,5,'EFFECT_RESTORE_HP',dict(healingMove='TRUE'),'bolhas','Recover',dict(CAPIVARO=31)),
('RIO_VOADOR','Rio Voador','Despenca a chuva de um rio','inteiro. Voador e Água.','FLYING','E',110,90,5,'EFFECT_TWO_TYPED_MOVE',dict(argument='{ .type = TYPE_WATER }'),'vento','Hurricane',dict(AEROARA=50)),
('PERDEU_PLAYBOY','Perdeu, Playboy','Passa de moto e leva o','item do alvo.','DARK','F',75,100,10,'EFFECT_STEAL_ITEM',dict(makesContact='TRUE'),'fumaca','Thief',dict(ASSALTOMON=23)),
('FIO_DE_COBRE','Fio de Cobre','Descarga do poste. Pode','subir o At. Esp.','ELECTRIC','E',85,100,10,[st('spAtk',1,30,True)],{},'faiscas','Discharge',dict(NOION=36)),
('COCO_NA_CUCA','Coco na Cuca','Derruba um coco que pode','fazer o alvo recuar.','GRASS','F',90,100,10,[ef('FLINCH',30)],{},'folhas','SeedBomb',dict(REDENGO=31)),
('OLEO_QUENTE','Óleo Quente','Fritura caprichada que pode','queimar o alvo.','FIRE','F',85,100,10,[ef('BURN',30)],dict(makesContact='TRUE'),'fumaca','FlareBlitz',dict(COXINHOTO=22,COXINHAO=22)),
('PASTEL_DE_VENTO','Pastel de Vento','Sopro quente de feira que','aumenta a Velocidade.','FLYING','E',75,100,15,[st('speed',1,100,True)],{},'vento','AirCutter',dict(PASTELVENTO=30)),
('CURA_MINEIRA','Queijada','Peso de queijo curado que','aumenta a Defesa.','ROCK','F',80,100,10,[st('defense',1,100,True)],dict(makesContact='TRUE'),'pedras','RockSlide',dict(QUEIJIM=27,QUEIJORRO=27)),
('CAFE_DAS_TRES','Café das Três','Café passado na hora. Pode','subir o At. Esp.','GHOST','E',85,100,10,[st('spAtk',1,30,True)],{},'fumaca','ShadowBall',dict(COADORZAO=31)),
('CANTO_DA_BALEIA','Canto Franco','Canto gelado do Sul que','reduz a Velocidade.','ICE','E',85,100,10,[st('speed',1,100)],dict(soundMove='TRUE'),'notas','AuroraBeam',dict(FRANCALEIA=36)),
('VACINA_DO_SAPO','Vacina do Sapo','Kambô que envenena de','verdade o alvo.','POISON','E',70,100,10,[ef('TOXIC',50)],{},'bolhas','SludgeBomb',dict(FOLHAPO=24,KAMBOLHA=24)),
('RABO_DE_ARRAIA','Rabo de Arraia','Chute de ponta-cabeça que','ataca primeiro.','FIGHTING','F',60,100,15,[],dict(makesContact='TRUE',priority=1),'notas','RollingKick',dict(BERIMICO=27)),
('CANTO_DE_CHUVA','Peitada do Galo','Peita o alvo no ar e pode','subir o Ataque.','FLYING','F',85,100,10,[st('attack',1,30,True)],dict(makesContact='TRUE'),'vento','SkyAttack',dict(GALOCAMPO=30)),
('SAL_GROSSO','Sal Grosso','Placas de sal que ferem o','alvo todo turno.','ROCK','F',60,100,10,[ef('SALT_CURE')],{},'pedras','RockThrow',dict(CAMARSAL=30)),
('BATUQUE_DE_PINCA','Pata de Guaiamum','Pinçada de mangue com alta','chance crítica.','WATER','F',85,95,10,[],dict(makesContact='TRUE',criticalHitStage=1),'bolhas','Crabhammer',dict(GUAIAZUL=30)),
('VAZANTE','Vazante','Leva a cheia do Pantanal.','Pode recuar o alvo.','WATER','E',85,100,10,[ef('FLINCH',20)],{},'vento','Surf',dict(TUIUVENTO=30)),
('SETIMO_FILHO','Sétimo Filho','Ataque da lua cheia que','aumenta o Ataque.','DARK','F',85,100,10,[st('attack',1,30,True)],dict(makesContact='TRUE'),'fogo','Crunch',dict(LOBISERIO=1)),
('VIRA_LATA','Raça Pura Rua','Mordida de rei da rua. Pode','subir o Ataque.','NORMAL','F',85,100,10,[st('attack',1,30,True)],dict(makesContact='TRUE'),'voz','Crunch',dict(CARAMELIM=22,CARAMELORD=22)),
('GATO_DE_LUZ','Gato de Luz','Puxa energia do vizinho e','cura metade do dano.','ELECTRIC','E',75,100,10,[dict(moveEffect='MOVE_EFFECT_ABSORB',**{'argument':'50'})],dict(healingMove='TRUE'),'faiscas','ChargeBeam',dict(GATONET=30)),
('VENCE_HOJE','Vence Hoje','Cobrança com juros. Pode','subir o At. Esp.','GHOST','E',80,100,10,[st('spAtk',1,30,True)],{},'fantasma','ShadowBall',dict(BOLETREVAS=30)),
('LIGACAO_A_COBRAR','Chamada a Cobrar','Alô? Quem fala? Pode','confundir o alvo.','PSYCHIC','E',85,100,10,[ef('CONFUSION',30)],dict(soundMove='TRUE'),'notas','Psybeam',dict(ORELHUDO=30)),
('FUSCA_AZUL','Fusca Azul!','Soquinho no braço que','ataca primeiro.','STEEL','F',60,100,15,[],dict(makesContact='TRUE',priority=1,punchingMove='TRUE'),'fumaca','BulletPunch',dict(FUSCARAVELHO=30)),
('CHIFRE_FLORIDO','Chifre Florido','Marrada de cacto que','aumenta a Defesa.','GRASS','F',80,100,10,[st('defense',1,100,True)],dict(makesContact='TRUE'),'folhas','Megahorn',dict(MANDACABRA=30)),
('RASTRO_FALSO','Rastro Falso','Bote na poeira que pode','reduzir a Precisão.','GROUND','F',85,100,10,[st('accuracy',1,30)],{},'vento','Dig',dict(CALANGACO=30)),
('ARRASTA_PE','Arrasta-Pé','Forró bom que aumenta','a Velocidade.','BUG','E',70,100,15,[st('speed',1,100,True)],dict(soundMove='TRUE',danceMove='TRUE'),'notas','SilverWind',dict(SANFOLAGARTA=20,FORROBLETA=20)),
('PULA_FOGUEIRA','Pula-Fogueira','Salta por cima do alvo e','pode queimar.','FIRE','E',85,100,10,[ef('BURN',30)],{},'fogo','FlameBurst',dict(FOGUEIRIM=30)),
('CORTOU_NA_MAO','Cortou na Mão','Linha de cerol com alta','chance crítica.','STEEL','F',80,95,15,[],dict(makesContact='TRUE',criticalHitStage=1,slicingMove='TRUE'),'vento','AirSlash',dict(PIPACEROL=30)),
('ESCAMA_DE_RUBI','Escama de Rubi','Rabada de pedras. Pode','subir a Defesa.','DRAGON','F',85,100,10,[st('defense',1,30,True)],dict(makesContact='TRUE'),'brilho','DragonTail',dict(PIRARUBI=33)),
('FLOR_DA_NOITE','Flor da Noite','Perfume de lua cheia que','cura metade do dano.','GRASS','E',75,100,10,[dict(moveEffect='MOVE_EFFECT_ABSORB',**{'argument':'50'})],dict(healingMove='TRUE'),'brilho','PetalDance',dict(VITOREGIA=30)),
('OLHO_ABERTO','Olho Aberto','Olhar sem sono que','aumenta a Velocidade.','PSYCHIC','E',70,100,15,[st('speed',1,100,True)],{},'fantasma','Extrasensory',dict(GUARANOLHO=27)),
('TREMOR_DO_JAMBU','Tremor do Jambu','Caldo que adormece a boca.','Pode paralisar.','WATER','E',80,100,10,[ef('PARALYSIS',30)],{},'bolhas','Scald',dict(TACACAO=30)),
('CARGA_DE_BARRO','Carga de Barro','Investida de búfalo. Pode','reduzir a Defesa.','GROUND','F',90,100,10,[st('defense',1,30)],dict(makesContact='TRUE'),'pedras','HighHorsepower',dict(MARAJOAR=33)),
('FAROL_NO_BREU','Farol no Breu','Olhos acesos no rio. Pode','reduzir a Precisão.','DARK','E',90,100,10,[st('accuracy',1,30)],{},'fantasma','DarkPulse',dict(BUIUNA=1)),
('RASANTE_DO_PAMPA','Rasante do Pampa','Quero-quero! Voa em brasa','e ataca primeiro.','FIRE','F',60,100,15,[],dict(makesContact='TRUE',priority=1),'voz','FlameCharge',dict(QUEROQUENTE=30)),
('NANA_NENEM','Nana, Neném','A Cuca vem pegar! Pode','fazer o alvo dormir.','POISON','E',85,100,10,[ef('SLEEP',20)],{},'notas','Sludge',dict(CUCABRA=36)),
('PISA_DA_UVA','Pisa da Uva','Dança da vindima que pode','fazer o alvo recuar.','GRASS','F',90,100,10,[ef('FLINCH',20)],dict(makesContact='TRUE'),'folhas','Stomp',dict(VINHEDOR=33)),
('GALOPE_EM_CHAMAS','Galope em Chamas','Dispara soltando fogo. Pode','subir a Velocidade.','FIRE','F',90,100,10,[st('speed',1,30,True)],dict(makesContact='TRUE'),'fogo','FlameWheel',dict(MULACEFA=1)),
('ABRACO_SECO','Abraço Seco','Galhos que sugam a vida.','Cura metade do dano.','GHOST','F',75,100,10,[dict(moveEffect='MOVE_EFFECT_ABSORB',**{'argument':'50'})],dict(makesContact='TRUE',healingMove='TRUE'),'fantasma','HornLeech',dict(CORPISSECO=30)),
('SURRA_DA_CAIPORA','Surra da Caipora','Castigo de quem caça sem','pedir. Pode recuar.','GRASS','F',85,100,10,[ef('FLINCH',30)],dict(makesContact='TRUE'),'fumaca','PowerWhip',dict(CAIPORCO=33)),
('ASSOBIO_DA_NOITE','Assobio da Noite','Fiiit! Agouro de Matinta','que pode confundir.','DARK','E',85,100,10,[ef('CONFUSION',30)],dict(soundMove='TRUE'),'fantasma','Snarl',dict(MATINTUBA=33)),
('A_MATA_CALA','A Mata Cala','Canto raro. Pode reduzir','o At. Esp. do alvo.','FAIRY','E',80,100,10,[st('spAtk',1,30)],dict(soundMove='TRUE'),'notas','DazzlingGleam',dict(UIRAPURO=30)),
('PASSO_DO_FREVO','Passo do Frevo','Tesoura e parafuso! Aumenta','a Velocidade.','FIGHTING','F',70,100,15,[st('speed',1,100,True)],dict(makesContact='TRUE',danceMove='TRUE'),'notas','TripleKick',dict(FREVOLIM=30)),
('PRIMEIRA_MANHA','Primeira Manhã','O rugido que fez o dia.','Pode queimar.','FIRE','E',100,100,5,[ef('BURN',30)],{},'fogo','Eruption',dict(GUARACOL=1)),
('VEU_DE_JACI','Véu de Jaci','Luar antigo que pode','subir a Def. Esp.','FAIRY','E',95,100,5,[st('spDef',1,50,True)],{},'brilho','Moonblast',dict(JACILUNA=1)),
('TAMBOR_DE_TUPA','Tambor de Tupã','O primeiro trovão. Pode','paralisar o alvo.','ELECTRIC','F',100,100,5,[ef('PARALYSIS',30)],dict(soundMove='TRUE'),'faiscas','Thunder',dict(TUPANA=1)),
('CURVA_DE_CONCRETO','Curva de Arco','Coluna de palácio. Pode','subir a Defesa.','ROCK','F',90,100,10,[st('defense',1,30,True)],dict(makesContact='TRUE'),'pedras','StoneEdge',dict(CANDANGOLEM=33)),
('CAROCO_DE_PEQUI','Caroço de Pequi','Espinhos de duas a cinco','vezes. Não morda!','GRASS','F',25,95,15,[],dict(strikeCount=0,multi=1),'folhas','PinMissile',dict(PEQUIZOURO=27)),
('ABRACO_DE_ACO','Abraço de Aço','Aperto de sucuri que','reduz a Velocidade.','STEEL','F',80,100,10,[st('speed',1,100)],dict(makesContact='TRUE'),'brilho','Bind',dict(SUCURIACO=33)),
('CARETA_DE_PROA','Careta de Proa','Espanta azar e pode','reduzir o Ataque.','DARK','F',85,100,10,[st('attack',1,30)],dict(makesContact='TRUE'),'voz','Crunch',dict(CARRANCUDO=33)),
('PAREDAO_DE_SOM','Paredão de Som','Tira o pé do chão! Pode','fazer o alvo recuar.','ELECTRIC','E',95,100,10,[ef('FLINCH',20)],dict(soundMove='TRUE'),'notas','HyperVoice',dict(TRIOELTRO=36)),
('PELEJA_EM_VERSO','Peleja em Verso','Rima afiada que pode','subir o At. Esp.','PSYCHIC','E',80,100,10,[st('spAtk',1,30,True)],dict(soundMove='TRUE'),'notas','Psychic',dict(CORDELIRIO=30)),
('POROROCA','Pororoca','Onda que sobe o rio. Pode','fazer o alvo recuar.','WATER','F',100,90,10,[ef('FLINCH',30)],{},'vento','Waterfall',dict(POROROCACO=1)),
]
PRE=dict(
notas=['createvisualtask AnimTask_MusicNotesRainbowBlend, 2','playsewithpan SE_M_SING, SOUND_PAN_ATTACKER']+sum([[f'createsprite gSlowFlyingMusicNotesSpriteTemplate, ANIM_ATTACKER, 2, {a}, 0, {b}, 0','delay 5'] for a,b in ((0,0),(1,1),(2,3),(3,0))],[])+['waitforvisualfinish','createvisualtask AnimTask_MusicNotesClearRainbowBlend, 2'],
voz=['playsewithpan SE_M_UPROAR, SOUND_PAN_ATTACKER','createvisualtask AnimTask_BlendMonInAndOut, 3, ANIM_ATTACKER, RGB_RED, 12, 2, 2','createsprite gHyperVoiceRingSpriteTemplate, ANIM_ATTACKER, 0, 45, 0, 0, 0, 0, 0, 1','delay 10','createsprite gHyperVoiceRingSpriteTemplate, ANIM_ATTACKER, 0, 45, 0, 0, 0, 0, 0, 1','createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 16, 1'],
folhas=['playsewithpan SE_M_POISON_POWDER, SOUND_PAN_ATTACKER','call CreateRazorLeaves'],
faiscas=['playsewithpan SE_M_THUNDERBOLT2, SOUND_PAN_ATTACKER']+sum([[f'createsprite gSparkElectricitySpriteTemplate, ANIM_ATTACKER, 0, {a}, 24, 165, 10, ANIM_ATTACKER, 1, 1','delay 4'] for a in (0,60,128,190)],[]),
coracoes=['playsewithpan SE_M_CHARM, SOUND_PAN_ATTACKER']+[f'createsprite gRedHeartBurstSpriteTemplate, ANIM_ATTACKER, 3, {a}, {b}' for a,b in ((160,-32),(-256,-40),(128,-16),(416,-38),(-128,-22),(-384,-31))],
fumaca=['playsewithpan SE_M_SAND_ATTACK, SOUND_PAN_ATTACKER','createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 16, 1']+[f'createsprite gBlackSmokeSpriteTemplate, ANIM_ATTACKER, 4, 0, {a}, {b}, {c}, 50' for a,b,c in ((-12,104,0),(-6,72,1),(6,72,0),(14,104,1))],
fantasma=['playsewithpan SE_M_NIGHTMARE, SOUND_PAN_ATTACKER','createvisualtask AnimTask_BlendMonInAndOut, 3, ANIM_ATTACKER, RGB_PURPLE, 14, 2, 2','createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 24, 1'],
brilho=['playsewithpan SE_M_MOONLIGHT, SOUND_PAN_ATTACKER']+sum([[f'createsprite gMoonlightSparkleSpriteTemplate, ANIM_ATTACKER, 40, {a}, 0','delay 6'] for a in (-12,-24,21,0,10)],[])+['createvisualtask AnimTask_BlendMonInAndOut, 3, ANIM_ATTACKER, RGB_WHITE, 12, 1, 1'],
bolhas=['playsewithpan SE_M_BUBBLE, SOUND_PAN_ATTACKER']+['createsprite gSmallDriftingBubblesSpriteTemplate, ANIM_ATTACKER, 4, 0, 0','delay 2']*6,
vento=['playsewithpan SE_M_GUST, SOUND_PAN_ATTACKER','createvisualtask AnimTask_TranslateMonEllipticalRespectSide, 2, ANIM_ATTACKER, 12, 6, 2, 3']+sum([[f'createsprite gFlyingSandCrescentSpriteTemplate, ANIM_ATTACKER, 40, {a}, {b}, 96, 1','delay 6'] for a,b in ((10,2304),(90,2048),(50,2560))],[]),
teia=['playsewithpan SE_M_STRING_SHOT, SOUND_PAN_ATTACKER','createvisualtask AnimTask_BlendMonInAndOut, 3, ANIM_ATTACKER, RGB_WHITE, 12, 2, 1','createsprite gSpiderWebSpriteTemplate, ANIM_ATTACKER, 2, 0, 0, FALSE'],
pedras=['playsewithpan SE_M_ROCK_THROW, SOUND_PAN_ATTACKER','createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 0, 4, 12, 1']+[f'createsprite gRockFragmentSpriteTemplate, ANIM_ATTACKER, 2, {a}, 0, {b}, {c}, 14, {d}' for a,b,c,d in ((0,20,24,2),(5,-20,24,1),(0,20,-24,2),(-5,-20,-24,2))],
fogo=['playsewithpan SE_M_FLAME_WHEEL, SOUND_PAN_ATTACKER']+sum([[f'createsprite gFireSpiralOutwardSpriteTemplate, ANIM_ATTACKER, 3, 0, 0, 56, {a}','delay 2'] for a in range(0,12,2)],[]))
cam=lambda k:'Br'+''.join(x.capitalize() for x in k.split('_'))
def main():
    ini,fim='    // golpes do Brasil\n','    // fim dos golpes do Brasil\n'
    t=rd('include/constants/moves.h'); t=re.sub(re.escape(ini)+'.*?'+re.escape(fim),'',t,flags=re.S)
    t=t.replace('    MOVES_COUNT = MOVES_COUNT_GEN9,\n','    MOVES_COUNT = MOVES_COUNT_BRASIL,\n')
    t=t.replace("    // Add any custom moves here, not further down!\n","    // Add any custom moves here, not further down!\n"+ini+''.join(f'    MOVE_BR_{m[0]}'+(' = MOVES_COUNT_GEN9' if i==0 else '')+',\n' for i,m in enumerate(M))+'    MOVES_COUNT_BRASIL,\n'+fim); wr('include/constants/moves.h',t)
    t=rd('src/data/moves_info.h'); t=re.sub(re.escape(ini)+'.*?'+re.escape(fim),'',t,flags=re.S); o=ini
    for k,n,a,b,ty,c,pw,ac,pp,fx,fl,pre,base,ap in M:
        assert len(n.encode('utf-16-le'))//2<=16,n
        fl=dict(fl); f=fx if isinstance(fx,str) else 'EFFECT_HIT'
        if fl.pop('multi',0): fl.pop('strikeCount'); f='EFFECT_HIT'; fl['multiHit']='TRUE'
        o+=f'    [MOVE_BR_{k}] =\n    {{\n        .name = COMPOUND_STRING("{n}"),\n        .description = COMPOUND_STRING(\n            "{a}\\n"\n            "{b}"),\n        .effect = {f},\n        .power = {pw},\n        .type = TYPE_{ty},\n        .accuracy = {ac},\n        .pp = {pp},\n        .target = {"TARGET_USER" if c=="S" else "TARGET_SELECTED"},\n        .priority = {fl.pop("priority",0)},\n        .category = DAMAGE_CATEGORY_{dict(F="PHYSICAL",E="SPECIAL",S="STATUS")[c]},\n'
        o+=''.join(f'        .{x} = {y},\n' for x,y in fl.items())
        if isinstance(fx,list) and fx:
            its=[]
            for e in fx:
                e=dict(e); arg=e.pop('argument',None); its.append('{\n'+''.join(f'            .{x} = {y},\n' for x,y in e.items())+(f'            {ARG}' if arg else '')+'        }')
            o+='        .additionalEffects = ADDITIONAL_EFFECTS('+',\n        '.join(its)+'),\n'
        o+=f'        .battleAnimScript = gBattleAnimMove_{cam(k)},\n    }},\n'
    p=t.index('    // Z-Moves') if '    // Z-Moves' in t else t.index('    [MOVE_BREAKNECK_BLITZ]'); wr('src/data/moves_info.h',t[:p]+o+fim+t[p:])
    I,F='// golpes do Brasil\n','// fim dos golpes do Brasil\n'
    t=rd('include/battle_anim_scripts.h'); t=re.sub(re.escape(I)+'.*?'+re.escape(F),'',t,flags=re.S); a='extern const u8 gBattleAnimMove_MalignantChain[];\n'; wr('include/battle_anim_scripts.h',t.replace(a,a+I+''.join(f'extern const u8 gBattleAnimMove_{cam(m[0])}[];\n' for m in M)+F))
    I2,F2='@ golpes do Brasil\n','@ fim dos golpes do Brasil\n'
    t=rd('data/battle_anim_scripts.s'); t=re.sub('\n?'+re.escape(I2)+'.*?'+re.escape(F2),'',t,flags=re.S); s=I2
    for m in M:
        assert f'gBattleAnimMove_{m[12]}::' in t,m[12]
        s+=f'gBattleAnimMove_{cam(m[0])}::\n'+''.join('\t'+l+'\n' for l in PRE[m[11]])+f'\twaitforvisualfinish\n\tgoto gBattleAnimMove_{m[12]}\n\n'
    wr('data/battle_anim_scripts.s',t.rstrip('\n')+'\n\n'+s+F2)
    for f in glob.glob(R+'src/data/pokemon/level_up_learnsets/brasil*.h'):
        t=open(f,encoding='utf8').read()
        def r(q):
            sp=re.sub(r'(?<!^)([A-Z])',r'_\1',q[1]).upper(); L=[x for x in re.findall(r'LEVEL_UP_MOVE\(\s*(\d+), (\w+)\)',q[2]) if not x[1].startswith('MOVE_BR_')]
            L+=[(str(m[13][sp]),'MOVE_BR_'+m[0]) for m in M if sp in m[13]]; L.sort(key=lambda x:int(x[0]))
            return f'static const struct LevelUpMove s{q[1]}LevelUpLearnset[] = {{\n'+''.join(f'    LEVEL_UP_MOVE({int(a):2d}, {b}),\n' for a,b in L)+'    LEVEL_UP_END\n};'
        t2=re.sub(r'static const struct LevelUpMove s(\w+)LevelUpLearnset\[\] = \{(.*?)\};',r,t,flags=re.S); assert t2.count('LEVEL_UP_MOVE')>=t.count('LEVEL_UP_MOVE'),f; open(f,'w',encoding='utf8').write(t2)
    # MTs e professores de golpes
    tms=re.findall(r'F\((\w+)\)',rd('include/constants/tms_hms.h')); tu=[x for x in re.findall(r'MOVE_(\w+)',rd('src/data/tutor_moves.h')) if x!='UNAVAILABLE']
    T=dict(TODOS='TOXIC HAIL HIDDEN_POWER SUNNY_DAY PROTECT RAIN_DANCE FRUSTRATION RETURN DOUBLE_TEAM FACADE SECRET_POWER REST ATTRACT ENDURE MIMIC SLEEP_TALK SNORE SUBSTITUTE SWAGGER PSYCH_UP DOUBLE_EDGE BODY_SLAM',
    GRASS='BULLET_SEED GIGA_DRAIN SOLAR_BEAM FLASH CUT SWORDS_DANCE',FIRE='SUNNY_DAY FLAMETHROWER FIRE_BLAST OVERHEAT',WATER='WATER_PULSE ICE_BEAM BLIZZARD SURF WATERFALL DIVE ICY_WIND',ELECTRIC='THUNDERBOLT THUNDER SHOCK_WAVE FLASH THUNDER_WAVE SWIFT',FIGHTING='FOCUS_PUNCH BULK_UP BRICK_BREAK ROCK_SMASH STRENGTH COUNTER MEGA_PUNCH MEGA_KICK DYNAMIC_PUNCH SEISMIC_TOSS',FLYING='AERIAL_ACE STEEL_WING FLY SWIFT',POISON='SLUDGE_BOMB TAUNT GIGA_DRAIN',FAIRY='CALM_MIND LIGHT_SCREEN REFLECT SAFEGUARD PSYCHIC FLASH METRONOME',DARK='TAUNT THIEF SNATCH TORMENT SHADOW_BALL',GHOST='SHADOW_BALL SKILL_SWAP DREAM_EATER TORMENT SNATCH',STEEL='IRON_TAIL REFLECT STEEL_WING DEFENSE_CURL ROCK_SMASH',ROCK='SANDSTORM ROCK_TOMB EARTHQUAKE ROCK_SMASH ROCK_SLIDE STRENGTH DEFENSE_CURL ROLLOUT EXPLOSION MUD_SLAP',GROUND='EARTHQUAKE DIG SANDSTORM ROCK_TOMB MUD_SLAP',ICE='ICE_BEAM BLIZZARD HAIL ICY_WIND',BUG='GIGA_DRAIN AERIAL_ACE FURY_CUTTER FLASH',DRAGON='DRAGON_CLAW ROAR FLAMETHROWER IRON_TAIL FURY_CUTTER',PSYCHIC='PSYCHIC CALM_MIND SKILL_SWAP LIGHT_SCREEN REFLECT SHADOW_BALL DREAM_EATER THUNDER_WAVE SWIFT',NORMAL='SWIFT HYPER_BEAM SHADOW_BALL')
    B=dict(CARAMELORD='STRENGTH ROAR DIG THIEF IRON_TAIL CUT',CARAMELIM='DIG THIEF IRON_TAIL CUT',GATONET='IRON_TAIL CUT AERIAL_ACE',FUSCARAVELHO='CUT STRENGTH BRICK_BREAK SWORDS_DANCE DIG',MANDACABRA='STRENGTH ROCK_SMASH IRON_TAIL',CALANGACO='CUT STRENGTH AERIAL_ACE BRICK_BREAK SWORDS_DANCE IRON_TAIL',FORROBLETA='AERIAL_ACE SILVER_WIND PSYCHIC',PIPACEROL='CUT SWORDS_DANCE',PIRARUBI='DRAGON_CLAW IRON_TAIL ROAR STRENGTH',VITOREGIA='PSYCHIC',TACACAO='CUT STRENGTH ROCK_SMASH SLUDGE_BOMB',MARAJOAR='STRENGTH ROCK_SMASH IRON_TAIL ROCK_SLIDE SURF',BUIUNA='IRON_TAIL ROAR PSYCHIC DRAGON_CLAW STRENGTH',QUEROQUENTE='SWORDS_DANCE STEEL_WING ROAR',CUCABRA='DREAM_EATER PSYCHIC IRON_TAIL SURF WATER_PULSE FLASH FLAMETHROWER',VINHEDOR='STRENGTH ROCK_SMASH BRICK_BREAK EARTHQUAKE ROCK_TOMB',MULACEFA='STRENGTH ROCK_SMASH EARTHQUAKE IRON_TAIL',CORPISSECO='CUT STRENGTH ROCK_SMASH BRICK_BREAK EARTHQUAKE',CAIPORCO='STRENGTH ROCK_SMASH EARTHQUAKE ROAR DIG FLAMETHROWER',MATINTUBA='PSYCHIC DREAM_EATER CALM_MIND',UIRAPURO='AERIAL_ACE',FREVOLIM='AERIAL_ACE SWORDS_DANCE',GUARACOL='FLY STRENGTH CUT ROAR SOLAR_BEAM EARTHQUAKE CALM_MIND CRUNCH AERIAL_ACE',JACILUNA='CALM_MIND SHADOW_BALL ICE_BEAM STRENGTH DREAM_EATER THUNDERBOLT',TUPANA='BRICK_BREAK BULK_UP FOCUS_PUNCH MEGA_PUNCH ROAR FLASH ICE_PUNCH FIRE_PUNCH THUNDER_PUNCH',CANDANGOLEM='BRICK_BREAK FOCUS_PUNCH MEGA_PUNCH IRON_TAIL',PEQUIZOURO='DIG ROLLOUT DEFENSE_CURL ROCK_SMASH',SUCURIACO='STRENGTH ROAR EARTHQUAKE ROCK_SLIDE',CARRANCUDO='STRENGTH ROCK_SMASH ROAR IRON_TAIL SURF',TRIOELTRO='STRENGTH ROCK_SMASH EARTHQUAKE ROAR OVERHEAT FLASH',CORDELIRIO='PSYCHIC CALM_MIND SHADOW_BALL SKILL_SWAP FLASH DREAM_EATER',POROROCACO='STRENGTH ROCK_SMASH BRICK_BREAK ROAR ROCK_SLIDE IRON_TAIL DRAGON_CLAW',ONCALOR='AERIAL_ACE DIG DRAGON_CLAW CUT STRENGTH ROAR FIRE_PUNCH THUNDER_PUNCH SWORDS_DANCE',GRALHUCA='FLY AERIAL_ACE BRICK_BREAK STRENGTH',MANGUEBIT='BRICK_BREAK DIG SLUDGE_BOMB STRENGTH MUD_SLAP',MAPINGOR='CUT STRENGTH ROAR BRICK_BREAK EARTHQUAKE FOCUS_PUNCH AERIAL_ACE MEGA_PUNCH',BUMBRASA='STRENGTH EARTHQUAKE IRON_TAIL ROAR SWORDS_DANCE',SOUSAURO='EARTHQUAKE STRENGTH CUT DIG BRICK_BREAK SURF',SOUSINHO='DIG CUT STRENGTH',REDENGO='CUT STRENGTH BRICK_BREAK EARTHQUAKE FOCUS_PUNCH AERIAL_ACE ROCK_SLIDE',CURUPIRO='CUT STRENGTH BRICK_BREAK DIG AERIAL_ACE FIRE_PUNCH',IARAPEMA='PSYCHIC CALM_MIND LIGHT_SCREEN HYPER_BEAM',SACIROL='BRICK_BREAK PSYCHIC FLASH',BOTOLABIA='PSYCHIC ATTRACT IRON_TAIL',CAPIVARO='DIG STRENGTH SURF ROCK_SMASH IRON_TAIL CUT',ASSALTOMON='FLAMETHROWER OVERHEAT BRICK_BREAK SLUDGE_BOMB CUT',NOION='SHOCK_WAVE SLUDGE_BOMB BRICK_BREAK',GINGABAU='SWORDS_DANCE AERIAL_ACE ROCK_TOMB EARTHQUAKE ROAR',JANGADIM='CUT ROCK_TOMB FLY',GUARAPLANO='CUT DIG STRENGTH IRON_TAIL FLASH',GUARAZINHO='CUT DIG IRON_TAIL FLASH',VARGINIX='SHOCK_WAVE FLASH THUNDERBOLT METRONOME',AEROARA='HYPER_BEAM PSYCHIC DRAGON_CLAW ROAR EARTHQUAKE',TUCACAI='FLY AERIAL_ACE CUT',PANELARO='EARTHQUAKE LIGHT_SCREEN REFLECT',SERINGOR='STRENGTH CUT EARTHQUAKE',BONDACU='FOCUS_PUNCH BRICK_BREAK THUNDER_PUNCH FIRE_PUNCH ICE_PUNCH',PINTUVARA='PSYCHIC CALM_MIND',GUERRESPELHO='CUT SWORDS_DANCE BRICK_BREAK AERIAL_ACE',BOITACHA='IRON_TAIL PSYCHIC DIG')
    out='// Pokémon Brasil: MTs, MOs e golpes ensinados, por tipo e corpo (gerado por golpes.py)\n'; n=0
    for f in sorted(glob.glob(R+'src/data/pokemon/species_info/brasil*.h')):
        t=open(f,encoding='utf8').read()
        def r(q):
            nonlocal out,n
            sp,b=q[1],q[2]; bs=sp.replace('_MEGA',''); nm=''.join(x.capitalize() for x in bs.split('_'))
            if f's{nm}TeachableLearnset[]' not in out:
                ty=re.findall(r'TYPE_(\w+)',re.search(r'\.types = (.*?),\n',b)[1]); ok=set((T['TODOS']+' '+' '.join(T[x] for x in ty)+' '+B.get(bs,'')).split())
                if sum(map(int,re.findall(r'\.base\w+\s*=\s*(\d+)',b)))>=480: ok.add('HYPER_BEAM')
                L=[x for x in dict.fromkeys(tms+tu) if x in ok]; out+=f'static const u16 s{nm}TeachableLearnset[] = {{\n'+''.join(f'    MOVE_{x},\n' for x in L)+'    MOVE_UNAVAILABLE,\n};\n'; n+=1
            return q[0].replace(b,re.sub(r'\.teachableLearnset = \w+,[^\n]*',f'.teachableLearnset = s{nm}TeachableLearnset,',b))
        t=re.sub(r'\[SPECIES_(\w+)\]\s*=\s*\{(.*?)\n\},',r,t,flags=re.S); open(f,'w',encoding='utf8').write(t)
    wr('src/data/pokemon/brasil_ensinaveis.h',out)
    f=next(x for x in ('src/pokemon.c','src/data/pokemon/species_info.h','src/data.c') if 'teachable_learnsets.h' in rd(x)); t=rd(f)
    if 'brasil_ensinaveis.h' not in t:
        l=next(x for x in t.split('\n') if 'teachable_learnsets.h' in x); t=t.replace(l,l+'\n'+l.replace('teachable_learnsets.h','brasil_ensinaveis.h'),1); wr(f,t)
    print(len(M),'golpes;',n,'espécies com MTs próprias')
def _arg():
    t=rd('src/data/moves_info.h'); b=t[t.index('[MOVE_GIGA_DRAIN]'):]; return re.search(r'\.moveEffect = MOVE_EFFECT_ABSORB,\s*(\.\w+[^\n]*\n)',b)[1]
ARG=_arg()
if __name__=='__main__': main()
