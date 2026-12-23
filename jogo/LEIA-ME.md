Base: rh-hideout/pokeemerald-expansion, commit 09791b20.

`codigo.patch` tem só as nossas mudanças de código e texto. A base do jogo não está aqui de propósito.
Para reconstruir: clone a base nesse commit, aplique o patch, copie `arte/iniciais/sprites/*` para `graphics/pokemon/`,
as paletas de `arte/jogador` para `graphics/object_events/palettes/` e `graphics/trainers/palettes/`, e redesenhe
ã/õ/Ã/Õ nas fontes `graphics/fonts/latin*.png` com a função de `ferramentas/ptbr.py` (os caminhos no topo dos scripts são desta sessão).
Depois, `make -j4`.
