import io
t = io.open('work/voice_v2b.txt', encoding='utf-8').read()
w = len(t.split())
print('v2b words:', w, 'min@130:', round(w / 130.0, 1))
t1 = io.open('work/voice_v1.txt', encoding='utf-8').read()
print('v1 words:', len(t1.split()))