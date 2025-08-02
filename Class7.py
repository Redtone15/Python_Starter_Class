from random import randint
def removeEven(L):
    for i in range(len(L)-1,-1,-1):
        if L[i] % 2 == 0:
            del L[i]



def removeDups(L):
    for index in range(len(L)-1,0,-1):
        if L[index]==L[index-1]:
            del L[index]

def invert(L):
    for i in range(len(L)-1,-1,-1):
        L1=[]
        for i in range(len(L)-1,-1,-1):
            L1.append(L[i])
        for i in range(len(L)):
            L[i]=L1[i]

def reverse3(L):
    for i in range(len(L)//2):
        j = len(L)-1-i
        L[i],L[j] = L[j],L[i]


L = [randint(1,10) for i in range(10)]
removeEven(L)
print(L)
invert(L)
print(L)
invert(L)
print(L)

