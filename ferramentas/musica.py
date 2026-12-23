# musica.py: instala a trilha brasileira no jogo (sons, lista de músicas e "rádio" regional). Uso: python3 musica.py [pasta do jogo]
import sys,re,os,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import trilha
G=(sys.argv[1] if len(sys.argv)>1 else '/home/user/pokemon-brasil').rstrip('/')+'/'
def le(f): return open(G+f,encoding='utf8').read()
def gr(f,t):
    if not os.path.exists(G+f) or le(f)!=t: open(G+f,'w',encoding='utf8').write(t)
R=trilha.tudo('/tmp/_br_mid'); ordem=['SE','NE','CO','SU','NO']; R.sort(key=lambda r:ordem.index(r[1]))
for r in R:
    f=f'mus_br_{r[0]}.mid'; d=open('/tmp/_br_mid/'+f,'rb').read(); p=G+'sound/songs/midi/'+f
    if not os.path.exists(p) or open(p,'rb').read()!=d: open(p,'wb').write(d)
shutil.rmtree('/tmp/_br_mid')
# configuração, tabela e constantes
def bloco(t,ini,fim,novo,antes=None):
    a=t.find(ini)
    if a>=0: b=t.index(fim,a)+len(fim); return t[:a]+novo+t[b:]
    return t.replace(antes,novo+'\n'+antes,1) if antes else t.rstrip('\n')+'\n'+novo+'\n'
