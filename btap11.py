#Đầu vào (Input): Nhận một số nguyên không âm n do người dùng nhập vào từ bàn phím.
#Đầu ra (Output): In giá trị Fibonacci vừa tính được ra màn hình.
def fibonacci(n):
    fib0= 0
    fib1= 1
    if n ==0:
        return 0
    elif n==1:
        return 1
    else:
        for i in range(2, n+1):
            fib_n= fib0 + fib1
            fib0= fib1
            fib1= fib_n
        return fib_n

n= int(input())
print(fibonacci(n))
