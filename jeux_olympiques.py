from tkinter import *
def rectangle():
    x1, y1, x2, y2 = 130, 170, 695,437
    can.create_rectangle(x1, y1, x2, y2, width =2, )
    
def cercle1():
    x, y, r = 215,100,80
    can.create_oval(x-r, y-r, x+r, y+r,width=6, outline = 'blue')
       
def cercle2():
    x, y, r = 320, 200, 80
    can.create_oval(x-r, y-r, x+r, y+r, width = 6, outline = 'yellow')
    
def cercle3():
    x, y, r = 420,100,80
    can.create_oval(x-r, y-r, x+r, y+r,width=6, outline = 'black')
    
def cercle4():
    x, y, r = 520, 200, 80
    can.create_oval(x-r, y-r, x+r, y+r, width = 6, outline = 'green')

def cercle5():
    x, y, r = 610,100,80
    can.create_oval(x-r, y-r, x+r, y+r, width = 6, outline = 'red')

fen = Tk()
can = Canvas(fen, height = 300, width =800, bg = 'white')
can.pack(side = LEFT)

bou1 = Button(fen, text = "Quitter", command = fen.quit)
bou1.pack(side = BOTTOM)

bou2 = Button(fen, text = 'Circle1', command = cercle1)
bou2.pack(side = TOP)

bou3 = Button(fen, text = 'cercle2', command = cercle2)
bou3.pack()

bou4 = Button(fen, text = 'Circle3', command = cercle3)
bou4.pack()

bou5 = Button(fen, text = 'cercle4', command = cercle4)
bou5.pack()

bou6 = Button(fen, text = 'cercle5', command = cercle5)
bou6.pack()

fen.mainloop()

fen.destroy()
    