@ Gerado por ferramentas/lendas.py: tramas das lendas de Pindorama

BR_Lenda_Cheia::
	msgbox BR_Lenda_Texto1, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Sinha::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_1, 1, BR_Lenda_Sinha1
	goto_if_eq VAR_BR_LENDA_1, 2, BR_Lenda_Sinha2
	goto_if_eq VAR_BR_LENDA_1, 3, BR_Lenda_Sinha3
	goto_if_eq VAR_BR_LENDA_1, 4, BR_Lenda_Sinha4
	goto_if_eq VAR_BR_LENDA_1, 5, BR_Lenda_Sinha5
	msgbox BR_Lenda_Texto2, MSGBOX_DEFAULT
	goto_if_unset FLAG_BADGE02_GET, BR_Lenda_SinhaCedo
	msgbox BR_Lenda_Texto3, MSGBOX_DEFAULT
	msgbox BR_Lenda_Texto4, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Lenda_SinhaNao
	setvar VAR_BR_LENDA_1, 1
	msgbox BR_Lenda_Texto5, MSGBOX_DEFAULT
	release
	end

BR_Lenda_SinhaCedo::
	msgbox BR_Lenda_Texto6, MSGBOX_DEFAULT
	release
	end

BR_Lenda_SinhaNao::
	msgbox BR_Lenda_Texto7, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Sinha1::
	msgbox BR_Lenda_Texto8, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Sinha2::
	msgbox BR_Lenda_Texto9, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Sinha3::
	msgbox BR_Lenda_Texto10, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Sinha4::
	msgbox BR_Lenda_Texto11, MSGBOX_DEFAULT
	giveitem ITEM_LUCKY_EGG
	goto_if_eq VAR_RESULT, FALSE, BR_Lenda_Cheia
	playfanfare MUS_OBTAIN_ITEM
	message BR_Lenda_Texto12
	waitfanfare
	waitmessage
	setvar VAR_BR_LENDA_1, 5
	msgbox BR_Lenda_Texto13, MSGBOX_DEFAULT
	goto BR_Lenda_Sinha5

BR_Lenda_Sinha5::
	goto_if_ge VAR_BR_LENDA_6, 2, BR_Lenda_SinhaFim
	goto_if_lt VAR_BR_LENDA_2, 4, BR_Lenda_SDica2
	goto_if_lt VAR_BR_LENDA_3, 4, BR_Lenda_SDica3
	goto_if_lt VAR_BR_LENDA_4, 4, BR_Lenda_SDica4
	goto_if_lt VAR_BR_LENDA_5, 4, BR_Lenda_SDica5
	setvar VAR_BR_LENDA_6, 1
	msgbox BR_Lenda_Texto14, MSGBOX_DEFAULT
	release
	end

BR_Lenda_SDica2::
	msgbox BR_Lenda_Texto15, MSGBOX_DEFAULT
	release
	end

BR_Lenda_SDica3::
	msgbox BR_Lenda_Texto16, MSGBOX_DEFAULT
	release
	end

BR_Lenda_SDica4::
	msgbox BR_Lenda_Texto17, MSGBOX_DEFAULT
	release
	end

BR_Lenda_SDica5::
	msgbox BR_Lenda_Texto18, MSGBOX_DEFAULT
	release
	end

BR_Lenda_SinhaFim::
	msgbox BR_Lenda_Texto19, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Garimpo::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_1, 1, BR_Lenda_Garimpo1
	msgbox BR_Lenda_Texto20, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Garimpo1::
	message BR_Lenda_Texto21
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Lenda_Opcao22, BR_Lenda_Opcao23, BR_Lenda_Opcao24
	closemessage
	goto_if_ne VAR_RESULT, 1, BR_Lenda_GarimpoNao
	playse SE_SUCCESS
	waitse
	setvar VAR_BR_LENDA_1, 2
	msgbox BR_Lenda_Texto25, MSGBOX_DEFAULT
	release
	end

BR_Lenda_GarimpoNao::
	playse SE_FAILURE
	waitse
	msgbox BR_Lenda_Texto26, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Zica::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_1, 2, BR_Lenda_Zica2
	msgbox BR_Lenda_Texto27, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Zica2::
	message BR_Lenda_Texto28
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Lenda_Opcao29, BR_Lenda_Opcao30, BR_Lenda_Opcao31
	closemessage
	goto_if_ne VAR_RESULT, 0, BR_Lenda_ZicaNao
	playse SE_SUCCESS
	waitse
	setvar VAR_BR_LENDA_1, 3
	msgbox BR_Lenda_Texto32, MSGBOX_DEFAULT
	release
	end

BR_Lenda_ZicaNao::
	playse SE_FAILURE
	waitse
	msgbox BR_Lenda_Texto33, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Saci::
	lock
	faceplayer
	msgbox BR_Lenda_Texto34, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_BR_PROVA_EM_CURSO
	waitse
	playmoncry SPECIES_SACIROL, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 0, 0, 1
	setwildbattle SPECIES_SACIROL, 20, ITEM_SITRUS_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, BR_Lenda_SaciNao
	message BR_Lenda_Texto35
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Lenda_Opcao36, BR_Lenda_Opcao37
	closemessage
	goto_if_eq VAR_RESULT, 1, BR_Lenda_SaciPreso
	msgbox BR_Lenda_Texto38, MSGBOX_DEFAULT
	goto BR_Lenda_SaciSai

BR_Lenda_SaciPreso::
	msgbox BR_Lenda_Texto39, MSGBOX_DEFAULT
	goto BR_Lenda_SaciSai

BR_Lenda_SaciSai::
	setvar VAR_BR_LENDA_1, 4
	fadescreen FADE_TO_BLACK
	setflag FLAG_TEMP_1A
	removeobject VAR_LAST_TALKED
	fadescreen FADE_FROM_BLACK
	msgbox BR_Lenda_Texto40, MSGBOX_DEFAULT
	release
	end

BR_Lenda_SaciNao::
	msgbox BR_Lenda_Texto41, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Brigada::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_2, 1, BR_Lenda_Brigada1
	goto_if_eq VAR_BR_LENDA_2, 2, BR_Lenda_Brigada2
	goto_if_eq VAR_BR_LENDA_2, 3, BR_Lenda_Brigada3
	goto_if_eq VAR_BR_LENDA_2, 4, BR_Lenda_Brigada4
	msgbox BR_Lenda_Texto42, MSGBOX_DEFAULT
	msgbox BR_Lenda_Texto43, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Lenda_BrigadaNao
	setvar VAR_BR_LENDA_2, 1
	msgbox BR_Lenda_Texto44, MSGBOX_DEFAULT
	release
	end

