# Make a fresh presigned POST (final/ only, jpeg, 20KB-10MB) from the env AWS key; writes ../aws/post4.json. Prints no secrets.
import boto3,json
from botocore.config import Config
s=boto3.client('s3',region_name='us-west-2',config=Config(signature_version='s3v4'))
p=s.generate_presigned_post('acquaco-linki-final-images-2026','final/${filename}',
  Fields={'Content-Type':'image/jpeg'},
  Conditions=[['starts-with','$key','final/'],{'Content-Type':'image/jpeg'},['content-length-range',20000,10000000]],
  ExpiresIn=43200)
p['url']='https://acquaco-linki-final-images-2026.s3.us-west-2.amazonaws.com/'
json.dump(p,open('../aws/post4.json','w'))
print('post4 refreshed; fields:',sorted(p['fields']))
