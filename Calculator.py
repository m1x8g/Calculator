import tkinter as tk

#Create the main window
root = tk.Tk()

#Window size
root.geometry("400x500")

#Set window title
root.title("YO yoyo ")

num = 0

# label
label=tk.Label(root,text=num)
label.place(x=200,y=50)

def round_num(number):
    if number == round(number):
        return int(number)
    return number

# buttons
def update(number, operator):
    global num
    if operator== "+":
        num +=number
    if operator=="-":
        num -=number
    if operator== "*":
        num=num * number  
        num=round_num(num)
    if operator== "half":
        num=num / number
        num=round_num(num)
    if operator== "square" or operator=="squareroot":
        num=num ** number
        num=round_num(num)   
    if operator== "reset":
        num=0

    label.config(text=num)

button_add = tk.Button(root, text="+", command=lambda: update(1,"+"))
button_add.place(x=100,y=100)

button_minus = tk.Button(root, text="-", command=lambda: update(1,"-"))
button_minus.place(x=300,y=100)

button_double = tk.Button(root, text="X", command=lambda: update(2,"*"))
button_double.place(x=100,y=300)

button_reset = tk.Button(root, text="C", command=lambda: update(0,"reset"))
button_reset.place(x=200,y=100)

button_half = tk.Button(root, text="/", command=lambda: update(2,"half"))
button_half.place(x=100,y=400)

button_square = tk.Button(root, text="x^2", command=lambda: update(2,"square"))
button_square.place(x=300,y=300)

button_root = tk.Button(root, text="Squareroot it!", command=lambda: update(0.5,"squareroot"))
button_root.place(x=300,y=400)

# Start the GUI event loop
root.mainloop()