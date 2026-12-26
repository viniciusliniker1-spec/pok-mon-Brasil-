"""golpes_ds.py JOGO_GBA FERRAMENTAS_GBA: golpes brasileiros e modernos no Platinum (dados, efeitos, animações)."""
import sys,os,re,json,shutil,textwrap
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; G=sys.argv[1].rstrip('/')+'/'; F=sys.argv[2]; sys.argv=['x']; sys.path.insert(0,F)
import golpes as g
INFO=open(G+'src/data/moves_info.h',encoding='utf8').read()
existe=[x for x in open(D+'generated/moves.txt').read().split() if x!='MAX_MOVES']; ORIG=existe[:468]
FADA='TYPE_MYSTERY'   # o tipo ??? vira o tipo Fada
snake=lambda s:re.sub(r'(?<!^)(?=[A-Z])','_',s).lower()
# animação do GBA que o Platinum não tem
ANIM=dict(dazzling_gleam='luster_purge',flame_burst='fire_blast',play_rough='covet',scald='hydro_pump',high_horsepower='stomp',flame_charge='flame_wheel',horn_leech='giga_drain',snarl='dark_pulse',moonblast='mist_ball',dragon_tail='dragon_rush',wild_charge='volt_tackle',triple_kick='triple_kick')
# novos efeitos secundários: nome, subscript, em quem
NOVOS=[('RAISE_SPEED_HIT','SPEED_UP_1_STAGE','TO_ATTACKER',0),('RAISE_SP_DEF_HIT','SP_DEFENSE_UP_1_STAGE','TO_ATTACKER',0),('SLEEP_HIT','SLEEP','TO_DEFENDER',0),('RAISE_SP_ATK_SP_DEF_SPEED','','',0)][:3]
E1=dict(PARALYSIS='PARALYZE_HIT',BURN='BURN_HIT',FLINCH='FLINCH_HIT',POISON='POISON_HIT',CONFUSION='CONFUSE_HIT',TOXIC='BADLY_POISON_HIT',SLEEP='SLEEP_HIT',ABSORB='RECOVER_HALF_DAMAGE_DEALT',SALT_CURE='LOWER_DEFENSE_HIT')
UP=dict(attack='RAISE_ATTACK_HIT',defense='RAISE_DEF_HIT',spAtk='RAISE_SP_ATK_HIT',spDef='RAISE_SP_DEF_HIT',speed='RAISE_SPEED_HIT')
DN=dict(attack='LOWER_ATTACK_HIT',defense='LOWER_DEFENSE_HIT',spAtk='LOWER_SP_ATK_HIT',spDef='LOWER_SP_DEF_HIT',speed='LOWER_SPEED_HIT',accuracy='LOWER_ACCURACY_HIT')
DESC=dict(MOINHO_DE_SAL='Joga sal grosso nos olhos. Pode reduzir a Defesa.',SAL_GROSSO='Placas de sal que corroem. Podem reduzir a Defesa.',LINHA_DO_EQUADOR='Calor e gelo de uma vez. Pode queimar o alvo.',RIO_VOADOR='Despenca a chuva de um rio inteiro no alvo.')
def desc(t): 
    L=textwrap.wrap(re.sub(r'\s+',' ',t),23); assert len(L)<=5,t; return [x+'\n' for x in L[:-1]]+[L[-1]]
