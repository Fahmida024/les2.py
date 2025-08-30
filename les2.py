def fibonacci(n):
    if n ==0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-2)+ fibonacci(n-1)



for i in range(9):
    print(fibonacci(i))

def factorial(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return n* factorial(n-1)
    
print (factorial(5))



def add(n):
    if n ==0:
        return 0
    elif n ==1:
        return 1
    else:
        return n+ add (n-1)
    
print(add(5))


def power(n,up):
    if up ==0:
        return 1
    elif up==1:
        return 1
    else:
        return (n) 