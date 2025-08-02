#CBCBA
import random as ran
#Code 1
a=int(input("First Quiz"))
b=int(input("Second Quiz"))
c=int(input("Third Quiz"))
print("Total:",a+b+c)
avg=(a+b+c)/3
print("Average: ",(a+b+c)/3)
if avg>90:
    print("A")
elif avg<90:
    print("B")
elif avg<80:
    print("C")
elif avg<70:
    print("D")
else:
    print("F")
#code 2
ans = ran.randint(0,1000)
rep=int(input("Make a guess: "))
T=0
while ans!=ans:
    if rep>ans:
        print("You guessed too high")
        T = T+1
    elif rep<ans:
        print("You guessed too low")
        T=T+1
    else:
        print("You guessed correctly")
        print(T)
#code 3

pies_ = int(input("how mauch money"))
pies = pies_//4
if pies<= 10:
    print(pies_//5)
elif pies>2:
    pies += pies//5
    print(pies)
    