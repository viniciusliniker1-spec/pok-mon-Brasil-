Sertao_MapScripts::
	.byte 0

Sertao_EventScript_Severino::
	trainerbattle_single TRAINER_SEVERINO, Sertao_Text_SeverinoIntro, Sertao_Text_SeverinoDerrota
	msgbox Sertao_Text_SeverinoDepois, MSGBOX_AUTOCLOSE
	end

Sertao_EventScript_Rosinha::
	trainerbattle_single TRAINER_ROSINHA, Sertao_Text_RosinhaIntro, Sertao_Text_RosinhaDerrota
	msgbox Sertao_Text_RosinhaDepois, MSGBOX_AUTOCLOSE
	end

Sertao_EventScript_Fossilino::
	trainerbattle_single TRAINER_FOSSILINO, Sertao_Text_FossilinoIntro, Sertao_Text_FossilinoDerrota
	msgbox Sertao_Text_FossilinoDepois, MSGBOX_AUTOCLOSE
	end

Sertao_EventScript_Vaqueiro::
	msgbox Sertao_Text_Vaqueiro, MSGBOX_NPC
	end

Sertao_EventScript_Menino::
	msgbox Sertao_Text_Menino, MSGBOX_NPC
	end

Sertao_EventScript_Placa::
	msgbox Sertao_Text_Placa, MSGBOX_SIGN
	end

Sertao_Text_SeverinoIntro:
	.string "Severino: Tá vendo esse gibão de couro?\n"
	.string "Aguenta espinho e pancada, cabra!$"

Sertao_Text_SeverinoDerrota:
	.string "Severino: Mas num aguentou você!$"

Sertao_Text_SeverinoDepois:
	.string "Severino: No Sertão tudo parece seco,\n"
	.string "mas basta uma chuva e floresce.$"

Sertao_Text_RosinhaIntro:
	.string "Rosinha: Fui buscar água no açude e\n"
	.string "achei foi uma batalha, visse?$"

Sertao_Text_RosinhaDerrota:
	.string "Rosinha: Oxente! Que força!$"

Sertao_Text_RosinhaDepois:
	.string "Rosinha: Os Sousinho gostam de lama. Por\n"
	.string "isso vivem perto do açude, visse?$"

Sertao_Text_FossilinoIntro:
	.string "Fossilino: Procuro pegadas e pinturas\n"
	.string "antigas. E encontrei um rival, cabra!$"

Sertao_Text_FossilinoDerrota:
	.string "Fossilino: Virei peça de museu…$"

Sertao_Text_FossilinoDepois:
	.string "Fossilino: Pintuvara é raro. Os bichos\n"
	.string "pintados nele contam histórias de\l"
	.string "milhares de anos.$"

Sertao_Text_Vaqueiro:
	.string "Vaqueiro: Eita, visita! Entre na casa\n"
	.string "do Mestre Raimundo.\p"
	.string "Ele faz cordel de tudo o que acontece\n"
	.string "em Pindorama.$"

Sertao_Text_Menino:
	.string "Oxente, o açude encheu! Fazia três ano\n"
	.string "que eu num via tanta água.\p"
	.string "Minha avó disse que foi um rio que\n"
	.string "passou avoando.$"

Sertao_Text_Placa:
	.string "SERTÃO\n"
	.string "“Quem bebe desta água, volta.”$"

