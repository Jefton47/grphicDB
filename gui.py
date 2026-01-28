import tkinter as tk
import diogram
import dataBase as db

class GUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tochbord GUI")
        self.root.geometry("800x600")
        self.root.configure(bg="#E6EDFF")
        self.root.iconbitmap(default='img/logo.ico')
        self.root.resizable(False, False)
        self.db=db.DataBase()
        self.students=self.db.students
        self.image()
        self.create_widgets()
        self.draw()
    
    
        

    def image(self):
        self.image_logo = tk.PhotoImage(file='img/logo.png')
        self.users = tk.PhotoImage(file='img/users.png')
        self.arrow = tk.PhotoImage(file='img/arrow.png')
        self.prize = tk.PhotoImage(file='img/prize.png')
        self.graduation_cap = tk.PhotoImage(file='img/graduation_cap.png')



    def create_widgets(self):
        self.row_1 =tk.Frame(self.root, width=755,height=50, bg="white")
        self.label_row_1=tk.Label(self.row_1, text=" Панель успеваемости студентов", bg="white", fg="black", font=("Arial", 20),image=self.image_logo, compound='left')

        self.row_2 =tk.Frame(self.root, width=755,height=75, bg="#E6EDFF")

        self.coloumn_2_0=tk.Frame(self.row_2, width=170,height=75, bg="white")
        self.label_coloumn_2_0_1=tk.Label(self.coloumn_2_0, text=" Студетов:", bg="white", fg="black", font=("Arial", 12,"italic"),image=self.users, compound='left')
        self.label_coloumn_2_0_2=tk.Label(self.coloumn_2_0, text=self.students, bg="white", fg="black", font=("Arial", 14,"bold"))

        self.coloumn_2_1=tk.Frame(self.row_2, width=170,height=75, bg="white")
        self.label_coloumn_2_1_1=tk.Label(self.coloumn_2_1, text=" Средний балл:", bg="white", fg="black", font=("Arial", 12,"italic"),image=self.arrow, compound='left')
        self.label_coloumn_2_1_2=tk.Label(self.coloumn_2_1, text=self.db.get_average_scores(), bg="white", fg="black", font=("Arial", 14,"bold"))

        self.coloumn_2_2=tk.Frame(self.row_2, width=170,height=75, bg="white")
        self.label_coloumn_2_2_1=tk.Label(self.coloumn_2_2, text=" Отличников:", bg="white", fg="black", font=("Arial", 12,"italic"),image=self.prize, compound='left')
        self.label_coloumn_2_2_2=tk.Label(self.coloumn_2_2, text=self.db.get_good(), bg="white", fg="black", font=("Arial", 14,"bold"))

        self.coloumn_2_3=tk.Frame(self.row_2, width=170,height=75, bg="white")
        self.label_coloumn_2_3_1=tk.Label(self.coloumn_2_3, text=" Предметов:", bg="white", fg="black", font=("Arial", 12,"italic"),image=self.graduation_cap, compound='left')
        self.label_coloumn_2_3_2=tk.Label(self.coloumn_2_3, text=len(self.db.subjects), bg="white", fg="black", font=("Arial", 14,"bold"))

        self.row_3 =tk.Frame(self.root, width=755,height=215, bg="#E6EDFF")
        self.coloumn_3_1=tk.Frame(self.row_3, width=360, height=215, bg="white")
        self.label_coloumn_3_1=tk.Label(self.coloumn_3_1, text="Линейный график", bg="white", fg="black", font=("Arial", 10,"bold"))
        self.coloumn_3_2=tk.Frame(self.row_3, width=360, height=215, bg="white")
        self.label_coloumn_3_2=tk.Label(self.coloumn_3_2, text="столбчатая диаграмма", bg="white", fg="black", font=("Arial", 10,"bold"))

        self.row_4=tk.Frame(self.root,width=755,height=200,bg="#E6EDFF")
        self.coloumn_4_1=tk.Frame(self.row_4, width=233, height=200, bg="white")
        self.label_coloumn_4_1=tk.Label(self.coloumn_4_1, text="Сводная таблица", bg="white", fg="black", font=("Arial", 10,"bold"))
        self.coloumn_4_2=tk.Frame(self.row_4, width=233, height=200, bg="white")
        self.label_coloumn_4_2=tk.Label(self.coloumn_4_2, text="Круговая диаграмма", bg="white", fg="black", font=("Arial", 10,"bold"))
        self.coloumn_4_3=tk.Frame(self.row_4, width=233, height=200, bg="white")
        self.label_coloumn_4_3=tk.Label(self.coloumn_4_3, text="Спарклайн", bg="white", fg="black", font=("Arial", 10,"bold"))

    def draw(self):
        # --- root: только grid ---
        self.root.grid_rowconfigure(0, weight=0)   # header
        self.root.grid_rowconfigure(1, weight=0)   # cards
        self.root.grid_columnconfigure(0, weight=1)

        # --- row_1 (header) ---
        self.row_1.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.row_1.grid_propagate(False)
        self.label_row_1.pack( padx=0.5,pady=0.5)

        # --- row_2 (cards row) ---
        self.row_2.grid(row=1, column=0, padx=20, pady=(0, 10), sticky="ew")
        self.row_2.grid_propagate(False)

        # --- row_3 (charts row) ---
        self.row_3.grid(row=2, column=0, padx=20, pady=(0, 10), sticky="ew",)
        self.row_3.grid_propagate(False)
       
       # --- 4 (charts row) ---
        self.row_4.grid(row=3, column=0, padx=20, pady=(0, 10), sticky="ew")
        self.row_4.grid_propagate(False)

        # 4 равные колонки
        for c in range(4):
            self.row_2.grid_columnconfigure(c, weight=1, uniform="cards")

        # карточки
        self.coloumn_2_0.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.coloumn_2_1.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.coloumn_2_2.grid(row=0, column=2, padx=10, pady=10, sticky="nsew")
        self.coloumn_2_3.grid(row=0, column=3, padx=10, pady=10, sticky="nsew")
        
        self.coloumn_3_1.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.coloumn_3_2.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        self.coloumn_4_1.grid(row=0, column=0,padx=10, pady=10, sticky="nsew")
        self.coloumn_4_2.grid(row=0, column=1,padx=10, pady=10, sticky="nsew")
        self.coloumn_4_3.grid(row=0, column=2,padx=10, pady=10, sticky="nsew")

        # фиксируем размеры карточек
        for card in (self.coloumn_2_0, self.coloumn_2_1, self.coloumn_2_2, self.coloumn_2_3,self.coloumn_3_1, self.coloumn_3_2,self.coloumn_4_1,self.coloumn_4_2,self.coloumn_4_3):
            card.pack_propagate(False)

        # содержимое карточки 0
        self.label_coloumn_2_0_1.pack(anchor="w", padx=10, pady=3)
        self.label_coloumn_2_0_2.pack(anchor="w", padx=10, pady=0)  
        # содержимое карточки 1
        self.label_coloumn_2_1_1.pack(anchor="w", padx=10, pady=3)
        self.label_coloumn_2_1_2.pack(anchor="w", padx=10, pady=0)
        # содержимое карточки 2
        self.label_coloumn_2_2_1.pack(anchor="w", padx=10, pady=3)
        self.label_coloumn_2_2_2.pack(anchor="w", padx=10, pady=0)  
        # содержимое карточки 3
        self.label_coloumn_2_3_1.pack(anchor="w", padx=10, pady=3)
        self.label_coloumn_2_3_2.pack(anchor="w", padx=10, pady=0)  

        self.row_3.grid_columnconfigure(0, weight=1)
        self.row_3.grid_columnconfigure(1, weight=1)

        # содержимое карточки 1


        self.label_coloumn_3_1.pack(padx=0.5 )
        self.label_coloumn_3_2.pack(padx=0.5 )


        self.label_coloumn_4_1.pack(padx=0.5)
        self.label_coloumn_4_2.pack(padx=0.5)
        self.label_coloumn_4_3.pack(padx=0.5)


    def run(self):
        self.db.get_average_scores() 
        diagram = diogram.Diogram(
            self.coloumn_3_1,   
            self.coloumn_3_2,
            self.coloumn_4_1,
            self.coloumn_4_2,
            self.coloumn_4_3,
            
            self.db,
            self.db.gender()
        )

        diagram.draw_line()   
        diagram.draw_bar()
        diagram.draw_pie()
        diagram.draw_summary_table()
        diagram.draw_sparkline()
        self.root.mainloop()