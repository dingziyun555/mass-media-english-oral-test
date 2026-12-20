import ctypes, os, sys
import espeakng_loader
data = espeakng_loader.get_data_path()
parent = os.path.dirname(data)
lib = ctypes.CDLL(espeakng_loader.get_library_path())
lib.espeak_Initialize.restype = ctypes.c_int
lib.espeak_Initialize.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p, ctypes.c_int]
mode = int(sys.argv[1]); voice = sys.argv[2].encode(); pm = int(sys.argv[3])
print('init:', lib.espeak_Initialize(mode, 500, parent.encode('utf-8'), 0), flush=True)
lib.espeak_SetVoiceByName.restype = ctypes.c_int
lib.espeak_SetVoiceByName.argtypes = [ctypes.c_char_p]
print('voice:', lib.espeak_SetVoiceByName(voice), flush=True)
lib.espeak_TextToPhonemes.restype = ctypes.c_char_p
lib.espeak_TextToPhonemes.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
o = lib.espeak_TextToPhonemes(b'Sure. According to the article.', 1, pm)
print('out:', o.decode('utf-8','replace') if o else None, flush=True)
