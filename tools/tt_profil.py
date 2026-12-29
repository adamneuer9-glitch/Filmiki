# Uzycie: python3 -I tools/tt_profil.py <katalog_tymczasowy> <nick> [nick...]
# Zapisuje zdjecie tylko z konta zweryfikowanego. Zdjec nie wrzucac do repo (jest publiczne).
import re,subprocess,time,json,sys
S=sys.argv.pop(1).rstrip('/')+'/'; UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
for k in sys.argv[1:]:
    r=subprocess.run(["curl","-s","-m","20","-A",UA,"-H","Accept-Language: pl","-o",S+k+".html","-w","%{http_code}","https://www.tiktok.com/embed/@"+k],capture_output=True,text=True).stdout
    h=open(S+k+".html",errors="ignore").read()
    g=lambda n:(re.search(r'"%s":("(?:[^"\\]|\\.)*"|[^,}]+)'%n,h) or [None,None])[1]
    v=g("verified"); fc=g("followerCount"); nn=g("nickname"); a=next((json.loads(x) for x in (g("avatarLarger"),g("avatarMedium"),g("avatarThumbUrl"),g("avatarThumb")) if x and x.startswith('"http')),None)
    c=""
    if v=="true" and a:
        host=a.split("/")[2]; c=host
        if host=="p16-common-sign.tiktokcdn-us.com": c+=" "+subprocess.run(["curl","-s","-m","20","-A",UA,"-o",S+k+".img","-w","%{http_code}",a],capture_output=True,text=True).stdout
    print(k,r,"verified",v,"obs",fc,nn,c,flush=True); time.sleep(28)
print("KONIEC")
