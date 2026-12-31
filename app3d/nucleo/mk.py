import glob,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
R='/tmp/claude-0/s/032453793863/scratchpad/app3d/'; S=R+'dw/desmume/'; O=R+'build/obj/'; os.makedirs(O,exist_ok=True)
fora={'OGLRender.cpp','OGLRender_3_2.cpp','gdbstub.cpp','lua-engine.cpp','arm_jit.cpp','commandline.cpp'}; tira=('compat_ifaddrs.c','compat_snprintf.c','rthreads.c','3dnow_win.cpp','cpu_detect_x86_win.cpp','task.cpp','async_job.c')
f=[x for x in glob.glob(S+'src/*.cpp') if os.path.basename(x) not in fora]
f+=[x for x in glob.glob(S+'src/addons/*.cpp')+glob.glob(S+'src/utils/*.cpp')+glob.glob(S+'src/utils/tinyxml/*.cpp')+glob.glob(S+'src/utils/libfat/*.cpp')+glob.glob(S+'src/utils/libfat/*.c')+glob.glob(S+'src/utils/decrypt/*.cpp')+glob.glob(S+'src/utils/dlditool.cpp')]
f+=[S+'src/utils/colorspacehandler/colorspacehandler.cpp',S+'wasm-port/main.cpp']+glob.glob(S+'src/metaspu/*.cpp')+glob.glob(S+'src/metaspu/SoundTouch/*.cpp')
f+=glob.glob(S+'src/libretro-common/rthreads/rthreads.c')+glob.glob(S+'src/filter/*.cpp')
f+=glob.glob(S+'src/libretro-common/compat/*.c')+glob.glob(S+'src/libretro-common/encodings/*.c')+glob.glob(S+'src/libretro-common/string/*.c')+[S+'src/libretro-common/'+q for q in('file/file_path.c','file/retro_stat.c','file/retro_dirent.c','streams/file_stream.c','rthreads/async_job.c')]
f=sorted({x for x in f if os.path.exists(x) and os.path.basename(x) not in tira})
env=dict(os.environ,PATH=R+'emsdk/upstream/emscripten:'+R+'emsdk:'+os.environ['PATH'],EM_CONFIG=R+'emsdk/.emscripten')
F='-O3 -msimd128 -DHAVE_LIBZ -DHOST_WASM -DHAVE_CONFIG_H=0 -UHAVE_CONFIG_H -sUSE_ZLIB=1 -w -fno-strict-aliasing'.split()+['-I'+S+'src','-I'+S+'src/libretro-common/include','-I'+S+'src/metaspu/SoundTouch']
def cc(x):
    o=O+os.path.relpath(x,S).replace('/','_')+'.o'
    if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(x): return o,''
    r=subprocess.run(['emcc' if x.endswith('.c') else 'em++','-c',x,'-o',o]+F+([] if x.endswith('.c') else ['-std=c++14']),env=env,capture_output=True,text=True); return (o,'') if r.returncode==0 else (None,x+'\n'+'\n'.join(l for l in r.stderr.splitlines() if 'error' in l)[:600])
r=list(ThreadPoolExecutor(4).map(cc,f)); e=[m for o,m in r if m]; print(len(f),'arquivos',len(e),'erros'); print('\n'.join(e)[:5000])
if not e:
    ex='main prepareRomBuffer getSymbol reset loadROM savGetSize savGetPointer savUpdateChangeFlag runFrame fillAudioBuffer setSampleRate estadoSalva estadoPonteiro estadoCarrega emuSetOpt malloc free'.split()
    r=subprocess.run(['em++','-O3','-o',R+'build/nds.js']+[o for o,_ in r]+['-sUSE_ZLIB=1','-sALLOW_MEMORY_GROWTH=1','-sINITIAL_MEMORY=402653184','-sMODULARIZE=1','-sEXPORT_NAME=NDS','-sEXPORT_ES6=1','-sENVIRONMENT=web,worker,node','-sEXPORTED_FUNCTIONS='+','.join('_'+q for q in ex),'-sEXPORTED_RUNTIME_METHODS=HEAPU8,HEAPU32,HEAP16','-sSTACK_SIZE=5242880','-sEXIT_RUNTIME=0','-sERROR_ON_UNDEFINED_SYMBOLS=1'],env=env,capture_output=True,text=True); print(r.returncode,r.stderr[:5000])
