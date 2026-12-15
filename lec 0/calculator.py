print("Welcome to Calculator")
name=input("What's your name? ").strip().title()
print ("Hello "+ name)
# choose = input("Wat clac you wanna perform?")
num1 = float(input("Enter the first num: "))
num2 = float(input("Enter the second num: "))
add=num1+num2
sub=num1-num2
mul=num1*num2
div=num1/num2
print(f"ADD: {add}\nSub: {sub}\nmul: {mul}\nDiv: {div:.2f}")