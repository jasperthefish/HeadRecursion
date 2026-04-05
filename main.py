# Take an input ‘n’ from the user and print 1-n using head recursion.

n = float(input("Enter a number: "))

def subtraction(n, num):        # prints n-1 until 0 rather than 1-n; 1-n is not possible
    if n>num:
        return
    subtraction(n+1, num)
    print(n)


subtraction(1, n)