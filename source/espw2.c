/* espeak-ng 整句音标封装（英式 RP 语音 en-GB-x-rp），保留连读与句内节奏
 * 编译：clang -O1 -o espw2 espw2.c -Wl,-rpath,<espeakng_loader 目录> <libespeak-ng.dylib>
 * 用法：每行一句，输出该句的连续音标（空格分隔）。
 */
#include <stdio.h>
#include <string.h>
typedef int espeak_AUDIO_OUTPUT; typedef int espeak_ERROR;
extern int espeak_Initialize(espeak_AUDIO_OUTPUT,int,const char*,int);
extern espeak_ERROR espeak_SetVoiceByName(const char*);
extern const char *espeak_TextToPhonemes(const void **,int,int);
extern void espeak_Terminate(void);
#define SYNC 2
#define UTF8 1
#define IPA 0x02
int main(int argc,char**argv){
  espeak_Initialize(SYNC,500,argv[1],0);
  if(argc>2 && argv[2][0]) espeak_SetVoiceByName(argv[2]);
  static char buf[65536];
  static char acc[65536];
  while(fgets(buf,sizeof(buf),stdin)){
    size_t n=strlen(buf);
    while(n && (buf[n-1]=='\n'||buf[n-1]=='\r')) buf[--n]=0;
    acc[0]=0;
    const void *textptr = buf;
    const char *out = NULL;
    int guard = 0;
    while(textptr && guard++ < 4000){
      out = espeak_TextToPhonemes(&textptr, UTF8, IPA);
      if(!out || !*out) break;
      size_t al=strlen(acc);
      if(al) acc[al++]=' ';
      strcpy(acc+al,out);
    }
    printf("%s\n", acc);
    fflush(stdout);
  }
  espeak_Terminate();
  return 0;
}
