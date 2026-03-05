#recursion means function inside same function
#factorial of n = (n-1) x (n-2) x (n-3)
#factorial of 5 = 5 x 4 x 3 x 2 x 1
def factorial(n):
    if(n==0 or n==1):
      return 1
    else:
      return n * factorial(n-1)
    # retrun 5 * factorial(4)  [factorial of 4 = 4*factorial(3)] [factorial of 3 = 3*factorial(2)]
      
    print(factorial(4))
