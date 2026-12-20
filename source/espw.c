/* espeak-ng 逐词音标封装（英式 RP 语音 en-GB-x-rp）
 * 编译：clang -O1 -o espw espw.c -Wl,-rpath,<espeakng_loader 目录> <libespeak-ng.dylib>
 * 用法：每行一个单词，输出「单词\t音标」；音标用 espeakPHONEMES_IPA。
 * 说明：Python 的 ctypes 绑定调用 espeak_TextToPhonemes 会段错误，故直接走 C。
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
  static char buf[8192];
  while(fgets(buf,sizeof(buf),stdin)){
    size_t n=strlen(buf);
    while(n && (buf[n-1]=='\n'||buf[n-1]=='\r')) buf[--n]=0;
    if(!n){ printf("\n"); fflush(stdout); continue; }
    const void *textptr = buf;
    const char *out = NULL;
    while(textptr){
      out = espeak_TextToPhonemes(&textptr, UTF8, IPA);
      if(!out) break;
    }
    printf("%s\t%s\n", buf, out?out:"");
    fflush(stdout);
  }
  espeak_Terminate();
  return 0;
}
