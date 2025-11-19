def multiply_single_iteration(n, m):
    return n*m
def multiply_n_iterations(n,m):

    result = 0
    for i in range(n):
        result+=m
    return result

n = int(input("Enter value for n: "))
m = int(input("Enter value for m: "))
print("Multiplication using single iteration:", multiply_single_iteration(n,m)) 
print("Multiplication using n iterations:", multiply_n_iterations(n,m))
