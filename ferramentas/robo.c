#include <mgba/core/core.h>
#include <mgba/core/log.h>
#include <mgba/gba/core.h>
#include <mgba-util/vfs.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void nl(struct mLogger*l,int c,enum mLogLevel v,const char*f,va_list a){}
/* uso: h rom prefixo  "keys:frames" ... ; "shot:nome" */
static struct mCore*C; static unsigned long A[9]; /* status, gTasks, scroll, yesno, msg, v8008, v8009, bflags, multi */
static unsigned r8(unsigned a){return C->busRead8(C,a);} static unsigned r32(unsigned a){return C->busRead32(C,a);}
static int tarefa(unsigned long f){ for(int i=0;i<16;i++){unsigned a=A[1]+40*i; if(r8(a+4)&&(r32(a)&~1u)==(f&~1u))return 1;} return 0; }
static void go(int k,int n){ C->setKeys(C,k); while(n--)C->runFrame(C); }
/* robo: conversa sozinho. respostas: digito = opcao; a/b = valor de 0x8008/0x8009; n/s = nao/sim em caixa de SIM/NAO (padrao sim) */
static void robo(const char*ops,int max){ unsigned h0=0; int parado=0; char q[512]=""; go(1,4);go(0,8);
 for(int t=0;t<max;t+=12){
  unsigned h=5381; for(int i=0;i<400;i++){unsigned c=r8(A[4]+i); if(c==0xFF)break; h=h*33+c;}
  if(h!=h0){h0=h; printf("T"); for(int i=0;i<400;i++){unsigned c=r8(A[4]+i); if(c==0xFF)break; printf("%02X",c);} printf("\n");}
  if(r8(A[0])==2){ if(++parado>4){printf("FIM\n");go(0,20);return;} } else parado=0;
  if(tarefa(A[2])||tarefa(A[8])){ int k=0; go(0,16); if(*ops){ if(*ops=='a')k=C->busRead16(C,A[5]); else if(*ops=='b')k=C->busRead16(C,A[6]); else k=*ops-'0'; ops++; } printf("M%d\n",k); while(k--){go(128,3);go(0,10);} go(1,4);go(0,20); continue; }
  if(tarefa(A[3])){ go(0,12); int s=1; if(*ops=='n'){s=0;ops++;} else if(*ops=='s')ops++; printf("Y%d\n",s); if(!s){go(128,3);go(0,10);} go(1,4);go(0,20); continue; }
  int m=0; for(int j=0;j<10;j++){ if(tarefa(A[2])||tarefa(A[3])||tarefa(A[8])){m=1;break;} go(0,1);} if(!m){go(parado?0:1,2);}
 } printf("TEMPO status=%u batalha=%x\n",r8(A[0]),r32(A[7])); }
int main(int n,char**v){ struct mLogger L={.log=nl}; mLogSetDefaultLogger(&L);
 struct mCore*c=GBACoreCreate(); c->init(c); mCoreInitConfig(c,NULL); unsigned w,h; c->desiredVideoDimensions(c,&w,&h);
 color_t*b=calloc(w*h,sizeof*b); c->setVideoBuffer(c,b,w); struct VFile*f=VFileOpen(v[1],O_RDONLY); if(!c->loadROM(c,f))return 1;
 c->reset(c);
 C=c; if(getenv("SYM")){char*p=getenv("SYM"); for(int i=0;i<9;i++)A[i]=strtoul(p,&p,16);}
 for(int i=3;i<n;i++){ if(!strncmp(v[i],"shot:",5)){ char p[512]; snprintf(p,512,"%s%s.ppm",v[2],v[i]+5); FILE*o=fopen(p,"wb"); fprintf(o,"P6 %u %u 255\n",w,h); for(unsigned k=0;k<w*h;k++){unsigned x=b[k]; fputc(x&255,o);fputc(x>>8&255,o);fputc(x>>16&255,o);} fclose(o);} else if(!strncmp(v[i],"le:",3)) { printf("V%08X\n",r32(strtoul(v[i]+3,0,16))); } else if(!strncmp(v[i],"robo:",5)){ char o[64]=""; int m=3000; char*d=strrchr(v[i],':'); m=atoi(d+1); snprintf(o,64,"%.*s",(int)(d-v[i]-5),v[i]+5); robo(o,m);} else { int k=0,fr=0; sscanf(v[i],"%i:%d",&k,&fr); c->setKeys(c,k); while(fr--)c->runFrame(c);} }
 return 0; }
