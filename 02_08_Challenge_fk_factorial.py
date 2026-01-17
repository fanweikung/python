def factorial(num):
    ## Using for loop
    # prod = 1
    # if type(num) == int:
    #     if num >= 0:
    #         for i in range(1, num+1):
    #             prod *= i
    #         return prod

    # Using recursion
     if type(num) == int:
        if num >= 0:
            if num == 1:
                return 1
            if num == 0:
                return 1
            else:
                return num*factorial(num-1)
num = 5
print(factorial(num))