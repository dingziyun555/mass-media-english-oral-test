import ctypes
import espeakng_loader
data = espeakng_loader.get_data_path()
lib = ctypes.CDLL(espeakng_loader.get_library_path())
lib.espeak_Initialize.restype = ctypes.c_int
lib.espeak_Initialize.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p, ctypes.c_int]
print('init:', lib.espeak_Initialize(0, 500, data.encode('utf-8'), 0), flush=True)
lib.espeak_ListVoices.restype = ctypes.c_void_p
lib.espeak_ListVoices.argtypes = [ctypes.c_void_p]
p = lib.espeak_ListVoices(None)
class V(ctypes.Structure):
    _fields_=[('name',ctypes.c_char_p),('languages',ctypes.c_char_p),('identifier',ctypes.c_char_p),('gender',ctypes.c_int),('age',ctypes.c_int),('variant',ctypes.c_char_p),('xx1',ctypes.c_int*3),('score',ctypes.c_int),('spare',ctypes.c_void_p)]
out=[]
i=0
while True:
    v = ctypes.cast(p + i*ctypes.sizeof(V), ctypes.POINTER(V)).contents
    if not v.name: break
    out.append((v.name.decode(), v.languages.decode() if v.languages else ''))
    i+=1
print('voices:', len(out), [x for x in out if 'en' in x[1]][:10], flush=True)
lib.espeak_SetVoiceByName.restype = ctypes.c_int
lib.espeak_SetVoiceByName.argtypes = [ctypes.c_char_p]
print('set en:', lib.espeak_SetVoiceByName(b'en'), flush=True)
lib.espeak_TextToPhonemes.restype = ctypes.c_char_p
lib.espeak_TextToPhonemes.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
o = lib.espeak_TextToPhonemes(b'Sure.', 1, 2)
print('ipa:', o, flush=True)
