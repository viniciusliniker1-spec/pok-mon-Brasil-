@ Gerado por ferramentas/desafios.py: desafios dos coordenadores e Provas do Mar

BR_Desafio_Tchau::
	msgbox BR_Desafio_Texto1, MSGBOX_DEFAULT
	release
	end

BR_Desafio1_Lider::
	lock
	faceplayer
	msgbox BR_Desafio_Texto2, MSGBOX_DEFAULT
	release
	end

BR_Desafio1_Chama::
	setvar VAR_TEMP_9, 1
	goto_if_set FLAG_DEFEATED_RUSTBORO_GYM, BR_Desafio1_Nada
	goto_if_set FLAG_BR_DESAFIO_1, BR_Desafio1_Nada
	lockall
	playse SE_PIN
	msgbox BR_Desafio_Texto3, MSGBOX_DEFAULT
	releaseall
	end

BR_Desafio1_Nada::
	end

BR_Desafio1::
	msgbox BR_Desafio_Texto4, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau

BR_Desafio1_De1::
	message BR_Desafio_Texto5
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao6, BR_Desafio_Opcao7, BR_Desafio_Opcao8
	closemessage
	goto_if_ne VAR_RESULT, 0, BR_Desafio1_Errou
	playse SE_SUCCESS
	waitse
	message BR_Desafio_Texto9
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao10, BR_Desafio_Opcao11, BR_Desafio_Opcao12
	closemessage
	goto_if_ne VAR_RESULT, 1, BR_Desafio1_Errou
	playse SE_SUCCESS
	waitse
	message BR_Desafio_Texto13
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao14, BR_Desafio_Opcao15, BR_Desafio_Opcao16
	closemessage
	goto_if_ne VAR_RESULT, 1, BR_Desafio1_Errou
	playse SE_SUCCESS
	waitse
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto17
	waitfanfare
	waitmessage
	setflag FLAG_BR_DESAFIO_1
	msgbox BR_Desafio_Texto18, MSGBOX_DEFAULT
	release
	end

BR_Desafio1_Errou::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto19, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau
	goto BR_Desafio1_De1

BR_Desafio2_Lider::
	lock
	faceplayer
	msgbox BR_Desafio_Texto20, MSGBOX_DEFAULT
	release
	end

BR_Desafio2_Chama::
	setvar VAR_TEMP_9, 1
	goto_if_set FLAG_DEFEATED_DEWFORD_GYM, BR_Desafio2_Nada
	goto_if_set FLAG_BR_DESAFIO_2, BR_Desafio2_Nada
	lockall
	playse SE_PIN
	msgbox BR_Desafio_Texto21, MSGBOX_DEFAULT
	releaseall
	end

BR_Desafio2_Nada::
	end

BR_Desafio2::
	msgbox BR_Desafio_Texto22, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau

BR_Desafio2_De1::
	setvar VAR_0x8008, 0
	msgbox BR_Desafio_Texto23, MSGBOX_DEFAULT

BR_Desafio2_Golpe::
	random 3
	copyvar VAR_0x8009, VAR_RESULT
	playse SE_M_DOUBLE_TEAM
	goto_if_eq VAR_0x8009, 1, BR_Desafio2_G1
	goto_if_eq VAR_0x8009, 2, BR_Desafio2_G2
	message BR_Desafio_Texto24
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao25, BR_Desafio_Opcao26, BR_Desafio_Opcao27
	closemessage
	goto BR_Desafio2_Ve

BR_Desafio2_G1::
	message BR_Desafio_Texto28
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao29, BR_Desafio_Opcao30, BR_Desafio_Opcao31
	closemessage
	goto BR_Desafio2_Ve

BR_Desafio2_G2::
	message BR_Desafio_Texto32
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao33, BR_Desafio_Opcao34, BR_Desafio_Opcao35
	closemessage
	goto BR_Desafio2_Ve

BR_Desafio2_Ve::
	goto_if_ne VAR_RESULT, VAR_0x8009, BR_Desafio2_Errou
	playse SE_SUCCESS
	addvar VAR_0x8008, 1
	goto_if_lt VAR_0x8008, 4, BR_Desafio2_Golpe
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto36
	waitfanfare
	waitmessage
	setflag FLAG_BR_DESAFIO_2
	msgbox BR_Desafio_Texto37, MSGBOX_DEFAULT
	release
	end

BR_Desafio2_Errou::
	playse SE_M_COMET_PUNCH
	msgbox BR_Desafio_Texto38, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau
	goto BR_Desafio2_De1

BR_Desafio3_Lider::
	lock
	faceplayer
	msgbox BR_Desafio_Texto39, MSGBOX_DEFAULT
	release
	end

BR_Desafio3_Chama::
	setvar VAR_TEMP_9, 1
	goto_if_set FLAG_DEFEATED_MAUVILLE_GYM, BR_Desafio3_Nada
	goto_if_set FLAG_BR_DESAFIO_3, BR_Desafio3_Nada
	lockall
	playse SE_PIN
	msgbox BR_Desafio_Texto40, MSGBOX_DEFAULT
	releaseall
	end

BR_Desafio3_Nada::
	end

BR_Desafio3::
	goto_if_set FLAG_BR_COMECOU_3, BR_Desafio3_Anda
	msgbox BR_Desafio_Texto41, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau
	setflag FLAG_BR_COMECOU_3
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto42
	waitfanfare
	waitmessage

BR_Desafio3_Pedido::
	msgbox BR_Desafio_Texto43, MSGBOX_DEFAULT
	release
	end

BR_Desafio3_Anda::
	goto_if_unset FLAG_BR_PASTEL_A, BR_Desafio3_Pedido
	goto_if_unset FLAG_BR_PASTEL_B, BR_Desafio3_Pedido
	goto_if_unset FLAG_BR_PASTEL_C, BR_Desafio3_Pedido
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto44
	waitfanfare
	waitmessage
	setflag FLAG_BR_DESAFIO_3
	msgbox BR_Desafio_Texto45, MSGBOX_DEFAULT
	release
	end

BR_Desafio4_Lider::
	lock
	faceplayer
	msgbox BR_Desafio_Texto46, MSGBOX_DEFAULT
	release
	end

BR_Desafio4_Chama::
	setvar VAR_TEMP_9, 1
	goto_if_set FLAG_DEFEATED_LAVARIDGE_GYM, BR_Desafio4_Nada
	goto_if_set FLAG_BR_DESAFIO_4, BR_Desafio4_Nada
	lockall
	playse SE_PIN
	msgbox BR_Desafio_Texto47, MSGBOX_DEFAULT
	releaseall
	end

BR_Desafio4_Nada::
	end

BR_Desafio4::
	msgbox BR_Desafio_Texto48, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau
	message BR_Desafio_Texto49
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao50, BR_Desafio_Opcao51, BR_Desafio_Opcao52
	closemessage
	goto_if_ne VAR_RESULT, 1, BR_Desafio4_Errou
	playse SE_SUCCESS
	message BR_Desafio_Texto53
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao54, BR_Desafio_Opcao55, BR_Desafio_Opcao56
	closemessage
	goto_if_ne VAR_RESULT, 2, BR_Desafio4_Errou
	playse SE_SUCCESS
	message BR_Desafio_Texto57
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao58, BR_Desafio_Opcao59, BR_Desafio_Opcao60
	closemessage
	goto_if_ne VAR_RESULT, 0, BR_Desafio4_Errou
	playse SE_SUCCESS
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto61
	waitfanfare
	waitmessage
	setflag FLAG_BR_DESAFIO_4
	msgbox BR_Desafio_Texto62, MSGBOX_DEFAULT
	release
	end

BR_Desafio4_Errou::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto63, MSGBOX_DEFAULT
	release
	end

BR_Desafio5_Lider::
	lock
	faceplayer
	msgbox BR_Desafio_Texto64, MSGBOX_DEFAULT
	release
	end

BR_Desafio5_Chama::
	setvar VAR_TEMP_9, 1
	goto_if_set FLAG_DEFEATED_PETALBURG_GYM, BR_Desafio5_Nada
	goto_if_set FLAG_BR_DESAFIO_5, BR_Desafio5_Nada
	goto_if_set FLAG_HIDE_PETALBURG_GYM_GREETER, BR_Desafio5_Nada
	lockall
	playse SE_PIN
	msgbox BR_Desafio_Texto65, MSGBOX_DEFAULT
	releaseall
	end

BR_Desafio5_Nada::
	end

BR_Desafio5::
	msgbox BR_Desafio_Texto66, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau

BR_Desafio5_De1::
	random 3
	copyvar VAR_0x8008, VAR_RESULT
	random 3
	copyvar VAR_0x8009, VAR_RESULT
	message BR_Desafio_Texto67
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao68, BR_Desafio_Opcao69, BR_Desafio_Opcao70
	closemessage
	copyvar VAR_0x800A, VAR_RESULT
	playse SE_BALL_TRADE
	goto_if_eq VAR_0x800A, 1, BR_Desafio5_SP1
	goto_if_eq VAR_0x800A, 2, BR_Desafio5_SP2
	goto_if_eq VAR_0x8008, 0, BR_Desafio5_SD0
	goto_if_eq VAR_0x8008, 1, BR_Desafio5_SD1
	goto BR_Desafio5_SIgual

BR_Desafio5_SP1::
	goto_if_eq VAR_0x8008, 0, BR_Desafio5_SD0
	goto_if_eq VAR_0x8008, 2, BR_Desafio5_SD2
	goto BR_Desafio5_SIgual

BR_Desafio5_SP2::
	goto_if_eq VAR_0x8008, 1, BR_Desafio5_SD1
	goto_if_eq VAR_0x8008, 2, BR_Desafio5_SD2
	goto BR_Desafio5_SIgual

BR_Desafio5_SD0::
	msgbox BR_Desafio_Texto71, MSGBOX_DEFAULT
	goto BR_Desafio5_SFim

BR_Desafio5_SD1::
	msgbox BR_Desafio_Texto72, MSGBOX_DEFAULT
	goto BR_Desafio5_SFim