BR_Lenda_BrigadaNao::
	msgbox BR_Lenda_Texto45, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Brigada1::
	msgbox BR_Lenda_Texto46, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Brigada2::
	msgbox BR_Lenda_Texto47, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Brigada3::
	msgbox BR_Lenda_Texto48, MSGBOX_DEFAULT
	giveitem ITEM_CHARCOAL
	goto_if_eq VAR_RESULT, FALSE, BR_Lenda_Cheia
	playfanfare MUS_OBTAIN_ITEM
	message BR_Lenda_Texto49
	waitfanfare
	waitmessage
	setvar VAR_BR_LENDA_2, 4
	msgbox BR_Lenda_Texto50, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Brigada4::
	msgbox BR_Lenda_Texto51, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Capanga::
	lock
	faceplayer
	msgbox BR_Lenda_Texto52, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_BR_PROVA_EM_CURSO
	waitse
	playmoncry SPECIES_TORKOAL, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 1
	setwildbattle SPECIES_TORKOAL, 27, ITEM_ORAN_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, BR_Lenda_CapangaNao
	setvar VAR_BR_LENDA_2, 2
	msgbox BR_Lenda_Texto53, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	setflag FLAG_TEMP_1B
	removeobject VAR_LAST_TALKED
	fadescreen FADE_FROM_BLACK
	msgbox BR_Lenda_Texto54, MSGBOX_DEFAULT
	release
	end

BR_Lenda_CapangaNao::
	msgbox BR_Lenda_Texto55, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Boita::
	lock
	faceplayer
	message BR_Lenda_Texto56
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Lenda_Opcao57, BR_Lenda_Opcao58, BR_Lenda_Opcao59
	closemessage
	goto_if_ne VAR_RESULT, 2, BR_Lenda_BoitaNao
	playse SE_SUCCESS
	waitse
	msgbox BR_Lenda_Texto60, MSGBOX_DEFAULT
	closemessage
	waitse
	playmoncry SPECIES_BOITACHA, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 1, 0, 1
	setwildbattle SPECIES_BOITACHA, 36, ITEM_CHARCOAL
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, BR_Lenda_BoitaSim
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_Lenda_BoitaSim
	msgbox BR_Lenda_Texto61, MSGBOX_DEFAULT
	release
	end

BR_Lenda_BoitaSim::
	setvar VAR_BR_LENDA_2, 3
	fadescreen FADE_TO_BLACK
	setflag FLAG_TEMP_1A
	removeobject VAR_LAST_TALKED
	fadescreen FADE_FROM_BLACK
	msgbox BR_Lenda_Texto62, MSGBOX_DEFAULT
	release
	end

BR_Lenda_BoitaNao::
	playse SE_FAILURE
	waitse
	msgbox BR_Lenda_Texto63, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Nha::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_3, 1, BR_Lenda_Nha1
	goto_if_eq VAR_BR_LENDA_3, 2, BR_Lenda_Nha2
	goto_if_eq VAR_BR_LENDA_3, 3, BR_Lenda_Nha3
	goto_if_eq VAR_BR_LENDA_3, 4, BR_Lenda_Nha4
	msgbox BR_Lenda_Texto64, MSGBOX_DEFAULT
	msgbox BR_Lenda_Texto65, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Lenda_NhaNao
	setvar VAR_BR_LENDA_3, 1
	msgbox BR_Lenda_Texto66, MSGBOX_DEFAULT
	release
	end

BR_Lenda_NhaNao::
	msgbox BR_Lenda_Texto67, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Nha1::
	msgbox BR_Lenda_Texto68, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Nha2::
	msgbox BR_Lenda_Texto69, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Nha3::
	msgbox BR_Lenda_Texto70, MSGBOX_DEFAULT
	giveitem ITEM_BLACK_GLASSES
	goto_if_eq VAR_RESULT, FALSE, BR_Lenda_Cheia
	playfanfare MUS_OBTAIN_ITEM
	message BR_Lenda_Texto71
	waitfanfare
	waitmessage
	setvar VAR_BR_LENDA_3, 4
	msgbox BR_Lenda_Texto72, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Nha4::
	msgbox BR_Lenda_Texto73, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Galdino::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_3, 1, BR_Lenda_Galdino1
	goto_if_eq VAR_BR_LENDA_3, 2, BR_Lenda_Galdino2
	msgbox BR_Lenda_Texto74, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Galdino1::
	message BR_Lenda_Texto75
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Lenda_Opcao76, BR_Lenda_Opcao77, BR_Lenda_Opcao78
	closemessage
	goto_if_ne VAR_RESULT, 0, BR_Lenda_GaldinoNao
	playse SE_SUCCESS
	waitse
	setvar VAR_BR_LENDA_3, 2
	clearflag FLAG_TEMP_1A
	clearflag FLAG_TEMP_1B
	addobject LOCALID_BR_LENDA_LOBI
	addobject LOCALID_BR_LENDA_SETINHO
	playmoncry SPECIES_LOBISERIO, CRY_MODE_ROAR_1
	waitmoncry
	msgbox BR_Lenda_Texto79, MSGBOX_DEFAULT
	release
	end

BR_Lenda_GaldinoNao::
	playse SE_FAILURE
	waitse
	msgbox BR_Lenda_Texto80, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Galdino2::
	msgbox BR_Lenda_Texto81, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Setinho::
	lock
	faceplayer
	msgbox BR_Lenda_Texto82, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Lobi::
	lock
	faceplayer
	msgbox BR_Lenda_Texto83, MSGBOX_DEFAULT
	closemessage
	waitse
	playmoncry SPECIES_LOBISERIO, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 0, 1
	setwildbattle SPECIES_LOBISERIO, 34, ITEM_BLACK_GLASSES
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_Lenda_LobiSim
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, BR_Lenda_LobiVolta
	msgbox BR_Lenda_Texto84, MSGBOX_DEFAULT
	release
	end

BR_Lenda_LobiVolta::
	msgbox BR_Lenda_Texto85, MSGBOX_DEFAULT
	release
	end

