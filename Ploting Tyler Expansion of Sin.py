import numpy as np
import matplotlib.pyplot as plt
import math



students = []


num_students = int(input("How many students? "))


for i in range(num_students):
    name = input("Enter the student’s name: ")
    score = input("Enter the student’s score: ")
    students.append((name, score))


print("Score Report:")
for name, score in students:
    print(f"{name} {score}")




def taylor_sine(x):
    return x - x**3/math.factorial(3) + x**5/math.factorial(5) - x**7/math.factorial(7)

x = np.linspace(0, np.pi/2, 100)
taylor_values = taylor_sine(x)
sine_values = np.sin(x)

plt.plot(x, sine_values,label='sinx',linestyle='--', color='blue')
plt.plot(x, taylor_values, label='Taylor', linestyle=':', color='black')
plt.title('Comparison of si and  7th degree Taylor expansion')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.show()