BR_Desafio5_SD2::
	msgbox BR_Desafio_Texto73, MSGBOX_DEFAULT
	goto BR_Desafio5_SFim

BR_Desafio5_SIgual::
	msgbox BR_Desafio_Texto74, MSGBOX_DEFAULT

BR_Desafio5_SFim::
	message BR_Desafio_Texto75
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao76, BR_Desafio_Opcao77, BR_Desafio_Opcao78
	closemessage
	goto_if_ne VAR_RESULT, VAR_0x8008, BR_Desafio5_Errou
	message BR_Desafio_Texto79
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao80, BR_Desafio_Opcao81, BR_Desafio_Opcao82
	closemessage
	copyvar VAR_0x800A, VAR_RESULT
	playse SE_BALL_TRADE
	goto_if_eq VAR_0x800A, 1, BR_Desafio5_NP1
	goto_if_eq VAR_0x800A, 2, BR_Desafio5_NP2
	goto_if_eq VAR_0x8009, 0, BR_Desafio5_ND0
	goto_if_eq VAR_0x8009, 1, BR_Desafio5_ND1
	goto BR_Desafio5_NIgual

BR_Desafio5_NP1::
	goto_if_eq VAR_0x8009, 0, BR_Desafio5_ND0
	goto_if_eq VAR_0x8009, 2, BR_Desafio5_ND2
	goto BR_Desafio5_NIgual

BR_Desafio5_NP2::
	goto_if_eq VAR_0x8009, 1, BR_Desafio5_ND1
	goto_if_eq VAR_0x8009, 2, BR_Desafio5_ND2
	goto BR_Desafio5_NIgual

BR_Desafio5_ND0::
	msgbox BR_Desafio_Texto83, MSGBOX_DEFAULT
	goto BR_Desafio5_NFim

BR_Desafio5_ND1::
	msgbox BR_Desafio_Texto84, MSGBOX_DEFAULT
	goto BR_Desafio5_NFim

BR_Desafio5_ND2::
	msgbox BR_Desafio_Texto85, MSGBOX_DEFAULT
	goto BR_Desafio5_NFim

BR_Desafio5_NIgual::
	msgbox BR_Desafio_Texto86, MSGBOX_DEFAULT

BR_Desafio5_NFim::
	message BR_Desafio_Texto87
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao88, BR_Desafio_Opcao89, BR_Desafio_Opcao90
	closemessage
	goto_if_ne VAR_RESULT, VAR_0x8009, BR_Desafio5_Errou
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto91
	waitfanfare
	waitmessage
	setflag FLAG_BR_DESAFIO_5
	msgbox BR_Desafio_Texto92, MSGBOX_DEFAULT
	release
	end

BR_Desafio5_Errou::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto93, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau
	goto BR_Desafio5_De1

BR_Desafio6_Lider::
	lock
	faceplayer
	msgbox BR_Desafio_Texto94, MSGBOX_DEFAULT
	release
	end

BR_Desafio6_Chama::
	setvar VAR_TEMP_9, 1
	goto_if_set FLAG_DEFEATED_FORTREE_GYM, BR_Desafio6_Nada
	goto_if_set FLAG_BR_DESAFIO_6, BR_Desafio6_Nada
	lockall
	playse SE_PIN
	msgbox BR_Desafio_Texto95, MSGBOX_DEFAULT
	releaseall
	end

BR_Desafio6_Nada::
	end

BR_Desafio6::
	goto_if_set FLAG_BR_COMECOU_6, BR_Desafio6_Anda
	msgbox BR_Desafio_Texto96, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau
	setflag FLAG_BR_COMECOU_6

BR_Desafio6_Falta::
	msgbox BR_Desafio_Texto97, MSGBOX_DEFAULT
	release
	end

BR_Desafio6_Anda::
	goto_if_unset FLAG_BR_PENA_A, BR_Desafio6_Falta
	goto_if_unset FLAG_BR_PENA_B, BR_Desafio6_Falta
	goto_if_unset FLAG_BR_PENA_C, BR_Desafio6_Falta
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto98
	waitfanfare
	waitmessage
	setflag FLAG_BR_DESAFIO_6
	msgbox BR_Desafio_Texto99, MSGBOX_DEFAULT
	release
	end

BR_Desafio7_Lider::
	lock
	faceplayer
	msgbox BR_Desafio_Texto100, MSGBOX_DEFAULT
	release
	end

BR_Desafio7_Chama::
	setvar VAR_TEMP_9, 1
	goto_if_set FLAG_DEFEATED_MOSSDEEP_GYM, BR_Desafio7_Nada
	goto_if_set FLAG_BR_DESAFIO_7, BR_Desafio7_Nada
	lockall
	playse SE_PIN
	msgbox BR_Desafio_Texto101, MSGBOX_DEFAULT
	releaseall
	end

BR_Desafio7_Nada::
	end

BR_Desafio7::
	msgbox BR_Desafio_Texto102, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau

BR_Desafio7_De1::
	random 15
	copyvar VAR_0x8008, VAR_RESULT
	setvar VAR_0x8009, 4

BR_Desafio7_Chute::
	message BR_Desafio_Texto103
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao104, BR_Desafio_Opcao105, BR_Desafio_Opcao106, BR_Desafio_Opcao107, BR_Desafio_Opcao108, BR_Desafio_Opcao109, BR_Desafio_Opcao110, BR_Desafio_Opcao111, BR_Desafio_Opcao112, BR_Desafio_Opcao113, BR_Desafio_Opcao114, BR_Desafio_Opcao115, BR_Desafio_Opcao116, BR_Desafio_Opcao117, BR_Desafio_Opcao118
	closemessage
	goto_if_eq VAR_RESULT, VAR_0x8008, BR_Desafio7_Certo
	subvar VAR_0x8009, 1
	copyvar VAR_0x800A, VAR_RESULT
	playse SE_FAILURE
	goto_if_eq VAR_0x8009, 0, BR_Desafio7_Errou
	buffernumberstring STR_VAR_1, VAR_0x8009
	goto_if_lt VAR_0x800A, VAR_0x8008, BR_Desafio7_Alto
	msgbox BR_Desafio_Texto119, MSGBOX_DEFAULT
	goto BR_Desafio7_Chute

BR_Desafio7_Alto::
	msgbox BR_Desafio_Texto120, MSGBOX_DEFAULT
	goto BR_Desafio7_Chute

BR_Desafio7_Certo::
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto121
	waitfanfare
	waitmessage
	setflag FLAG_BR_DESAFIO_7
	msgbox BR_Desafio_Texto122, MSGBOX_DEFAULT
	release
	end

BR_Desafio7_Errou::
	msgbox BR_Desafio_Texto123, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau
	goto BR_Desafio7_De1

BR_Desafio8_Lider::
	lock
	faceplayer
	msgbox BR_Desafio_Texto124, MSGBOX_DEFAULT
	release
	end

BR_Desafio8_Chama::
	setvar VAR_TEMP_9, 1
	goto_if_set FLAG_DEFEATED_SOOTOPOLIS_GYM, BR_Desafio8_Nada
	goto_if_set FLAG_BR_DESAFIO_8, BR_Desafio8_Nada
	lockall
	playse SE_PIN
	msgbox BR_Desafio_Texto125, MSGBOX_DEFAULT
	releaseall
	end

BR_Desafio8_Nada::
	end

BR_Desafio8::
	msgbox BR_Desafio_Texto126, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BR_Desafio_Tchau
	closemessage
	setflag FLAG_BR_PROVA_EM_CURSO
	playmoncry SPECIES_GRALHUCA, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 0, 0, 1, 1
	setwildbattle SPECIES_GRALHUCA, 42, ITEM_SITRUS_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, BR_Desafio8_Nao
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto127
	waitfanfare
	waitmessage
	setflag FLAG_BR_DESAFIO_8
	msgbox BR_Desafio_Texto128, MSGBOX_DEFAULT
	release
	end

BR_Desafio8_Nao::
	msgbox BR_Desafio_Texto129, MSGBOX_DEFAULT
	release
	end

MauvilleCity_EventScript_BR_Mecanico::
	lock
	faceplayer
	goto_if_set FLAG_BR_PASTEL_A, MauvilleCity_EventScript_BR_Mecanico_Papo
	goto_if_unset FLAG_BR_COMECOU_3, MauvilleCity_EventScript_BR_Mecanico_Papo
	message BR_Desafio_Texto130
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao131, BR_Desafio_Opcao132, BR_Desafio_Opcao133
	closemessage
	goto_if_ne VAR_RESULT, 0, MauvilleCity_EventScript_BR_Mecanico_Nao
	playse SE_SUCCESS
	waitse
	setflag FLAG_BR_PASTEL_A
	msgbox BR_Desafio_Texto134, MSGBOX_DEFAULT
	release
	end

MauvilleCity_EventScript_BR_Mecanico_Nao::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto135, MSGBOX_DEFAULT
	release
	end

MauvilleCity_EventScript_BR_Mecanico_Papo::
	msgbox BR_Desafio_Texto136, MSGBOX_DEFAULT
	release
	end

MauvilleCity_EventScript_BR_Moleca::
	lock
	faceplayer
	goto_if_set FLAG_BR_PASTEL_B, MauvilleCity_EventScript_BR_Moleca_Papo
	goto_if_unset FLAG_BR_COMECOU_3, MauvilleCity_EventScript_BR_Moleca_Papo
	message BR_Desafio_Texto137
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao138, BR_Desafio_Opcao139, BR_Desafio_Opcao140
	closemessage
	goto_if_ne VAR_RESULT, 1, MauvilleCity_EventScript_BR_Moleca_Nao
	playse SE_SUCCESS
	waitse
	setflag FLAG_BR_PASTEL_B
	msgbox BR_Desafio_Texto141, MSGBOX_DEFAULT
	release
	end

MauvilleCity_EventScript_BR_Moleca_Nao::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto142, MSGBOX_DEFAULT
	release
	end

