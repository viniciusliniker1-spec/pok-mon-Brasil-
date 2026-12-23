#!/bin/bash
# copia o jogo para testrom/, põe o gancho de teste e compila
S=/tmp/claude-0/s/032453793863/scratchpad; python3 - <<'P'
import subprocess,os,filecmp,shutil
G='/home/user/pokemon-brasil/';T='/tmp/claude-0/s/032453793863/scratchpad/testrom/'
n=0
for f in subprocess.check_output(['git','ls-files','-co','--exclude-standard'],cwd=G,text=True).split('\n'):
    if not f or f=='src/intro.c' or not os.path.isfile(G+f): continue
    if not os.path.exists(T+f) or not filecmp.cmp(G+f,T+f,False):
        os.makedirs(os.path.dirname(T+f),exist_ok=True); shutil.copyfile(G+f,T+f); n+=1
s=open(G+'src/intro.c').read(); h=open(T+'../hook.c').read(); i=s.index('void CB2_InitCopyrightScreenAfterBootup(void)')
a,b=s[:i]+h,s[i:]; b=b.replace('InitHeap(gHeap, HEAP_SIZE);\n','InitHeap(gHeap, HEAP_SIZE);\n        if (BrTest()) return;\n',1)
if open(T+'src/intro.c').read()!=a+b: open(T+'src/intro.c','w').write(a+b)
print('copiados',n)
P
cd $S/testrom && make -j4 > $S/bt.log 2>&1; echo fim $? >> $S/bt.log
