#List comphrension
#create list of n natural numbers
n=int(input("Enter the number"))
l1=[i for i in range(1,n+1)]
print(l1)
#list of even natrual numbers
#list of palindrome numbers
l2=[i for i in range(1,n+1) if i%2==0]
print(l2)

l3=[i for i in range(1,n+1) if str(i)==str(i)[::-1]]
print(l3)

l4=[3,55,34,42,21]
l5=['even' if i%2==0 else 'odd' for i in l4]
print(l5)

s='cat'
l5=[]
j=0
for i in s:
    for j in range(len(s)):
        if len(s)<4:
            l5+=[(i,j)]
print(l5)

l6=[(i,j) for i in s for j in range(len(s)) ]
print(l6)

#Set comphrension

#Extract all the unique vowels present in the string
s='we are what we are'
unique_vowels={i for i in s if i in 'aeiouAEIOU'}
print(unique_vowels)


#Zip function:shortst iterable length is prority
l1=[1,2,3]
l2=[1.11,2.22,3.33,4.44]
s='abcdf'
var=zip(l1,s,l2)
print(list(var))
#Dictonery comphrension
#Create a dictonary where n natural numbers are the key and squire of the numbers are the values
l1=[1,2,3,4]
var1={i:i**2 for i in l1}
print(var1)
# 1:
s='we are what we are'
l1=s.split()
# d1={'we':2,'what':1,'are':2}
d2={i:l1.count(i) for i in l1}
print(d2)
# 2:
n=5
# d1={1:1,2:4,3:27,4:16,5:125}
d3={i:i**i for i in [i for i in range(1,n+1)]}
print(d3)

# 3
l1=[1,2,3,4,5]
l3=[]
l3={i:sum(range(1,i+1) )for i in l1}
print(l3)

l1=[1,2,3]
l2=['hii','hello','Bye']
d4=zip(l1,l2[::-1])
print(dict(d4))