MauvilleCity_EventScript_BR_Moleca_Papo::
	msgbox BR_Desafio_Texto143, MSGBOX_DEFAULT
	release
	end

MauvilleCity_EventScript_BR_Dona::
	lock
	faceplayer
	goto_if_set FLAG_BR_PASTEL_C, MauvilleCity_EventScript_BR_Dona_Papo
	goto_if_unset FLAG_BR_COMECOU_3, MauvilleCity_EventScript_BR_Dona_Papo
	message BR_Desafio_Texto144
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao145, BR_Desafio_Opcao146, BR_Desafio_Opcao147
	closemessage
	goto_if_ne VAR_RESULT, 2, MauvilleCity_EventScript_BR_Dona_Nao
	playse SE_SUCCESS
	waitse
	setflag FLAG_BR_PASTEL_C
	msgbox BR_Desafio_Texto148, MSGBOX_DEFAULT
	release
	end

MauvilleCity_EventScript_BR_Dona_Nao::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto149, MSGBOX_DEFAULT
	release
	end

MauvilleCity_EventScript_BR_Dona_Papo::
	msgbox BR_Desafio_Texto150, MSGBOX_DEFAULT
	release
	end

LavaridgeTown_EventScript_BR_Erva::
	msgbox BR_Desafio_Texto151, MSGBOX_NPC
	end

LavaridgeTown_EventScript_BR_Agua::
	msgbox BR_Desafio_Texto152, MSGBOX_NPC
	end

LavaridgeTown_EventScript_BR_Tempo::
	msgbox BR_Desafio_Texto153, MSGBOX_NPC
	end

FortreeCity_EventScript_BR_Pena1::
	lockall
	goto_if_unset FLAG_BR_COMECOU_6, FortreeCity_EventScript_BR_Pena1_Olha
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto154
	waitfanfare
	waitmessage
	closemessage
	setflag FLAG_BR_PENA_A
	removeobject VAR_LAST_TALKED
	releaseall
	end

FortreeCity_EventScript_BR_Pena1_Olha::
	msgbox BR_Desafio_Texto155, MSGBOX_DEFAULT
	releaseall
	end

FortreeCity_EventScript_BR_Pena2::
	lockall
	goto_if_unset FLAG_BR_COMECOU_6, FortreeCity_EventScript_BR_Pena2_Olha
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto156
	waitfanfare
	waitmessage
	closemessage
	setflag FLAG_BR_PENA_B
	removeobject VAR_LAST_TALKED
	releaseall
	end

FortreeCity_EventScript_BR_Pena2_Olha::
	msgbox BR_Desafio_Texto157, MSGBOX_DEFAULT
	releaseall
	end

FortreeCity_EventScript_BR_Pena3::
	lockall
	goto_if_unset FLAG_BR_COMECOU_6, FortreeCity_EventScript_BR_Pena3_Olha
	playfanfare MUS_OBTAIN_ITEM
	message BR_Desafio_Texto158
	waitfanfare
	waitmessage
	closemessage
	setflag FLAG_BR_PENA_C
	removeobject VAR_LAST_TALKED
	releaseall
	end

FortreeCity_EventScript_BR_Pena3_Olha::
	msgbox BR_Desafio_Texto159, MSGBOX_DEFAULT
	releaseall
	end

DewfordTown_EventScript_BR_ProvaJangada::
	lock
	faceplayer
	goto_if_set FLAG_BR_PREMIO_1, DewfordTown_EventScript_BR_ProvaJangada_Depois
	goto_if_set FLAG_BR_PROVA_1, DewfordTown_EventScript_BR_ProvaJangada_Premio
	msgbox BR_Desafio_Texto160, MSGBOX_DEFAULT
	msgbox BR_Desafio_Texto161, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, DewfordTown_EventScript_BR_ProvaJangada_Nao
	message BR_Desafio_Texto162
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao163, BR_Desafio_Opcao164, BR_Desafio_Opcao165
	closemessage
	goto_if_ne VAR_RESULT, 1, DewfordTown_EventScript_BR_ProvaJangada_Errou
	playse SE_SUCCESS
	waitse
	message BR_Desafio_Texto166
	waitmessage
	setflag FLAG_BR_PROVA_EM_CURSO
	playmoncry SPECIES_JANGADIM, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 0, 1, 0
	setwildbattle SPECIES_JANGADIM, 17, ITEM_SITRUS_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, DewfordTown_EventScript_BR_ProvaJangada_Nao
	setflag FLAG_BR_PROVA_1
	msgbox BR_Desafio_Texto167, MSGBOX_DEFAULT

DewfordTown_EventScript_BR_ProvaJangada_Premio::
	checkitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, TRUE, DewfordTown_EventScript_BR_ProvaJangada_TemAnel
	msgbox BR_Desafio_Texto168, MSGBOX_DEFAULT
	giveitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, FALSE, DewfordTown_EventScript_BR_ProvaJangada_Cheia

DewfordTown_EventScript_BR_ProvaJangada_TemAnel::
	checkitem ITEM_WATERIUM_Z
	goto_if_eq VAR_RESULT, TRUE, DewfordTown_EventScript_BR_ProvaJangada_C0
	giveitem ITEM_WATERIUM_Z
	goto_if_eq VAR_RESULT, FALSE, DewfordTown_EventScript_BR_ProvaJangada_Cheia

DewfordTown_EventScript_BR_ProvaJangada_C0::
	checkitem ITEM_FIGHTINIUM_Z
	goto_if_eq VAR_RESULT, TRUE, DewfordTown_EventScript_BR_ProvaJangada_C1
	giveitem ITEM_FIGHTINIUM_Z
	goto_if_eq VAR_RESULT, FALSE, DewfordTown_EventScript_BR_ProvaJangada_Cheia

DewfordTown_EventScript_BR_ProvaJangada_C1::
	checkitem ITEM_GROUNDIUM_Z
	goto_if_eq VAR_RESULT, TRUE, DewfordTown_EventScript_BR_ProvaJangada_C2
	giveitem ITEM_GROUNDIUM_Z
	goto_if_eq VAR_RESULT, FALSE, DewfordTown_EventScript_BR_ProvaJangada_Cheia

DewfordTown_EventScript_BR_ProvaJangada_C2::
	setflag FLAG_BR_PREMIO_1
	msgbox BR_Desafio_Texto169, MSGBOX_DEFAULT
	release
	end

DewfordTown_EventScript_BR_ProvaJangada_Depois::
	msgbox BR_Desafio_Texto170, MSGBOX_DEFAULT
	release
	end

DewfordTown_EventScript_BR_ProvaJangada_Cheia::
	msgbox BR_Desafio_Texto171, MSGBOX_DEFAULT
	release
	end

DewfordTown_EventScript_BR_ProvaJangada_Errou::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto172, MSGBOX_DEFAULT
	release
	end

DewfordTown_EventScript_BR_ProvaJangada_Nao::
	msgbox BR_Desafio_Texto173, MSGBOX_DEFAULT
	release
	end

SlateportCity_EventScript_BR_ProvaMangue::
	lock
	faceplayer
	goto_if_set FLAG_BR_PREMIO_2, SlateportCity_EventScript_BR_ProvaMangue_Depois
	goto_if_set FLAG_BR_PROVA_2, SlateportCity_EventScript_BR_ProvaMangue_Premio
	msgbox BR_Desafio_Texto174, MSGBOX_DEFAULT
	msgbox BR_Desafio_Texto175, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SlateportCity_EventScript_BR_ProvaMangue_Nao
	message BR_Desafio_Texto176
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao177, BR_Desafio_Opcao178, BR_Desafio_Opcao179
	closemessage
	goto_if_ne VAR_RESULT, 0, SlateportCity_EventScript_BR_ProvaMangue_Errou
	playse SE_SUCCESS
	waitse
	message BR_Desafio_Texto180
	waitmessage
	setflag FLAG_BR_PROVA_EM_CURSO
	playmoncry SPECIES_PARABOLEJO, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 0, 0, 1
	setwildbattle SPECIES_PARABOLEJO, 21, ITEM_SITRUS_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, SlateportCity_EventScript_BR_ProvaMangue_Nao
	setflag FLAG_BR_PROVA_2
	msgbox BR_Desafio_Texto181, MSGBOX_DEFAULT

SlateportCity_EventScript_BR_ProvaMangue_Premio::
	checkitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, TRUE, SlateportCity_EventScript_BR_ProvaMangue_TemAnel
	msgbox BR_Desafio_Texto182, MSGBOX_DEFAULT
	giveitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, FALSE, SlateportCity_EventScript_BR_ProvaMangue_Cheia

SlateportCity_EventScript_BR_ProvaMangue_TemAnel::
	checkitem ITEM_ELECTRIUM_Z
	goto_if_eq VAR_RESULT, TRUE, SlateportCity_EventScript_BR_ProvaMangue_C0
	giveitem ITEM_ELECTRIUM_Z
	goto_if_eq VAR_RESULT, FALSE, SlateportCity_EventScript_BR_ProvaMangue_Cheia

SlateportCity_EventScript_BR_ProvaMangue_C0::
	checkitem ITEM_FLYINIUM_Z
	goto_if_eq VAR_RESULT, TRUE, SlateportCity_EventScript_BR_ProvaMangue_C1
	giveitem ITEM_FLYINIUM_Z
	goto_if_eq VAR_RESULT, FALSE, SlateportCity_EventScript_BR_ProvaMangue_Cheia

SlateportCity_EventScript_BR_ProvaMangue_C1::
	checkitem ITEM_POISONIUM_Z
	goto_if_eq VAR_RESULT, TRUE, SlateportCity_EventScript_BR_ProvaMangue_C2
	giveitem ITEM_POISONIUM_Z
	goto_if_eq VAR_RESULT, FALSE, SlateportCity_EventScript_BR_ProvaMangue_Cheia

SlateportCity_EventScript_BR_ProvaMangue_C2::
	setflag FLAG_BR_PREMIO_2
	msgbox BR_Desafio_Texto183, MSGBOX_DEFAULT
	release
	end

