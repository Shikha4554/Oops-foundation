l1=[1,2,'hii',3,4]
def type_check(n):
        if type(n)==int:
            return True
        else: 
            False

var=filter(type_check,l1)
print(list(var))

l2=[1,2,'hii',3,4]
def check_odd(a):
    if type(a)==int:
        if a%2==1:
            return True
        else:
            return False
# #filter the odd Values
var1=filter(check_odd,l2)
print(list(var1))
# #filter the palindrome numbers
l3=[22,33,4,5,123,234]
var=filter(lambda a:True if str(a)[::-1]==str(a) else False,l3)
print(list(var))
# #filter the prime numbers
l4=[2,3,5,4,6,11,222]
# def prime(n):
#      c=0
#      for i in range(1, n+1):
#           if n%i==0:
#                c+=1
#      if c==2:
#           return True
#      else:
#           return False

def is_prime(n):
     for i in range(2,n):
          if n%i==0:
               return False
     return True
     
var=filter(is_prime,l4)
print(list(var))

l5=['hii',False,5,2+3j,3,4]
#output:[120, 6, 24]
def fact(n):
    f=1
    for i in range(1,n+1):
        f*=i
    return f
     
val=map(fact,filter(type_check,l5))
print(list(val))

l6=[56,2.3,'python',91,345,5+6j,8]
#output:[11, 10, 12, 8]
#return sum([int(i) fo i in list(str(num))]) #lsit comphrension
def sod(n):
     s=0
     while n>0:
        q=n%10
        s+=q
        n//=10
     return s
val=map(sod,filter(type_check,l6))
print(list(val))