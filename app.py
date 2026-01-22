import tkinter as tk


class DataGraph:
    def __init__(self):
        self.window = tk.Tk()
        self.window.geometry("830x630")
        self.window.resizable(False,False)
        self.window.title("DataGraph")
        self.window.grid_propagate(False)

        self.diogram=["Круговая диаграмма","Столбчатая диаграмма","Линейная диаграмма","Спарклайн","Сводная таблица"]
        self.active_button=None

        self.image_logo=tk.PhotoImage(file="logo.png",)

    def frame(self):
        self.frame_header_left = tk.Frame(self.window, bg="#ECEFF3", width=180, height=50)
        self.frame_header_right = tk.Frame(self.window, bg="white", width=650, height=50)
        self.frame_left = tk.Frame(self.window, bg="#ECEFF3", width=160, height=630,  )
        self.frame_main = tk.Frame(self.window, bg="#ECEFF3", width=650, height=630,highlightbackground="#C0BABA", highlightthickness=1)
        self.frame_main_graph = tk.Frame(self.frame_main, bg="white", width=600, height=540,highlightbackground="#C0BABA", highlightthickness=1)
        self.frame_nav= tk.Frame(self.frame_left, width=100, height=100, bg="#ECEFF3")

    def on_button_click(self, btn,index):
        if self.active_button is not None:
            self.active_button.config(bg="#ECEFF3", fg="black")
        
        btn.config(bg="#4A88DA", fg="white")
        self.active_button = btn

        self.H2_label.config(text=self.diogram[index])
        
    def buttons(self):
        self.btn_pie = tk.Button(self.frame_nav, text=self.diogram[0], font=("Arial", 10, "bold"), border=0, fg="white", bg="#4A88DA", activebackground="#2F7BDF", activeforeground="white", pady=5, padx=5, command=lambda: self.on_button_click(self.btn_pie, 0))
        
        self.btn_bar = tk.Button(self.frame_nav, text=self.diogram[1], font=("Arial", 10, "bold"), border=0, bg="#ECEFF3", fg="black", activebackground="#D9DEE4", activeforeground="#5A5A5A", pady=5, padx=5, command=lambda: self.on_button_click(self.btn_bar, 1))
        
        self.btn_line = tk.Button(self.frame_nav, text=self.diogram[2], font=("Arial", 10, "bold"), border=0, bg="#ECEFF3", fg="black", activebackground="#D9DEE4", activeforeground="#5A5A5A", pady=5, padx=5, command=lambda: self.on_button_click(self.btn_line, 2))
        
        self.btn_sparkline = tk.Button(self.frame_nav, text=self.diogram[3], font=("Arial", 10, "bold"), border=0, bg="#ECEFF3", fg="black", activebackground="#D9DEE4", activeforeground="#5A5A5A", pady=5, padx=5, command=lambda: self.on_button_click(self.btn_sparkline, 3))
        
        self.btn_summary = tk.Button(self.frame_nav, text=self.diogram[4], font=("Arial", 10, "bold"), border=0, bg="#ECEFF3", fg="black", activebackground="#D9DEE4", activeforeground="#5A5A5A", pady=5, padx=5, command=lambda: self.on_button_click(self.btn_summary, 4))

        self.active_button = self.btn_pie

    def labels(self):
        self.H1_label = tk.Label(self.frame_main_graph, text="Добро пожаловать в DataGraph", fg="#5A5A5A", font=("Arial", 16,"bold"), bg="white")
        self.H2_label = tk.Label(self.frame_header_right, text=self.diogram[0], font=("Arial", 14,"bold"), bg="white")
        self.label_logo = tk.Label(self.frame_header_left, text="DataGraph", fg="black", font=("Arial",16,"bold"), bg="#ECEFF3", image=self.image_logo, compound="left")
    def loop(self):
        self.frame_header_left.grid(row=0, column=0)
        self.frame_header_right.grid(row=0, column=1)
        self.frame_left.grid(row=1, column=0)
        self.frame_main.grid(row=1, column=1)

        self.btn_pie.pack(pady=7, padx=5, anchor="w")
        self.btn_line.pack(pady=7, padx=5, anchor="w")
        self.btn_bar.pack(pady=7, padx=5, anchor="w")
        self.btn_sparkline.pack(pady=7, padx=5, anchor="w")
        self.btn_summary.pack(pady=7, padx=5, anchor="w")

        self.H1_label.place(relx=0.5, rely=0.5, anchor="center")
        self.frame_main_graph.place(relx=0.5, rely=0.46, anchor="center")
        self.frame_nav.place(relx=0.5, rely=0.18, anchor="center")
        self.H2_label.place(relx=0.5, rely=0.5, anchor="center")

        self.label_logo.place(relx=0.5, rely=0.5, anchor="center")

    def run(self):
        self.frame()
        self.buttons()
        self.labels()
        self.loop()
        self.window.mainloop()

app = DataGraph()
app.run()