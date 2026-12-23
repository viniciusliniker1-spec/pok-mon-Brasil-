import numpy as np
S='/tmp/claude-0/s/032453793863/scratchpad/tri/'
exec(open(S+'../afina.py').read().split("for r in R:")[0]); S='/tmp/claude-0/s/032453793863/scratchpad/tri/'
N=8192;F=np.fft.rfftfreq(N,1/32768)
for id in ('marabaixo','cacete','cavalhada','vassourinhas','boemio','siria','guarany','moda'):
    a=np.fromfile(f'{S}wav/{id}.raw','<i2').reshape(-1,2).mean(1); ev=sorted([x for x in eventos(f'{S}mid/mus_br_{id}.mid') if x[0]==0],key=lambda x:x[2]); ev=[x for x in ev if x[3]-x[2]>.24 and x[2]<11][:3]
    for c,k,p,q in ev:
        w=a[int((p+.03+np.argmax(np.abs(a)>600)/32768)*32768):][:N]; X=np.abs(np.fft.rfft(w*np.hanning(N))); X[F<180]=0; pk=[]
        for _ in range(5): i=X.argmax(); pk.append((round(69+12*np.log2(F[i]/440)-k,1),int(X[i]/1e4))); X[max(0,i-6):i+7]=0
        print(id,k,pk)
