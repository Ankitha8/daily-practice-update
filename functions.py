def even(num):
    if num % 2 == 0:
        print(num,"even")
    else:
        print(num,"not even")

def odd(num):
    if num % 2 != 0:
        print(num,"odd")
    else:
        print(num,"not odd")

def prime(num):
    if num <= 1:
        print(num,"not prime")
        return
    for i in range(2,num):
        if num % i == 0:
            print(num,"not prime")
            return
    print(num,"prime")