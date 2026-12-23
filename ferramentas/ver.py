import sys
src=open('labs.py').read().split("for g,l in sorted")[0]; exec(src)
for g in sys.argv[1:]:
    for k in G[g]: print('@'+k); print(D[k])
