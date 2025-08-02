
pia = 0
sign = 1
denom = 1
# 进行迭代计算
for i in range(10000000):
    pia += sign / denom
    sign = -sign
    denom += 2
pi = pia * 4
print('pi = %.5f' % pi)

a, b, c = 0, 0, 0

for i in range(1, 1000):
    for j in range(i + 1, 1000 - i):
        k = 1000 - i - j
        if i ** 2 + j ** 2 == k ** 2 and k > j:
            a, b, c = i, j, k

print(a, b, c)