BR_Lenda_LobiSim::
	setvar VAR_BR_LENDA_3, 3
	fadescreen FADE_TO_BLACK
	setflag FLAG_TEMP_1A
	setflag FLAG_TEMP_1B
	removeobject LOCALID_BR_LENDA_LOBI
	fadescreen FADE_FROM_BLACK
	msgbox BR_Lenda_Texto86, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BR_LENDA_SETINHO
	fadescreen FADE_FROM_BLACK
	release
	end

BR_Lenda_Raimundo::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_4, 1, BR_Lenda_Raimundo1
	goto_if_eq VAR_BR_LENDA_4, 2, BR_Lenda_Raimundo2
	goto_if_eq VAR_BR_LENDA_4, 3, BR_Lenda_Raimundo3
	goto_if_eq VAR_BR_LENDA_4, 4, BR_Lenda_Raimundo4
	msgbox BR_Lenda_Texto87, MSGBOX_DEFAULT
	msgbox BR_Lenda_Texto88, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Lenda_RaimundoNao
	setvar VAR_BR_LENDA_4, 1
	msgbox BR_Lenda_Texto89, MSGBOX_DEFAULT
	release
	end

BR_Lenda_RaimundoNao::
	msgbox BR_Lenda_Texto90, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Raimundo1::
	msgbox BR_Lenda_Texto91, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Raimundo2::
	msgbox BR_Lenda_Texto92, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Raimundo3::
	msgbox BR_Lenda_Texto93, MSGBOX_DEFAULT
	giveitem ITEM_MIRACLE_SEED
	goto_if_eq VAR_RESULT, FALSE, BR_Lenda_Cheia
	playfanfare MUS_OBTAIN_ITEM
	message BR_Lenda_Texto94
	waitfanfare
	waitmessage
	setvar VAR_BR_LENDA_4, 4
	msgbox BR_Lenda_Texto95, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Raimundo4::
	msgbox BR_Lenda_Texto96, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Curica::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_4, 1, BR_Lenda_Curica1
	msgbox BR_Lenda_Texto97, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Curica1::
	message BR_Lenda_Texto98
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Lenda_Opcao99, BR_Lenda_Opcao100, BR_Lenda_Opcao101
	closemessage
	goto_if_ne VAR_RESULT, 1, BR_Lenda_CuricaNao
	playse SE_SUCCESS
	waitse
	setvar VAR_BR_LENDA_4, 2
	clearflag FLAG_TEMP_1A
	addobject LOCALID_BR_LENDA_LENHA
	msgbox BR_Lenda_Texto102, MSGBOX_DEFAULT
	release
	end

BR_Lenda_CuricaNao::
	playse SE_FAILURE
	waitse
	msgbox BR_Lenda_Texto103, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Lenha::
	lock
	faceplayer
	msgbox BR_Lenda_Texto104, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_BR_PROVA_EM_CURSO
	waitse
	playmoncry SPECIES_CRAWDAUNT, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 1
	setwildbattle SPECIES_CRAWDAUNT, 38, ITEM_SITRUS_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, BR_Lenda_LenhaNao
	msgbox BR_Lenda_Texto105, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	setflag FLAG_TEMP_1A
	removeobject VAR_LAST_TALKED
	fadescreen FADE_FROM_BLACK
	msgbox BR_Lenda_Texto106, MSGBOX_DEFAULT
	closemessage
	waitse
	playmoncry SPECIES_MAPINGOR, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 1, 0, 1
	setwildbattle SPECIES_MAPINGOR, 42, ITEM_MIRACLE_SEED
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, BR_Lenda_LenhaSim
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, BR_Lenda_LenhaSim
	msgbox BR_Lenda_Texto107, MSGBOX_DEFAULT
	release
	end

BR_Lenda_LenhaSim::
	setvar VAR_BR_LENDA_4, 3
	msgbox BR_Lenda_Texto108, MSGBOX_DEFAULT
	release
	end

BR_Lenda_LenhaNao::
	msgbox BR_Lenda_Texto109, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Marlene::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_5, 1, BR_Lenda_Marlene1
	goto_if_eq VAR_BR_LENDA_5, 2, BR_Lenda_Marlene2
	goto_if_eq VAR_BR_LENDA_5, 3, BR_Lenda_Marlene3
	goto_if_eq VAR_BR_LENDA_5, 4, BR_Lenda_Marlene4
	msgbox BR_Lenda_Texto110, MSGBOX_DEFAULT
	msgbox BR_Lenda_Texto111, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Lenda_MarleneNao
	setvar VAR_BR_LENDA_5, 1
	msgbox BR_Lenda_Texto112, MSGBOX_DEFAULT
	release
	end

BR_Lenda_MarleneNao::
	msgbox BR_Lenda_Texto113, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Marlene1::
	msgbox BR_Lenda_Texto114, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Marlene2::
	msgbox BR_Lenda_Texto115, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Marlene3::
	msgbox BR_Lenda_Texto116, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Marlene4::
	msgbox BR_Lenda_Texto117, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Zeca::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_5, 1, BR_Lenda_Zeca1
	goto_if_eq VAR_BR_LENDA_5, 2, BR_Lenda_Zeca2
	goto_if_eq VAR_BR_LENDA_5, 3, BR_Lenda_Zeca3
	goto_if_ge VAR_BR_LENDA_5, 4, BR_Lenda_Zeca4
	msgbox BR_Lenda_Texto118, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Zeca1::
	playmoncry SPECIES_IARAPEMA, CRY_MODE_ENCOUNTER
	waitmoncry
	message BR_Lenda_Texto119
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Lenda_Opcao120, BR_Lenda_Opcao121, BR_Lenda_Opcao122
	closemessage
	goto_if_ne VAR_RESULT, 2, BR_Lenda_ZecaNao
	playse SE_SUCCESS
	waitse
	setvar VAR_BR_LENDA_5, 2
	msgbox BR_Lenda_Texto123, MSGBOX_DEFAULT
	release
	end