SlateportCity_EventScript_BR_ProvaMangue_Depois::
	msgbox BR_Desafio_Texto184, MSGBOX_DEFAULT
	release
	end

SlateportCity_EventScript_BR_ProvaMangue_Cheia::
	msgbox BR_Desafio_Texto185, MSGBOX_DEFAULT
	release
	end

SlateportCity_EventScript_BR_ProvaMangue_Errou::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto186, MSGBOX_DEFAULT
	release
	end

SlateportCity_EventScript_BR_ProvaMangue_Nao::
	msgbox BR_Desafio_Texto187, MSGBOX_DEFAULT
	release
	end

Route109_EventScript_BR_ProvaRede::
	lock
	faceplayer
	goto_if_set FLAG_BR_PREMIO_3, Route109_EventScript_BR_ProvaRede_Depois
	goto_if_set FLAG_BR_PROVA_3, Route109_EventScript_BR_ProvaRede_Premio
	msgbox BR_Desafio_Texto188, MSGBOX_DEFAULT
	msgbox BR_Desafio_Texto189, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Route109_EventScript_BR_ProvaRede_Nao
	message BR_Desafio_Texto190
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao191, BR_Desafio_Opcao192, BR_Desafio_Opcao193
	closemessage
	goto_if_ne VAR_RESULT, 1, Route109_EventScript_BR_ProvaRede_Errou
	playse SE_SUCCESS
	waitse
	message BR_Desafio_Texto194
	waitmessage
	setflag FLAG_BR_PROVA_EM_CURSO
	playmoncry SPECIES_REDENGO, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 0, 1, 0, 0, 1
	setwildbattle SPECIES_REDENGO, 24, ITEM_SITRUS_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, Route109_EventScript_BR_ProvaRede_Nao
	setflag FLAG_BR_PROVA_3
	msgbox BR_Desafio_Texto195, MSGBOX_DEFAULT

Route109_EventScript_BR_ProvaRede_Premio::
	checkitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, TRUE, Route109_EventScript_BR_ProvaRede_TemAnel
	msgbox BR_Desafio_Texto196, MSGBOX_DEFAULT
	giveitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, FALSE, Route109_EventScript_BR_ProvaRede_Cheia

Route109_EventScript_BR_ProvaRede_TemAnel::
	checkitem ITEM_NORMALIUM_Z
	goto_if_eq VAR_RESULT, TRUE, Route109_EventScript_BR_ProvaRede_C0
	giveitem ITEM_NORMALIUM_Z
	goto_if_eq VAR_RESULT, FALSE, Route109_EventScript_BR_ProvaRede_Cheia

Route109_EventScript_BR_ProvaRede_C0::
	checkitem ITEM_GRASSIUM_Z
	goto_if_eq VAR_RESULT, TRUE, Route109_EventScript_BR_ProvaRede_C1
	giveitem ITEM_GRASSIUM_Z
	goto_if_eq VAR_RESULT, FALSE, Route109_EventScript_BR_ProvaRede_Cheia

Route109_EventScript_BR_ProvaRede_C1::
	checkitem ITEM_BUGINIUM_Z
	goto_if_eq VAR_RESULT, TRUE, Route109_EventScript_BR_ProvaRede_C2
	giveitem ITEM_BUGINIUM_Z
	goto_if_eq VAR_RESULT, FALSE, Route109_EventScript_BR_ProvaRede_Cheia

Route109_EventScript_BR_ProvaRede_C2::
	setflag FLAG_BR_PREMIO_3
	msgbox BR_Desafio_Texto197, MSGBOX_DEFAULT
	release
	end

Route109_EventScript_BR_ProvaRede_Depois::
	msgbox BR_Desafio_Texto198, MSGBOX_DEFAULT
	release
	end

Route109_EventScript_BR_ProvaRede_Cheia::
	msgbox BR_Desafio_Texto199, MSGBOX_DEFAULT
	release
	end

Route109_EventScript_BR_ProvaRede_Errou::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto200, MSGBOX_DEFAULT
	release
	end

Route109_EventScript_BR_ProvaRede_Nao::
	msgbox BR_Desafio_Texto201, MSGBOX_DEFAULT
	release
	end

LilycoveCity_EventScript_BR_ProvaArrastao::
	lock
	faceplayer
	goto_if_set FLAG_BR_PREMIO_4, LilycoveCity_EventScript_BR_ProvaArrastao_Depois
	goto_if_set FLAG_BR_PROVA_4, LilycoveCity_EventScript_BR_ProvaArrastao_Premio
	msgbox BR_Desafio_Texto202, MSGBOX_DEFAULT
	msgbox BR_Desafio_Texto203, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LilycoveCity_EventScript_BR_ProvaArrastao_Nao
	message BR_Desafio_Texto204
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao205, BR_Desafio_Opcao206, BR_Desafio_Opcao207
	closemessage
	goto_if_ne VAR_RESULT, 1, LilycoveCity_EventScript_BR_ProvaArrastao_Errou
	playse SE_SUCCESS
	waitse
	message BR_Desafio_Texto208
	waitmessage
	setflag FLAG_BR_PROVA_EM_CURSO
	playmoncry SPECIES_ASSALTOMON, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 0, 1
	setwildbattle SPECIES_ASSALTOMON, 38, ITEM_SITRUS_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, LilycoveCity_EventScript_BR_ProvaArrastao_Nao
	setflag FLAG_BR_PROVA_4
	msgbox BR_Desafio_Texto209, MSGBOX_DEFAULT

LilycoveCity_EventScript_BR_ProvaArrastao_Premio::
	checkitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, TRUE, LilycoveCity_EventScript_BR_ProvaArrastao_TemAnel
	msgbox BR_Desafio_Texto210, MSGBOX_DEFAULT
	giveitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, FALSE, LilycoveCity_EventScript_BR_ProvaArrastao_Cheia

LilycoveCity_EventScript_BR_ProvaArrastao_TemAnel::
	checkitem ITEM_DARKINIUM_Z
	goto_if_eq VAR_RESULT, TRUE, LilycoveCity_EventScript_BR_ProvaArrastao_C0
	giveitem ITEM_DARKINIUM_Z
	goto_if_eq VAR_RESULT, FALSE, LilycoveCity_EventScript_BR_ProvaArrastao_Cheia

LilycoveCity_EventScript_BR_ProvaArrastao_C0::
	checkitem ITEM_ROCKIUM_Z
	goto_if_eq VAR_RESULT, TRUE, LilycoveCity_EventScript_BR_ProvaArrastao_C1
	giveitem ITEM_ROCKIUM_Z
	goto_if_eq VAR_RESULT, FALSE, LilycoveCity_EventScript_BR_ProvaArrastao_Cheia

LilycoveCity_EventScript_BR_ProvaArrastao_C1::
	checkitem ITEM_STEELIUM_Z
	goto_if_eq VAR_RESULT, TRUE, LilycoveCity_EventScript_BR_ProvaArrastao_C2
	giveitem ITEM_STEELIUM_Z
	goto_if_eq VAR_RESULT, FALSE, LilycoveCity_EventScript_BR_ProvaArrastao_Cheia

LilycoveCity_EventScript_BR_ProvaArrastao_C2::
	setflag FLAG_BR_PREMIO_4
	msgbox BR_Desafio_Texto211, MSGBOX_DEFAULT
	release
	end

LilycoveCity_EventScript_BR_ProvaArrastao_Depois::
	msgbox BR_Desafio_Texto212, MSGBOX_DEFAULT
	release
	end

LilycoveCity_EventScript_BR_ProvaArrastao_Cheia::
	msgbox BR_Desafio_Texto213, MSGBOX_DEFAULT
	release
	end

LilycoveCity_EventScript_BR_ProvaArrastao_Errou::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto214, MSGBOX_DEFAULT
	release
	end

LilycoveCity_EventScript_BR_ProvaArrastao_Nao::
	msgbox BR_Desafio_Texto215, MSGBOX_DEFAULT
	release
	end

MossdeepCity_EventScript_BR_ProvaBoi::
	lock
	faceplayer
	goto_if_set FLAG_BR_PREMIO_5, MossdeepCity_EventScript_BR_ProvaBoi_Depois
	goto_if_set FLAG_BR_PROVA_5, MossdeepCity_EventScript_BR_ProvaBoi_Premio
	msgbox BR_Desafio_Texto216, MSGBOX_DEFAULT
	msgbox BR_Desafio_Texto217, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MossdeepCity_EventScript_BR_ProvaBoi_Nao
	message BR_Desafio_Texto218
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao219, BR_Desafio_Opcao220, BR_Desafio_Opcao221
	closemessage
	goto_if_ne VAR_RESULT, 0, MossdeepCity_EventScript_BR_ProvaBoi_Errou
	playse SE_SUCCESS
	waitse
	message BR_Desafio_Texto222
	waitmessage
	setflag FLAG_BR_PROVA_EM_CURSO
	playmoncry SPECIES_BUMBRASA, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 1, 0, 0, 1
	setwildbattle SPECIES_BUMBRASA, 42, ITEM_SITRUS_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, MossdeepCity_EventScript_BR_ProvaBoi_Nao
	setflag FLAG_BR_PROVA_5
	msgbox BR_Desafio_Texto223, MSGBOX_DEFAULT

MossdeepCity_EventScript_BR_ProvaBoi_Premio::
	checkitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, TRUE, MossdeepCity_EventScript_BR_ProvaBoi_TemAnel
	msgbox BR_Desafio_Texto224, MSGBOX_DEFAULT
	giveitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, FALSE, MossdeepCity_EventScript_BR_ProvaBoi_Cheia

MossdeepCity_EventScript_BR_ProvaBoi_TemAnel::
	checkitem ITEM_FIRIUM_Z
	goto_if_eq VAR_RESULT, TRUE, MossdeepCity_EventScript_BR_ProvaBoi_C0
	giveitem ITEM_FIRIUM_Z
	goto_if_eq VAR_RESULT, FALSE, MossdeepCity_EventScript_BR_ProvaBoi_Cheia

