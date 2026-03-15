
l1=[1,2,3,4]
l2=[2,3,4]

#use_defined function
def mul_10(n):
    return n*10
#Anonymous function
pro_10=lambda NUM:NUM*10

var=map(pro_10,l2)
print(list(var))

#find length of element in given list using lembda
l3=['python','java','perl','ruby','C','C++']
var=map(lambda v:len(v),l3)
print(tuple(var))
#using inbuild
l3=['python','java','perl','ruby','C','C++']
var=map(len,l3)
print(tuple(var))

#Print the length of word in given list
l1="This is a string"
var=map(len, l1.split())
print(list(var))

l2=[2,4,5,0]
def fact(n):
    f=1
    for i in range(1,n+1):
        f*=i
    return f
var=map(fact,l2)
print(list(var))
