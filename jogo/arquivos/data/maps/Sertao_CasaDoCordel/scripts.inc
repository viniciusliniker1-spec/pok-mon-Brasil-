Sertao_CasaDoCordel_MapScripts::
	.byte 0

Sertao_CasaDoCordel_EventScript_Cordelista::
	lock
	faceplayer
	goto_if_set FLAG_RECEBEU_CORDEL, Sertao_CasaDoCordel_EventScript_JaRecebeu
	msgbox Sertao_CasaDoCordel_Text_Cordel, MSGBOX_DEFAULT
	giveitem ITEM_SOFT_SAND
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEBEU_CORDEL
	msgbox Sertao_CasaDoCordel_Text_Presente, MSGBOX_DEFAULT
	release
	end

Sertao_CasaDoCordel_EventScript_JaRecebeu::
	msgbox Sertao_CasaDoCordel_Text_Depois, MSGBOX_DEFAULT
	release
	end

Sertao_CasaDoCordel_Text_Cordel:
	.string "Mestre Raimundo: Puxe um banco!\n"
	.string "Esse cordel é novinho:\p"
	.string "“No céu corre um rio inteiro\n"
	.string "que ninguém sabe nadar.\p"
	.string "“Sai da mata, cruza a serra,\n"
	.string "vem no Sertão desaguar.\p"
	.string "“Se prenderem essa serpente\n"
	.string "para a água alguém comprar,\p"
	.string "“nem o mandacaru valente\n"
	.string "vai ter força de aguentar.”\p"
	.string "Bonito e triste, não é? Tome, leve um\n"
	.string "punhado deste chão com você.$"

Sertao_CasaDoCordel_Text_Presente:
	.string "Mestre Raimundo: Essa areia dá força\n"
	.string "aos golpes do tipo Terra.$"

Sertao_CasaDoCordel_Text_Depois:
	.string "Mestre Raimundo: Vá viver sua\n"
	.string "história. Depois volte aqui, que eu\l"
	.string "faço um cordel com ela!$"