MossdeepCity_EventScript_BR_ProvaBoi_C0::
	checkitem ITEM_FAIRIUM_Z
	goto_if_eq VAR_RESULT, TRUE, MossdeepCity_EventScript_BR_ProvaBoi_C1
	giveitem ITEM_FAIRIUM_Z
	goto_if_eq VAR_RESULT, FALSE, MossdeepCity_EventScript_BR_ProvaBoi_Cheia

MossdeepCity_EventScript_BR_ProvaBoi_C1::
	checkitem ITEM_PSYCHIUM_Z
	goto_if_eq VAR_RESULT, TRUE, MossdeepCity_EventScript_BR_ProvaBoi_C2
	giveitem ITEM_PSYCHIUM_Z
	goto_if_eq VAR_RESULT, FALSE, MossdeepCity_EventScript_BR_ProvaBoi_Cheia

MossdeepCity_EventScript_BR_ProvaBoi_C2::
	setflag FLAG_BR_PREMIO_5
	msgbox BR_Desafio_Texto225, MSGBOX_DEFAULT
	release
	end

MossdeepCity_EventScript_BR_ProvaBoi_Depois::
	msgbox BR_Desafio_Texto226, MSGBOX_DEFAULT
	release
	end

MossdeepCity_EventScript_BR_ProvaBoi_Cheia::
	msgbox BR_Desafio_Texto227, MSGBOX_DEFAULT
	release
	end

MossdeepCity_EventScript_BR_ProvaBoi_Errou::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto228, MSGBOX_DEFAULT
	release
	end

MossdeepCity_EventScript_BR_ProvaBoi_Nao::
	msgbox BR_Desafio_Texto229, MSGBOX_DEFAULT
	release
	end

PacifidlogTown_EventScript_BR_ProvaBoto::
	lock
	faceplayer
	goto_if_set FLAG_BR_PREMIO_6, PacifidlogTown_EventScript_BR_ProvaBoto_Depois
	goto_if_set FLAG_BR_PROVA_6, PacifidlogTown_EventScript_BR_ProvaBoto_Premio
	msgbox BR_Desafio_Texto230, MSGBOX_DEFAULT
	msgbox BR_Desafio_Texto231, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PacifidlogTown_EventScript_BR_ProvaBoto_Nao
	message BR_Desafio_Texto232
	waitmessage
	dynmultichoice 0, 0, TRUE, 6, 0, DYN_MULTICHOICE_CB_NONE, BR_Desafio_Opcao233, BR_Desafio_Opcao234, BR_Desafio_Opcao235
	closemessage
	goto_if_ne VAR_RESULT, 1, PacifidlogTown_EventScript_BR_ProvaBoto_Errou
	playse SE_SUCCESS
	waitse
	message BR_Desafio_Texto236
	waitmessage
	setflag FLAG_BR_PROVA_EM_CURSO
	playmoncry SPECIES_BOTOLABIA, CRY_MODE_ENCOUNTER
	waitmoncry
	settotemboost B_POSITION_OPPONENT_LEFT, 0, 0, 1, 1
	setwildbattle SPECIES_BOTOLABIA, 42, ITEM_SITRUS_BERRY
	dowildbattle
	clearflag FLAG_BR_PROVA_EM_CURSO
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, PacifidlogTown_EventScript_BR_ProvaBoto_Nao
	setflag FLAG_BR_PROVA_6
	msgbox BR_Desafio_Texto237, MSGBOX_DEFAULT

PacifidlogTown_EventScript_BR_ProvaBoto_Premio::
	checkitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, TRUE, PacifidlogTown_EventScript_BR_ProvaBoto_TemAnel
	msgbox BR_Desafio_Texto238, MSGBOX_DEFAULT
	giveitem ITEM_Z_POWER_RING
	goto_if_eq VAR_RESULT, FALSE, PacifidlogTown_EventScript_BR_ProvaBoto_Cheia

PacifidlogTown_EventScript_BR_ProvaBoto_TemAnel::
	checkitem ITEM_ICIUM_Z
	goto_if_eq VAR_RESULT, TRUE, PacifidlogTown_EventScript_BR_ProvaBoto_C0
	giveitem ITEM_ICIUM_Z
	goto_if_eq VAR_RESULT, FALSE, PacifidlogTown_EventScript_BR_ProvaBoto_Cheia

PacifidlogTown_EventScript_BR_ProvaBoto_C0::
	checkitem ITEM_GHOSTIUM_Z
	goto_if_eq VAR_RESULT, TRUE, PacifidlogTown_EventScript_BR_ProvaBoto_C1
	giveitem ITEM_GHOSTIUM_Z
	goto_if_eq VAR_RESULT, FALSE, PacifidlogTown_EventScript_BR_ProvaBoto_Cheia

PacifidlogTown_EventScript_BR_ProvaBoto_C1::
	checkitem ITEM_DRAGONIUM_Z
	goto_if_eq VAR_RESULT, TRUE, PacifidlogTown_EventScript_BR_ProvaBoto_C2
	giveitem ITEM_DRAGONIUM_Z
	goto_if_eq VAR_RESULT, FALSE, PacifidlogTown_EventScript_BR_ProvaBoto_Cheia

PacifidlogTown_EventScript_BR_ProvaBoto_C2::
	setflag FLAG_BR_PREMIO_6
	msgbox BR_Desafio_Texto239, MSGBOX_DEFAULT
	release
	end

PacifidlogTown_EventScript_BR_ProvaBoto_Depois::
	msgbox BR_Desafio_Texto240, MSGBOX_DEFAULT
	release
	end

PacifidlogTown_EventScript_BR_ProvaBoto_Cheia::
	msgbox BR_Desafio_Texto241, MSGBOX_DEFAULT
	release
	end

PacifidlogTown_EventScript_BR_ProvaBoto_Errou::
	playse SE_FAILURE
	waitse
	msgbox BR_Desafio_Texto242, MSGBOX_DEFAULT
	release
	end

PacifidlogTown_EventScript_BR_ProvaBoto_Nao::
	msgbox BR_Desafio_Texto243, MSGBOX_DEFAULT
	release
	end

BR_Desafio_Texto1:
	.string "Sem pressa. Quando quiser, é só falar\n"
	.string "comigo.$"

BR_Desafio_Texto2:
	.string "Calma, visse? Aqui em Pedra Grande\n"
	.string "ninguém me enfrenta sem passar no\l"
	.string "Desafio do Cordel.\p"
	.string "Fale com o Zé Rimador, o coordenador, lá\n"
	.string "na entrada. Eu espero!$"

BR_Desafio_Texto3:
	.string "Ei, visitante! Antes da Líder, venha cá:\n"
	.string "tem o Desafio do Cordel!$"

BR_Desafio_Texto4:
	.string "Eu sou o Zé Rimador, coordenador do\n"
	.string "Ginásio.\p"
	.string "A regra da casa: quem quer enfrentar a\n"
	.string "Aurora completa três rimas de cordel.\p"
	.string "Vamos?$"

BR_Desafio_Texto5:
	.string "Subi a serra de pedra\n"
	.string "com meu Pokémon na mão,\p"
	.string "na ladeira mais comprida\n"
	.string "bateu forte o…$"

BR_Desafio_Opcao6:
	.string "coração$"

BR_Desafio_Opcao7:
	.string "joelho$"

BR_Desafio_Opcao8:
	.string "cansaço$"

BR_Desafio_Texto9:
	.string "O Geodude é bem pesado,\n"
	.string "não corre, só sabe rolar.\p"
	.string "Se vem chuva lá do alto,\n"
	.string "é melhor ele se…$"

BR_Desafio_Opcao10:
	.string "molhar$"

BR_Desafio_Opcao11:
	.string "abrigar$"

BR_Desafio_Opcao12:
	.string "dormir cedo$"

BR_Desafio_Texto13:
	.string "Quem só pensa na vitória\n"
	.string "esquece quem o ajudou.\p"
	.string "Quem divide a sua história\n"
	.string "já no começo…$"

BR_Desafio_Opcao14:
	.string "perdeu$"

BR_Desafio_Opcao15:
	.string "ganhou$"

BR_Desafio_Opcao16:
	.string "cansou$"

BR_Desafio_Texto17:
	.string "Desafio do Ginásio concluído!$"

BR_Desafio_Texto18:
	.string "Eita, que rima arretada! Pode ir falar\n"
	.string "com a Aurora, visse?\p"
	.string "Dica de poeta: Água e Planta acabam com\n"
	.string "Pedra.$"

BR_Desafio_Texto19:
	.string "Vixe! Quebrou o verso! Preste atenção\n"
	.string "no som da última palavra.\p"
	.string "Quer começar de novo?$"

BR_Desafio_Texto20:
	.string "Ôxe, meu rei! Pra jogar comigo tem que\n"
	.string "entrar na roda primeiro.\p"
	.string "Procure o Contramestre Mola na\n"
	.string "entrada. Passe na roda dele e volte!$"

BR_Desafio_Texto21:
	.string "Iê! Antes do Mestre, meu rei, tem a roda.\n"
	.string "Fale comigo!$"

BR_Desafio_Texto22:
	.string "Eu sou o Contramestre Mola. Na roda é\n"
	.string "assim, meu rei:\p"
	.string "na meia-lua, você AGACHA.\p"
	.string "Na rasteira, você PULA.\p"
	.string "Na bênção, que vem reta, você ESQUIVA\n"
	.string "pro lado.\p"
	.string "Acerte quatro seguidas e o Mestre\n"
	.string "Dendê te recebe. Bora?$"

BR_Desafio_Texto23:
	.string "Iê! Olha o berimbau!$"

BR_Desafio_Texto24:
	.string "Lá vem a MEIA-LUA!$"

BR_Desafio_Opcao25:
	.string "Agachar$"

BR_Desafio_Opcao26:
	.string "Pular$"

BR_Desafio_Opcao27:
	.string "Esquivar$"

BR_Desafio_Texto28:
	.string "Lá vem a RASTEIRA!$"

