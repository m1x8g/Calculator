import tkinter as tk

#Create the main window
root = tk.Tk()

#Window size
root.geometry("550x650")

#Set window title
root.title("YO yoyo ")

num = 0

# label
label=tk.Label(root,text=num)
label.place(x=250,y=300)

# buttons
def update(number, operator):
    global num
    if operator== "+":
        num +=number
    if operator=="-":
        num -=number
    if operator== "*":
        num=num * number  
    if operator== "reset":
        num=0

    label.config(text=num)

button = tk.Button(root, text="Add 1", command=lambda: update(1,"+"))
button.place(x=100,y=100)

button2 = tk.Button(root, text="Add 2", command=lambda: update(2,"+"))
button2.place(x=400,y=100)

button3 = tk.Button(root, text="Minus 1", command=lambda: update(1,"-"))
button3.place(x=100,y=200)

button4 = tk.Button(root, text="Minus 2", command=lambda: update(2,"-"))
button4.place(x=400,y=200)

button5 = tk.Button(root, text="Double it!", command=lambda: update(2,"*"))
button5.place(x=100,y=300)

button6 = tk.Button(root, text="Reset", command=lambda: update(0,"reset"))
button6.place(x=400,y=300)

# Start the GUI event loop
root.mainloop()