 
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from login1 import login_page
import os
from face_recoginition import Face_Recognition
from attendance import Attendance
from time import strftime
from datetime import datetime

class Attendance_system:
    def __init__(self, root):
        self.root = root  # root initialize
        self.root.geometry("1540x790+0+0")  # width, height, x-axis, y-axis
        self.root.title("Attendance Management System")

        title_lbl = Label(text="Padmabhooshan VasantraoDada Patil Institute Of Technology, Budhgaon", 
                          font=("times new roman", 30, "bold"), bg="white", fg="blue")
        title_lbl.place(x=0, y=0, width=1540, height=45)

        def time():
            string = strftime('%H:%M:%S %p')
            lbl.config(text= string)
            lbl.after(1000, time)

        lbl=Label(title_lbl, font=("times new roman",14,'bold'), background='white',foreground='blue')
        lbl.place(x=0,y=(0),width=110, height=50)
        time()

        img = Image.open(r"D:\FaceDetection_attendance\Img\pvpit3.jpg")
        img = img.resize((1540, 400), Image.ANTIALIAS)  # antilias convert image high level to low level
        self.photoimg1 = ImageTk.PhotoImage(img)  # set image

        label1 = Label(self.root, image=self.photoimg1)
        label1.place(x=0, y=55, width=1540, height=400)

        #student button
        img4 = Image.open(r"D:\FaceDetection_attendance\Img\register.png")
        img4 = img4.resize((220, 220), Image.ANTIALIAS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        label4 = Label(self.root, image=self.photoimg4)
        label4.place(x=10, y=500, width=220, height=220)

        btn1 = Button(image=self.photoimg4, command=self.login_new, cursor="hand2")
        btn1.place(x=10, y=500, width=220, height=220)

        btn_1 = Button(text="Student Details", command=self.login_new, cursor="hand2",
                     font=("times new roman", 13, "bold"), bg="red", fg="white")
        btn_1.place(x=10, y=720, width=220, height=30)

        # face detect button
        img5 = Image.open(r"D:\FaceDetection_attendance\Img\face_detect.png")
        img5 = img5.resize((220, 220), Image.ANTIALIAS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        label5 = Label(self.root, image=self.photoimg5)
        label5.place(x=300, y=500, width=220, height=220)

        btn2 = Button(image=self.photoimg5, cursor="hand2", command=self.face_data)
        btn2.place(x=300, y=500, width=220, height=220)

        btn_2 = Button(text="Face Detector", cursor="hand2",command=self.face_data, font=("times new roman", 13, "bold"), bg="red", fg="white")
        btn_2.place(x=300, y=720, width=220, height=30)

        img6 = Image.open(r"D:\FaceDetection_attendance\Img\students.jpg")
        img6 = img6.resize((220, 220), Image.ANTIALIAS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        # Create and place the label
        label6 = Label(self.root, image=self.photoimg6)
        label6.place(x=600, y=500, width=220, height=220)

        # Create and place the button with the image
        btn6 = Button(self.root, image=self.photoimg6, cursor="hand2", command=self.open_img)
        btn6.place(x=600, y=500, width=220, height=220)

        # Create and place the text button
        btn_6 = Button(self.root, text="Photos", cursor="hand2", command=self.open_img, font=("times new roman", 13, "bold"), bg="red", fg="white")
        btn_6.place(x=600, y=720, width=220, height=30)


        #train data button
        img8 = Image.open(r"D:\FaceDetection_attendance\Img\aI.png")
        img8 = img8.resize((220, 220), Image.ANTIALIAS)
        self.photoimg8 = ImageTk.PhotoImage(img8)

        label8 = Label(self.root, image=self.photoimg8)
        label8.place(x=900, y=500, width=220, height=220) 

        btn8 = Button(image=self.photoimg8, cursor="hand2",command=self.train_data)
        btn8.place(x=900, y=500, width=220, height=220)

        btn_8 = Button(text="Train Data", cursor="hand2",command=self.train_data, font=("times new roman", 13, "bold"), bg="red", fg="white")
        btn_8.place(x=900, y=720, width=220, height=30)

        # Attendance button
        img7 = Image.open(r"D:\FaceDetection_attendance\Img\attendance.png")
        img7 = img7.resize((220, 220), Image.ANTIALIAS)
        self.photoimg7 = ImageTk.PhotoImage(img7)

        label7 = Label(self.root, image=self.photoimg7)
        label7.place(x=1200, y=500, width=220, height=220)

        btn4 = Button(image=self.photoimg7, cursor="hand2",command=self.attend_data)
        btn4.place(x=1200, y=500, width=220, height=220)

        btn_4 = Button(text="Attendance", cursor="hand2",command=self.attend_data, font=("times new roman", 13, "bold"), bg="red", fg="white")
        btn_4.place(x=1200, y=720, width=220, height=30)

    def open_img(self):
        os.startfile(r"D:\FaceDetection_attendance\Data")

    def login_new(self):
        print("Button clicked!")
        self.root.withdraw()
        self.root.destroy()  # Close the current window
        os.system('python login1.py')  # Open the login page
    
    def train_data(self):
        print("Button clicked!")
        self.root.withdraw()
        self.root.destroy()  # Close the current window
        os.system('python train.py')  # Open the login page

    def face_data(self):
        print("Button clicked!")
        self.root.withdraw()
        self.root.destroy()  # Close the current window
        os.system('python face_recoginition.py')  # Open the login page'''
    
    def attend_data(self):
        print("Button clicked!")
        self.root.withdraw()
        self.root.destroy()  # Close the current window
        os.system('python attendance.py')  # Open the login page 

if __name__ == "__main__":
    root = Tk()   
    obj = Attendance_system(root)
    root.mainloop()

