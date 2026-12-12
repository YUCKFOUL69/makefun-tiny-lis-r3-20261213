import bisect,glob
q,=glob.glob('/input/*');p=open('/out'+q[3:-2]+'out','w').write
for s in open(q).readlines()[2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect.bisect(t,x-1);t[i:i+1]=x,
 p(f'{len(t)}\n')