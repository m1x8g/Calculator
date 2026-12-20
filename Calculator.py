import tkinter as tk

#Create the main window
window = tk.Tk()

#colors
bg="#1E2022"
nk="#363A3F"
fk="#52575D"
reset="#E63946"
equals="#FF6B00"
Text="#F8F9FA"

#Window size
window.geometry("410x500")

#Set window title
window.title("Calculator")

#Window background
window.configure(bg=bg)

total_output=""
latest=""
operators=["+","-","*","/"]

# label
label=tk.Label(window,text=total_output ,width=14, bg=bg, fg=Text,font=("Arial", 20))
label.place(x=170,y=15)

# Rounding numbers
def round_num(number):
    if number == round(number):
        return int(number)
    return number

# Updating
def update(number):
        global total_output
        global latest
        global last

        if number == "reset":
            total_output = ""
            latest = ""
            label.config(text=total_output)
            return

        if number == "equals":
            latest = number
            return

        if number in operators:
            if latest not in operators and latest != "equals" and len(total_output)<15:
                total_output += number
                latest = number
        else:
            if latest == "equals":
                total_output = ""
            elif latest == "^2":
                return
            elif latest == "^0.5":
                return
            elif len(total_output)<15:
                total_output += number

        label.config(text=total_output)

        latest=number

# Actual calculations
def calculate():
    global latest

    expression = total_output

    if not expression:
        return

    # Add spaces for the split
    expression = expression.replace("^2", " ^2 ")
    expression = expression.replace("^0.5", " ^0.5 ")

    for op in operators:
        expression = expression.replace(op, f" {op} ")

    # Split
    x = expression.split()

    # turning numbers strings into int
    for index, num in enumerate(x):
        if num not in operators and num not in ["^2", "^0.5"]:
            x[index] = int(num)

    # Calculate individual operations
    def calc(operator):
        # First number, operator and second number locations:
        operator_pos=x.index(operator)
        left_num=operator_pos-1
        right_num=operator_pos+1

        #check for bugs
        if left_num < 0:
            label.config(text="Invalid")
            return False
        if operator not in ["^2", "^0.5"] and right_num >= len(x):
            label.config(text="Invalid")
            return False
        
        # check ^2
        if operator == "^2":
            x[operator_pos] = x[left_num] ** 2
            x.pop(left_num)

        # check ^0.5
        elif operator == "^0.5":
            x[operator_pos] = x[left_num] ** 0.5
            x.pop(left_num)

        # operators
        else:
            if operator == "+": 
                    result = x[left_num] + x[right_num]
            elif operator == "-":
                result = x[left_num] - x[right_num]
            elif operator == "*":
                result = x[left_num] * x[right_num]
            elif operator == "/":
                if x[right_num] == 0:
                    label.config(text="Invalid")
                    return False
                result = x[left_num] / x[right_num]

            x[operator_pos] = result
            x.pop(right_num)
            x.pop(left_num)
        return True

    # ^2 and ^0.5
    while "^2" in x or "^0.5" in x:
        if "^2" in x and "^0.5" in x:
            if x.index("^2") < x.index("^0.5"):
                if calc("^2") == False:
                    return
            else:
                if calc("^0.5") == False:
                    return
        elif "^2" in x:
            if calc("^2") == False:
                return
        else:
            if calc("^0.5") == False:
                return

    # Multiplication and division
    while "*" in x or "/" in x:
        if "*" in x and "/" in x:
            if x.index("*") < x.index("/"):
                if calc("*") == False:
                    return
            else:
                if calc("/") == False:
                    return
        elif "*" in x:
            if calc("*") == False:
                return
        else:
            if calc("/") == False:
                return

    # Add and minus
    while "+" in x or "-" in x:
        if "+" in x and "-" in x:
            if x.index("+") < x.index("-"):
                if calc("+") == False:
                    return
            else:
                if calc("-") == False:
                    return
        elif "+" in x:
            if calc("+") == False:
                return
        else:
            if calc("-") == False:
                return

    # Check if its a desimal and display answer
    answer = round_num(x[0])
    label.config(text=answer)

    latest = "equals"


