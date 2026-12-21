import numpy as np
import pandas as pd
import tkinter as tk
from tkinter import messagebox
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from PIL import Image,ImageTk

data = pd.read_excel("iris_dataset.xlsx")
train, test = train_test_split(data, test_size=0.2)

features = ["SepalLengthCm", "SepalWidthCm", "PetalLengthCm", "PetalWidthCm"]
target = "Species"

x = train[features]
y = train[target]

mina = LogisticRegression()
mina.fit(x, y)

screen = tk.Tk()
screen.geometry("400x500")
screen.config(bg="#5ADAC3")

entries = []

e1 = tk.Entry(screen)
e1.place(x=200, y=100, anchor="center")
l1 = tk.Label(screen, text="SepalLengthCm", bg="#5ADAC3")
l1.place(x=50, y=100, anchor="center")
entries.append(e1)

e2 = tk.Entry(screen)
e2.place(x=200, y=150, anchor="center")
l2 = tk.Label(screen, text="SepalWidthCm", bg="#5ADAC3")
l2.place(x=50, y=150, anchor="center")
entries.append(e2)

e3 = tk.Entry(screen)
e3.place(x=200, y=200, anchor="center")
l3 = tk.Label(screen, text="PetalLengthCm", bg="#5ADAC3")
l3.place(x=50, y=200, anchor="center")
entries.append(e3)

e4 = tk.Entry(screen)
e4.place(x=200, y=250, anchor="center")
l4 = tk.Label(screen, text="PetalWidthCm", bg="#5ADAC3")
l4.place(x=50, y=250, anchor="center")
entries.append(e4)


def cal():
    global img1
    t=float(e1.get())
    u=float(e2.get())
    p=float(e3.get())
    c=float(e4.get())
    pred=mina.predict(np.array([t,u,p,c]).reshape((1,-1))) [0]
    if pred=="setosa":
        img1=ImageTk.PhotoImage(Image.open("Setsosa.jpg").resize((150,150)))

        L2=tk.Label(screen,image=img1,bg='#00AAFF')
        L2.image = img1
        L2.place(x=200,y=350,anchor='center')
    elif pred=="virginica":
        img1=ImageTk.PhotoImage(Image.open("Virginica.jpg").resize((100,100)))

        L2=tk.Label(screen,image=img1,bg='#00AAFF')
        L2.image = img1
        L2.place(x=200,y=350,anchor='center')
    else:
        img1=ImageTk.PhotoImage(Image.open("Versicolor.jpg").resize((100,100)))

        L2=tk.Label(screen,image=img1,bg='#00AAFF')
        L2.image = img1
        L2.place(x=200,y=350,anchor='center')

b1 = tk.Button(screen, text="Test It", bg="#4CB9A5", fg="white", font=("", 11, "bold"), relief="flat", cursor="hand2", command=cal, pady=6,)
b1.place(x=200, y=315, anchor="center")




screen.mainloop()