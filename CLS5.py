def f(x):
     y= x*x +1
     return y
def factorial(x):
     y= x*(x+1)
     return y
print(factorial(5))
print(factorial(5))

def num(e):
     while True:

          dig_sum = 0
          og = e
          while e> 0:
               dig_sum += e % 10
               e //= 10
          print(f"The sum of the digits of {og} is {dig_sum}")
          break
num(10)
def leftnum(num2):
     while num2 >=10:
          num2 //=10
     return num2
def isGoldbach(num):
     