def grava(k,nome,ds,tipo,cl,pw,ac,pp,ef,ch,pr,contato,anim,alvo=None):
    st=k.lower(); d=D+f'res/moves/{st}/'; os.makedirs(d,exist_ok=True); assert os.path.exists(D+f'res/moves/{anim}/anim.s'),(k,anim)
    fl=['MOVE_FLAG_CAN_PROTECT','MOVE_FLAG_CAN_MIRROR_MOVE'] if cl!='STATUS' else ['MOVE_FLAG_CAN_SNATCH']
    if contato: fl.insert(0,'MOVE_FLAG_MAKES_CONTACT')
    if cl!='STATUS' and not ch: fl.append('MOVE_FLAG_TRIGGERS_KINGS_ROCK')
    j={'name':nome,'description':desc(ds),'class':'CLASS_'+cl,'type':FADA if tipo=='FAIRY' else 'TYPE_'+tipo,'power':pw,'accuracy':ac,'pp':pp,'effect':{'type':'BATTLE_EFFECT_'+ef,'chance':ch},'range':alvo or ('RANGE_USER' if cl=='STATUS' else 'RANGE_SINGLE_TARGET'),'priority':pr,'flags':fl,'contest':json.load(open(D+f'res/moves/{anim}/data.json'))['contest']}
    json.dump(j,open(d+'data.json','w'),ensure_ascii=False,indent=4)
    shutil.copy(D+f'res/moves/{anim}/anim.s',d+'anim.s'); shutil.copy(D+'res/moves/flamethrower/script.s',d+'script.s'); LISTA.append('MOVE_'+k)
LISTA=[]; SOM=[]; SOCO=[]
def brasil():
    for k,n,a,b,ty,c,pw,ac,pp,fx,fl,pre,base,ap in g.M:
        ch=0; ef='HIT'
        if fx=='EFFECT_RESTORE_HP': ef='RESTORE_HALF_HP'
        elif fx=='EFFECT_STEAL_ITEM': ef,ch='STEAL_HELD_ITEM',100
        elif isinstance(fx,list) and fx:
            e=dict(fx[0]); q=e['moveEffect'].replace('MOVE_EFFECT_',''); ch=int(e.get('chance',100))
            if q.startswith('STAT_'): s=[x for x in e if x in DN or x in UP][0]; ef=(UP if q=='STAT_PLUS' else DN)[s]
            else: ef=E1[q]; ch=0 if q=='ABSORB' else 50 if q=='SALT_CURE' else ch
        if fl.get('multi'): ef='MULTI_HIT'
        if fl.get('criticalHitStage'): ef='HIGH_CRITICAL'
        an=snake(base); an=ANIM.get(an,an); K='BR_'+k
        grava(K,n,DESC.get(k,a+' '+b),ty,dict(F='PHYSICAL',E='SPECIAL',S='STATUS')[c],pw,ac,pp,ef,ch,fl.get('priority',0),'makesContact' in fl,an)
        if 'soundMove' in fl: SOM.append('MOVE_'+K)
        if 'punchingMove' in fl: SOCO.append('MOVE_'+K)
