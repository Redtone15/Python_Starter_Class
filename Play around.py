from matplotlib import pyplot as plt
import math

N= 63
x,dx = 0,0.1
X,Y,Z = [],[],[]
for i in range(N+1):
    X.append(x)
    Y.append(math.sin(x))
    Z.append(math.cos(x))
    x += dx

plt.plot(X,Y,'r')
plt.plot(X,Z,'g')
plt.xlabel('x')
plt.ylabel('sin cos')
plt.title('sin')
plt.show()

nr,nc = 5,5
V = []
for r in range(nr):
    row=[]
    for c in range(nc):
        row.append(r+c)
    V.append(row)
plt.pcolor(V)
plt.colorbar()
plt.show()