BR_Desafio_Opcao29:
	.string "Agachar$"

BR_Desafio_Opcao30:
	.string "Pular$"

BR_Desafio_Opcao31:
	.string "Esquivar$"

BR_Desafio_Texto32:
	.string "Lá vem a BÊNÇÃO!$"

BR_Desafio_Opcao33:
	.string "Agachar$"

BR_Desafio_Opcao34:
	.string "Pular$"

BR_Desafio_Opcao35:
	.string "Esquivar$"

BR_Desafio_Texto36:
	.string "Desafio do Ginásio concluído!$"

BR_Desafio_Texto37:
	.string "Que ginga, meu rei! O Mestre vai gostar\n"
	.string "de você.\p"
	.string "Leve um Pokémon Voador ou Psíquico pra\n"
	.string "essa roda.$"

BR_Desafio_Texto38:
	.string "Ai, essa pegou! Meia-lua AGACHA,\n"
	.string "rasteira PULA, bênção ESQUIVA.\p"
	.string "De novo?$"

BR_Desafio_Texto39:
	.string "Ô loco, meu! Sem crachá da firma não tem\n"
	.string "luta!\p"
	.string "Fala com o Cidão, o coordenador, ali na\n"
	.string "porta. Ele te passa o serviço.$"

BR_Desafio_Texto40:
	.string "Ô, chefia! Antes da luta tem um trampo.\n"
	.string "Cola aqui, meu!$"

BR_Desafio_Texto41:
	.string "Cidão, da firma. O negócio é o seguinte:\n"
	.string "o motoboy faltou e tem três entregas\l"
	.string "na rua.\p"
	.string "Entregou tudo certo, o Seu Faísca te\n"
	.string "recebe. Pega o trampo?$"

BR_Desafio_Texto42:
	.string "Você pegou a sacola dos pastéis!$"

BR_Desafio_Texto43:
	.string "Anota aí, meu:\p"
	.string "o de QUEIJO é do mecânico, na frente da\n"
	.string "bicicletaria.\p"
	.string "O de CARNE é da moleca do fliperama.\p"
	.string "E o de PALMITO é da dona que espera na\n"
	.string "calçada de baixo, no sul da cidade.$"

BR_Desafio_Texto44:
	.string "Desafio do Ginásio concluído!$"

BR_Desafio_Texto45:
	.string "Entregou tudo e nem amassou! Cê é\n"
	.string "ligeiro, meu!\p"
	.string "Pode ir no Seu Faísca. Pokémon de Terra\n"
	.string "nem sente o choque dele.$"

BR_Desafio_Texto46:
	.string "Uai, sô! Cê ainda não fez o Chá da Casa!\p"
	.string "Sem ele ninguém aguenta o calor da\n"
	.string "minha luta. O Seu Nonô, na entrada,\l"
	.string "explica o trem direitim.$"

BR_Desafio_Texto47:
	.string "Ô sô! Antes de subir, chega aqui pra\n"
	.string "mode eu explicar o Chá da Casa!$"

BR_Desafio_Texto48:
	.string "Eu sou o Nonô, sô. Aqui a gente só luta\n"
	.string "depois de fazer o Chá da Casa.\p"
	.string "A receita não é segredo: três pessoas\n"
	.string "da cidade sabem um pedacim cada uma.\p"
	.string "Já perguntou pra elas? Bora fazer o\n"
	.string "chá?$"

BR_Desafio_Texto49:
	.string "Qual erva vai no chá?$"

BR_Desafio_Opcao50:
	.string "Boldo$"

BR_Desafio_Opcao51:
	.string "Capim-cidreira$"

BR_Desafio_Opcao52:
	.string "Hortelã$"

BR_Desafio_Texto53:
	.string "E a água, como é que tem que tá?$"

BR_Desafio_Opcao54:
	.string "Fervendo forte$"

BR_Desafio_Opcao55:
	.string "Fria da bica$"

BR_Desafio_Opcao56:
	.string "Só chiando$"

BR_Desafio_Texto57:
	.string "Quanto tempo abafado?$"

BR_Desafio_Opcao58:
	.string "O de uma prosa$"

BR_Desafio_Opcao59:
	.string "O de uma soneca$"

BR_Desafio_Opcao60:
	.string "Nem um tiquim$"

BR_Desafio_Texto61:
	.string "Desafio do Ginásio concluído!$"

BR_Desafio_Texto62:
	.string "Nó, mas que chá bão, sô! Agora ocê\n"
	.string "guenta o calor.\p"
	.string "A Jurema é fogo puro. Água, Pedra e\n"
	.string "Terra ajudam demais da conta.$"

BR_Desafio_Texto63:
	.string "Credo, que trem ruim! Cê errou a\n"
	.string "receita.\p"
	.string "Tem uma senhora perto da Loja, um moço\n"
	.string "embaixo do Ginásio e um menino no meio\l"
	.string "da praça que sabem tudim.$"

BR_Desafio_Texto64:
	.string "Filho de peixe também entra na fila!\p"
	.string "Antes de me enfrentar, passe pela\n"
	.string "Balança de Ouro do Tonho, na entrada.\l"
	.string "Eu passei por ela na sua idade.$"

BR_Desafio_Texto65:
	.string "Uai, chegou! Antes do Bento, tem a\n"
	.string "Balança de Ouro. Prosa comigo aqui!$"

BR_Desafio_Texto66:
	.string "Tonho, às ordens. Aqui em Ouro Velho o\n"
	.string "desafio é de equilíbrio.\p"
	.string "São nove pepitas em três saquinhos: A,\n"
	.string "B e C. Oito são iguais e UMA pesa mais.\p"
	.string "Ocê tem duas pesagens pra achar a\n"
	.string "pesada. Topa?$"

BR_Desafio_Texto67:
	.string "Primeira pesagem. Quais saquinhos vão\n"
	.string "na balança?$"

BR_Desafio_Opcao68:
	.string "A contra B$"

BR_Desafio_Opcao69:
	.string "A contra C$"

BR_Desafio_Opcao70:
	.string "B contra C$"

BR_Desafio_Texto71:
	.string "A balança desceu do lado do saquinho A!$"

BR_Desafio_Texto72:
	.string "A balança desceu do lado do saquinho B!$"

BR_Desafio_Texto73:
	.string "A balança desceu do lado do saquinho C!$"

BR_Desafio_Texto74:
	.string "A balança ficou retinha, sem mexer.$"

BR_Desafio_Texto75:
	.string "Em qual saquinho tá a pepita pesada?$"

BR_Desafio_Opcao76:
	.string "Saquinho A$"

BR_Desafio_Opcao77:
	.string "Saquinho B$"

BR_Desafio_Opcao78:
	.string "Saquinho C$"

BR_Desafio_Texto79:
	.string "Isso! Agora abre o saquinho: tem três\n"
	.string "pepitas. Quais ocê pesa?$"

BR_Desafio_Opcao80:
	.string "1 contra 2$"

BR_Desafio_Opcao81:
	.string "1 contra 3$"

BR_Desafio_Opcao82:
	.string "2 contra 3$"

BR_Desafio_Texto83:
	.string "A balança desceu do lado da pepita 1!$"

BR_Desafio_Texto84:
	.string "A balança desceu do lado da pepita 2!$"

BR_Desafio_Texto85:
	.string "A balança desceu do lado da pepita 3!$"

BR_Desafio_Texto86:
	.string "A balança ficou retinha, sem mexer.$"

BR_Desafio_Texto87:
	.string "E então, qual é a pesada?$"

BR_Desafio_Opcao88:
	.string "Pepita 1$"

BR_Desafio_Opcao89:
	.string "Pepita 2$"

BR_Desafio_Opcao90:
	.string "Pepita 3$"

BR_Desafio_Texto91:
	.string "Desafio do Ginásio concluído!$"

BR_Desafio_Texto92:
	.string "Na mosca, uai! Cabeça fria, igual ao pai.\p"
	.string "O Bento bate com calma e bate forte. Um\n"
	.string "Lutador ajuda demais.$"

BR_Desafio_Texto93:
	.string "Ih, essa era das leves. Lembra: se a\n"
	.string "balança não mexe, a pesada é a que\l"
	.string "ficou de fora!\p"
	.string "Embaralho e a gente tenta de novo?$"

BR_Desafio_Texto94:
	.string "Égua, mano! Tu ainda não me trouxe as\n"
	.string "penas da arara.\p"
	.string "O Cauã, lá na entrada, coordena a busca.\n"
	.string "Ache as três e a gente voa junto!$"

BR_Desafio_Texto95:
	.string "Mano, espia aqui! Antes da Iracema tem\n"
	.string "a Busca das Penas.$"

BR_Desafio_Texto96:
	.string "Fala, mano! Eu sou o Cauã. A arara da\n"
	.string "Iracema trocou de pena e o vento levou\l"
	.string "três pela cidade.\p"
	.string "Achou as três, a Líder te recebe. Bora\n"
	.string "lá?$"

BR_Desafio_Texto97:
	.string "Procura no chão, no meio das árvores,\n"
	.string "dos dois lados da cidade.\p"
	.string "É uma perto da saída de baixo, a oeste,\n"
	.string "e duas lá pro lado leste, mano.$"

BR_Desafio_Texto98:
	.string "Desafio do Ginásio concluído!$"

BR_Desafio_Texto99:
	.string "Égua, achou todas! Essas aqui vão virar\n"
	.string "cocar de festa.\p"
	.string "A Iracema é do vento. Elétrico, Gelo e\n"
	.string "Pedra derrubam até arara braba.$"

BR_Desafio_Texto100:
	.string "Cosme: A gente já sabia que tu vinha!\p"
	.string "Damião: E que tu não fez a Contagem com\n"
	.string "o Cazumbá!\p"
	.string "Cosme: Ele tá na entrada, viu? Vai lá!$"

BR_Desafio_Texto101:
	.string "Hum, já sabia que tu vinha! Antes dos\n"
	.string "Gêmeos, faz a Contagem comigo.$"

