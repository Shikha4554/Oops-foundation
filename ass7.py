str1='He is gay'.split()#[he,is,gay]
max1=str1[0]#he
for i in str1:
    if len(i)>len(max1):
        max1=i
print(max1)

#
