#Generator expression
n=int(input("En"))
pl1=[i for i in range(1,n+1) if str(i)==str(i)[::-1]]
print(pl1)
pl2=(i for i in range(1,n+1) if str(i)==str(i)[::-1])
print(pl2)

import sys
print(sys.getsizeof(pl1))
print(sys.getsizeof(pl2))