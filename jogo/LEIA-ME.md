# Como reconstruir o jogo

Base: [rh-hideout/pokeemerald-expansion](https://github.com/rh-hideout/pokeemerald-expansion), commit `09791b20`. Créditos do motor à equipe RHH e aos projetos pret/pokeemerald.
A base e a ROM não estão aqui de propósito: este repositório é público e guarda só o que é nosso.

- `mudancas.json`: só as linhas novas do nosso jogo (código e textos em português).
- `arquivos/`: arquivos feitos por nós (sprites, dados das espécies, mapas).

1. Clone a base nesse commit.
2. `python3 ferramentas/aplicar.py CAMINHO_DA_BASE .`
3. As imagens de interface redesenhadas (fontes com ã/õ, rótulos em português, título) saem dos scripts `ferramentas/ptbr.py`, `rot.py`, `selos.py`; a lista está em `mudancas.json`, na chave `arte_redesenhada_por_script`. Os caminhos no topo dos scripts são desta sessão.
4. `make -j4` (ou `make release`).

`ferramentas/bot.py` + `h2.c` jogam sozinhos num emulador (libmgba) e servem de teste.
- Os cenários são desenhados por `ferramentas/relva.py`, `cen_br.py` e `mapas_br.py`; o `aplicar.py` roda tudo sozinho.
