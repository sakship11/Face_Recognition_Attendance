from tkinter import * 
from tkinter import ttk 
from PIL import Image, ImageTk 
from tkinter import messagebox 
import mysql.connector 
from mysql.connector import Error 
from shared import Student 
import os

class login_page:
    def __init__(self,root):
        self.root=root  #root initialize
        self.root.geometry("1540x790+0+0") #width, height, x-asix, y-sxis
        self.root.title("Login Page")
        #main Frame
        main_frame=Frame(bd=2,bg="azure")
        main_frame.place(x=0,y=0,width=1540,height=790)
 
        #CENTER frame
        log_frame=Frame(main_frame,bd=4,relief="ridge",bg="white")
        log_frame.place(x=10, y=150,width=1500,height=450)

        #Usenrname
        user_label=Label(log_frame,text="Username" ,font=("Times new roman",12,"bold"),bg="white",fg="black")
        user_label.place(x=960, y=100)

        self.user_entry=ttk.Entry(log_frame,width=20, font=("times new roman",13))
        self.user_entry.place(x=920, y=140, width=270)

        img1=Image.open(r"D:\FaceDetection_attendance\Img\users.jpg")
        img1=img1.resize((35,35),Image.ANTIALIAS)
        self.photoimage1=ImageTk.PhotoImage(img1)
        lblimg1=Label(image=self.photoimage1,bg="white",borderwidth=0)
        lblimg1.place(x=930,y=250,width=35,height=35)

        #password
        pass_label=Label(log_frame,text="Password",font=("Times new roman",12,"bold"),bg="white",fg="black")
        pass_label.place(x=960, y=190)

        self.pass_entry=ttk.Entry(log_frame,width=20, font=("times new roman",12),show='*')
        self.pass_entry.place(x=930,y=230,width=270)

        img2=Image.open(r"D:\FaceDetection_attendance\Img\pass11.png")
        img2=img2.resize((35,35),Image.ANTIALIAS)
        self.photoimage2=ImageTk.PhotoImage(img2)
        lblimg2=Label(image=self.photoimage2,bg="black",borderwidth=0)
        lblimg2.place(x=930,y=340,width=35,height=35)

        #submit
        submit_btn=Button(log_frame,text="Login",width=10, command=self.login, font=("times new roman",13,"bold"),bg="green", fg="white",bd=3,relief=RIDGE, activeforeground="white", activebackground="green")
        submit_btn.place(x=1000,y=280,width=120, height=35)

        img3=Image.open(r"D:\FaceDetection_attendance\Img\pvpit_logo.png")
        img3=img3.resize((430,430),Image.ANTIALIAS)
        self.photoimage3=ImageTk.PhotoImage(img3)
        lblimg3=Label(image=self.photoimage3,bg="white",borderwidth=0)
        lblimg3.place(x=200,y=162,width=430,height=430)  

        #back button
        back_img = Image.open(r"D:\FaceDetection_attendance\Img\back.png") # Replace with your image path
        back_img = back_img.resize((35, 35), Image.ANTIALIAS)
        self.photoimage_back = ImageTk.PhotoImage(back_img)
        back_label_img = Label(main_frame, image=self.photoimage_back, bg="white", cursor="hand2")
        back_label_img.place(x=10, y=10, width=35, height=35)
        back_label_img.bind("<Button-1>", lambda e: self.go_back())

    def login(self):
        username = self.user_entry.get()
        password = self.pass_entry.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                connection = mysql.connector.connect(
                    host='localhost',
                    database='face_recoginition',
                    user='system',
                    password='sakshipawar'
                )
                if connection.is_connected():
                    cursor = connection.cursor()
                    cursor.execute("SELECT * FROM loginpage WHERE username=%s AND password=%s", (username, password))
                    row = cursor.fetchone()
                    if row:    
                        self.student_dtl1()
                    else:
                        messagebox.showerror("Error", "Invalid Username or Password")
                    cursor.close()
                    connection.close()
            except Error as e:
                messagebox.showerror("Error", f"Error connecting to MySQL: {e}")
    def student_dtl1(self):
        print("Button clicked!")
        self.root.destroy() 
        os.system('python student_details.py')  # Open the login page

    def go_back(self): 
        self.root.destroy() # Close the current window 
        os.system('python main.py') # Open the main page

if __name__=="__main__":
    root=Tk()
    obj=login_page(root)
    root.mainloop()
