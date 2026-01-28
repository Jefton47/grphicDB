import tkinter as tk
from tkinter import ttk


class Diogram():
    def __init__(self,frame1,frame2,frame3,frame4,frame5,db,gender):
        self.frame_1 = frame1
        self.frame_2=frame2
        self.frame_3=frame3
        self.frame_4=frame4
        self.frame_5=frame5

        self.db = db
        self.gender=gender
        self.margin = 5
        self.MAX_Y = 100
        self.w = 250
        self.h = 140

    def draw_line(self):
        try:
            if not getattr(self.db, "data", None):
                return
            if not getattr(self.db, "subjects", None):
                return

            cw = self.w + 30
            ch = self.h + 20

            canvas = tk.Canvas(
                self.frame_1,
                width=cw,
                height=ch,
                bg="white",
                highlightthickness=1,
                highlightbackground="#E0E0E0",
                relief=tk.FLAT
            )

            left = 30    
            right = 10
            top = 10
            bottom = 25   

            x0 = left
            y0 = ch - bottom     
            x1 = cw - right
            y1 = top              

     
            canvas.create_line(x0, y0, x1, y0, width=2, fill="#333333")  # X
            canvas.create_line(x0, y1, x0, y0, width=2, fill="#333333")  # Y

            for val in range(0, 101, 20):
                y = y0 - (val / 100) * (y0 - y1)
                canvas.create_line(x0, y, x1, y, width=1, fill="#F0F0F0")
                canvas.create_text(
                    x0 - 6, y,
                    text=str(val),
                    font=("Arial", 8),
                    fill="#555555",
                    anchor="e"
                )

            if len(self.db.data) > 1:
                step_x = (x1 - x0) / (len(self.db.data) - 1) * 0.9
                points = []

                for i, (value, label) in enumerate(zip(self.db.data, self.db.subjects)):
                    x = x0 + i * step_x+13
                    y = y0 - (value / self.MAX_Y) * (y0 - y1)

                    points.extend([x, y])

                    canvas.create_oval(x - 3, y - 3, x + 3, y + 3,
                                    fill="#4A88DA", outline="#2E5C8A", width=1)

                    canvas.create_text(x, y - 12, text=f"{value:.1f}",
                                    font=("Arial", 8, "bold"), fill="#2E5C8A")

                    canvas.create_text(x, y0 + 12, text=label,
                                    font=("Arial", 7), fill="#555555")

                if len(points) >= 4:
                    canvas.create_line(points, fill="#4A88DA", width=2, smooth=False)

            canvas.pack(expand=True)

        except Exception as e:
            print(f"Error drawing diagram: {e}")


    def draw_bar(self):
        try:

            cw = self.w + 30
            ch = self.h + 20

            canvas = tk.Canvas(
                self.frame_2,
                width=cw,
                height=ch,
                bg="white",
                highlightthickness=1,
                highlightbackground="#E0E0E0",
                relief=tk.FLAT
            )

            left = 30     
            right = 10
            top = 10
            bottom = 25   

            x0 = left
            y0 = ch - bottom   
            x1 = cw - right
            y1 = top           

            canvas.create_line(x0, y0, x1, y0, width=2, fill="#333333")  # X
            canvas.create_line(x0, y1, x0, y0, width=2, fill="#333333")  # Y

            for val in range(0, 101, 20):
                y = y0 - (val / 100) * (y0 - y1)
                canvas.create_line(x0, y, x1, y, width=1, fill="#F0F0F0")
                canvas.create_text(x0 - 6, y, text=str(val), anchor="e",
                                font=("Arial", 8), fill="#555555")

            n = len(self.db.data)
            if n == 0:
                return

            plot_w = x1 - x0
            gap = 6                              
            bar_w = max(8, (plot_w - gap*(n+1)) / n) 

            for i, (value, label) in enumerate(zip(self.db.data, self.db.subjects)):
                value = max(0, min(value, 100))  

                x_left = x0 + gap + i * (bar_w + gap)
                x_right = x_left + bar_w

                bar_h = (value / 100) * (y0 - y1)
                y_top = y0 - bar_h

                canvas.create_rectangle(
                    x_left, y_top, x_right, y0,
                    fill="#4A88DA",
                    outline="#2E5C8A",
                    width=1
                )

                canvas.create_text(
                    (x_left + x_right) / 2,
                    y_top - 10,
                    text=f"{value:.1f}",
                    font=("Arial", 8, "bold"),
                    fill="#2E5C8A"
                )

                canvas.create_text(
                    (x_left + x_right) / 2,
                    y0 + 12,
                    text=label,
                    font=("Arial", 7),
                    fill="#555555"
                )

            canvas.pack(expand=True)

        except Exception as e:
            print(f"Error drawing diagram: {e}")

    def draw_pie(self):
        try:
            size = 150
            
            canvas = tk.Canvas(
                self.frame_4, 
                width=size, 
                height=size, 
                bg="white", 
                highlightthickness=0
            )

            data = [self.gender[0], self.gender[1]]
            colors = ["#4A88DA", "#F700D6"]
            total = sum(data) if sum(data) > 0 else 1
            start_angle = 0

            cx = size // 2
            cy = size // 2
            r = 70

            x1 = cx - r
            y1 = cy - r
            x2 = cx + r
            y2 = cy + r
            


            for value, color in zip(data, colors):
                extent = (value / total * 360) if total > 0 else 0
                canvas.create_arc(
                    x1, y1, x2, y2,
                    start=start_angle,
                    extent=extent,
                    fill=color,
                    outline="white",
                    width=2
                ) 
                start_angle += extent


            pie_label1 = tk.Label(    self.frame_4,
                text=f"Мужчины: {data[0]}   |   Женщины: {data[1]}",
                fg="#5A5A5A",
                font=("Arial", 8, "bold"),
                bg="white")
            

            pie_label1.pack()
            canvas.pack(padx=0.5,pady=0)
        except Exception as e:
            print(f"Error drawing pie chart: {e}")

    def draw_summary_table(self):

        columns = ["name", "gender", "avg"]

        tree = ttk.Treeview(self.frame_3, columns=columns, show="headings", height=10)
        tree.heading("name", text="ФИО")
        tree.column("name", width=80, anchor="w")

        tree.heading("gender", text="Пол")
        tree.column("gender", width=25, anchor="center")

        tree.heading("avg", text="оценка")
        tree.column("avg", width=60, anchor="center")

        for row in self.db.get_summary_table():
            tree.insert("", "end", values=(row["name"], row["gender"], row["avg"]))

        tree.pack(fill="both",padx=0.5,pady=8)

    def draw_sparkline(self):
        try:

            cw = self.w 
            ch = 60  

            canvas = tk.Canvas(
                self.frame_5,
                width=cw,
                height=ch,
                bg="white",
                highlightthickness=0  
            )

            left = 8
            right = 8
            top = 6
            bottom = 6

            x0 = left
            y0 = ch - bottom
            x1 = cw - right
            y1 = top

            data = self.db.data
            n = len(data)
            if n < 2:
                canvas.pack(expand=True)
                return

            mn = min(data)
            mx = max(data)
            if mx == mn:
                mx = mn + 1  

            step_x = (x1 - x0) / (n - 1)
            points = []

            for i, value in enumerate(data):
                x = x0 + i * step_x
                y = y0 - (value - mn) / (mx - mn) * (y0 - y1)
                points.extend([x, y])

            canvas.create_line(points, fill="#4A88DA", width=2, smooth=True)

            for i in range(0, len(points), 2):
                canvas.create_oval(
                    points[i] - 2, points[i+1] - 2,
                    points[i] + 2, points[i+1] + 2,
                    fill="#4A88DA", outline=""
                )

            canvas.pack(expand=True)

        except Exception as e:
            print(f"Error drawing sparkline: {e}")

