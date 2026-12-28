# Daily progress: broken-image scope (Dec 20 baseline, broken_models.json) vs images now on S3 final/. Prints no secrets.
import json,boto3,collections,datetime
b=json.load(open('broken_models.json'))
s=boto3.client('s3',region_name='us-west-2')
objs=[]
for p in s.get_paginator('list_objects_v2').paginate(Bucket='acquaco-linki-final-images-2026',Prefix='final/'):
  objs+=p.get('Contents',[])
skus={o['Key'].split('/')[-1][:-4] for o in objs}
held=set('DEC337 DEC351 DEC302 DEC303 DEC404 DEC412 DEC202 DEC333 DEC357 LOP341 LOP351 LOP352 LOP353 LOP361 LOP381 LOP382 LOP391 LOP393 LOP401 LOP402 LOP403 IOO272 IOO271 TEK072 DEC201 PUR230 IOI271 ARW103'.split())
tot=done=remh=0; full=part=none=0; rem=collections.Counter()
for m,v in b.items():
  d=set(v['kids_dead']); n=len(d&skus); tot+=len(d); done+=n
  if not d: continue
  full+= n==len(d); part+= 0<n<len(d); none+= n==0
  for k in d-skus:
    if m in held: remh+=1
    else: rem[m[:3]]+=1
now=datetime.datetime.now(datetime.timezone.utc)
last7=sum(1 for o in objs if (now-o['LastModified']).days<7)
print(f"Parents in scope: {len(b)} | fully fixed {full}, partly {part}, not started {none}")
print(f"Child images: {done}/{tot} fixed ({100*done/tot:.0f}%), {tot-done} left ({remh} held for David)")
print(f"Uploaded last 7 days: {last7} (~{last7/7:.0f}/day)")
print("Left by series:", ", ".join(f"{k} {v}" for k,v in rem.most_common()))
