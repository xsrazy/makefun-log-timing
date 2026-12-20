import glob,re
r,=glob.glob('/input/*')
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(r).read()))),file=open('/output'+r[6:-2]+'out','w'))