BR_Lenda_ZecaNao::
	playse SE_FAILURE
	waitse
	msgbox BR_Lenda_Texto124, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Zeca2::
	msgbox BR_Lenda_Texto125, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Zeca3::
	msgbox BR_Lenda_Texto126, MSGBOX_DEFAULT
	clearflag FLAG_TEMP_1A
	addobject LOCALID_BR_LENDA_IARA
	playmoncry SPECIES_IARAPEMA, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox BR_Lenda_Texto127, MSGBOX_DEFAULT
	giveitem ITEM_MYSTIC_WATER
	goto_if_eq VAR_RESULT, FALSE, BR_Lenda_Cheia
	playfanfare MUS_OBTAIN_ITEM
	message BR_Lenda_Texto128
	waitfanfare
	waitmessage
	setvar VAR_BR_LENDA_5, 4
	fadescreen FADE_TO_BLACK
	setflag FLAG_TEMP_1A
	removeobject LOCALID_BR_LENDA_IARA
	fadescreen FADE_FROM_BLACK
	msgbox BR_Lenda_Texto129, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Zeca4::
	msgbox BR_Lenda_Texto130, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Iara::
	lock
	faceplayer
	release
	end

BR_Lenda_Feira::
	lock
	faceplayer
	goto_if_eq VAR_BR_LENDA_5, 2, BR_Lenda_Feira2
	msgbox BR_Lenda_Texto131, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Feira2::
	msgbox BR_Lenda_Texto132, MSGBOX_DEFAULT
	message BR_Lenda_Texto133
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Lenda_Opcao134, BR_Lenda_Opcao135, BR_Lenda_Opcao136
	closemessage
	goto_if_ne VAR_RESULT, 1, BR_Lenda_FeiraNao
	playse SE_SUCCESS
	waitse
	setvar VAR_BR_LENDA_5, 3
	msgbox BR_Lenda_Texto137, MSGBOX_DEFAULT
	release
	end

BR_Lenda_FeiraNao::
	playse SE_FAILURE
	waitse
	msgbox BR_Lenda_Texto138, MSGBOX_DEFAULT
	release
	end

BR_Lenda_ConA::
	lock
	faceplayer
	goto BR_Lenda_Conselho

BR_Lenda_ConC::
	lock
	faceplayer
	goto BR_Lenda_Conselho

BR_Lenda_ConD::
	lock
	faceplayer
	goto BR_Lenda_Conselho

BR_Lenda_ConB::
	lock
	faceplayer
	goto BR_Lenda_Conselho

BR_Lenda_Conselho::
	msgbox BR_Lenda_Texto139, MSGBOX_DEFAULT
	msgbox BR_Lenda_Texto140, MSGBOX_DEFAULT
	msgbox BR_Lenda_Texto141, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Lenda_ConNao
	closemessage
	setflag FLAG_BR_PROVA_EM_CURSO
	waitse
	playmoncry SPECIES_SACIROL, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 1, 1, 1, 1
	setwildbattle SPECIES_SACIROL, 55, ITEM_SITRUS_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, BR_Lenda_ConNao
	msgbox BR_Lenda_Texto142, MSGBOX_DEFAULT
	giveitem ITEM_MASTER_BALL
	goto_if_eq VAR_RESULT, FALSE, BR_Lenda_Cheia
	playfanfare MUS_OBTAIN_ITEM
	message BR_Lenda_Texto143
	waitfanfare
	waitmessage
	setvar VAR_BR_LENDA_6, 2
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BR_LENDA_CONA
	removeobject LOCALID_BR_LENDA_CONB
	removeobject LOCALID_BR_LENDA_CONC
	removeobject LOCALID_BR_LENDA_COND
	setflag FLAG_TEMP_1B
	setflag FLAG_TEMP_1C
	setflag FLAG_TEMP_1D
	setflag FLAG_TEMP_1E
	fadescreen FADE_FROM_BLACK
	msgbox BR_Lenda_Texto144, MSGBOX_DEFAULT
	release
	end

BR_Lenda_ConNao::
	msgbox BR_Lenda_Texto145, MSGBOX_DEFAULT
	release
	end

BR_Lenda_Transicao_Route101::
	setflag FLAG_TEMP_1A
	call_if_eq VAR_BR_LENDA_1, 3, BR_Lenda_Mostra_1A
	setflag FLAG_TEMP_1B
	call_if_eq VAR_BR_LENDA_6, 1, BR_Lenda_Mostra_1B
	setflag FLAG_TEMP_1C
	call_if_eq VAR_BR_LENDA_6, 1, BR_Lenda_Mostra_1C
	setflag FLAG_TEMP_1D
	call_if_eq VAR_BR_LENDA_6, 1, BR_Lenda_Mostra_1D
	setflag FLAG_TEMP_1E
	call_if_eq VAR_BR_LENDA_6, 1, BR_Lenda_Mostra_1E
	return

BR_Lenda_Transicao_Route113::
	setflag FLAG_TEMP_1B
	call_if_eq VAR_BR_LENDA_2, 1, BR_Lenda_Mostra_1B
	return

BR_Lenda_Transicao_Route114::
	setflag FLAG_TEMP_1A
	call_if_eq VAR_BR_LENDA_2, 2, BR_Lenda_Mostra_1A
	return

BR_Lenda_Transicao_Route117::
	setflag FLAG_TEMP_1A
	call_if_eq VAR_BR_LENDA_3, 2, BR_Lenda_Mostra_1A
	setflag FLAG_TEMP_1B
	call_if_eq VAR_BR_LENDA_3, 2, BR_Lenda_Mostra_1B
	return

BR_Lenda_Transicao_Route120::
	setflag FLAG_TEMP_1A
	call_if_eq VAR_BR_LENDA_4, 2, BR_Lenda_Mostra_1A
	return

BR_Lenda_Transicao_LilycoveCity::
	setflag FLAG_TEMP_1A
	return

BR_Lenda_Mostra_1A::
	clearflag FLAG_TEMP_1A
	return

BR_Lenda_Mostra_1B::
	clearflag FLAG_TEMP_1B
	return

BR_Lenda_Mostra_1C::
	clearflag FLAG_TEMP_1C
	return

BR_Lenda_Mostra_1D::
	clearflag FLAG_TEMP_1D
	return

BR_Lenda_Mostra_1E::
	clearflag FLAG_TEMP_1E
	return

BR_Lenda_Texto1:
	.string "Sua Mochila está cheia! Abra um espaço\n"
	.string "e fale comigo de novo.$"

BR_Lenda_Texto2:
	.string "Ocê gosta de causo, fio? Eu sou a Vó\n"
	.string "Sinhá e guardo no meu Caderno toda\l"
	.string "lenda dessa terra.\p"
	.string "Lenda é bicho vivo: se ninguém conta,\n"
	.string "ela some.$"