BR_Desafio_Texto102:
	.string "Cazumbá, do boi e do foguete! Pensei no\n"
	.string "número da nossa contagem, de 1 a 15.\p"
	.string "Tu tem quatro palpites, e eu digo se é\n"
	.string "mais alto ou mais baixo. Bora?$"

BR_Desafio_Texto103:
	.string "Diz aí: qual número?$"

BR_Desafio_Opcao104:
	.string "1$"

BR_Desafio_Opcao105:
	.string "2$"

BR_Desafio_Opcao106:
	.string "3$"

BR_Desafio_Opcao107:
	.string "4$"

BR_Desafio_Opcao108:
	.string "5$"

BR_Desafio_Opcao109:
	.string "6$"

BR_Desafio_Opcao110:
	.string "7$"

BR_Desafio_Opcao111:
	.string "8$"

BR_Desafio_Opcao112:
	.string "9$"

BR_Desafio_Opcao113:
	.string "10$"

BR_Desafio_Opcao114:
	.string "11$"

BR_Desafio_Opcao115:
	.string "12$"

BR_Desafio_Opcao116:
	.string "13$"

BR_Desafio_Opcao117:
	.string "14$"

BR_Desafio_Opcao118:
	.string "15$"

BR_Desafio_Texto119:
	.string "É mais BAIXO! Palpites que sobram:\n"
	.string "{STR_VAR_1}.$"

BR_Desafio_Texto120:
	.string "É mais ALTO! Palpites que sobram:\n"
	.string "{STR_VAR_1}.$"

BR_Desafio_Texto121:
	.string "Desafio do Ginásio concluído!$"

BR_Desafio_Texto122:
	.string "Três, dois, um… subiu! Tu leu meu\n"
	.string "pensamento!\p"
	.string "Os Gêmeos lutam em dupla. Sombrio e\n"
	.string "Fantasma quebram a mente deles.$"

BR_Desafio_Texto123:
	.string "Acabou a contagem e o foguete não\n"
	.string "subiu, viu?\p"
	.string "Começa pelo meio que tu acha! Outro\n"
	.string "número?$"

BR_Desafio_Texto124:
	.string "Bah, tchê! Falta a Prova do Minuano.\p"
	.string "O Bagual te espera na entrada. Quem\n"
	.string "aguenta o vento dele, aguenta a minha\l"
	.string "chuva.$"

BR_Desafio_Texto125:
	.string "Buenas, vivente! Antes do Januário, tem\n"
	.string "a Prova do Minuano. Te achega!$"

BR_Desafio_Texto126:
	.string "Buenas! Sou o Bagual, e a prova é\n"
	.string "simples: aguentar o Minuano.\p"
	.string "Minha Gralhuca vai soprar com força. Se\n"
	.string "tu vencer, o Januário te recebe. Tá\l"
	.string "pronto, tchê?$"

BR_Desafio_Texto127:
	.string "Desafio do Ginásio concluído!$"

BR_Desafio_Texto128:
	.string "Bah, mas que barbaridade! Nem o Minuano\n"
	.string "te derruba, vivente!\p"
	.string "O Januário é da Água. Leva Planta e\n"
	.string "Elétrico, e boa peleia!$"

BR_Desafio_Texto129:
	.string "O vento passou, mas tu não venceu.\n"
	.string "Descansa e volta, tchê.$"

BR_Desafio_Texto130:
	.string "Opa, é o meu pastel? De que que é esse\n"
	.string "aí?$"

BR_Desafio_Opcao131:
	.string "Queijo$"

BR_Desafio_Opcao132:
	.string "Carne$"

BR_Desafio_Opcao133:
	.string "Palmito$"

BR_Desafio_Texto134:
	.string "Queijo derretendo! Agora sim eu\n"
	.string "conserto bicicleta o dia todo. Valeu,\l"
	.string "meu!$"

BR_Desafio_Texto135:
	.string "Xi, esse não é o meu, não! Confere com o\n"
	.string "Cidão, lá no Ginásio.$"

BR_Desafio_Texto136:
	.string "Firmeza? Aqui em Nova Faísca todo\n"
	.string "mundo tá com pressa e com fome, meu.$"

BR_Desafio_Texto137:
	.string "Aí sim! Bateu a fome bem na fase do\n"
	.string "chefão. Qual cê trouxe pra mim?$"

BR_Desafio_Opcao138:
	.string "Queijo$"

BR_Desafio_Opcao139:
	.string "Carne$"

BR_Desafio_Opcao140:
	.string "Palmito$"

BR_Desafio_Texto141:
	.string "De carne! Mano, agora eu zero esse\n"
	.string "jogo. Tamo junto!$"

BR_Desafio_Texto142:
	.string "Xi, esse não é o meu, não! Confere com o\n"
	.string "Cidão, lá no Ginásio.$"

BR_Desafio_Texto143:
	.string "Mano, tô a três fichas de bater o\n"
	.string "recorde do fliper!$"

BR_Desafio_Texto144:
	.string "Ai, meu filho, até que enfim! Trouxe qual\n"
	.string "pastel?$"

BR_Desafio_Opcao145:
	.string "Queijo$"

BR_Desafio_Opcao146:
	.string "Carne$"

BR_Desafio_Opcao147:
	.string "Palmito$"

BR_Desafio_Texto148:
	.string "De palmito, do jeitinho que eu gosto.\n"
	.string "Deus te pague, viu?$"

BR_Desafio_Texto149:
	.string "Xi, esse não é o meu, não! Confere com o\n"
	.string "Cidão, lá no Ginásio.$"

BR_Desafio_Texto150:
	.string "Pastel de feira bom é o que queima a\n"
	.string "boca, meu bem.$"

BR_Desafio_Texto151:
	.string "O chá do Ginásio, uai? Boldo é pra\n"
	.string "ressaca e hortelã é pra bala.\p"
	.string "Chá de verdade é de CAPIM-CIDREIRA!$"

BR_Desafio_Texto152:
	.string "Se a água ferver forte, queima a erva,\n"
	.string "sô.\p"
	.string "Tira do fogo quando ela tiver SÓ\n"
	.string "CHIANDO.$"

BR_Desafio_Texto153:
	.string "Vovó abafa o chá só O TEMPO DE UMA\n"
	.string "PROSA.\p"
	.string "Uma vez ela tirou uma soneca e ficou\n"
	.string "amargo que só!$"

BR_Desafio_Texto154:
	.string "Você achou uma pena de arara!$"

BR_Desafio_Texto155:
	.string "Tem uma pena colorida presa aqui. De\n"
	.string "quem será?$"

BR_Desafio_Texto156:
	.string "Você achou uma pena de arara!$"

BR_Desafio_Texto157:
	.string "Tem uma pena colorida presa aqui. De\n"
	.string "quem será?$"

BR_Desafio_Texto158:
	.string "Você achou uma pena de arara!$"

BR_Desafio_Texto159:
	.string "Tem uma pena colorida presa aqui. De\n"
	.string "quem será?$"

BR_Desafio_Texto160:
	.string "Ôxe, macho! Aqui no litoral de Pindorama\n"
	.string "tem as PROVAS DO MAR. São seis, uma em\l"
	.string "cada praia.\p"
	.string "Quem vence o Totem da praia leva os\n"
	.string "Cristais Z dela!$"

BR_Desafio_Texto161:
	.string "Quer encarar a prova agora? O Totem é\n"
	.string "forte, viu?$"

BR_Desafio_Texto162:
	.string "Pra chamar o meu Totem, puxe a rede na\n"
	.string "hora certa. Quando é que se puxa?$"

BR_Desafio_Opcao163:
	.string "Na maré enchendo$"

BR_Desafio_Opcao164:
	.string "Quando a onda recua$"

BR_Desafio_Opcao165:
	.string "De olho fechado$"

BR_Desafio_Texto166:
	.string "O Pokémon Totem apareceu!$"

BR_Desafio_Texto167:
	.string "Arre égua, tu venceu o Totem da\n"
	.string "jangada!$"

BR_Desafio_Texto168:
	.string "Tome este Anel Z. Sem ele o cristal é só\n"
	.string "enfeite.$"

BR_Desafio_Texto169:
	.string "Dê o cristal para o Pokémon segurar. Na\n"
	.string "luta, aperte START na hora de escolher\l"
	.string "o golpe.\p"
	.string "Se o golpe for do mesmo tipo do cristal,\n"
	.string "sai um GOLPE Z! Só vale uma vez por\l"
	.string "batalha.$"

BR_Desafio_Texto170:
	.string "As Provas do Mar ficam em Ilha da\n"
	.string "Jangada, Porto Maré, na praia da Rota\l"
	.string "109, em Baía Bela, Lança Céu e Palafita.\p"
	.string "Já passou por todas?$"

BR_Desafio_Texto171:
	.string "Sua Mochila está cheia! Abra um espaço\n"
	.string "e volte aqui, que eu guardo o resto.$"

BR_Desafio_Texto172:
	.string "Vixe, a rede voltou vazia! Rede se puxa\n"
	.string "com a onda voltando, macho.$"

BR_Desafio_Texto173:
	.string "Tudo bem. O mar não foge. Volte quando\n"
	.string "quiser.$"

BR_Desafio_Texto174:
	.string "Diga aí! Eu vim do mangue, visse? E\n"
	.string "trouxe a minha prova.\p"
	.string "O Totem daqui tem uma parabólica no\n"
	.string "lugar da garra e só vem quando a batida\l"
	.string "tá certa.$"

BR_Desafio_Texto175:
	.string "Quer encarar a prova agora? O Totem é\n"
	.string "forte, viu?$"

BR_Desafio_Texto176:
	.string "Bumbo, caixa, bumbo, bumbo… Qual vem\n"
	.string "pra fechar o baque?$"

BR_Desafio_Opcao177:
	.string "Caixa$"

BR_Desafio_Opcao178:
	.string "Silêncio$"

BR_Desafio_Opcao179:
	.string "Buzina$"

BR_Desafio_Texto180:
	.string "O Pokémon Totem apareceu!$"

