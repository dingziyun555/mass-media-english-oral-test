import ctypes, os
import espeakng_loader
data = espeakng_loader.get_data_path()
parent = os.path.dirname(data)
lib = ctypes.CDLL(espeakng_loader.get_library_path())
lib.espeak_Initialize.restype = ctypes.c_int
lib.espeak_Initialize.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p, ctypes.c_int]
print('init(parent):', lib.espeak_Initialize(0, 500, parent.encode('utf-8'), 0), flush=True)
lib.espeak_SetVoiceByName.restype = ctypes.c_int
lib.espeak_SetVoiceByName.argtypes = [ctypes.c_char_p]
for v in [b'en-gb', b'en-GB-x-rp', b'en']:
    print('set', v, '->', lib.espeak_SetVoiceByName(v), flush=True)
lib.espeak_TextToPhonemes.restype = ctypes.c_char_p
lib.espeak_TextToPhonemes.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
for txt in [b'Sure.', b'Sure. According to the article, the answer has three parts.']:
    o = lib.espeak_TextToPhonemes(txt, 1, 2)
    print(repr(txt), '->', o.decode('utf-8','replace') if o else None, flush=True)
