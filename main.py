import json,glob,os
p=glob.glob('/input/*.in')[0]
d={}
for l in open(p,'rb').read().decode().split('\n')[:-1]:
 try:
  r=json.loads(l,parse_constant=int);i=r['id'];t=r['ts']
  if str==type(i)and i and int==type(t)and(i not in d or t>d[i][0]):d[i]=t,i,r
 except:0
os.makedirs('/output',exist_ok=1)
open('/output/'+p[7:-3]+'.out','wb').write(b''.join(json.dumps(r,separators=(',',':')).encode()+b'\n'for t,i,r in sorted(d.values())))
