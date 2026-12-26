import sherpa_onnx, soundfile as sf, sys
d='kokoro-multi-lang-v1_0/'
t=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2)))
L=["Last one to fall asleep wins this giant pancake mountain!",
"One rule. If your eyes close, you're out. Ready? Go!",
"Hour two. Nubbin puts snow on his head. Tock won't stop hopping!",
"Hour five. Uh oh. Those eyes are getting heavy. And wait... who is that?",
"Three. Two. One. They're both asleep! So who won?",
"The baby owl wins! Because owls stay up all night! And the winner shares every single pancake. Would you have stayed awake?"]
for sid in (int(x) for x in sys.argv[1:]):
    for i,l in enumerate(L):
        a=t.generate(l,sid=sid,speed=1.12); sf.write(f'vo_{sid}_{i+1}.wav',a.samples,a.sample_rate); print(sid,i+1,round(len(a.samples)/a.sample_rate,2))
