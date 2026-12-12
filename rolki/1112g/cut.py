import numpy as np, soundfile as sf, json, sys
a,sr=sf.read("glos48.wav")
CUTS=[(0,0.42),(4.10,4.58),(10.53,10.74),(18.62,18.76),(23.80,23.96),(27.95,28.88),(34.90,35.08)]
END=37.05
keep=[];t=0
for s,e in CUTS:
  if s>t: keep.append((t,s))
  t=e
keep.append((t,END))
f=int(0.008*sr);out=[]
for s,e in keep:
  x=a[int(s*sr):int(e*sr)].copy(); r=np.linspace(0,1,f); x[:f]*=r; x[-f:]*=r[::-1]; out.append(x)
y=np.concatenate(out); sf.write("glos_ciety.wav",y,sr)
json.dump(keep,open("keep.json","w"))
def m(t):  # map original time -> new
  n=0
  for s,e in keep:
    if t<s: return n
    if t<=e: return n+t-s
    n+=e-s
  return n
json.dump({"keep":keep},open("keep.json","w"))
print(len(y)/sr)