BR_Lenda_Texto3:
	.string "E tem uma aqui no Arraial aprontano!\n"
	.string "Sargaram meu café, deram nó na crina da\l"
	.string "égua e sumiram com meus óculos.\p"
	.string "Isso é arte do Sacirol! Pra pegar ele\n"
	.string "carece de peneira, garrafa e reza.$"

BR_Lenda_Texto4:
	.string "Ocê me ajuda a pegar esse danado?$"

BR_Lenda_Texto5:
	.string "Deus lhe pague! A peneira tá com o Zé do\n"
	.string "Garimpo, na Rota 102.\p"
	.string "Despois a garrafa, com a Dona Zica, em\n"
	.string "Ouro Velho.$"

BR_Lenda_Texto6:
	.string "Ocê inda é novinho na estrada. Volte\n"
	.string "com duas Insígnias, que eu tenho um\l"
	.string "serviço procê!$"

BR_Lenda_Texto7:
	.string "Tá bão. Mas esconde bem as suas meia,\n"
	.string "viu? Ele adora um pé só!$"

BR_Lenda_Texto8:
	.string "A peneira tá com o Zé do Garimpo, ali na\n"
	.string "Rota 102. Vai lá, fio!$"

BR_Lenda_Texto9:
	.string "Peneira boa! Agora farta a garrafa da\n"
	.string "Dona Zica, em Ouro Velho.$"

BR_Lenda_Texto10:
	.string "Já tem tudo! O redemoinho dele tá\n"
	.string "rodano na Rota 101.\p"
	.string "Joga a peneira em riba e não pisca!$"

BR_Lenda_Texto11:
	.string "Meus óculos! Tavam na minha cabeça o\n"
	.string "tempo todo… Mas o resto foi ele, viu?$"

BR_Lenda_Texto12:
	.string "Lenda registrada no Caderno da Vó\n"
	.string "Sinhá!$"

BR_Lenda_Texto13:
	.string "Arteiro também é gente boa. Sem o\n"
	.string "Sacirol, quem é que ia lembrar a gente\l"
	.string "de rir?\p"
	.string "Agora eu vô lhe contar onde tem mais\n"
	.string "lenda precisano docê.$"

BR_Lenda_Texto14:
	.string "Fio do céu… O Caderno tá cheinho! O\n"
	.string "Arteiro, a Cobra de Fogo, o Sétimo Filho,\l"
	.string "o Guardião e a Mãe do Rio!\p"
	.string "Hoje de noite as lendas tão se juntano\n"
	.string "na Rota 101. É o Conselho!\p"
	.string "Vai lá, que é ocê que elas tão esperano.$"

BR_Lenda_Texto15:
	.string "Em Cinzal tem brigadista pedino\n"
	.string "socorro. O cerrado tá queimano e tem\l"
	.string "cobra de fogo no meio!$"

BR_Lenda_Texto16:
	.string "Em Brejo Verde tem mãe chorano: o\n"
	.string "sétimo filho some toda lua cheia. Vá\l"
	.string "ver, fio.$"

BR_Lenda_Texto17:
	.string "Lá no Seringal tão ouvino grito na mata\n"
	.string "e árvore caino. Procure o Seu Raimundo.$"

BR_Lenda_Texto18:
	.string "Em Baía Bela tem pescador que largou\n"
	.string "tudo pra ficar olhano o mar. Isso é\l"
	.string "canto da Iara!$"

BR_Lenda_Texto19:
	.string "O Caderno da Vó Sinhá tá completo, e a\n"
	.string "última página tem o seu nome, {PLAYER}.\p"
	.string "Agora conta ocê os causo pros mais\n"
	.string "novo. É assim que a lenda vive!$"

BR_Lenda_Texto20:
	.string "Tô peneirano esse córgo faz vinte ano.\n"
	.string "Já achei três botão e uma dentadura!$"

BR_Lenda_Texto21:
	.string "A Vó Sinhá mandou buscar a peneira?\n"
	.string "Mas só levo fé em quem conhece o\l"
	.string "Sacirol! Quantas perna ele tem?$"

BR_Lenda_Opcao22:
	.string "Duas$"

BR_Lenda_Opcao23:
	.string "Uma só$"

BR_Lenda_Opcao24:
	.string "Quatro, igual mesa$"

BR_Lenda_Texto25:
	.string "Uma só, e corre mais que nóis tudo! Toma\n"
	.string "a peneira.\p"
	.string "Falta a garrafa: Dona Zica, em Ouro\n"
	.string "Velho!$"

BR_Lenda_Texto26:
	.string "Xii! Assim ele leva até as suas bota.\n"
	.string "Pensa mió e volta.$"

BR_Lenda_Texto27:
	.string "Uai, eu faço doce de leite, sô! Guardo\n"
	.string "tudo em garrafa, por causa das formiga.$"

BR_Lenda_Texto28:
	.string "Garrafa pra prender o Sacirol? Eu\n"
	.string "tenho! Mas e a rolha? O que é que a\l"
	.string "gente risca nela pra ele num fugir?$"

BR_Lenda_Opcao29:
	.string "Uma cruz$"

BR_Lenda_Opcao30:
	.string "Um coração$"

BR_Lenda_Opcao31:
	.string "O preço$"

BR_Lenda_Texto32:
	.string "Isso mesmo, uma cruz! Leva a garrafa,\n"
	.string "uai.\p"
	.string "O redemoinho passou aqui agorinha, ino\n"
	.string "pras banda da Rota 101.$"

BR_Lenda_Texto33:
	.string "Nó! Desse jeito ele sai e ainda come o\n"
	.string "doce. Pensa outra vez, sô.$"

BR_Lenda_Texto34:
	.string "O redemoinho para bem na sua frente. Lá\n"
	.string "dentro alguém ri!\p"
	.string "Você joga a peneira…$"

BR_Lenda_Texto35:
	.string "Sacirol está preso na garrafa! Ele tira\n"
	.string "a carapuça e faz cara de choro. O que\l"
	.string "você faz?$"

BR_Lenda_Opcao36:
	.string "Solta o Sacirol$"

BR_Lenda_Opcao37:
	.string "Fecha com a rolha$"

BR_Lenda_Texto38:
	.string "Sacirol ri, dá uma pirueta e devolve\n"
	.string "tudo: os óculos, as meias e o açúcar!$"

BR_Lenda_Texto39:
	.string "Você fecha a garrafa… mas ela está\n"
	.string "vazia!\p"
	.string "Sacirol já está atrás de você, com a sua\n"
	.string "rolha na mão. Ele ri e devolve o que\l"
	.string "pegou.$"

