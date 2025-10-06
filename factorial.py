def factorial(n):
    if n<0:
        print("Factorial is not defined for negative numbers")
    elif n==0 or n==1:
        return 1
    else:
        return n * factorial(n-1)
# Example usage
r=int(input("Enter a number to compute its factorial: "))
print("the factorial of",r,"is:",factorial(r))