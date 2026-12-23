# Pokémon Brasil: mundo, personagens e história (como está no jogo)

O jogo usa a estrutura de eventos do Pokémon Emerald, com lugares, personagens, organizações, falas e lendas próprios.

## Pindorama
| Lugar | Original | | Lugar | Original |
|---|---|---|---|---|
| Vila Cafundó | Littleroot | | Cinzal | Fallarbor |
| Arraial do Meio | Oldale | | Águas Quentes | Lavaridge |
| Ouro Velho | Petalburg | | Seringal | Fortree |
| Pedra Grande | Rustboro | | Baía Bela | Lilycove |
| Ilha da Jangada | Dewford | | Lança Céu | Mossdeep |
| Porto Maré | Slateport | | Lagoa Funda | Sootopolis |
| Nova Faísca | Mauville | | Palafita | Pacifidlog |
| Brejo Verde | Verdanturf | | Planalto | Ever Grande |

## Quem é quem
- **Você:** boné, camiseta amarela e mochila verde, ou cabelo cacheado e camisa amarela amarrada. Mora com a **Mainha**; o **Painho (Bento)** é líder em Ouro Velho.
- **Prof. Jacarandá**, que resolve tudo com café, e **Craudin**, seu rival, que também é da família do professor.
- **Tico**, menino tímido que vira grande treinador. **Seu Dorival** e a **Pipa** levam você de barco. **Ciro Rocha** entrega o Mega Anel.

## Quem ameaça Pindorama
- **El Progresso** (Don Valerio, Lucrecia e El Tanque): organização argentina que quer represar e vender a água de Pindorama. Fala portunhol e vive provocando no futebol.
- **Coivara** (Coronel Brasa, Tição, Labareda): quer abrir terra com fogo.

## Lendas
**Curupyro** (fogo e mata), **Iarapema** (águas), **Sacirol** (redemoinho) e **Aeroará**, a serpente dos rios voadores, que põe ordem na briga entre os dois primeiros.

## Insígnias e Liga
Pedra (Aurora), Berimbau (Mestre Dendê), Dínamo (Seu Faísca), Fogueira (Jurema), Equilíbrio (Bento), Pena (Iracema), Mente (Cosme e Damião), Chuva (Januário).
Elite dos 4: Ferrugem, Dandara, Catarina e Jaú. Campeão: Iberê.

Antes de cada líder há o desafio do coordenador do Ginásio, e no litoral há as seis Provas do Mar, com Totem e Cristais Z (detalhes em `BRASIL.md`).

## O Caderno da Vó Sinhá: as tramas das lendas
Com duas Insígnias, a **Vó Sinhá**, em Arraial do Meio, abre o Caderno e vai indicando onde há lenda precisando de ajuda. As tramas 2 a 5 também começam direto na cidade de cada uma.

| Trama | Começa em | O que acontece | Encontro | Prêmio |
|---|---|---|---|---|
| 1. O Arteiro | Arraial do Meio | Juntar peneira (Rota 102) e garrafa (Ouro Velho) para pegar quem anda sumindo com tudo | Sacirol, Rota 101 | Ovo da Sorte |
| 2. A Cobra de Fogo | Cinzal | A Coivara queima o cerrado na Rota 113 e acorda a guardiã, que não perdoa quem corre ou encara | Boitachá, Rota 114 | Carvão |
| 3. O Sétimo Filho | Brejo Verde | O caçula da Dona Nhá some na lua cheia, mas ele não é o lobisomem | Lobisério, Rota 117 (único lugar para capturar) | Óculos Escuros |
| 4. O Guardião da Mata | Seringal | Rastros de pés virados levam à motosserra de El Progresso | Mapingor, Rota 120 | Semente Milagrosa |
| 5. O Canto da Mãe do Rio | Baía Bela | Um pescador enfeitiçado e um pente de ouro roubado, que foi parar na feira de Porto Maré | Iarapema (conversa) | Água Mística |
| 6. O Conselho das Lendas | Rota 101 | Todas se reúnem para a última prova e falam dos três mais antigos: o Sol, a Lua e o Trovão | Sacirol | Bola Mestra |
| 7. A Mula sem Cabeça | Águas Quentes | Toda quinta passa um galope em chamas; o Chico Ferreiro (Rota 112) ensina a chegar perto e tirar o freio de ferro | Mulacefa, Rota 112 | Amuleto Fantasma |
| 8. A Cuca vem pegar | Nova Faísca | A cantiga de ninar sumiu e ninguém dorme; o seresteiro Nestor (Rota 117) lembra só do começo | Cucabra, Túnel Esperança | Lodo Preto |
| 9. A Cobra Grande | Seringal | Barcos somem no rio; Mestre Josué (Rota 119) sabe diferenciar barco de Buiúna | Buiúna, Rota 119 | Quentinha |
| 10 a 12. Os três mais antigos | Arraial do Meio | Depois do Conselho e das tramas 7 a 9, a Vó Sinhá lê os nomes de Guaraci, Jaci e Tupã; cada um só acorda com o nome certo | Guaraçol (Rota 111), Jaciluna (Monte das Almas), Tupanã (Trilha de Pedras), nível 65 | Adesivo do Dom |

Quem perde ou sai no meio pode tentar de novo. O estado fica em `VAR_BR_LENDA_1` a `12`, e o roteiro sai de `ferramentas/lendas.py`.