BR_Lenda_Texto40:
	.string "O vento sumiu. A Vó Sinhá precisa saber\n"
	.string "disso!$"

BR_Lenda_Texto41:
	.string "O redemoinho escapou da peneira!$"

BR_Lenda_Texto42:
	.string "Uai, moço, ajuda nóis! Sou o Tonhão, da\n"
	.string "Brigada do Cerrado. O fogo tá comeno\l"
	.string "tudo na beira da Rota 113!\p"
	.string "E num foi raio não. Foi gente da Coivara,\n"
	.string "com galão de gasolina!$"

BR_Lenda_Texto43:
	.string "Cê vai lá apagar esse trem com nóis?$"

BR_Lenda_Texto44:
	.string "Bão demais! O sujeito tá na Rota 113, no\n"
	.string "meio da cinza. Cuidado, que ele num é\l"
	.string "flor que se cheire!$"

BR_Lenda_Texto45:
	.string "Tá certo. Mas se mudar de ideia, o\n"
	.string "cerrado agradece.$"

BR_Lenda_Texto46:
	.string "O homem da Coivara tá na Rota 113, com\n"
	.string "o galão na mão!$"

BR_Lenda_Texto47:
	.string "Cê botou ele pra correr! Mas agora tem\n"
	.string "um fogo diferente andano na Rota 114,\l"
	.string "cheio de olho…\p"
	.string "Minha avó dizia: com a Boitachá, num\n"
	.string "corre e num encara. Fecha o olho e fica\l"
	.string "quietim!$"

BR_Lenda_Texto48:
	.string "Ela te reconheceu? Então é verdade: a\n"
	.string "Boitachá num queima a mata, ela guarda!$"

BR_Lenda_Texto49:
	.string "Lenda registrada no Caderno da Vó\n"
	.string "Sinhá!$"

BR_Lenda_Texto50:
	.string "Esse Carvão sobrou do último incêndio.\n"
	.string "Que ele sirva pra lembrar, e não pra\l"
	.string "queimar.$"

BR_Lenda_Texto51:
	.string "O capim-dourado já tá brotano de novo.\n"
	.string "O cerrado é teimoso, uai!$"

BR_Lenda_Texto52:
	.string "Coivara: Qual é? Tô só limpando o\n"
	.string "terreno! Com fogo é mais rápido.\p"
	.string "Quem vai me impedir? Você? Torkoal,\n"
	.string "acende esse aí!$"

BR_Lenda_Texto53:
	.string "Coivara: Meu Torkoal apagou! E… que luz\n"
	.string "é aquela na Rota 114? São olhos! Muitos\l"
	.string "olhos!\p"
	.string "Eu vou embora daqui!$"

BR_Lenda_Texto54:
	.string "O homem fugiu e largou o galão. Você\n"
	.string "apagou o resto do fogo.$"

BR_Lenda_Texto55:
	.string "Coivara: Vai ficar olhando?$"

BR_Lenda_Texto56:
	.string "Uma cobra de fogo com cem olhos se\n"
	.string "ergue na sua frente. Ela acha que foi\l"
	.string "você! O que você faz?$"

BR_Lenda_Opcao57:
	.string "Sai correndo$"

BR_Lenda_Opcao58:
	.string "Encara os olhos dela$"

BR_Lenda_Opcao59:
	.string "Fecha os olhos, parado$"

BR_Lenda_Texto60:
	.string "O calor passa bem perto do seu rosto… e\n"
	.string "para.\p"
	.string "Boitachá sentiu a água nas suas mãos.\n"
	.string "Ela sabe quem apagou o fogo!\p"
	.string "Agora ela quer medir a sua coragem.$"

BR_Lenda_Texto61:
	.string "Boitachá continua ali, de olhos\n"
	.string "abertos.$"

BR_Lenda_Texto62:
	.string "No chão queimado, já apareceu um broto\n"
	.string "verde. Tonhão vai gostar de saber!$"

BR_Lenda_Texto63:
	.string "O clarão cega você por um instante!\n"
	.string "Quem corre ou encara a Boitachá perde\l"
	.string "o rumo.\p"
	.string "Pense no que os antigos ensinam.$"

BR_Lenda_Texto64:
	.string "Vôte! Num prego o olho faz é tempo,\n"
	.string "tchá por Deus! Tenho sete filho homem,\l"
	.string "e o caçula, o Setinho, some toda noite\l"
	.string "de lua.\p"
	.string "O povo já tá falano que ele vira bicho!$"

BR_Lenda_Texto65:
	.string "Ocê procura meu guri pra mim?$"

BR_Lenda_Texto66:
	.string "Agora o quê que nós faz? Pergunta pro\n"
	.string "Seu Galdino, que cria galo na Rota 117.\l"
	.string "Ele vê tudo que passa de noite.$"

BR_Lenda_Texto67:
	.string "Ah… Então num vai espalhar, que o povo\n"
	.string "daqui fala demais.$"

BR_Lenda_Texto68:
	.string "O Seu Galdino tá na Rota 117, com os\n"
	.string "galo dele. Vai lá, xômano!$"

BR_Lenda_Texto69:
	.string "Tem uivo na Rota 117? Ai, meu Setinho!\n"
	.string "Corre lá!$"

BR_Lenda_Texto70:
	.string "O Setinho voltou e contou tudo! Ele num\n"
	.string "virava bicho, vôte! Ele levava janta pro\l"
	.string "bicho!\p"
	.string "E eu aqui sem saber por que sumia tanto\n"
	.string "bolo de arroz…$"

BR_Lenda_Texto71:
	.string "Lenda registrada no Caderno da Vó\n"
	.string "Sinhá!$"

BR_Lenda_Texto72:
	.string "Cuida bem do Lobisério. Noite de lua, dá\n"
	.string "um bolo de arroz pra ele!$"

BR_Lenda_Texto73:
	.string "O Setinho agora quer ser Treinador.\n"
	.string "Culpa sua, xômano!$"

BR_Lenda_Texto74:
	.string "Meu galo canta às quatro e meia, faça\n"
	.string "sol ou faça chuva. Relógio pra quê, meu?$"

BR_Lenda_Texto75:
	.string "O filho da Nhá? Ó, na lua cheia meu galo\n"
	.string "não cantou, e tinha pegada de lobo no\l"
	.string "terreiro. Você sabe até quando dura o\l"
	.string "Lobisomem?$"

