import json,time,subprocess,numpy as np
A=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.wav','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
from faster_whisper import WhisperModel
t=time.time();m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
s,_=m.transcribe(A,language='pl',word_timestamps=True)
w=[(x.word.strip(),round(float(x.start),2),round(float(x.end),2)) for q in s for x in q.words]
json.dump(w,open('wh.json','w'),ensure_ascii=False);print(round(time.time()-t),' '.join(x[0] for x in w))
