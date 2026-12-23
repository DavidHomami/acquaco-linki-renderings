import json,os,subprocess,concurrent.futures as cf
B='https://cdn.shopify.com/s/files/1/0069/0575/7761/files/'
L335={'PGS':'168605bd-31f5-4de5-b634-2a15368ce298','PGL':'2e71427a-7cdc-46b9-8176-5c181afa27b1','MKS':'b437e63e-af8f-4bef-83db-ec160cbaf7cd','MKL':'299c398e-217c-45de-8b45-4ec02a70b197','LGS':'294140c0-b0f8-4e83-acf1-8e99eb0c6d05','LGL':'19383ded-9165-4103-9571-81282aa3cf05','L':'4574ed50-c816-48f2-9328-1ee36790dd4c','GDS':'dc291e7b-e947-4a10-affa-50931c40befe','GDL':'4e89f17a-b38d-4082-b910-41eefe34a05b','BKS':'fa46ffd9-c773-4955-a794-880f3587726a','BKL':'6986c667-d7a1-4c05-8d69-362ca05c7616'}
M=['DEC020','LOP340','LOP335','LOP334','DEC335','DEC003','DEC334','DEC002','DEC336','DEC015','DEC013','DEC113','DEC001','DEC106','DEC108','DEC102','DEC101','DEC061','ARW355','ARW356']
U={}
for m in M:
    for f in sorted(os.listdir(m)):
        if not f.endswith('.jpg'):continue
        s=f[:-4]; suf=s[len(m):]
        U[s]=B+(f"{s}_{L335[suf]}.jpg" if m=='LOP335' and suf in L335 else f)
def chk(s):
    m=next(x for x in M if s.startswith(x))
    o=subprocess.run(['curl','-sI',U[s]],capture_output=True,text=True).stdout.lower()
    st=o.split()[1] if o else '?'
    cl=[l.split(':')[1].strip() for l in o.splitlines() if l.startswith('content-length')]
    return s,st,cl[0] if cl else None,str(os.path.getsize(f'{m}/{s}.jpg'))
with cf.ThreadPoolExecutor(16) as ex: R=list(ex.map(chk,U))
bad=[r for r in R if r[1]!='200' or r[2]!=r[3]]
print(len(U),'bad',bad[:10],len(bad))
json.dump(U,open('roll_urls.json','w'),indent=0)
