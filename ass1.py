#create a class name school
#prop1-school name
# prop2=address
# prop3-principle
#s1,s2,s3 obj-3
#Access and modify this object properties
class school:
    s_name='JVM International School'
    s_address='Noida'
    s_priciple='MR. KP Vadia'

s1=school()
s2=school()
s3=school()

#Access The property using class and object
print(school.s_name,school.s_address,school.s_priciple, sep='\n')
print('*'*25)
print(s1.s_name,s2.s_address,s3.s_priciple,sep='\n')
print('*'*25)
#Modifying the properties using class and object
school.s_priciple='Mrs. Sunita Khanna'
s1.s_address='New Delhi'
s2.s_name='JVM Public School'
s3.s_priciple='Ms. Priya Varma'
print(school.s_name,school.s_address,school.s_priciple, sep='\n')
print('*'*25)
print(s1.s_name,s1.s_address,s1.s_priciple,sep='\n')
print('*'*25)
print(s2.s_name,s2.s_address,s2.s_priciple,sep='\n')
print('*'*25)
print(s3.s_name,s3.s_address,s3.s_priciple,sep='\n')
print('*'*25)
#creating properties for objects
s1.sname='Ron'
s1.addr='Gkp'
s1.pno='244394309'
print(s1.sname,s1.addr,s1.pno,sep='\n')
print('*'*25)
s2.sname='Hina'
s2.addr='Bihar'
s2.pno='24894309'
print(s2.sname,s2.addr,s2.pno,sep='\n')
s3.sname='Lina'
s3.addr='Mumbai'
s3.pno='244394566'
print('*'*25)
print(s3.sname,s3.addr,s3.pno,sep='\n')