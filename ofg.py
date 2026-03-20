from customtkinter import *
from random import *
class Win2(CTk):
    def __init__(self):
        super().__init__()
        self.geometry("800x600")
        self.title("the game")
        btn_click = CTkButton(self, text=" ", command=self.change_pos)
        btn_click.place(x=250, y=250)
        self.mainloop()
        уда





    def change_pos(self):
        x_random = randint(0, self.winfo_width() - btn_click.winfo_width())
        y_random = randint(0, self.winfo_height() - btn_click.winfo_height())
        btn_click.place(x=x_random, y=y_random)



def open():
    window.destroy()
    win2 = Win2()
    win2.mainloop()

def close():
    window.destroy()


window = CTk()
window.title("the lobby")
window.geometry("700x400")
name = CTkLabel(window, text="Вітаємо в гру Доценка", font=("Arial", 30))
name.place(x=200, y=90)
btn_start = CTkButton(window, text="Start", height=50, width=300, command=open)
btn_start.place(x=200, y=200)
btn_leave = CTkButton(window, text="Quit", height=50, width=300, command=close)
btn_leave.place(x=200, y=250)
window.mainloop()


