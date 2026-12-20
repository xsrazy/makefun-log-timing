import glob,re
p,=glob.glob('/input/*')
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(p).read()))),file=open('/output'+p[6:-2]+'out','w'))