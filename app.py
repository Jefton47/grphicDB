import tkinter as tk

window = tk.Tk()
window.geometry("850x635")
window.resizable(False,False)
window.title("DataGraph")
window.grid_propagate(False)


frame_left_panel = tk.Frame(window,width=150,height=630, bg="#ECEFF3")
frame_main = tk.Frame(window,width=650,height=630, bg="#ECEFF3")
frame_nav= tk.Frame(frame_left_panel, width=150, height=100, bg="#ECEFF3")

frame_header = tk.Frame(frame_main, width=800, height=50, bg="blue")
frame_graph = tk.Frame(frame_main, width=600, height=500, bg="white")
#image 

image_logo=tk.PhotoImage(file="logo.png",)

label_logo=tk.Label(frame_left_panel,
                    text="DataGraph",
                    fg="black",
                    font=("Arial",16,"bold"),
                    bg="#ECEFF3",
                    image=image_logo,
                    compound="left",
                    )


btn_pie =tk.Button(frame_nav, 
                    text="Круговая диаграмма", 
                    font=("Arial", 10,"bold"),
                    border=0,
                    activeforeground="#5A5A5A")

btn_bar =tk.Button(frame_nav, 
                    text="Столбчатая диаграмма", 
                    font=("Arial",10,"bold"),
                    border=0,
                    activeforeground="#5A5A5A")

btn_line =tk.Button(frame_nav, 
                    text="Линейная диаграмма", 
                    font=("Arial", 10,"bold"),
                    border=0,
                    activeforeground="#5A5A5A")

btn_sparkline =tk.Button(frame_nav, 
                    text="Спарклайн", 
                    font=("Arial", 10,"bold"),
                    border=0,
                    activeforeground="#5A5A5A")

btn_summary =tk.Button(frame_nav,
                    text="Сводная таблица", 
                    font=("Arial", 10,"bold"),
                    border=0,
                    activeforeground="#5A5A5A")

H1_label=tk.Label(frame_main,
                    text="Круговая диаграмма",
                    bg="#ECEFF3",
                    font=("Arial", 16,"bold"),
                    )

frame_header.grid(row=0,column=0, columnspan=2)
frame_left_panel.grid(row=1,column=0)
frame_main.grid(row=1,column=1)


label_logo.place(relx=0.5, rely=0.04, anchor="center")
btn_pie.pack(pady=5,)
btn_line.pack(pady=5)
btn_bar.pack(pady=5)
btn_sparkline.pack(pady=5)
btn_summary.pack(pady=5)
H1_label.place(relx=0.5, rely=0.04, anchor="center")
frame_graph.place(relx=0.5, rely=0.5, anchor="center")
frame_nav.place(relx=0.5, rely=0.5,anchor="center")
window.mainloop()