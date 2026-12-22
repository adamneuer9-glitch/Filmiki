import glob,re,sys
d,n=sys.argv[1],int(sys.argv[2]); R=[]
for f in sorted(glob.glob(d+'/g*.txt')):
    k=0
    for l in open(f):
        m=re.search(r':\s*([0-3]{%d})\s*$'%n,l)
        if m: R.append((f[-7:-4],m.group(1))); k+=1
    if k!=30: print(f[-7:],k)
print("osoby",len(R))
G=sorted({g for g,_ in R}); o=[]
for i in range(n):
    c=[int(r[i]) for _,r in R]; N=len(c)
    per=[sum(1 for g,r in R if g==G_ and r[i]!='0') for G_ in G]
    o.append((sum(x==3 for x in c)/N*100,sum(x>=2 for x in c)/N*100,sum(x>0 for x in c)/N*100,i+1,per))
for s,l,w,i,p in sorted(o,key=lambda t:-(t[2]+2*t[1]+4*t[0])): print(f"{i:02d} koniec {w:4.0f}% lajk+ {l:4.0f}% wysyla {s:4.1f}%  {p}")