t=le('sound/songs/midi/midi.cfg'); t='\n'.join(l for l in t.split('\n') if not l.startswith('mus_br_')).rstrip('\n')+'\n'+''.join(f'mus_br_{r[0]}.mid: -E -R40 -G_brasil -V{84 if r[4] in ("frevo","marcha","toada") else 92:03d}\n' for r in R); gr('sound/songs/midi/midi.cfg',t)
t=le('sound/song_table.inc'); gr('sound/song_table.inc',bloco(t,'@ BRASIL','@ FIM BRASIL','@ BRASIL\n'+''.join(f'\tsong mus_br_{r[0]}, MUSIC_PLAYER_BGM, 0\n' for r in R)+'@ FIM BRASIL','\n\t.align 2\ndummy_song_header:'))
n0=610; defs=[f'#define {"MUS_BR_"+r[0].upper():<27} {n0+i} // {r[2]} ({r[3]})' for i,r in enumerate(R)]
defs+=[f'#define MUS_BR_PRIMEIRA             {n0}',f'#define MUS_BR_ULTIMA               {n0+len(R)-1}']
t=le('include/constants/songs.h'); gr('include/constants/songs.h',bloco(t,'// BRASIL','// FIM BRASIL','// BRASIL: trilha regional\n'+'\n'.join(defs)+'\n// FIM BRASIL\n','#define MUS_ROUTE118 '))
# instrumentos
q='\tvoice_square_1 60, 0, 0, 2, 0, 0, 15, 0\n'; ds=lambda s,e:f'\tvoice_directsound 60, 0, DirectSoundWaveData_{s}, {e}\n'
V=['\tvoice_keysplit_all voicegroup_brasil_bateria\n',ds('sc88pro_nylon_str_guitar','255, 249, 25, 76'),ds('sc88pro_accordion','255, 0, 255, 165'),ds('sc88pro_flute','255, 0, 255, 127'),ds('sc88pro_fretless_bass','255, 253, 0, 149'),
'\tvoice_square_1_alt 60, 0, 0, 2, 0, 2, 4, 1\n','\tvoice_keysplit voicegroup_trumpet_keysplit, keysplit_trumpet\n','\tvoice_square_2_alt 60, 0, 2, 0, 2, 4, 1\n',ds('sc88pro_pizzicato_strings','255, 235, 0, 165'),'\tvoice_keysplit voicegroup_strings_keysplit, keysplit_strings\n','\tvoice_keysplit voicegroup_tuba_keysplit, keysplit_tuba\n',
ds('sd90_classical_oboe','255, 204, 154, 165'),ds('sd90_classical_shakuhachi','255, 0, 255, 204'),ds('sd90_classical_whistle','255, 0, 255, 127'),ds('sc88pro_harp','255, 246, 0, 235'),ds('sd90_classical_detuned_ep1_low','255, 249, 0, 165')]
gr('sound/voicegroups/brasil.inc','voice_group brasil\n'+''.join(V)+q*(128-len(V)))
nr=lambda k,p,s,e:f'\tvoice_directsound_no_resample {k}, {p}, DirectSoundWaveData_{s}, {e}\n'
B={36:nr(60,64,'sc88pro_rnd_kick','255, 0, 255, 242'),38:nr(60,64,'sc88pro_rnd_snare','255, 0, 255, 242'),39:nr(64,54,'sc88pro_tr909_hand_clap','255, 255, 255, 127'),40:nr(64,72,'sc88pro_orchestra_snare','255, 0, 255, 242'),41:nr(60,64,'sc88pro_taiko','255, 0, 255, 0'),
54:nr(64,34,'sc88pro_tambourine','255, 127, 77, 204'),56:nr(64,89,'sd90_cowbell','255, 0, 255, 242'),62:nr(64,34,'sc88pro_mute_high_conga','255, 0, 255, 0'),64:nr(64,90,'sc88pro_open_low_conga','255, 0, 255, 0'),70:'\tvoice_noise_alt 60, 0, 0, 0, 1, 0, 0\n',80:nr(64,39,'sd90_open_triangle','255, 165, 0, 127'),81:nr(64,79,'sd90_open_triangle','255, 242, 103, 188')}
gr('sound/voicegroups/drumsets/brasil_bateria.inc','voice_group brasil_bateria, 36\n'+''.join(B.get(k,q) for k in range(36,82)))
t=le('sound/voice_groups.inc')
if 'brasil.inc' not in t: gr('sound/voice_groups.inc',t.rstrip('\n')+'\n.include "sound/voicegroups/drumsets/brasil_bateria.inc"\n.include "sound/voicegroups/brasil.inc"\n')
t=le('src/m4a.c'); gr('src/m4a.c',t.replace('(5 << SOUND_MODE_MAXCHN_SHIFT)','(7 << SOUND_MODE_MAXCHN_SHIFT)'))
# rádio regional
ini={}; 
for i,r in enumerate(R): ini.setdefault(r[1],[r[0].upper(),0])[1]+=1
SEC=dict(SE='LITTLEROOT_TOWN OLDALE_TOWN PETALBURG_CITY PETALBURG_WOODS MAUVILLE_CITY NEW_MAUVILLE LILYCOVE_CITY MT_PYRE SAFARI_ZONE SHOAL_CAVE ROUTE_101 ROUTE_102 ROUTE_103 ROUTE_104 ROUTE_110 ROUTE_117 ROUTE_118 ROUTE_121 ROUTE_122 ROUTE_124',
NE='RUSTBORO_CITY DEWFORD_TOWN SLATEPORT_CITY MOSSDEEP_CITY RUSTURF_TUNNEL GRANITE_CAVE ABANDONED_SHIP ROUTE_105 ROUTE_106 ROUTE_107 ROUTE_108 ROUTE_109 ROUTE_111 ROUTE_112 ROUTE_115 ROUTE_116 ROUTE_125 ROUTE_127',
CO='VERDANTURF_TOWN FALLARBOR_TOWN LAVARIDGE_TOWN EVER_GRANDE_CITY MT_CHIMNEY JAGGED_PASS METEOR_FALLS ROUTE_113 ROUTE_114 VICTORY_ROAD',SU='SOOTOPOLIS_CITY ROUTE_126 ROUTE_128',
NO='FORTREE_CITY PACIFIDLOG_TOWN ROUTE_119 ROUTE_120 ROUTE_123 ROUTE_129 ROUTE_130 ROUTE_131 ROUTE_132 ROUTE_133 ROUTE_134')
TROCA='LITTLEROOT OLDALE PETALBURG RUSTBORO DEWFORD SLATEPORT VERDANTURF FALLARBOR FORTREE LILYCOVE SOOTOPOLIS EVER_GRANDE ROUTE101 ROUTE104 ROUTE110 ROUTE111 ROUTE113 ROUTE118 ROUTE119 ROUTE120 ROUTE122 DESERT SCHOOL LILYCOVE_MUSEUM OCEANIC_MUSEUM SAFARI_ZONE PETALBURG_WOODS'.split()
songs=le('include/constants/songs.h'); TROCA=[x for x in TROCA if re.search(rf'define MUS_{x}\s',songs)]
c='''// BRASIL: rádio regional. Cada região tem a sua lista; a faixa muda de um lugar para o outro e, parado, depois de algumas voltas.
static EWRAM_DATA u8 sRadioFaixa = 0;
static EWRAM_DATA u16 sRadioQuadros = 0;

static const u8 sRadioSegundos[] = { // duração de uma volta de cada música
'''+''.join(f'    {round(r[5])}, // {r[2]}\n' for r in R)+'''};

static u16 GetMusicaRegional(u16 music, mapsec_u16_t mapsec)
{
    u32 primeira, total;

    switch (music)
    {
'''+''.join(f'    case MUS_{x}:\n' for x in TROCA)+'''        break;
    default:
        return music;
    }
    switch (mapsec)
    {
'''+''.join(''.join(f'    case MAPSEC_{s}:\n' for s in SEC[g].split())+f'        primeira = MUS_BR_{ini[g][0]};\n        total = {ini[g][1]};\n        break;\n' for g in ordem)+'''    default:
        return music;
    }
    return primeira + (mapsec * 7 + sRadioFaixa) % total;
}

static void RadioRegional(void)
{
    u16 atual = GetCurrentMapMusic();

    if (atual < MUS_BR_PRIMEIRA || atual > MUS_BR_ULTIMA)
    {
        sRadioQuadros = 0;
        return;
    }
    if (++sRadioQuadros < sRadioSegundos[atual - MUS_BR_PRIMEIRA] * 60 * (sRadioSegundos[atual - MUS_BR_PRIMEIRA] < 40 ? 3 : 2))
        return;
    if (ArePlayerFieldControlsLocked() || gPaletteFade.active || GetCurrLocationDefaultMusic() != atual)
        return;
    sRadioFaixa++;
    sRadioQuadros = 0;
    FadeOutAndPlayNewMapMusic(GetCurrLocationDefaultMusic(), 4);
}
// FIM BRASIL

'''
t=le('src/overworld.c'); t=re.sub(r'// BRASIL: rádio regional.*?// FIM BRASIL\n\n','',t,flags=re.S)
t=t.replace('u16 GetLocationMusic(struct WarpData *warp)\n',c+'u16 GetLocationMusic(struct WarpData *warp)\n',1)
if 'GetMusicaRegional(mapHeader->music' not in t:
    t=t.replace('    if (mapHeader->nightMusic != MUS_NONE && GetTimeOfDay() == TIME_NIGHT)\n        return mapHeader->nightMusic;\n    \n    return mapHeader->music;','    if (mapHeader->nightMusic != MUS_NONE && GetTimeOfDay() == TIME_NIGHT)\n        return mapHeader->nightMusic;\n\n    return GetMusicaRegional(mapHeader->music, mapHeader->regionMapSectionId);')
    t=t.replace('''     && GetSavedWeather() == WEATHER_SANDSTORM)
        return MUS_DESERT;''','''     && GetSavedWeather() == WEATHER_SANDSTORM)
        return GetMusicaRegional(MUS_DESERT, MAPSEC_ROUTE_111);''')
    t=t.replace('    if (GetTimeOfDay() != TIME_NIGHT)\n        return track;','    if (GetTimeOfDay() != TIME_NIGHT || track < START_MUS || track >= END_MUS)\n        return track;')
    t=t.replace('static void OverworldBasic(void)\n{\n','static void OverworldBasic(void)\n{\n    RadioRegional();\n')
    # bicicleta e surfe não calam a música da região
    t=t.replace('        if (gSaveBlock1Ptr->savedMusic)\n            music','        if (music >= MUS_BR_PRIMEIRA && music <= MUS_BR_ULTIMA && (gSaveBlock1Ptr->savedMusic == MUS_DUMMY || gSaveBlock1Ptr->savedMusic == MUS_CYCLING))\n            ; // a música da região continua na bicicleta e no surfe\n        else if (gSaveBlock1Ptr->savedMusic)\n            music')
    t=t.replace('void Overworld_ChangeMusicTo(u16 newMusic)\n{\n','void Overworld_ChangeMusicTo(u16 newMusic)\n{\n    if ((newMusic == MUS_SURF || newMusic == MUS_CYCLING) && GetCurrentMapMusic() >= MUS_BR_PRIMEIRA && GetCurrentMapMusic() <= MUS_BR_ULTIMA)\n        return; // a música da região continua na bicicleta e no surfe\n')
t=t.replace('            if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING))\n                newMusic =','            if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING) && (newMusic < MUS_BR_PRIMEIRA || newMusic > MUS_BR_ULTIMA))\n                newMusic =')
gr('src/overworld.c',t); print(len(R),'músicas;',{g:ini[g][1] for g in ordem},len(TROCA),'temas trocados')
