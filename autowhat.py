# from tkinter import *
# from pywhatkit import *
# import tkinter.simpledialog as sd
#
# def send():
#
#     if rb.get() == 1 or rb.get() == 0:
#         sendwhatmsg_instantly(phone_no = numval.get(), message = msgval.get(), wait_time = 15, tab_close = True, close_time = 3)
#
#     elif rb.get() == 2:
#         hr = sd.askinteger(title = "Information Fetchment", prompt = "Enter the hour of sending time(in 24 hours format): ")
#         min = sd.askinteger(title = "Information Fetchment", prompt = "Enter the minutes of sending time: ")
#         sendwhatmsg(phone_no = numval.get(), message = msgval.get(), time_hour = int(hr), time_min = int(min), wait_time = 15, tab_close = True, close_time = 3)
#
# def clear():
#
#     numval.set("")
#     msgval.set("")
#     rb.set(0)
#
# root = Tk()
# root.geometry("550x600")
# root.title("AUTOWHAT")
# root.wm_iconbitmap("autowhat.ico")
# root.configure(bg = "light green")
#
# #Phone Number
# x = Label(root, text = "Enter reciever's number: ", anchor = "w", font = "Algerian 11 bold", bg = "light green", fg = "
# ")
# x.grid(row = 0, column = 0, padx = 5, pady = 5)
# numval = StringVar()
# numval.set("")
# number = Entry(root, textvariable = numval, font = "Algerian 9", bg = "light green", fg = "green")
# number.grid(row = 0, column = 1, padx = 5, pady = 5)
#
# #Message
# x = Label(root, text = "Enter message: ", anchor = "w", font = "Algerian 11 bold", bg = "light green", fg = "green")
# x.grid(row = 1, column = 0, padx = 5, pady = 5)
# msgval = StringVar()
# msgval.set("")
# message = Entry(root, textvariable = msgval, font = "Lucida 9 bold", bg = "light green", fg = "green")
# message.grid(row = 1, column = 1, padx = 5, pady = 5)
#
# #Radio Button
# rb = IntVar()
# rb.set(0)
# Radiobutton(root, text = "Send Instantly", variable = rb, font = "Algerian 10 bold", value = 1, bg = "light green", fg = "green").grid(row = 2, column = 1)
# Radiobutton(root, text = "Send At Fixed Time", variable = rb, font = "Algerian 10 bold", value = 2, bg = "light green", fg = "green").grid(row = 3, column = 1)
#
# #Sending and closing buttons
# b = Button(root, text = "Send ->", font = "Algerian 10 bold", command = send, bg = "light green", fg = "green")
# b.grid(row = 4, column = 1)
# q = Button(root, text = "Close", font = "Algerian 10 bold", command = quit, bg = "light green", fg = "green")
# q.grid(row = 4, column = 2)
# c = Button(root, text = "Clear", font = "Algerian 10 bold", command = clear, bg = "light green", fg = "green")
# c.grid(row = 4, column = 0)
#
# root.mainloop()

#using pack(pady = 10)
from tkinter import *
from pywhatkit import *
import tkinter.simpledialog as sd

def send():

    if rb.get() == 1 or rb.get() == 0:
        sendwhatmsg_instantly(phone_no = numval.get(), message = msgval.get(), wait_time = 15, tab_close = True, close_time = 5)

    elif rb.get() == 2:
        hr = sd.askinteger(title = "Information Fetchment", prompt = "Enter the hour of sending time(in 24 hours format): ")
        min = sd.askinteger(title = "Information Fetchment", prompt = "Enter the minutes of sending time: ")
        sendwhatmsg(phone_no = numval.get(), message = msgval.get(), time_hour = int(hr), time_min = int(min), wait_time = 25, tab_close = True, close_time = 3)

def clear():

    numval.set("")
    msgval.set("")
    rb.set(0)

def maxi():

    x = root.attributes("-fullscreen")
    root.attributes("-fullscreen", not x)

root = Tk()
root.geometry("550x600")
root.title("AUTOWHAT")
root.wm_iconbitmap("autowhat.ico")
root.configure(bg = "light green")

main_frame = Frame(root, bg = "light grey")

#Phone Number
f = Frame(main_frame, bg = "light green", relief = "ridge")
x = Label(f, text = "Enter reciever's number: ", anchor = "w", font = "Algerian 14 bold", bg = "light grey", fg = "green", borderwidth = 3)
x.pack(side = "left", padx = 10)
numval = StringVar()
numval.set("")
number = Entry(f, textvariable = numval, font = "Algerian 14 bold", bg = "light grey", fg = "green", borderwidth = 3)
number.pack(pady = 10)
f.pack(fill = "x")

#Message
f = Frame(main_frame, bg = "light green", relief = "ridge")
x = Label(f, text = "Enter message: ", anchor = "w", font = "Algerian 11 bold", bg = "light grey", fg = "green", borderwidth = 3)
x.pack(side = "left", padx = 10)
msgval = StringVar()
msgval.set("")
message = Entry(f, textvariable = msgval, font = "Lucida 9 bold", bg = "light grey", fg = "green", borderwidth = 3)
message.pack(pady = 10, padx = 10)
f.pack(fill = "x")

#Radio Button
f = Frame(main_frame, bg = "light green", relief = "ridge")
rb = IntVar()
rb.set(0)
Radiobutton(f, text = "Send Instantly", variable = rb, font = "Algerian 12 bold", value = 1, bg = "light grey", fg = "green", borderwidth = 3).pack(side = "left", padx = 10)
Radiobutton(f, text = "Send At Fixed Time", variable = rb, font = "Algerian 12 bold", value = 2, bg = "light grey", fg = "green", borderwidth = 3).pack(pady = 10, padx = 10)
f.pack(fill = "x")

#Sending and closing buttons

f = Frame(main_frame, bg = "light green", relief = "ridge")
b = Button(f, text = "Send ->", font = "Algerian 10 bold", command = send, bg = "light grey", fg = "green", borderwidth = 3)
b.pack(padx = 10, side = "left", pady = 10)
q = Button(f, text = "Close", font = "Algerian 10 bold", command = quit, bg = "light grey", fg = "green", borderwidth = 3)
q.pack(padx = 10, side = "left", pady = 10)
c = Button(f, text = "Clear", font = "Algerian 10 bold", command = clear, bg = "light grey", fg = "green", borderwidth = 3)
c.pack(side = "left", padx = 10, pady = 10)
m = Button(f, text = "Maximize", font = "Algerian 10 bold", command = maxi, bg = "light grey", fg = "green", borderwidth = 3)
m.pack(padx = 10, pady = 10)
f.pack(fill = "x")

main_frame.pack(anchor = "center", expand = True)
root.mainloop()