# Pindorama 3D
Aplicativo que roda a ROM de DS do Pindorama e desenha o mundo em 3D por cima, lendo a memória do jogo.
A ROM não vem junto: o jogador escolhe o arquivo no aparelho.

- `src/`: motor 3D (Three.js), leitor dos mapas da ROM e ligação com o emulador. `npm i && npm run build`.
- `nucleo/`: emulador DeSmuME (GPL-2.0, https://github.com/44670/desmume-wasm) com `main.cpp` alterado; `mk.py` compila com emscripten 3.1.64.
- `android/`: casca do aplicativo; `faz.sh` gera o APK. A chave de assinatura não é guardada aqui.
- `testes/`: fotos, uso real e gravação do save.

O endereço `FS` em `src/emu.js` vale para a ROM entregue em 26/12/2026; se a ROM for recompilada, atualize-o pelo `main.nef.xMAP`.
