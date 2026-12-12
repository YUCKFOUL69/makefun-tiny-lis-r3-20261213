import bisect,glob
f,=glob.glob('/input/*');w=open('/out'+f[3:-2]+'out','w').write
for s in open(f).readlines()[2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect.bisect(t,x-1);t[i:i+1]=x,
 w(f'{len(t)}\n')