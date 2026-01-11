from tkinter import *

root = Tk()
root.geometry("800x800")
root.config(background="#f886eb")
root.title("Celcius-->Fahrenheit")

cf=Label(root,text="Celcius-->Fahrenheit",font=("Arial",30),bg="#f886eb",fg="white")
cf.grid(row=0,column=0,columnspan=2,padx=225,pady=50)

entercel=Label(root,text="Enter temperature in degree Celcius",font=("Arial",15),bg="#f591e9",fg="white",anchor="nw")
entercel.grid(row=1,column=0,padx=50,pady=100,sticky="e")

celentry=Entry(root)
celentry.grid(row=1,column=1,sticky="w")#padx=100,pady=100

root.mainloop()