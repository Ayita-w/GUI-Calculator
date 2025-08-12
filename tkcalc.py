from tkinter import *
root=Tk()
def click(event):
    global scvalue
    text=event.widget.cget("text")
    print(text)
    if text == "=":
       if scvalue.get().isdigit():
           value=int(scvalue.get())
       else:
           value=eval(screen.get())
           
       scvalue.set(value) 
       screen.update()  
    elif text == "C":
        scvalue.set("")
        screen.update()
    
    else:
        scvalue.set(scvalue.get()  + text)
        screen.update()
    
    
root.geometry("600x700")
root.title("Calculator")

scvalue= StringVar()
scvalue.set("")
screen=Entry(root,textvariable=scvalue,font="lucida 40 bold")
screen.grid(row=0,column=0,columnspan=4,ipadx=8,pady=10,padx=10)

buttons=[
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
    ["0",".","=","+"],
    ["C","%"]
]
for i, row in enumerate(buttons, start=1):
    for j, btn in enumerate(row):
        b = Button(root, text=btn, padx=20, pady=13, font="lucida 35 bold", bg="grey")
        b.grid(row=i, column=j, padx=5, pady=5, sticky="nsew")
        b.bind("<Button-1>", click)


for col in range(4):
    root.grid_columnconfigure(col, weight=1)


root.mainloop()
print(root)