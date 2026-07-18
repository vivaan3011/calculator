# 1) Define a function `add(P, Q)` that returns the sum of two numbers (P + Q).

# 2) Define a function `subtract(P, Q)` that returns the difference of two numbers (P - Q).

# 3) Define a function `multiply(P, Q)` that returns the product of two numbers (P * Q).

# 4) Define a function `divide(P, Q)` that returns the division result of two numbers (P / Q).

# 5) Display a menu to the user showing the available operations:
#    a) Add
#    b) Subtract
#    c) Multiply
#    d) Divide

# 6) Take the user's choice as input and store it in `choice`.

# 7) Take two integer inputs from the user:
#    a) Store the first number in `num_1`
#    b) Store the second number in `num_2`

# 8) Use conditional statements to perform the chosen operation:
#    a) If `choice` is 'a', call `add(num_1, num_2)` and print the result.
#    b) Else if `choice` is 'b', call `subtract(num_1, num_2)` and print the result.
#    c) Else if `choice` is 'c', call `multiply(num_1, num_2)` and print the result.
#    d) Else if `choice` is 'd', call `divide(num_1, num_2)` and print the result.

# 9) If the user enters anything other than a/b/c/d, print an invalid input message.

def add(P,Q):
    return P+Q
def subtract(P,Q):
    return P-Q
def multiply (P,Q):
    return P*Q
def divide (P,Q):
    return P/Q
print("chose from the below operations:")
print("a. addition")
print("b. subtract")
print("c. multiply")
print("d. divide")
choice=input("enter your choice: ")
num1=int(input("enter first number: "))
num2=int(input("enter second number: "))
if choice=="a":
    res=add(num1,num2)
    print("sun of given numbers:",res)
elif choice == "b":
    res=subtract(num1,num2)
    print("difference of given numbers:",res)
elif choice == "c":
    res=multiply(num1,num2)
    print("product of given numbers:",res)
elif choice == "d":
    res=divide(num1,num2)
    print("quotient of given numbers:",res)
else:
    print("invalid choice")

