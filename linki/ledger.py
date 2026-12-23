import csv,os,datetime
F='/home/user/linki_ledger.csv'
def add(model,sku,status,note=''):
    new=not os.path.exists(F)
    with open(F,'a',newline='') as f:
        w=csv.writer(f)
        if new:w.writerow(['time_utc','model','sku','status','note'])
        w.writerow([datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M'),model,sku,status,note])
if __name__=='__main__':
    import sys,json
    m=sys.argv[1]
    for s in json.load(open(f'{m}/finishes.json')):add(m,s,'LIVE_VERIFIED','shopify-only; product linki')