#Number buttons
button1 = tk.Button(window, text="1", command=lambda: update("1"),height=3 ,width=7, bg=nk, fg=Text,font=("Arial", 10))
button1.grid(row=2,column=1, padx=8, pady=6,sticky="nsew")

button2 = tk.Button(window, text="2", command=lambda: update("2"),height=3 ,width=7, bg=nk, fg=Text,font=("Arial", 10))
button2.grid(row=2,column=2, padx=8, pady=6,sticky="nsew")

button3 = tk.Button(window, text="3", command=lambda: update("3"),height=3 ,width=7, bg=nk, fg=Text,font=("Arial", 10))
button3.grid(row=2,column=3, padx=8, pady=6,sticky="nsew")

button4 = tk.Button(window, text="4", command=lambda: update("4"),height=3 ,width=7, bg=nk, fg=Text,font=("Arial", 10))
button4.grid(row=3,column=1, padx=8, pady=6,sticky="nsew")

button5 = tk.Button(window, text="5", command=lambda: update("5"),height=3 ,width=7, bg=nk, fg=Text,font=("Arial", 10))
button5.grid(row=3,column=2, padx=8, pady=6,sticky="nsew")

button6 = tk.Button(window, text="6", command=lambda: update("6"),height=3 ,width=7, bg=nk, fg=Text,font=("Arial", 10))
button6.grid(row=3,column=3, padx=8, pady=6,sticky="nsew")

button7 = tk.Button(window, text="7", command=lambda: update("7"),height=3 ,width=7, bg=nk, fg=Text,font=("Arial", 10))
button7.grid(row=4,column=1, padx=8, pady=6,sticky="nsew")

button8 = tk.Button(window, text="8", command=lambda: update("8"),height=3 ,width=7, bg=nk, fg=Text,font=("Arial", 10))
button8.grid(row=4,column=2, padx=8, pady=6,sticky="nsew")

button9 = tk.Button(window, text="9", command=lambda: update("9"),height=3 ,width=7, bg=nk, fg=Text,font=("Arial", 10))
button9.grid(row=4,column=3, padx=8, pady=6,sticky="nsew")

button0 = tk.Button(window, text="0", command=lambda: update("0"),height=3 ,width=7, bg=nk, fg=Text,font=("Arial", 10))
button0.grid(row=5,column=2, padx=8, pady=6,sticky="nsew")


# Operative buttons
button_add = tk.Button(window, text="+", command=lambda: update("+"),height=3 ,width=7, bg=fk, fg=Text,font=("Arial", 10))
button_add.grid(row=2,column=6, padx=8, pady=6,sticky="nsew")

button_minus = tk.Button(window, text="-", command=lambda: update("-"),height=3,width=7, bg=fk, fg=Text,font=("Arial", 10))
button_minus.grid(row=2,column=7, padx=8, pady=6,sticky="nsew")

button_double = tk.Button(window, text="*", command=lambda: update("*"),height=3 ,width=7, bg=fk, fg=Text,font=("Arial", 10))
button_double.grid(row=3,column=6, padx=8, pady=6,sticky="nsew")

button_half = tk.Button(window, text="/", command=lambda: update("/"),height=3 ,width=7, bg=fk, fg=Text,font=("Arial", 10))
button_half.grid(row=3,column=7, padx=8, pady=6,sticky="nsew")

button_square = tk.Button(window, text="x^2", command=lambda: update("^2"),height=3 ,width=7, bg=fk, fg=Text,font=("Arial", 10))
button_square.grid(row=4,column=6, padx=8, pady=6,sticky="nsew")

button_root = tk.Button(window, text="√", command=lambda: update("^0.5"),height=3 ,width=7, bg=fk, fg=Text,font=("Arial", 10))
button_root.grid(row=4,column=7, padx=8, pady=6,sticky="nsew")

button_reset = tk.Button(window, text="C", command=lambda: update("reset"),height=3 ,width=7, bg=reset, fg=Text,font=("Arial", 10))
button_reset.grid(row=1,column=1, padx=8, pady=6,sticky="nsew")

button_equals = tk.Button(window, text="=", command=calculate, height=3, width=7, bg=equals, fg=Text, font=("Arial", 10))
button_equals.grid(row=1,column=2, padx=8, pady=6,sticky="nsew")

# Start the GUI event loop
window.mainloop()