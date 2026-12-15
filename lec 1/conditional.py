def turn_into_num(user_text):
    if "." in user_text:
        return float(user_text)
    else:
        return int(user_text)
print("Welcome to my Calculator")
first_text = float(input("What's your first number? "))
second_text = float(input ("What's your second number? "))
x = turn_into_num(first_text)
y = turn_into_num(second_text)
# print(")
n = int(input("choose an operation:\nADD 1\nSUB 2\nMUL 3\nDIV 4\nREM 5\n"))
match n:
    case 1:
        print("Your ans is:",+(x+y))
    case 2:
        print("Your ans is:",+(x-y))
    case 3:
        print("Your ans is:",+(x*y))
    case 4:
        if y == 0:
            print("You cannot divide with zero")
        else:
            print("Your ans is:",+(x/y))
    case 5:
        if y == 0:
            print("You cannot find remainder with zero")
        else:
            print("Your ans is:",+(x%y))
    case _:
        print("Invalid input,plz recheck your option")
    #day 2 program
    