import ctypes, sys
import espeakng_loader
data = espeakng_loader.get_data_path()
lib = ctypes.CDLL(espeakng_loader.get_library_path())
lib.espeak_Initialize.restype = ctypes.c_int
lib.espeak_Initialize.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p, ctypes.c_int]
rc = lib.espeak_Initialize(0, 500, data.encode('utf-8'), 0)
print('init rc:', rc, flush=True)
lib.espeak_SetVoiceByName.restype = ctypes.c_int
lib.espeak_SetVoiceByName.argtypes = [ctypes.c_char_p]
print('voice rc:', lib.espeak_SetVoiceByName(b'en-gb'), flush=True)
lib.espeak_TextToPhonemes.restype = ctypes.c_char_p
lib.espeak_TextToPhonemes.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
for txt in [b'Sure.', b'Sure. According to the article, the answer has three parts.']:
    out = lib.espeak_TextToPhonemes(txt, 1, 2)
    print(repr(txt), '->', out.decode('utf-8','replace') if out else None, flush=True)
