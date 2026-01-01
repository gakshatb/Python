t = int(input("Enter the number of test runs: "))
if t in range(1, 101):
    for i in range(t):
        n = int(input("Enter the square size: "))
        if n in range(101):
            print("Square size", n)
            for j in range(n):
                if j == 0 or j == n - 1:
                    print('*' * n)
                else:
                    if n % 2 == 0:
                        print('*' * n)
                    else:
                        print('*' + ' ' * (n - 2) + '*')
