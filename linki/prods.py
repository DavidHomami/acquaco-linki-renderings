# prods.py MARKER : merge a products query result into products.json  {MODEL:{id,handle,title,variants:{sku:vid},linked:[sku]}}
import json,sys,os;from lib import *
d=result(sys.argv[1],'variants');P=json.load(open('products.json')) if os.path.exists('products.json') else {}
for n in d['products']['nodes']:
    vs={v['sku']:v['id'] for v in n['variants']['nodes']};m=model(next(iter(vs)))
    P[m]={'id':n['id'],'handle':n['handle'],'title':n['title'],'variants':vs,'linked':[v['sku'] for v in n['variants']['nodes'] if v['media']['nodes']]}
json.dump(P,open('products.json','w'),indent=1);print({k:(len(v['variants']),len(v['linked'])) for k,v in P.items()})
