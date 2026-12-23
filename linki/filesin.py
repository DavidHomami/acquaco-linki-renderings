import json,sys
F=[]
for m in sys.argv[1:]:
    for x in json.load(open(f'{m}/media.json'))['m']:
        F.append({'originalSource':x['originalSource'],'contentType':'IMAGE','alt':x['alt'],'filename':x['originalSource'].rsplit('/',1)[1]})
print(json.dumps({'files':F}))
