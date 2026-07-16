# Function factorial calculate karega recursion ka use karke
def factorial(n):

    # Agar number 0 ya 1 hai to factorial 1 hota hai
    if n == 0 or n == 1:
        return 1

    # Function khud ko dubara call karega jab tak n 1 na ho jaye
    return n * factorial(n - 1)


# User se input lena
num = int(input("Enter a number: "))

# Function ko call karke result store karna
result = factorial(num)

# Final answer print karna
print("Factorial of", num, "is:", result)