#include <mgba/core/core.h>
#include <mgba/core/log.h>
#include <mgba/gba/core.h>
#include <mgba-util/vfs.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void nl(struct mLogger*l,int c,enum mLogLevel v,const char*f,va_list a){}
/* uso: h rom prefixo  "keys:frames" ... ; "shot:nome" */
int main(int n,char**v){ struct mLogger L={.log=nl}; mLogSetDefaultLogger(&L);
 struct mCore*c=GBACoreCreate(); c->init(c); mCoreInitConfig(c,NULL); unsigned w,h; c->desiredVideoDimensions(c,&w,&h);
 color_t*b=calloc(w*h,sizeof*b); c->setVideoBuffer(c,b,w); struct VFile*f=VFileOpen(v[1],O_RDONLY); if(!c->loadROM(c,f))return 1;
 c->reset(c);
 for(int i=3;i<n;i++){ if(!strncmp(v[i],"shot:",5)){ char p[512]; snprintf(p,512,"%s%s.ppm",v[2],v[i]+5); FILE*o=fopen(p,"wb"); fprintf(o,"P6 %u %u 255\n",w,h); for(unsigned k=0;k<w*h;k++){unsigned x=b[k]; fputc(x&255,o);fputc(x>>8&255,o);fputc(x>>16&255,o);} fclose(o);} else { int k=0,fr=0; sscanf(v[i],"%i:%d",&k,&fr); c->setKeys(c,k); while(fr--)c->runFrame(c);} }
 return 0; }
