#Task1

def harmonic_number():
    ans=0
    for number in range(1, 10001):
        if number % 2 == 1:
            ans += 1 / number
        else:
            ans -= 1 / number

    return ans
print(harmonic_number())
#task2
def pa(num):
    og = num
    rev=0
    rem=abs(og)
    while rem !=0:
        rev = rev*10 + rem%10
        rem = rem//10
    return rev==og
print(pa(int(input())))

#TRSK3
def isprime(n):
    if n==2 or n==3 or n==5 or n==7:
        return True
    elif n%2==0 or n%3==0 or n%5==0:
        return False
    elif n !=1:
        return True
    else:
        return False
for i in range(10000,100000):
    if isprime(i):

        print("Smallestt 5 dig",i)
        break
def sqr2():
    ans=0
    for i in range(1000):
        ans = ans/