BR_Lenda_Opcao76:
	.string "Até o galo cantar$"

BR_Lenda_Opcao77:
	.string "Até o Carnaval$"

BR_Lenda_Opcao78:
	.string "Até a hora do almoço$"

BR_Lenda_Texto79:
	.string "Isso! Quando o galo canta, ele volta ao\n"
	.string "normal.\p"
	.string "Orra, você ouviu? Tá uivando aqui na\n"
	.string "rota! Vai, que eu fico com os galos!$"

BR_Lenda_Texto80:
	.string "Tá de brincadeira, né, meu? Pensa bem:\n"
	.string "quem é que manda a noite embora?$"

BR_Lenda_Texto81:
	.string "O uivo veio daqui da rota mesmo! Eu não\n"
	.string "saio do galinheiro nem a pau!$"

BR_Lenda_Texto82:
	.string "Setinho: Psiu! Eu não sou lobisomem,\n"
	.string "não! Eu trago comida pra ele.\p"
	.string "Ele guarda a estrada de noite, e todo\n"
	.string "mundo joga pedra só porque ele é feio.\p"
	.string "Se você ganhar dele numa luta justa,\n"
	.string "ele confia em você. Leva ele pra um\l"
	.string "lugar bom?$"

BR_Lenda_Texto83:
	.string "O lobo de juba em brasa mostra os\n"
	.string "dentes. Atrás dele, um menino segura um\l"
	.string "prato de bolo de arroz.$"

BR_Lenda_Texto84:
	.string "Lobisério recuou um passo, mas não foi\n"
	.string "embora.$"

BR_Lenda_Texto85:
	.string "Setinho: Você ganhou! Mas ele só vai\n"
	.string "embora com quem oferece uma Poké Bola.\l"
	.string "Descansa e tenta de novo, eu cuido\l"
	.string "dele!$"

BR_Lenda_Texto86:
	.string "Setinho: Ele abanou o rabo! Os dois\n"
	.string "rabos!\p"
	.string "Vou correndo contar tudo pra minha\n"
	.string "mãe. Passa lá em casa, em Brejo Verde!$"

BR_Lenda_Texto87:
	.string "Égua, maninho, a mata tá gritando! É\n"
	.string "motosserra de dia e um urro medonho de\l"
	.string "noite.\p"
	.string "Eu cortei seringa quarenta anos e te\n"
	.string "digo: é o Mapingor. Ele só aparece\l"
	.string "quando derrubam árvore.$"

BR_Lenda_Texto88:
	.string "Tu ajuda a descobrir quem tá\n"
	.string "derrubando?$"

BR_Lenda_Texto89:
	.string "Tu é dos bons! A Curica, minha neta, tá\n"
	.string "na Rota 120 seguindo uns rastros. Fala\l"
	.string "com ela!$"

BR_Lenda_Texto90:
	.string "Pois fica esperto na mata, maninho. Ela\n"
	.string "tem dono.$"

BR_Lenda_Texto91:
	.string "A Curica tá na Rota 120, atrás dos\n"
	.string "rastros.$"

BR_Lenda_Texto92:
	.string "O pessoal de El Progresso tá na Rota\n"
	.string "120! Vai lá antes do Mapingor, que ele\l"
	.string "não conversa!$"

BR_Lenda_Texto93:
	.string "Maninho, a motosserra calou! Ouve só: é\n"
	.string "passarinho!$"

BR_Lenda_Texto94:
	.string "Lenda registrada no Caderno da Vó\n"
	.string "Sinhá!$"

BR_Lenda_Texto95:
	.string "Eu já plantei cem mudas onde eles\n"
	.string "derrubaram. O Mapingor ficou olhando de\l"
	.string "longe, e foi embora em paz.$"

BR_Lenda_Texto96:
	.string "De noite ainda ouço o urro. Mas agora eu\n"
	.string "durmo tranquilo: é o vigia trabalhando.$"

BR_Lenda_Texto97:
	.string "Meu avô me ensinou a ler rastro. Este\n"
	.string "aqui é de… hum, é o meu mesmo.$"

BR_Lenda_Texto98:
	.string "Tem dois rastros! Um é de bota e vai pro\n"
	.string "sul. O outro é de pé descalço e vai pro\l"
	.string "norte, mas o calcanhar tá na frente. De\l"
	.string "quem é esse?$"

BR_Lenda_Opcao99:
	.string "De um dançarino$"

BR_Lenda_Opcao100:
	.string "Do Curupyro$"

BR_Lenda_Opcao101:
	.string "De El Progresso$"

BR_Lenda_Texto102:
	.string "Pés virados, é o Curupyro! Então ele foi\n"
	.string "pro sul, atrás das botas!\p"
	.string "É lá que tá quem derruba a mata.\n"
	.string "Procura mais pra baixo aqui na rota!$"

BR_Lenda_Texto103:
	.string "Olha direito, maninho! Que bicho anda\n"
	.string "com o pé virado pra trás?$"

BR_Lenda_Texto104:
	.string "Progresso: ¡Che, pibe! Esta madera es\n"
	.string "para la nueva represa del Jefe. Árbol\l"
	.string "hay de sobra, ¿no?\p"
	.string "¿Que no? ¡Crawdaunt, cortá a este\n"
	.string "también!$"

BR_Lenda_Texto105:
	.string "Progresso: ¡Mi sierra se rompió! ¿Y ese\n"
	.string "olor? ¿Y esa boca en la panza?\p"
	.string "¡Mamita querida!$"

BR_Lenda_Texto106:
	.string "O chão treme. Mapingor sai da mata e\n"
	.string "olha para a motosserra quebrada… e\l"
	.string "depois para você.\p"
	.string "Ele bate no peito: quer saber se você é\n"
	.string "forte o bastante para guardar a mata.$"

BR_Lenda_Texto107:
	.string "Mapingor voltou para o meio das\n"
	.string "árvores, mas a questão não acabou.$"

BR_Lenda_Texto108:
	.string "A mata ficou em silêncio, e depois cheia\n"
	.string "de cantos. O Seu Raimundo precisa ouvir\l"
	.string "isso!$"

BR_Lenda_Texto109:
	.string "Progresso: ¿Seguís acá?$"

