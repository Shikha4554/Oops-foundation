#sum of two numbers
add=lambda a,b:a+b
print(add(10,20))
#square of a numbet
square=lambda a:a**2
print(square(5))
#reverse of a number
rev=lambda a:int(str(a)[::-1])
print(rev(4566))
#is_odd
odd=lambda a:'odd' if a%2==1 else 'even'
print(odd(56))
#is_even
even=lambda a:'even' if a%2==0 else 'odd'
print(even(5))
#check user is eligible for vote or not
eligible_user=lambda age:'eligible for vote' if age>=18 else 'not eligible for vote'
print(eligible_user(34))

is_palindrome=lambda n:"plaindrome" if (str(n)[::-1])==str(n) else 'Not palindrome'
print(is_palindrome(666))

#filter all the palindrome number from the given list
l1=[2.3,404,500,202]
for i in l1:
    if is_palindrome(i)=='plaindrome':
        print(i)
        
#Find the greatest no b/w two number
is_greatest=lambda a,b:a if a>b else b
print(is_greatest(2,3))

#lambda args:TSB if cond1 else TSB if cond2 else.............

is_greatest=lambda a,b:a if a>b else b if b>a else "Both are equal"
print(is_greatest(3,3))

#Check the number is divisibility by 5 only if the number is even

is_divisible=lambda n:'Divisible by 5 even nymber' if n%2==0 and n%5==0 else "Not even number"
print(is_divisible(55))
print(is_divisible(10))

#number is positive, neagative and zero
check_number=lambda n:'positive' if n>0 else 'negative' if n<0 else "Zero"
print(check_number(3))
print(check_number(0))
print(check_number(-9))