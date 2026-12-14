import os;i,o=[os.environ.get('MAKEFUN_'+x+'_DIR','/'+x.lower())for x in('INPUT','OUTPUT')]
f=os.listdir(i)[0]
a=open(i+'/'+f).read().split()[1:];z=''
while a:
 r,c=map(int,a[:2]);a=a[2:];w=c+1;m='#'*w+'#'.join(a[:r])+'#'*w;a=a[r:]
 s={m.index('S')};v={*s};d=0;e=m.index('E')
 while s and e not in s:d+=1;s={p+n for p in s for n in(1,-1,w,-w)if m[p+n]!='#'}-v;v|=s
 z+=f'{d*(e in s)or-1}\n'
open(o+'/'+f[:-2]+'out','w').write(z)