BR_Lenda_Texto110:
	.string "Caraca, me ajuda! Meu marido, o Zeca, tá\n"
	.string "plantado na praia há três dias. Não\l"
	.string "come, não dorme, só olha pro mar!\p"
	.string "Diz que tem uma moça cantando. Eu não\n"
	.string "ouço é nada!$"

BR_Lenda_Texto111:
	.string "Tu descobre o que tá rolando com ele?$"

BR_Lenda_Texto112:
	.string "Valeu, tu é brabo! Fala com ele ali na\n"
	.string "areia. Mas não escuta cantoria\l"
	.string "nenhuma, hein?$"

BR_Lenda_Texto113:
	.string "Pô, mané… Se ouvir alguém cantando,\n"
	.string "tapa o ouvido!$"

BR_Lenda_Texto114:
	.string "O Zeca tá lá na praia do lado do hotel,\n"
	.string "feito poste. Fala com ele!$"

BR_Lenda_Texto115:
	.string "Pente? Que pente? Ih, em Porto Maré\n"
	.string "tem uma feira que vende de tudo, até\l"
	.string "coisa que não devia…$"

BR_Lenda_Texto116:
	.string "Tu achou o pente dela? Então corre lá\n"
	.string "na praia, mermão!$"

BR_Lenda_Texto117:
	.string "O Zeca voltou! Com fome de três dias,\n"
	.string "mas voltou!\p"
	.string "Agora ele só pesca o que a gente come,\n"
	.string "e joga uma flor no mar toda sexta. Valeu\l"
	.string "demais!$"

BR_Lenda_Texto118:
	.string "Zeca: …Que voz bonita…$"

BR_Lenda_Texto119:
	.string "O canto sai das ondas e as suas pernas\n"
	.string "começam a andar sozinhas! O que você\l"
	.string "faz?$"

BR_Lenda_Opcao120:
	.string "Canta junto$"

BR_Lenda_Opcao121:
	.string "Entra na água$"

BR_Lenda_Opcao122:
	.string "Tapa os ouvidos$"

BR_Lenda_Texto123:
	.string "Com os ouvidos tapados, você enxerga:\n"
	.string "Iarapema chora entre as ondas.\p"
	.string "Ela passa a mão no cabelo solto.\n"
	.string "Roubaram o pente dela!\p"
	.string "Zeca: Um argentino… passou aqui…\n"
	.string "vendendo um pente de ouro… ia pra\l"
	.string "feira… de Porto Maré…$"

BR_Lenda_Texto124:
	.string "Quando você percebe, está com água\n"
	.string "pela cintura! Uma onda joga você de\l"
	.string "volta na areia.\p"
	.string "Não dá para vencer esse canto ouvindo.$"

BR_Lenda_Texto125:
	.string "Zeca: …o pente dela… na feira… de Porto\n"
	.string "Maré…$"

BR_Lenda_Texto126:
	.string "Você ergue o pente de ouro. O mar fica\n"
	.string "liso feito espelho.$"

BR_Lenda_Texto127:
	.string "Iarapema: Quem cuida do que é da água,\n"
	.string "a água cuida também.\p"
	.string "O homem que você soltou vai lembrar do\n"
	.string "meu canto só em sonho.\p"
	.string "Guarde esta gota. Quando os rios forem\n"
	.string "presos, eu vou precisar de você.$"

BR_Lenda_Texto128:
	.string "Lenda registrada no Caderno da Vó\n"
	.string "Sinhá!$"

BR_Lenda_Texto129:
	.string "Zeca: Ué… que dia é hoje? Mermão, que\n"
	.string "fome! Cadê a Marlene?$"

BR_Lenda_Texto130:
	.string "Zeca: Eu sonhei com uma música… Mas ó,\n"
	.string "não conta pra Marlene, não!$"

BR_Lenda_Texto131:
	.string "Ôxe, chegue mais! Tenho rádio sem pilha,\n"
	.string "pilha sem rádio e sandália do pé\l"
	.string "esquerdo!$"

BR_Lenda_Texto132:
	.string "O pente de ouro? Comprei de um gringo\n"
	.string "de El Progresso, meu rei. Desde então,\l"
	.string "toda noite pinga água do mar no meu\l"
	.string "teto!$"

BR_Lenda_Texto133:
	.string "Se tu me disser de quem é, eu devolvo\n"
	.string "sem cobrar nada!$"

BR_Lenda_Opcao134:
	.string "É da sua sogra$"

BR_Lenda_Opcao135:
	.string "É da Mãe do Rio$"

BR_Lenda_Opcao136:
	.string "É de plástico$"

BR_Lenda_Texto137:
	.string "Valei-me! Leve, leve logo! E diga a ela\n"
	.string "que eu sou inocente, viu?\p"
	.string "Agora volte pra praia de Baía Bela, e vá\n"
	.string "com fé!$"

BR_Lenda_Texto138:
	.string "Ôxe, e desde quando isso faz chover\n"
	.string "dentro de casa? Pense direito, painho!$"

BR_Lenda_Texto139:
	.string "Lobisério uiva, Boitachá acende os cem\n"
	.string "olhos, Mapingor bate no peito e\l"
	.string "Sacirol… rouba o seu boné e devolve.\p"
	.string "De longe, no vento, vem o canto de\n"
	.string "Iarapema.$"

BR_Lenda_Texto140:
	.string "Vozes: Você nos ouviu quando ninguém\n"
	.string "mais contava as nossas histórias.\p"
	.string "Mas há três mais antigos do que nós. O\n"
	.string "Sol, que acende o dia. A Lua, que conta\l"
	.string "as noites. E aquele que fala com o\l"
	.string "trovão.\p"
	.string "Eles dormem. Quando Pindorama lembrar\n"
	.string "os nomes deles, vão acordar.$"

BR_Lenda_Texto141:
	.string "O Conselho pede uma última prova. Você\n"
	.string "aceita?$"

BR_Lenda_Texto142:
	.string "Vozes: Guardião de Pindorama, leve o\n"
	.string "que é seu.$"

BR_Lenda_Texto143:
	.string "Lenda registrada no Caderno da Vó\n"
	.string "Sinhá!$"

BR_Lenda_Texto144:
	.string "A clareira está vazia. No chão ficaram\n"
	.string "uma pegada virada, um tufo de pelo, uma\l"
	.string "brasa e… o seu boné, de novo.$"

BR_Lenda_Texto145:
	.string "Vozes: Estaremos aqui até o galo\n"
	.string "cantar.$"
