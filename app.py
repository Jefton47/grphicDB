from tkinter import *

class Application:
    def __init__(self):
        self.root = Tk()
        self.root.title("GraphicDB")
        self.root.geometry("600x600")
        self.root.resizable(False, False)
        self.root.iconbitmap("logo.ico")

        self.active = "#3579CD"
        self.status = {"error": "red", "connected": "green"}

        # --- FRAMES ---
        self.top = Frame(self.root)
        self.top.pack(side=TOP, pady=20)

        self.midle = Frame(self.root)
        self.midle.pack(expand=True)

        self.bottom = Frame(self.root)
        self.bottom.pack(side=BOTTOM, fill=X)

        # --- BUTTONS  ---
        self.btn_pie = Button(self.top, text="Круговая диаграмма", command=self.show_pie, font=("Arial", 12))
        self.btn_pie.pack(side=LEFT, padx=10)

        self.btn_bar = Button(self.top, text="Столбчатая диаграмма", command=self.show_bar, font=("Arial", 12))
        self.btn_bar.pack(side=LEFT, padx=10)

        self.btn_line = Button(self.top, text="Линейная диаграмма", command=self.show_line, font=("Arial", 12))
        self.btn_line.pack(side=LEFT, padx=10)

        # --- STATUS BAR ---
        self.status_label = Label(
            self.bottom,
            text="Статус: Подключение к MongoDB",
            fg=self.status["connected"],
            font=("Arial", 10)
        )
        self.status_label.pack(pady=5)

        self.show_pie()
        self.root.mainloop()

    def clear_midle(self):
        for widget in self.midle.winfo_children():
            widget.destroy()

    def set_active(self, active_button):
        for button in (self.btn_pie, self.btn_bar, self.btn_line):
            button.config(bg="SystemButtonFace", fg="black")
        active_button.config(bg=self.active, fg="white")

    def show_pie(self):
        self.clear_midle()
        self.set_active(self.btn_pie)
        Label(self.midle, text="Круговая диаграмма", font=("Arial", 20)).pack()

    def show_bar(self):
        self.clear_midle()
        self.set_active(self.btn_bar)
        Label(self.midle, text="Столбчатая диаграмма", font=("Arial", 20)).pack()

    def show_line(self):
        self.clear_midle()
        self.set_active(self.btn_line)
        Label(self.midle, text="Линейная диаграмма", font=("Arial", 20)).pack()

Application()
