from doctest import master
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import login1 
from shared import Student

class Student:
    def __init__(self,root):
        self.root=root  #root initialize
        self.root.geometry("1540x790+0+0") #width, height, x-asix, y-sxis
        self.root.title("Student Details")

        #varibles for store data
        self.var_name=StringVar()
        self.var_roll=StringVar()
        self.var_prn=StringVar()
        self.var_year=StringVar()
        self.var_class=StringVar()
        self.var_semester=StringVar()
        self.var_div=StringVar()
        self.var_email=StringVar()
        self.var_mb=StringVar()
        self.var_pmb=StringVar()
        self.var_photo=StringVar()

        title_lbl=Label(text="Computer Science and Engineering[Artificial Intelligence and Data Science]", font=("times new roman", 30, "bold"), bg="white",fg="blue")
        title_lbl.place(x=0, y=0, width=1540, height=45)

        main_frame=Frame(bd=2,bg="white")
        main_frame.place(x=5,y=55,width=1540,height=745)

        #left Side
        left_frame=LabelFrame(main_frame,bd=3,bg="white",relief=RIDGE,text="Student Details", font=("times new roman",16,"bold"))
        left_frame.place(x=10, y=10, width=740, height=700)

        #right Side
        right_frame=LabelFrame(main_frame,bd=3,bg="white",relief=RIDGE,text="Student Details", font=("times new roman",16,"bold"))
        right_frame.place(x=760, y=10, width=740, height=700)
         
        img2=Image.open(r"D:\FaceDetection_attendance\Img\pvpit3.jpg")
        img2=img2.resize((700,180),Image.ANTIALIAS)
        self.photoimage2=ImageTk.PhotoImage(img2)
        lblimg2=Label(image=self.photoimage2,bg="black",borderwidth=0)
        lblimg2.place(x=790,y=100,width=700,height=180)

        #current course
        currentcourse = LabelFrame(left_frame,bd=2,bg="azure",relief=RIDGE,text="Current Course", font=("times new roman",12,"bold"))
        currentcourse.place(x=10, y=40, width=715, height=150)

        # Year
        year_lbl = Label(currentcourse, text="Year", font=("times new roman", 12, "bold"), bg="white")
        year_lbl.grid(row=1, column=0, padx=10, sticky=W)

        year_combo = ttk.Combobox(currentcourse, textvariable=self.var_year, font=("times new roman", 12, "bold"), state="readonly")
        year_combo["values"] = ("Select Year", "2023-2024", "2024-2025", "2025-2026")
        year_combo.current(0)
        year_combo.grid(row=1, column=1, padx=5, pady=10, sticky=W)

        # Class
        class_lbl = Label(currentcourse, text="Class", font=("times new roman", 12, "bold"), bg="white")
        class_lbl.grid(row=0, column=2, padx=10, sticky=W)

        class_combo = ttk.Combobox(currentcourse, textvariable=self.var_class, font=("times new roman", 12, "bold"), width=20, state="readonly")
        class_combo["values"] = ("Select Class", "FY", "SY", "TY", "BTECH")
        class_combo.current(0)
        class_combo.grid(row=0, column=3, padx=2, pady=10, sticky=W)

        #semester
        sem=Label(currentcourse, text="Semester", font=("times new roman", 12,"bold"),bg="white")
        sem.grid(row=1, column=2, padx=10,sticky=W)

        sem_combo=ttk.Combobox(currentcourse,textvariable=self.var_semester, font=("times new roman", 12, "bold"), state="readonly")
        sem_combo["values"]=("Select Semester","Semester 1","Semester 2")
        sem_combo.current(0)
        sem_combo.grid(row=1,column=3, padx=5, pady=10,sticky=W)

        #class information
        classinfo = LabelFrame(left_frame,bd=2,bg="azure",relief=RIDGE,text="Class Information", font=("times new roman",12,"bold"))
        classinfo.place(x=10, y=220, width=715, height=420)

        #PRN NO
        prn_no=Label(classinfo, text="PRN No", font=("times new roman",12,"bold"), bg="white")
        prn_no.grid(row=0, column=0, padx=10, pady=10, sticky=W)

        prn_no_entry=ttk.Entry(classinfo, width=20,textvariable=self.var_prn, font=("times new roman",12,"bold"))
        prn_no_entry.grid(row=0, column=1,padx=10, sticky=W)

        #Roll No
        roll_no=Label(classinfo, text="Roll No", font=("times new roman",12,"bold"), bg="white")
        roll_no.grid(row=0, column=2, padx=10, pady=10, sticky=W)

        roll_entry=ttk.Entry(classinfo, width=20,textvariable=self.var_roll, font=("times new roman",12,"bold"))
        roll_entry.grid(row=0, column=3,padx=10, sticky=W)

        #NAME
        name=Label(classinfo, text="Student Name", font=("times new roman",12,"bold"), bg="white")
        name.grid(row=1, column=0, padx=10, pady=10, sticky=W)

        name_entry=ttk.Entry(classinfo, width=20, textvariable=self.var_name,font=("times new roman",12,"bold"))
        name_entry.grid(row=1, column=1,padx=10, sticky=W)

        #Division
        division=Label(classinfo, text="Division", font=("times new roman",12,"bold"), bg="white")
        division.grid(row=1, column=2, padx=10, pady=10, sticky=W)

        division_combo=ttk.Combobox(classinfo, textvariable=self.var_div,font=("times new roman", 12, "bold"),width=20, state="readonly")
        division_combo["values"]=("Select Division","A","B", "C","D")
        division_combo.current(0)
        division_combo.grid(row=1, column=3, padx=2, pady=10, sticky=W)

        #Email
        email=Label(classinfo, text="Email ID", font=('times new roman',12,'bold'),bg="white")
        email.grid(row=2,column=0, padx=10, pady=10, sticky=W)

        email_entry=ttk.Entry(classinfo,textvariable=self.var_email, width=20, font=("times new roman",12,"bold"))
        email_entry.grid(row=2, column=1,padx=10, sticky=W)

        #Student Mobile Number
        mb_no=Label(classinfo, text="Mobile No", font=('times new roman',12,'bold'),bg="white")
        mb_no.grid(row=2,column=2, padx=10, pady=10, sticky=W)

        mb_no=ttk.Entry(classinfo, width=20, textvariable=self.var_mb,font=("times new roman",12,"bold"))
        mb_no.grid(row=2, column=3,padx=10, sticky=W)

        #Parents Mobile Number
        p_no=Label(classinfo, text="Parents Mobile No",font=('times new roman',12,'bold'),bg="white")
        p_no.grid(row=3,column=0, padx=10, pady=10, sticky=W)

        p_no=ttk.Entry(classinfo, width=20,textvariable=self.var_pmb,  font=("times new roman",12,"bold"))
        p_no.grid(row=3, column=1,padx=10, sticky=W)
        
        #button frames
        btn_frame=Frame(classinfo,bd=2,relief=RIDGE, bg="white")
        btn_frame.place(x=10, y=280, width=690, height=35)

        save_btn=Button(btn_frame,text="Save", command=self.add_data, width=25,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0 )

        update_btn=Button(btn_frame,text="Update",command=self.update_data,width=25,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=1)

        delete_btn=Button(btn_frame,text="Delete",command=self.delete_data,width=25,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        delete_btn.grid(row=0,column=2)

        btn_frame1=Frame(classinfo,bd=2,relief=RIDGE, bg="white")
        btn_frame1.place(x=10, y=320, width=690, height=35)
    
        takephoto_btn=Button(btn_frame1,text="Take Photo Sample",command=self.generate_dataset,width=37,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        takephoto_btn.grid(row=0,column=0)

        reset_btn=Button(btn_frame1,text="Reset",command=self.reset_data,width=37,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=1)

        #back button
        back_img = Image.open(r"D:\FaceDetection_attendance\Img\back.png") # Replace with your image path
        back_img = back_img.resize((35, 35), Image.ANTIALIAS)
        self.photoimage_back = ImageTk.PhotoImage(back_img)
        back_label_img = Label(image=self.photoimage_back, bg="white", cursor="hand2")
        back_label_img.place(x=10, y=10, width=35, height=35)
        back_label_img.bind("<Button-1>", lambda e: self.go_back())


        #updatephoto_btn=Button(btn_frame1,text="Update Photo Sample",width=37,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        #updatephoto_btn.grid(row=0,column=1)

        #Right Frame Search

        #table Frame
        tableframe = Frame(right_frame,bd=2,bg="black",relief=RIDGE)
        tableframe.place(x=10, y=200, width=715, height=460)

        scrollbar_x=Scrollbar(tableframe,orient=HORIZONTAL)
        scrollbar_y=Scrollbar(tableframe,orient=VERTICAL)

        self.student_table=ttk.Treeview(tableframe,columns=("Name","Roll No","PRN No","Class","Year","Semester","Division","Email ID","Mobile No","Parents Mobile No","Photo Sample"),xscrollcommand=scrollbar_x.set,yscrollcommand=scrollbar_y.set)
        scrollbar_x.pack(side=BOTTOM, fill=X)
        scrollbar_y.pack(side=RIGHT, fill=Y)
        scrollbar_x.config(command=self.student_table.xview)
        scrollbar_y.config(command=self.student_table.yview)

        #column names
        self.student_table.heading("Name", text="Name")
        self.student_table.heading("Roll No", text="Roll No")
        self.student_table.heading("PRN No", text="PRN No")   
        self.student_table.heading("Class", text="Class")
        self.student_table.heading("Year", text="Year")
        self.student_table.heading("Semester", text="Semester")   
        self.student_table.heading("Division", text="Division")
        self.student_table.heading("Email ID", text="Email ID")
        self.student_table.heading("Mobile No", text="Mobile No")
        self.student_table.heading("Parents Mobile No", text="Parents Mobile No")
        self.student_table.heading("Photo Sample", text="Photo Sample")
        self.student_table["show"]="headings"

        #size if columns
        self.student_table.column("Name", width=180)
        self.student_table.column("Roll No", width=100)
        self.student_table.column("PRN No", width=120)
        self.student_table.column("Class", width=80)
        self.student_table.column("Year", width=100)
        self.student_table.column("Semester", width=120)
        self.student_table.column("Division", width=100)
        self.student_table.column("Email ID", width=180)
        self.student_table.column("Mobile No", width=120)
        self.student_table.column("Parents Mobile No", width=120)
        self.student_table.column("Photo Sample", width=120)

        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()
 
    def add_data(self):
        if self.var_name.get()==" " or self.var_prn.get()==" " or self.var_roll.get()==" " or self.var_year.get()=="Select Year" or self.var_class.get()=="Select Class" or self.var_semester.get()=="Select Semester" or self.var_div.get()=="Select Division" or self.var_email.get()==" " or self.var_mb.get()==" " or self.var_pmb.get()==" " or self.var_photo.get()==" " :
            messagebox.showerror("Error","All Fields are Required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="system",password="sakshipawar",database="face_recoginition")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into student_details values(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",(
                                                                                                                        self.var_name.get(),
                                                                                                                        self.var_roll.get(),
                                                                                                                        self.var_prn.get(),
                                                                                                                        self.var_class.get(),
                                                                                                                        self.var_year.get(),    
                                                                                                                        self.var_semester.get(),
                                                                                                                        self.var_div.get(),
                                                                                                                        self.var_email.get(),
                                                                                                                        self.var_mb.get(),
                                                                                                                        self.var_pmb.get(),
                                                                                                                        self.var_photo.get()
                                                                                                        
                                                                                                                    
                                                                                                                     ))
                
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Student details has been added successfully",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due to :{str(es)}",parent=self.root)
    


    #Fetch data
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",user="system",password="sakshipawar",database="face_recoginition")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student_details")
        data=my_cursor.fetchall()

        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close()

    #get cursor
    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]

        self.var_name.set(data[0]),
        self.var_roll.set(data[1]),
        self.var_prn.set(data[2]),
        self.var_class.set(data[3]),
        self.var_year.set(data[4]),
        self.var_semester.set(data[5]),
        self.var_div.set(data[6]),
        self.var_email.set(data[7]),
        self.var_mb.set(data[8]),
        self.var_pmb.set(data[9]),
        self.var_photo.set(data[10])

 
    def update_data(self):
        if self.var_name.get() == "" or self.var_prn.get() == "" or self.var_roll.get() == "" or self.var_year.get() == "Select Year" or self.var_class.get() == "Select Class" or self.var_semester.get() == "Select Semester" or self.var_div.get() == "Select Division" or self.var_email.get() == "" or self.var_mb.get() == "" or self.var_pmb.get() == "" :
            messagebox.showerror("Error", "All Fields are Required", parent=self.root)
        else:
            try:
                update = messagebox.askyesno("Update", "Do you want to update this student details?", parent=self.root)
                if update > 0:
                    conn = mysql.connector.connect(host="localhost", user="system", password="sakshipawar", database="face_recoginition")
                    my_cursor = conn.cursor()
                    print("Updating student with Roll No:", self.var_roll.get())
                    my_cursor.execute("""
                        UPDATE student_details 
                        SET `Name`=%s, `Roll No`=%s, `PRN No`=%s, `Class`=%s, `Year`=%s, `Semester`=%s, `Division`=%s, `Email ID`=%s, `Mobile No`=%s, `Parents Mobile No`=%s, `Photo Sample`=%s 
                    WHERE `Roll No`=%s
                    """, (
                        self.var_name.get(),
                        self.var_roll.get(),
                        self.var_prn.get(),
                        self.var_class.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_div.get(),
                        self.var_email.get(),
                        self.var_mb.get(),
                        self.var_pmb.get(),
                        self.var_photo.get(),
                        self.var_roll.get()
                    ))
                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success", "Student details successfully updated", parent=self.root)
                else:
                    return
            except Exception as e:
                messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

    def delete_data(self):
        if self.var_roll.get() == "":
            messagebox.showerror("Error", "Student roll must be required", parent=self.root)
        else:
            try:
                delete = messagebox.askyesno("Student Delete Page", "Do you want to delete this student details?", parent=self.root)
                if delete > 0:
                    conn = mysql.connector.connect(host="localhost", user="system", password="sakshipawar", database="face_recoginition")
                    my_cursor = conn.cursor()
                    sql = "DELETE FROM student_details WHERE `Roll No` = %s"
                    val = (self.var_roll.get(),)
                    my_cursor.execute(sql, val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete", "Successfully deleted", parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

    def go_back(self): 
        self.root.destroy()

    def reset_data(self):
        self.var_name.set(""),
        self.var_roll.set(""),
        self.var_prn.set(""),
        self.var_class.set(""),   
        self.var_year.set(""),    
        self.var_semester.set(""),
        self.var_div.set(""),
        self.var_email.set(""),
        self.var_mb.set(""),
        self.var_pmb.set(""),
        self.var_photo.set("")
       
        messagebox.showinfo("Reset", "Form has been reset", parent=self.root)

    def generate_dataset(self):
        if self.var_name.get() == "" or self.var_prn.get() == "" or self.var_roll.get() == "" or self.var_year.get() == "Select Year" or self.var_class.get() == "Select Class" or self.var_semester.get() == "Select Semester" or self.var_div.get() == "Select Division" or self.var_email.get() == "" or self.var_mb.get() == "" or self.var_pmb.get() == "":
            messagebox.showerror("Error", "All Fields are Required", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", user="system", password="sakshipawar", database="face_recoginition")
                my_cursor = conn.cursor()
                my_cursor.execute("SELECT * FROM student_details")
                myresult = my_cursor.fetchall()
                id = 0
                for x in myresult:
                    id += 1
                my_cursor.execute("""
                    UPDATE student_details 
                    SET `Name`=%s, `Roll No`=%s, `PRN No`=%s, `Class`=%s, `Year`=%s, `Semester`=%s, `Division`=%s, `Email ID`=%s, `Mobile No`=%s, `Parents Mobile No`=%s, `Photo Sample`=%s 
                    WHERE `Roll No`=%s
                    """, (
                        self.var_name.get(),
                        self.var_roll.get(),
                        self.var_prn.get(),
                        self.var_class.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_div.get(),
                        self.var_email.get(),
                        self.var_mb.get(),
                        self.var_pmb.get(),
                        self.var_photo.get(),
                        self.var_roll.get()
                    ))
                conn.commit()
                self.fetch_data()
                conn.close()

                # Load predefined data on face frontals from OpenCV
                face_classifier = cv2.CascadeClassifier(r"C:\Users\Sakshi\AppData\Local\Programs\Python\Python39\Lib\site-packages\cv2\data\haarcascade_frontalface_default.xml")

                def face_cropped(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # Converting BGR images to gray
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)  
                    for (x, y, w, h) in faces:
                        face_cropped = img[y:y+h, x:x+w]
                        return face_cropped

                cap = cv2.VideoCapture(0)  # Web camera has value 0 #initializes the webcam capture and starts reading frames in a loop.
                img_id = 0
                while True:
                    ret, my_frame = cap.read()
                    if face_cropped(my_frame) is not None:  #
                        img_id += 1
                        face = cv2.resize(face_cropped(my_frame), (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                        person_dir = os.path.join("Data", "user_" + str(self.var_roll.get()))  # Person specific directory
                        if not os.path.exists(person_dir):
                            os.makedirs(person_dir)
                        file_name_path = os.path.join(person_dir, "user_" + str(self.var_roll.get()) + "." + str(img_id) + ".jpg")
                        cv2.imwrite(file_name_path, face)
                        cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)  # Ensure coordinates are correct
                        cv2.imshow("Cropped Face", face)

                    if cv2.waitKey(1) == 13 or int(img_id) == 100:
                        break
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result", "Generating dataset completed!!")
            except Exception as e:
                messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

    def show_frame(self, frame_class): 
        new_frame = frame_class(self) 
        if self.current_frame is not None: 
            self.current_frame.destroy() 
        self.current_frame = new_frame 
        self.current_frame.pack(fill="both", expand=True)

    def go_back(self): 
        self.root.destroy() # Close the current window 
        os.system('python main.py') # Open the main page
              
if __name__=="__main__":
    root=Tk()
    obj=Student(root)
    root.mainloop()