# golpe: (tipo, classe, poder, precisão, PP, efeito, chance, contato, animação[, prioridade])
P,E,S='PHYSICAL','SPECIAL','STATUS'
MOD=dict(FLAME_CHARGE=('FIRE',P,50,100,20,'RAISE_SPEED_HIT',100,1,'flame_wheel'),DISARMING_VOICE=('FAIRY',E,40,0,15,'BYPASS_ACCURACY',0,0,'hyper_voice'),SNARL=('DARK',E,55,95,15,'LOWER_SP_ATK_HIT',100,0,'dark_pulse'),ROUND=('NORMAL',E,60,100,15,'HIT',0,0,'hyper_voice'),
BULLDOZE=('GROUND',P,60,100,20,'LOWER_SPEED_HIT',100,0,'earthquake'),HURRICANE=('FLYING',E,110,70,10,'CONFUSE_HIT',30,0,'air_slash'),DAZZLING_GLEAM=('FAIRY',E,80,100,10,'HIT',0,0,'luster_purge'),DRAINING_KISS=('FAIRY',E,50,100,10,'RECOVER_HALF_DAMAGE_DEALT',0,1,'giga_drain'),
PLAY_ROUGH=('FAIRY',P,90,90,10,'LOWER_ATTACK_HIT',10,1,'covet'),MOONBLAST=('FAIRY',E,95,100,15,'LOWER_SP_ATK_HIT',30,0,'mist_ball'),BODY_PRESS=('FIGHTING',P,80,100,10,'HIT',0,1,'body_slam'),LOW_SWEEP=('FIGHTING',P,65,100,20,'LOWER_SPEED_HIT',100,1,'low_kick'),
HEX=('GHOST',E,75,100,10,'HIT',0,0,'shadow_ball'),COIL=('POISON',S,0,0,20,'ATK_DEF_UP',0,0,'bulk_up'),HEAVY_SLAM=('STEEL',P,85,100,10,'HIT',0,1,'iron_head'),ACROBATICS=('FLYING',P,75,100,15,'HIT',0,1,'aerial_ace'),DRAGON_TAIL=('DRAGON',P,70,95,10,'FLINCH_HIT',10,1,'dragon_rush'),
LEAFAGE=('GRASS',P,40,100,40,'HIT',0,0,'razor_leaf'),STRUGGLE_BUG=('BUG',E,50,100,20,'LOWER_SP_ATK_HIT',100,0,'bug_bite'),VENOSHOCK=('POISON',E,75,100,10,'HIT',0,0,'sludge_bomb'),FLAME_BURST=('FIRE',E,70,100,15,'HIT',0,0,'fire_blast'),QUIVER_DANCE=('BUG',S,0,0,20,'SP_ATK_SP_DEF_UP',0,0,'calm_mind'),
SCALD=('WATER',E,80,100,15,'BURN_HIT',30,0,'hydro_pump'),ACID_SPRAY=('POISON',E,40,100,20,'LOWER_SP_DEF_2_HIT',100,0,'acid'),WILD_CHARGE=('ELECTRIC',P,90,100,15,'RECOIL_QUARTER',0,1,'volt_tackle'),LIFE_DEW=('WATER',S,0,0,10,'RESTORE_HALF_HP',0,0,'recover'),WAVE_CRASH=('WATER',P,120,100,10,'RECOIL_THIRD',0,1,'waterfall'),
SMACK_DOWN=('ROCK',P,50,100,15,'HIT',0,0,'rock_throw'),WORK_UP=('NORMAL',S,0,0,30,'ATK_UP',0,0,'howl'),LIQUIDATION=('WATER',P,85,100,10,'LOWER_DEFENSE_HIT',20,1,'aqua_tail'),HIGH_HORSEPOWER=('GROUND',P,95,95,10,'HIT',0,1,'stomp'),BOOMBURST=('NORMAL',E,140,100,10,'HIT',0,0,'hyper_voice'),FREEZE_DRY=('ICE',E,70,100,20,'FREEZE_HIT',10,0,'ice_beam'),
SACRED_SWORD=('FIGHTING',P,90,100,15,'HIT',0,1,'night_slash'),CLEAR_SMOG=('POISON',E,50,0,15,'BYPASS_ACCURACY',0,0,'smog'),METEOR_BEAM=('ROCK',E,100,90,10,'RAISE_SP_ATK_HIT',30,0,'power_gem'),INCINERATE=('FIRE',E,60,100,15,'HIT',0,0,'flamethrower'),DUAL_WINGBEAT=('FLYING',P,40,90,10,'HIT_TWICE',0,1,'wing_attack'),
SHELL_SMASH=('NORMAL',S,0,0,15,'ATK_SPEED_UP',0,0,'withdraw'),HORN_LEECH=('GRASS',P,75,100,10,'RECOVER_HALF_DAMAGE_DEALT',0,1,'giga_drain'),FAIRY_WIND=('FAIRY',E,40,100,30,'HIT',0,0,'silver_wind'),THROAT_CHOP=('DARK',P,80,100,15,'HIT',0,1,'night_slash'))
TXT=dict(ROUND='Canção que ataca o alvo.',HEX='Maldição que persegue o alvo.',COIL='Enrola o corpo. Sobe o Ataque e a Defesa.',HEAVY_SLAM='Joga todo o peso do corpo no alvo.',ACROBATICS='Golpe ágil no ar.',DRAGON_TAIL='Rabada que pode fazer o alvo recuar.',VENOSHOCK='Jorro de líquido venenoso no alvo.',FLAME_BURST='Chama que explode no alvo.',QUIVER_DANCE='Dança leve. Sobe o At. Esp. e a Def. Esp.',LIFE_DEW='Orvalho que cura metade dos PS.',SMACK_DOWN='Atira uma pedra e derruba o alvo.',WORK_UP='Toma coragem e sobe o Ataque.',FREEZE_DRY='Frio seco. Pode congelar.',CLEAR_SMOG='Fumaça que sempre acerta o alvo.',METEOR_BEAM='Raio de pedra. Pode subir o At. Esp.',INCINERATE='Chama que queima o que toca.',SHELL_SMASH='Quebra a casca. Sobe Ataque e Velocidade.',THROAT_CHOP='Pancada na garganta do alvo.',SACRED_SWORD='Corte firme com lâmina sagrada.',BODY_PRESS='Joga o corpo no alvo.',ACID_SPRAY='Ácido que reduz muito a Def. Esp.',DISARMING_VOICE='Voz encantada que sempre acerta.',BOOMBURST='Estouro de som com força total.',WAVE_CRASH='Onda com o corpo todo. Também fere quem usa.',WILD_CHARGE='Carga elétrica que também fere quem usa.')
def moderno():
    for k,v in MOD.items():
        if 'MOVE_'+k in ORIG: continue
        b=re.search(r'\[MOVE_%s\] =\s*\{(.*?)\n    \},'%k,INFO,re.S)[1]; n=re.search(r'name = COMPOUND_STRING\("(.*?)"',b)[1]; ds=''.join(re.findall(r'"(.*?)"',re.search(r'description = COMPOUND_STRING\((.*?)\),',b,re.S)[1])).replace('\\n',' ')
        ty,cl,pw,ac,pp,ef,ch,ct,an=v[:9]; grava(k,n,TXT.get(k,ds),ty,cl,pw,ac,pp,ef,ch,0,ct,an)
        if k in('DISARMING_VOICE','SNARL','ROUND','BOOMBURST'): SOM.append('MOVE_'+k)
