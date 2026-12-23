import random
from tkinter import Tk,Canvas,messagebox,font
from itertools import cycle

window_width=600
window_height=350

root=Tk()
root.title("Egg catcher")

c= Canvas(root, width=window_width, height=window_height, background="steelBlue1")
c.create_rectangle(-5, window_height-100, window_width+5, window_height+5, fill="dark sea green")
c.pack()
c.create_oval(-100, -80, 120, 120, fill="Gold")
c.pack()

alotofcolors=cycle("light salmon", "aliceblue", "mintcream", "peachpuff", "lavender", "midnightblue", "antiquewhite")

eggs=[]

def create_egg():
    c.create_oval(-80, -60, 80, 80, fill=next(alotofcolors))
    c. pack
root.mainloop()