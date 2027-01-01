// node lado.mjs saida [nomes] : arte frente | 3D no mesmo ângulo | arte costas | 3D | outro lado
import {execSync} from 'child_process';import fs from 'fs';const S='/tmp/claude-0/s/032453793863/scratchpad/';const [o,...n]=process.argv.slice(2);
execSync(`${S}tri/ve/bin/python ${S}tri/lado.py ${o} ${n.join(' ')}`,{stdio:'inherit'});
