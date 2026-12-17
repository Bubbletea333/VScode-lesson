import random
from tkinter import Tk,Canvas,messagebox,font

window_width=550
window_height=300

root=Tk()
root.title("Egg catcher")

c= Canvas(root, width=window_width, height=window_height, background="steelBlue1")
c.create_rectangle(-5, window_height-100, window_width+5, window_height+5, fill="dark sea green")
c.pack()

root.mainloop()