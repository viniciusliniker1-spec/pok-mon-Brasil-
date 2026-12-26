# Pokémon Pindorama DS

Versão para Nintendo DS, feita sobre o código aberto de Pokémon Platinum (`pret/pokeplatinum`, commit `fe02bc64bbfbb05a09bc08f19827ef176240696c`). Aqui ficam só as mudanças; a ROM não é publicada.

## Remontar

1. Baixe o código do `pret/pokeplatinum`, vá para o commit acima e siga o `INSTALL.md` dele para preparar as ferramentas.
2. Aplique as mudanças: `xz -dc pindorama-ds.patch.xz | git apply`
3. Copie a pasta `ferramentas` para dentro do projeto.
4. Rode `make rom`. O jogo sai em `build/pokeplatinum.us.nds`.

## Ferramentas

- `novos.py`: Pokémon brasileiros (dados, desenhos, ícones e gritos), a partir do jogo de GBA
- `dex_nativos.py`: nomes, categorias e descrições dos 493 originais
- `textos.py` + `textos/`: cenas de abertura e nomes de lugares
- `grupo.py` + `grupos/`: textos por grupo (`.en` lista as frases, `.pt` traz a tradução)
- `luta.py` + `luta.txt`: mensagens de batalha
- `nomes.py` + `itens_ds.txt`: golpes, itens, habilidades e naturezas
- `icones_tipo.py`, `dex_botoes.py`: rótulos desenhados
- `caixa.py`, `transporte.py`: ícones das ferramentas, asa-delta e jangada
- `nomes_personagens.txt`: quem é quem

## Situação

- [x] Três linhas iniciais, texto do começo até o Arraial do Meio, batalha, menus e Pokédex
- [x] Ferramentas no lugar das HMs e Postinho (1 a 5 cargas)
- [ ] Visual brasileiro dos personagens
- [ ] Textos das demais cidades, com o sotaque de cada região
- [ ] Os 100 Pokémon brasileiros, golpes próprios, megas e tipo Fada
- [ ] Músicas, mapas, Pokémon visíveis no mato e companheiro
