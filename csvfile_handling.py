import csv
var=open('employee.csv','w')
obj=csv.writer(var)
head1=['Name',"Age","Sal"]
row1=['Suraj',"Noida",1000]
row3=['Nirja',"Delhi",1000]
row2=['Sanya',"Mumbai",1000]
obj.writerow(head1)
obj.writerows([row1,row2,row3])
var.close()

var1=open('employee.csv','a')
obj=csv.writer(var1)
row1=['Suraj',"Noida",1000]
row3=['Nirja',"Delhi",1000]
row2=['Sanya',"Mumbai",1000]
obj.writerows([row1,row2,row3])
var1.close()

var1=open('employee.csv','r')
obj=csv.reader(var1)
# print(list(obj))
l1=list(obj)
for i in l1:
    if i!=[]:
        print(i)
var1.close()