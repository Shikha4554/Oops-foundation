# l1=[1,2,3,4]
# iter_obj=iter(l1)
# print(next(iter_obj))
# print(next(iter_obj))
# print(next(iter_obj))
# print(next(iter_obj))
# print(next(iter_obj))

def MyLoop(data):
    iter_obj=iter(data)
    while True:
        try:
            print(next(iter_obj))
        except StopIteration:
            break

MyLoop([10,20,34,56,78,90])
MyLoop({67,10,20,34})

#Generator
def gen_func():
    yield "dsjndj"
    yield "lfffgjm"
    yield "jmmbmmbmm"

iter_obj=gen_func()
for i in iter_obj:
    print(i)


#Create a generator function to print n natural palindrome numbers
#decrease space consuptions
def print_palin(n):
    for i in range(1,n+1):
        if str(i)==str(i)[::-1]:
            yield i

iter_obj=print_palin(23)
for i in iter_obj:
    print(i)

def fibo(n):
    n1=0
    n2=1
    for i in range(1,n+1):
        n3=n1+n2
        yield n1
        n1=n2
        n2=n3
for i in fibo(7):
    print(i)


def infinite():
    i=0
    while True:
        yield(i)
        i+=1
num=infinite()
print(next(num))
print(next(num))
print(next(num))
print(next(num))

while i in num:
    print(i)
    if i==8:
        break
print('='*30)
print(next(num))
print(next(num))
