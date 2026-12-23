#include <mgba/core/core.h>
#include <mgba/core/log.h>
#include <mgba/gba/core.h>
#include <mgba-util/vfs.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void nl(struct mLogger*l,int c,enum mLogLevel v,const char*f,va_list a){}
/* interativo: k KEYS FRAMES | s ARQ | r ADDR LEN | w ADDR HEX8 | S arq (salva estado) | L arq | Z (reset) */
int main(int n,char**v){ struct mLogger L={.log=nl}; mLogSetDefaultLogger(&L);
 struct mCore*c=GBACoreCreate(); c->init(c); mCoreInitConfig(c,NULL); unsigned w,h; c->desiredVideoDimensions(c,&w,&h);
 color_t*b=calloc(w*h,sizeof*b); c->setVideoBuffer(c,b,w); struct VFile*f=VFileOpen(v[1],O_RDONLY); if(!c->loadROM(c,f))return 1;
 struct VFile*sv=VFileMemChunk(NULL,0); c->loadSave(c,sv); c->reset(c); char l[1024];
 while(fgets(l,sizeof l,stdin)){ unsigned a,k; char p[600];
  if(l[0]=='k'){ sscanf(l+1,"%i %i",&a,&k); c->setKeys(c,a); while(k--)c->runFrame(c); puts("ok"); }
  else if(l[0]=='s'){ sscanf(l+1," %599s",p); FILE*o=fopen(p,"wb"); fprintf(o,"P6 %u %u 255\n",w,h); for(unsigned i=0;i<w*h;i++){unsigned x=b[i]; fputc(x&255,o);fputc(x>>8&255,o);fputc(x>>16&255,o);} fclose(o); puts("ok"); }
  else if(l[0]=='r'){ sscanf(l+1,"%i %i",&a,&k); for(unsigned i=0;i<k;i++)printf("%02x",c->busRead8(c,a+i)&255); puts(""); }
  else if(l[0]=='w'){ sscanf(l+1,"%i %i",&a,&k); c->busWrite8(c,a,k); puts("ok"); }
  else if(l[0]=='S'){ sscanf(l+1," %599s",p); size_t z=c->stateSize(c); void*m=malloc(z); c->saveState(c,m); FILE*o=fopen(p,"wb"); fwrite(m,1,z,o); fclose(o); free(m); puts("ok"); }
  else if(l[0]=='L'){ sscanf(l+1," %599s",p); size_t z=c->stateSize(c); void*m=malloc(z); FILE*o=fopen(p,"rb"); fread(m,1,z,o); fclose(o); c->loadState(c,m); free(m); puts("ok"); }
  else if(l[0]=='Z'){ c->reset(c); puts("ok"); }
  else break; fflush(stdout); }
 return 0; }
