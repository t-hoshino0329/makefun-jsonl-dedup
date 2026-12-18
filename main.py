import json,glob,os
p=glob.glob('/input/*.in')[0]
d={}
for l in open(p,'rb').read().decode().split('\n'):
 try:
  r=json.loads(l,parse_constant=int);i=r['id'];t=r['ts']
  if i>''and int==type(t)and t>d.get(i,[t-1])[0]:d[i]=t,i,r
 except:0
os.makedirs('/output',exist_ok=1)
open('/output'+p[6:-2]+'out','w',newline='').write(''.join(json.dumps(r,separators=(',',':'))+'\n'for*_,r in sorted(d.values())))
