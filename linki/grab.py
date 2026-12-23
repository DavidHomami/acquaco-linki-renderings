import json,re,shutil,os,sys
# map Drive blob files to titles from transcript; copy into linki/<MODEL>/<title>
L=open('/root/.claude/projects/-home-user/2a139cbd-0445-5ae3-b756-e3d7cba427e2.jsonl')
n=0
for l in L:
    if 'mcp-Google_Drive-blob' not in l:continue
    for blob,title in re.findall(r'(/root/\.claude/projects/[^"\]\s]*mcp-Google_Drive-blob-[\w-]+\.jpg).{0,400}?\\"title\\":\\"([^\\"]+)\\"',l):
        m=re.match(r'([A-Z]+\d+)',title)
        if not m or not os.path.exists(blob):continue
        d=m.group(1);os.makedirs(d,exist_ok=True)
        if not os.path.exists(f'{d}/{title}'):shutil.copy(blob,f'{d}/{title}');n+=1
print('copied',n)
