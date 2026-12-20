import glob,re
t,=glob.glob('/input/*')
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(t).read()))),file=open('/output'+t[6:-2]+'out','w'))