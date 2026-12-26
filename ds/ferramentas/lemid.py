import struct,sys
def le(arq):
    d=open(arq,'rb').read(); f,n,div=struct.unpack('>HHH',d[8:14]); p=14; T=[]
    for _ in range(n):
        l=struct.unpack('>I',d[p+4:p+8])[0]; q=p+8; fim=q+l; p=fim; t=0; ev=[]; st=0
        def v():
            nonlocal q
            r=0
            while 1:
                b=d[q]; q+=1; r=r<<7|b&127
                if b<128: return r
        while q<fim:
            t+=v()
            if d[q]>=0x80: st=d[q]; q+=1
            if st==0xFF: ty=d[q]; q+=1; n_=v(); ev.append((t,'meta',ty,d[q:q+n_])); q+=n_
            elif st in(0xF0,0xF7): n_=v(); q+=n_
            else:
                k=1 if st>>4 in(0xC,0xD) else 2; ev.append((t,st>>4,st&15,tuple(d[q:q+k]))); q+=k
        T.append(ev)
    return div,T
if __name__=='__main__':
    div,T=le(sys.argv[1]); print('div',div,'pistas',len(T))
    for i,ev in enumerate(T):
        print(i,len(ev),ev[:14],'...',ev[-4:]); print('   loops',[e for e in ev if e[1]==0xB and e[3][0] in(89,90)])
