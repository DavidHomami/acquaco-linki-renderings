# link.py MODEL : from the productUpdate result, build variant->media bulk input
import json,sys;from lib import *
m=sys.argv[1];P=json.load(open('products.json'))[m];d=result(P['id'],'productUpdate')
rev={f'{P["title"]} - {v}':m+k for k,v in SUF.items()}
v=[{'id':P['variants'][rev[x['alt']]],'mediaId':x['id']} for x in d['productUpdate']['product']['media']['nodes'] if x['alt'] in rev and rev[x['alt']] in P['variants']]
print(json.dumps({'p':P['id'],'v':v}))
