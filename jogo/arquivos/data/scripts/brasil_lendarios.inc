@ lendários originais no pós-jogo (mistura.py)
BR_EventScript_GROUDON::
	lockall
	msgbox BR_Text_GROUDON, MSGBOX_DEFAULT
	closemessage
	waitse
	playmoncry SPECIES_GROUDON, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_GROUDON, 70
	special BattleSetup_StartLegendaryBattle
	waitstate
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_EventScript_GROUDON_Some
	releaseall
	end

BR_EventScript_GROUDON_Some::
	setflag FLAG_BR_HIDE_GROUDON
	removeobject VAR_LAST_TALKED
	releaseall
	end

BR_Text_GROUDON:
	.string "A terra racha e uma voz antiga\nacorda!$"

BR_EventScript_KYOGRE::
	lockall
	msgbox BR_Text_KYOGRE, MSGBOX_DEFAULT
	closemessage
	waitse
	playmoncry SPECIES_KYOGRE, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_KYOGRE, 70
	special BattleSetup_StartLegendaryBattle
	waitstate
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_EventScript_KYOGRE_Some
	releaseall
	end

BR_EventScript_KYOGRE_Some::
	setflag FLAG_BR_HIDE_KYOGRE
	removeobject VAR_LAST_TALKED
	releaseall
	end

BR_Text_KYOGRE:
	.string "O mar inteiro parece respirar!$"

BR_EventScript_RAYQUAZA::
	lockall
	msgbox BR_Text_RAYQUAZA, MSGBOX_DEFAULT
	closemessage
	waitse
	playmoncry SPECIES_RAYQUAZA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_RAYQUAZA, 70
	special BattleSetup_StartLegendaryBattle
	waitstate
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_EventScript_RAYQUAZA_Some
	releaseall
	end

BR_EventScript_RAYQUAZA_Some::
	setflag FLAG_BR_HIDE_RAYQUAZA
	removeobject VAR_LAST_TALKED
	releaseall
	end

BR_Text_RAYQUAZA:
	.string "O céu se abre num clarão verde!$"