moderno(); brasil()
open(D+'generated/moves.txt','w').write('\n'.join(ORIG+LISTA+['MAX_MOVES'])+'\n')
# efeitos
q=D+'res/battle/scripts/effects/'; o=open(q+'effect_scripts.order').read().rstrip('\n'); m=open(q+'meson.build').read(); e=open(D+'generated/move_battle_effects.txt').read().rstrip('\n')
for n,s,w,_ in NOVOS:
    f='effect_script_'+n.lower(); open(q+f+'.s','w').write('#include "macros/btlcmd.inc"\n\n\n_000:\n    UpdateVar OPCODE_SET, BTLVAR_SIDE_EFFECT_FLAGS_INDIRECT, MOVE_SIDE_EFFECT_%s|MOVE_SUBSCRIPT_PTR_%s\n    CalcCrit \n    CalcDamage \n    End \n'%(w,s))
    if f not in o: o+='\n'+f; m=re.sub(r"('effect_script_raise_sp_atk_hit.s'),?",lambda z:z[1]+",\n    '%s.s',"%f,m,count=1); e+='\nBATTLE_EFFECT_'+n
open(q+'effect_scripts.order','w').write(o+'\n'); open(q+'meson.build','w').write(m); open(D+'generated/move_battle_effects.txt','w').write(e+'\n')
# sons, socos
f=D+'src/battle/battle_lib.c'; t=open(f).read()
for nome,v,fim in (('sSoundMoves',SOM,'    MOVE_CHATTER,\n'),('sPunchingMoves',SOCO,'    MOVE_SKY_UPPERCUT')):
    a=t.index(nome+'[] = {'); b=t.index('};',a); c=t[a:b]; i=c.index(fim)+len(fim); c=c[:i].rstrip(',\n')+',\n'+''.join(f'    {x},\n' for x in v); t=t[:a]+c+t[b:]
open(f,'w').write(t)
# maldição passa a ser do tipo Fantasma
f=D+'res/moves/curse/data.json'; t=open(f).read(); open(f,'w').write(t.replace('TYPE_MYSTERY','TYPE_GHOST'))
print(len(LISTA),'golpes')
