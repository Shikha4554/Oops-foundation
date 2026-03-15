from functools import reduce

l1=[1,2,3,4,5]
out=120

def mul_val(a,b):
    return a*b
val=reduce(lambda a,b:a*b,l1)
print(val)

#Find the greatest value in the list
l1=[10,83,55,77,45]

val=reduce(lambda a,b:a if a>b else b, l1)
print(val)
#reduce with filter
l2=[1,2,3,"python",4,"sql",5]
def type_check(n):
        if type(n)==int:
            return True
        else: 
            False
val=reduce(lambda a,b:a+b,filter(type_check,l2) )
print(val)