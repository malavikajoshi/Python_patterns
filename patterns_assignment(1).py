n=5
for i in range(1,n+1):
    for j in range(i):  
        print(j+1,end=' ')
    print()

# 1.floyd's triangle
n=5
m=1
for i in range(1,n+1):
    for j in range(0,i):
        print(m,end=' ')
        m+=1
    print()

# 101
# n=int(input("enter a number:"))
n=5
for i in range(n+1,1,-1):
    for j in range(1,i):
        print(j,end=" ")
    print()


# 102
# n=int(input())
for i in range(n+1,1,-1):
    for j in range(i-1):
        print(n-(i-2), end=" ")
    print()


# 100
# n=int(input())
for i in range(0,n+1):
    for j in range(i):
        print(j+1,end=' ')
    print(1)

# 103
# n=int(input())
for i  in range(n,0,-1):
    for j in range(i):
        print(i,end=" ")
    print()

# 104
# n=int(input())
for i  in range(n,0,-1):
    for j in range(i):
        print(n-j,end=" ")
    print()

# 105
# n=int(input())
for i in range(1,n+1):
    for j in range(i):
        print(n-j,end=" ")
    print()

# n=int(input())
for i in range(n,0,-1):
    print(" "*(n-i), end=" ")
    for j in range(1,i):
        print(n-i,end=" ")
    print()

# n=int(input())
for i in range(1,n+1):
    print("  "*i, end=" ")
    for j in range(n,i-1,-1):
        print(i,end=" ")
    print(" ")

# n=int(input())
for i in range(1,n+1):
    print("  "*i, end=" ")
    for j in range(1,n-(i-(n-3))):
    # for j in range(1,n-i):
        print(j,end=" ")
    print()

# 108,110
# n=int(input())
for i in range(1,n+1):
    print("  "*i, end=" ")
    for j in range(i,n+1):
        print(j,end=" ")
    print()

n=5
for i in range(1,n+1):
    print("  "*(n-i),end=" ")
    for j in range(1,i+1):
        print(j,end=" ")
    print()


n=5
for i in range(1,n+1):
    print("  "*(i-1),end=" ")
    for j in range(1,n+1):
        if j==i or j>i:
            print(j,end=" ")
    print()


# 108
n=5
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

n=5 
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(n-(i-1),end=" ")
    print()

# 111
n=5
for i in range(n,0,-1):
    for j in range(n,n-i,-1):
        print(j,end=" ")
    print()

# 110 and 118
n=5
for i in range(n,0,-1):
    print("  "*(n-i),end=" ")
    for j in range(i):
        print(i,end=" ")
    print()

n=5
for i in range(n,0,-1):
    print((n-i)*" ",end=" ")
    for j in range(i):
        print(i,end=" ")
    print()

#117
n=5
for i in range(n,0,-1):
    print("  "*(n-(n-i)),end=" ")
    for j in range(n,i-1,-1):
        print(i,end=" ")
    print()


#119
n=5
for i in range(1,n+1):
    print("  "*(n-i),end="  ")
    for j in range(1,i+1):
        print(j,end="   ")
    print()

# 120
n=5
for i in range(1,n+1):
    print("  "*(n-i),end="  ")
    for j in range(1,i+1):
        print(i,end="   ")
    print()