BR_Desafio_Texto181:
	.string "Eita, que descarga! Tu venceu o Totem\n"
	.string "do mangue!$"

BR_Desafio_Texto182:
	.string "Tome este Anel Z. Sem ele o cristal é só\n"
	.string "enfeite.$"

BR_Desafio_Texto183:
	.string "Dê o cristal para o Pokémon segurar. Na\n"
	.string "luta, aperte START na hora de escolher\l"
	.string "o golpe.\p"
	.string "Se o golpe for do mesmo tipo do cristal,\n"
	.string "sai um GOLPE Z! Só vale uma vez por\l"
	.string "batalha.$"

BR_Desafio_Texto184:
	.string "As Provas do Mar ficam em Ilha da\n"
	.string "Jangada, Porto Maré, na praia da Rota\l"
	.string "109, em Baía Bela, Lança Céu e Palafita.\p"
	.string "Já passou por todas?$"

BR_Desafio_Texto185:
	.string "Sua Mochila está cheia! Abra um espaço\n"
	.string "e volte aqui, que eu guardo o resto.$"

BR_Desafio_Texto186:
	.string "Oxe, atravessou o ritmo! Bumbo, caixa,\n"
	.string "bumbo, bumbo… e caixa!$"

BR_Desafio_Texto187:
	.string "Tudo bem. O mar não foge. Volte quando\n"
	.string "quiser.$"

BR_Desafio_Texto188:
	.string "Ô, meu rei… chegue devagar. Aqui é a\n"
	.string "Prova da Rede.\p"
	.string "O Totem tá dormindo entre os coqueiros.\n"
	.string "Tem que acordar ele com jeito.$"

BR_Desafio_Texto189:
	.string "Quer encarar a prova agora? O Totem é\n"
	.string "forte, viu?$"

BR_Desafio_Texto190:
	.string "Como é que se acorda quem tá na rede?$"

BR_Desafio_Opcao191:
	.string "Gritando$"

BR_Desafio_Opcao192:
	.string "Balançando de leve$"

BR_Desafio_Opcao193:
	.string "Jogando água$"

BR_Desafio_Texto194:
	.string "O Pokémon Totem apareceu!$"

BR_Desafio_Texto195:
	.string "Oxente, ele levantou e você derrubou!\n"
	.string "Que preguiça boa, meu rei!$"

BR_Desafio_Texto196:
	.string "Tome este Anel Z. Sem ele o cristal é só\n"
	.string "enfeite.$"

BR_Desafio_Texto197:
	.string "Dê o cristal para o Pokémon segurar. Na\n"
	.string "luta, aperte START na hora de escolher\l"
	.string "o golpe.\p"
	.string "Se o golpe for do mesmo tipo do cristal,\n"
	.string "sai um GOLPE Z! Só vale uma vez por\l"
	.string "batalha.$"

BR_Desafio_Texto198:
	.string "As Provas do Mar ficam em Ilha da\n"
	.string "Jangada, Porto Maré, na praia da Rota\l"
	.string "109, em Baía Bela, Lança Céu e Palafita.\p"
	.string "Já passou por todas?$"

BR_Desafio_Texto199:
	.string "Sua Mochila está cheia! Abra um espaço\n"
	.string "e volte aqui, que eu guardo o resto.$"

BR_Desafio_Texto200:
	.string "Assim não, meu rei! Ele virou pro outro\n"
	.string "lado e dormiu mais. Tem que ser de\l"
	.string "levinho.$"

BR_Desafio_Texto201:
	.string "Tudo bem. O mar não foge. Volte quando\n"
	.string "quiser.$"

BR_Desafio_Texto202:
	.string "Qual é, parceiro? Aqui na areia rola a\n"
	.string "Prova do Arrastão.\p"
	.string "O Totem é uma dupla ligeira de moto.\n"
	.string "Eles vêm atrás do teu celular.$"

BR_Desafio_Texto203:
	.string "Quer encarar a prova agora? O Totem é\n"
	.string "forte, viu?$"

BR_Desafio_Texto204:
	.string "Tão chegando! Onde tu esconde o\n"
	.string "celular?$"

BR_Desafio_Opcao205:
	.string "Na mão, filmando$"

BR_Desafio_Opcao206:
	.string "Dentro da sunga$"

BR_Desafio_Opcao207:
	.string "Na mochila aberta$"

BR_Desafio_Texto208:
	.string "O Pokémon Totem apareceu!$"

BR_Desafio_Texto209:
	.string "Caraca, maluco! Tu botou o arrastão pra\n"
	.string "correr!$"

BR_Desafio_Texto210:
	.string "Tome este Anel Z. Sem ele o cristal é só\n"
	.string "enfeite.$"

BR_Desafio_Texto211:
	.string "Dê o cristal para o Pokémon segurar. Na\n"
	.string "luta, aperte START na hora de escolher\l"
	.string "o golpe.\p"
	.string "Se o golpe for do mesmo tipo do cristal,\n"
	.string "sai um GOLPE Z! Só vale uma vez por\l"
	.string "batalha.$"

BR_Desafio_Texto212:
	.string "As Provas do Mar ficam em Ilha da\n"
	.string "Jangada, Porto Maré, na praia da Rota\l"
	.string "109, em Baía Bela, Lança Céu e Palafita.\p"
	.string "Já passou por todas?$"

BR_Desafio_Texto213:
	.string "Sua Mochila está cheia! Abra um espaço\n"
	.string "e volte aqui, que eu guardo o resto.$"

BR_Desafio_Texto214:
	.string "Ih, perdeu, parceiro! Assim eles levam e\n"
	.string "nem lutam. Esconde direito!$"

BR_Desafio_Texto215:
	.string "Tudo bem. O mar não foge. Volte quando\n"
	.string "quiser.$"

BR_Desafio_Texto216:
	.string "Tu chegou na hora da Prova do Boi, viu?\p"
	.string "No nosso auto, o boi morre, todo mundo\n"
	.string "chora e aí ele levanta pra dançar. Só\l"
	.string "então o Totem aparece.$"

BR_Desafio_Texto217:
	.string "Quer encarar a prova agora? O Totem é\n"
	.string "forte, viu?$"

BR_Desafio_Texto218:
	.string "Quem é que cura o boi pra ele levantar?$"

BR_Desafio_Opcao219:
	.string "O pajé$"

BR_Desafio_Opcao220:
	.string "O dono da fazenda$"

BR_Desafio_Opcao221:
	.string "O foguete$"

BR_Desafio_Texto222:
	.string "O Pokémon Totem apareceu!$"

BR_Desafio_Texto223:
	.string "Urrou meu boi! Tu dançou bonito e\n"
	.string "venceu o Totem!$"

BR_Desafio_Texto224:
	.string "Tome este Anel Z. Sem ele o cristal é só\n"
	.string "enfeite.$"

BR_Desafio_Texto225:
	.string "Dê o cristal para o Pokémon segurar. Na\n"
	.string "luta, aperte START na hora de escolher\l"
	.string "o golpe.\p"
	.string "Se o golpe for do mesmo tipo do cristal,\n"
	.string "sai um GOLPE Z! Só vale uma vez por\l"
	.string "batalha.$"

BR_Desafio_Texto226:
	.string "As Provas do Mar ficam em Ilha da\n"
	.string "Jangada, Porto Maré, na praia da Rota\l"
	.string "109, em Baía Bela, Lança Céu e Palafita.\p"
	.string "Já passou por todas?$"

BR_Desafio_Texto227:
	.string "Sua Mochila está cheia! Abra um espaço\n"
	.string "e volte aqui, que eu guardo o resto.$"

BR_Desafio_Texto228:
	.string "Não, meu bem! No auto do boi é o PAJÉ\n"
	.string "que faz ele levantar.$"

BR_Desafio_Texto229:
	.string "Tudo bem. O mar não foge. Volte quando\n"
	.string "quiser.$"

BR_Desafio_Texto230:
	.string "Égua, visitante por aqui! Então encare\n"
	.string "a Prova do Boto.\p"
	.string "Em noite de festa ele vira moço bonito,\n"
	.string "de chapéu. Tem que descobrir qual é ele.$"

BR_Desafio_Texto231:
	.string "Quer encarar a prova agora? O Totem é\n"
	.string "forte, viu?$"

BR_Desafio_Texto232:
	.string "Três moços no trapiche. Qual deles é o\n"
	.string "boto?$"

BR_Desafio_Opcao233:
	.string "O que dança mal$"

BR_Desafio_Opcao234:
	.string "O que não tira o chapéu$"

BR_Desafio_Opcao235:
	.string "O que comeu açaí$"

BR_Desafio_Texto236:
	.string "O Pokémon Totem apareceu!$"

BR_Desafio_Texto237:
	.string "Pai d'égua! Tu fisgou a atenção do boto\n"
	.string "e venceu!$"

BR_Desafio_Texto238:
	.string "Tome este Anel Z. Sem ele o cristal é só\n"
	.string "enfeite.$"

BR_Desafio_Texto239:
	.string "Dê o cristal para o Pokémon segurar. Na\n"
	.string "luta, aperte START na hora de escolher\l"
	.string "o golpe.\p"
	.string "Se o golpe for do mesmo tipo do cristal,\n"
	.string "sai um GOLPE Z! Só vale uma vez por\l"
	.string "batalha.$"

BR_Desafio_Texto240:
	.string "As Provas do Mar ficam em Ilha da\n"
	.string "Jangada, Porto Maré, na praia da Rota\l"
	.string "109, em Baía Bela, Lança Céu e Palafita.\p"
	.string "Já passou por todas?$"

BR_Desafio_Texto241:
	.string "Sua Mochila está cheia! Abra um espaço\n"
	.string "e volte aqui, que eu guardo o resto.$"

BR_Desafio_Texto242:
	.string "Que nada, mana, esse é o meu primo! O\n"
	.string "boto esconde o furo da cabeça embaixo\l"
	.string "do chapéu.$"

BR_Desafio_Texto243:
	.string "Tudo bem. O mar não foge. Volte quando\n"
	.string "quiser.$"
