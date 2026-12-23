// BR_TEST
#include "battle_main.h"
#include "battle.h"
#include "battle_setup.h"
#include "new_game.h"
#include "wild_encounter.h"
#include "event_data.h"
#include "item.h"
#include "overworld.h"
#include "field_screen_effect.h"
#include "field_player_avatar.h"
#include "script.h"
#include "safari_zone.h"
#include "play_time.h"
#include "string_util.h"
#include "m4a.h"
#include "constants/items.h"
#include "pokemon.h"
#include "pokedex.h"
#include "evolution_scene.h"
#include "constants/battle.h"
struct BrCfg { char magic[8]; u8 mode, gender; s8 grp, num, x, y; u8 lvl, elvl; u16 party[6]; u16 enemy; u16 held; u16 trainer; u16 nada; u16 flags[40]; u16 vars[20][2]; u16 items[12]; u16 moves[4]; };
const volatile struct BrCfg gBrCfg = { .magic = "BRCFG01", .mode = 0 };
static void BrNPC(struct Pokemon *p, u16 t) { CreateNPCTrainerPartyFromTrainer(p, GetTrainerStructFromId(t)); }
static void CB2_BrIdle(void) {}
static bool32 BrTest(void)
{
    u32 i, it;
    if (gBrCfg.mode == 0) return FALSE;
    ResetSafariZoneFlag();
    NewGameInitData(); gSaveBlock2Ptr->playerGender = gBrCfg.gender; StringCopy(gSaveBlock2Ptr->playerName, COMPOUND_STRING("Jaci"));
    gSaveBlock2Ptr->optionsTextSpeed = 2; gSaveBlock2Ptr->optionsBattleStyle = 1; gSaveBlock2Ptr->optionsBattleSceneOff = 1;
    ZeroPlayerPartyMons();
    for (i = 0; gBrCfg.mode != 5 && i < 6 && gBrCfg.party[i]; i++) { CreateRandomMon(&gParties[B_TRAINER_PLAYER][i], gBrCfg.party[i], gBrCfg.lvl); }
    it = gBrCfg.held; if (it) SetMonData(&gParties[B_TRAINER_PLAYER][0], MON_DATA_HELD_ITEM, &it);
    for (i = 0; i < 4 && gBrCfg.moves[i]; i++) SetMonMoveSlot(&gParties[B_TRAINER_PLAYER][0], gBrCfg.moves[i], i);
    CalculatePlayerPartyCount();
    for (i = 0; gBrCfg.mode != 5 && i < 6 && gBrCfg.party[i]; i++) { GetSetPokedexFlag(SpeciesToNationalPokedexNum(gBrCfg.party[i]), FLAG_SET_SEEN); GetSetPokedexFlag(SpeciesToNationalPokedexNum(gBrCfg.party[i]), FLAG_SET_CAUGHT); }
    for (i = 0; i < 40; i++) if (gBrCfg.flags[i] & 0x8000) FlagClear(gBrCfg.flags[i] & 0x7FFF); else if (gBrCfg.flags[i]) FlagSet(gBrCfg.flags[i]);
    for (i = 0; i < 20; i++) if (gBrCfg.vars[i][0]) VarSet(gBrCfg.vars[i][0], gBrCfg.vars[i][1]);
    for (i = 0; i < 12; i++) if (gBrCfg.items[i]) AddBagItem(gBrCfg.items[i], 5);
    if (gBrCfg.mode == 1)
    {
        gMain.savedCallback = CB2_BrIdle;
        CreateWildMon(gBrCfg.enemy, gBrCfg.elvl);
        gBattleTypeFlags = 0;
        SetMainCallback2(CB2_InitBattle);
        return TRUE;
    }
    if (gBrCfg.mode == 5) { m4aSongNumStart(gBrCfg.party[0]); SetMainCallback2(CB2_BrIdle); return TRUE; }
    if (gBrCfg.mode == 3) { gCB2_AfterEvolution = CB2_BrIdle; BeginEvolutionScene(&gParties[B_TRAINER_PLAYER][0], gBrCfg.enemy, TRUE, 0); return TRUE; }
    if (gBrCfg.mode == 4) { gMain.savedCallback = CB2_BrIdle; TRAINER_BATTLE_PARAM.opponentA = gBrCfg.trainer; gBattleTypeFlags = BATTLE_TYPE_TRAINER; BrNPC(&gParties[B_TRAINER_OPPONENT_A][0], gBrCfg.trainer); SetMainCallback2(CB2_InitBattle); return TRUE; }
    if (gBrCfg.nada == 9) for (i = 1; i < NATIONAL_DEX_COUNT; i++) { GetSetPokedexFlag(i, FLAG_SET_SEEN); GetSetPokedexFlag(i, FLAG_SET_CAUGHT); } if (gBrCfg.nada == 9) EnableNationalPokedex();
    ResetInitialPlayerAvatarState();
    PlayTimeCounter_Start();
    ScriptContext_Init();
    UnlockPlayerFieldControls();
    SetWarpDestination(gBrCfg.grp, gBrCfg.num, -1, gBrCfg.x, gBrCfg.y);
    WarpIntoMap();
    gFieldCallback = FieldCB_WarpExitFadeFromBlack;
    gFieldCallback2 = NULL;
    SetMainCallback1(CB1_Overworld);
    SetMainCallback2(CB2_LoadMap);
    return TRUE;
}
