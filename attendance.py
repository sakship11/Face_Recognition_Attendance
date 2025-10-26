
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import os
import cv2
import csv
from tkinter import filedialog
from datetime import datetime, timedelta
from time import strftime

mydata = []

class Attendance:
    def __init__(self, root):
        self.root = root  # root initialize
        self.root.geometry("1540x790+0+0")  # width, height, x-axis, y-axis
        self.root.title("Student Details")

        # text variables
        self.var_atten_name = StringVar()
        self.var_atten_prn = StringVar()
        self.var_atten_roll = StringVar()
        self.var_atten_class = StringVar()
        self.var_atten_time = StringVar()
        self.var_atten_date = StringVar()
        self.var_atten_mb = StringVar()
        self.var_atten_status = StringVar()

        main_frame = Frame(bd=2, bg="white")
        main_frame.place(x=0, y=0, width=1540, height=745)

        # left Side
        left_frame = LabelFrame(main_frame, bd=3, bg="white", relief=RIDGE, font=("times new roman", 16, "bold"))
        left_frame.place(x=5, y=5, width=750, height=700)

        left_insideframe = Frame(left_frame, bd=2, bg="white", relief=RIDGE)
        left_insideframe.place(x=10, y=10, width=710, height=600)

        # Student Name
        name = Label(left_insideframe, text="Student Name", font=("times new roman", 12, "bold"), bg="white")
        name.grid(row=0, column=0, padx=10, pady=20, sticky=W)

        name_entry = ttk.Entry(left_insideframe, textvariable=self.var_atten_name, width=20, font=("times new roman", 12, "bold"))
        name_entry.grid(row=0, column=1, padx=20, sticky=W)

        # PRN No
        attn_prn_no = Label(left_insideframe, text="PRN No", font=("times new roman", 12, "bold"), bg="white")
        attn_prn_no.grid(row=0, column=2, padx=20, pady=20, sticky=W)

        attn_prn_no_entry = ttk.Entry(left_insideframe, textvariable=self.var_atten_prn, width=20, font=("times new roman", 12, "bold"))
        attn_prn_no_entry.grid(row=0, column=3, padx=20, sticky=W)

        # Roll No
        attn_roll_no = Label(left_insideframe, text="Roll No", font=("times new roman", 12, "bold"), bg="white")
        attn_roll_no.grid(row=1, column=0, padx=20, pady=20, sticky=W)

        attn_roll_entry = ttk.Entry(left_insideframe, textvariable=self.var_atten_roll, width=20, font=("times new roman", 12, "bold"))
        attn_roll_entry.grid(row=1, column=1, padx=20, sticky=W)

        # Time
        timelabel = Label(left_insideframe, text="Time", font=("times new roman", 12, "bold"), bg="white")
        timelabel.grid(row=1, column=2, padx=20, pady=20, sticky=W)

        timelabel_entry = ttk.Entry(left_insideframe, textvariable=self.var_atten_time, width=20, font=("times new roman", 12, "bold"))
        timelabel_entry.grid(row=1, column=3, padx=20, sticky=W)

        # Date
        datelabel = Label(left_insideframe, text="Date", font=("times new roman", 12, "bold"), bg="white")
        datelabel.grid(row=2, column=0, padx=20, pady=20, sticky=W)

        datelabel_entry = ttk.Entry(left_insideframe, textvariable=self.var_atten_date, width=20, font=("times new roman", 12, "bold"))
        datelabel_entry.grid(row=2, column=1, padx=20, sticky=W)

        # Mobile No
        mb_no = Label(left_insideframe, text="Mobile No", font=("times new roman", 12, "bold"), bg="white")
        mb_no.grid(row=2, column=2, padx=20, pady=20, sticky=W)

        mb_no_entry = ttk.Entry(left_insideframe, textvariable=self.var_atten_mb, width=20, font=("times new roman", 12, "bold"))
        mb_no_entry.grid(row=2, column=3, padx=20, sticky=W)

        # Attendance Status
        attn_label = Label(left_insideframe, text="Attendance Status", font=("times new roman", 12, "bold"), bg="white")
        attn_label.grid(row=3, column=0, padx=20, pady=20, sticky=W)

        division_combo = ttk.Combobox(left_insideframe, textvariable=self.var_atten_status, font=("times new roman", 12, "bold"), width=20, state="readonly")
        division_combo["values"] = ("Status", "Present", "Late")
        division_combo.current(0)
        division_combo.grid(row=3, column=1, padx=2, pady=20, sticky=W)

        # Button frames
        btn_frame = Frame(left_insideframe, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=10, y=500, width=690, height=35)

        imp_btn = Button(btn_frame, text="Import CSV", command=self.importCsv, width=38, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        imp_btn.grid(row=0, column=0)

        exp_btn = Button(btn_frame, text="Export CSV", command=self.exportCsv, width=38, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        exp_btn.grid(row=0, column=1)

        '''update_btn = Button(btn_frame, text="Update", width=18, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        update_btn.grid(row=0, column=2)

        reset_btn = Button(btn_frame, text="Reset", width=18, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        reset_btn.grid(row=0, column=3)'''

        back_img = Image.open(r"D:\FaceDetection_attendance\Img\back.png") # Replace with your image path
        back_img = back_img.resize((35, 35), Image.ANTIALIAS)
        self.photoimage_back = ImageTk.PhotoImage(back_img)
        back_label_img = Label(main_frame, image=self.photoimage_back, bg="white", cursor="hand2")
        back_label_img.place(x=10, y=5, width=35, height=35)
        back_label_img.bind("<Button-1>", lambda e: self.go_back())

        # Right Side
        right_frame = LabelFrame(main_frame, bd=3, bg="white", relief=RIDGE, text="Student Attendance", font=("times new roman", 16, "bold"))
        right_frame.place(x=770, y=5, width=750, height=700)

        table_frame = Frame(right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=10, y=10, width=720, height=600)

        # Scroll Bar
        scrollbar_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scrollbar_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.AttendanceReportTable = ttk.Treeview(table_frame, column=("Name", "PRN No", "Roll No", "Class","Mobile No",  "Time", "Date", "Attendance","Late"), xscrollcommand=scrollbar_x.set, yscrollcommand=scrollbar_y.set)

        scrollbar_x.pack(side=BOTTOM, fill=X)
        scrollbar_y.pack(side=RIGHT, fill=Y)
        scrollbar_x.config(command=self.AttendanceReportTable.xview)
        scrollbar_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("Name", text="Name")
        self.AttendanceReportTable.heading("PRN No", text="PRN No")
        self.AttendanceReportTable.heading("Roll No", text="Roll No")
        self.AttendanceReportTable.heading("Class", text="Class")
        self.AttendanceReportTable.heading("Time", text="Time")
        self.AttendanceReportTable.heading("Date", text="Date")
        self.AttendanceReportTable.heading("Mobile No", text="Mobile No")
        self.AttendanceReportTable.heading("Attendance", text="Attendance")

        self.AttendanceReportTable["show"] = "headings"

        self.AttendanceReportTable.column("Name", width=180)
        self.AttendanceReportTable.column("PRN No", width=180)
        self.AttendanceReportTable.column("Roll No", width=100)
        self.AttendanceReportTable.column("Class", width=80)
        self.AttendanceReportTable.column("Time", width=100)
        self.AttendanceReportTable.column("Date", width=100)
        self.AttendanceReportTable.column("Mobile No", width=180)
        self.AttendanceReportTable.column("Attendance", width=180)
        
        self.AttendanceReportTable.pack(fill=BOTH, expand=1)
        self.AttendanceReportTable.bind("<ButtonRelease-1>", self.get_cursor)

        # fetch data
    '''def fetchdata(self, rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("", END, values=i)'''
    def fetchdata(self, rows): 
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children()) 
        lecture_times = [ 
            ("10:00:00", "11:00:00"), 
            ("11:00:00", "12:00:00"), 
            ("12:45:00", "13:45:00"), 
            ("13:45:00", "14:45:00"), 
            ("15:00:00", "16:00:00"), 
            ("16:00:00", "17:00:00") 
        ] 
        for i in rows: 
            if len(i) > 5:
                try:
                    attendance_time = datetime.strptime(i[5], "%H:%M:%S").time() 
                    for start, end in lecture_times: 
                        start_time = datetime.strptime(start, "%H:%M:%S").time() 
                        end_time = datetime.strptime(end, "%H:%M:%S").time() 
                        late_cutoff = (datetime.strptime(start, "%H:%M:%S") + timedelta(minutes=10)).time() # Cutoff time for being late 
                        
                        if start_time <= attendance_time <= end_time: 
                            if attendance_time > late_cutoff and i[7] == "Present": 
                                i[7] = "Late" 
                            break 
                    self.AttendanceReportTable.insert("", END, values=i)
                except ValueError:
                    print(f"Incorrect time format in row: {i}")
            else:
                print(f"Row does not have enough columns: {i}")

    # import csv
    def importCsv(self):
        global mydata
        mydata.clear()
        fin = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV file", "*.csv"), ("All File", "*.*")), parent=self.root)
        with open(fin) as myfile:
            csvread = csv.reader(myfile, delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchdata(mydata)

    # export csv
    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No Data Found", parent=self.root)
                return False
            fin = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV", filetypes=(("CSV file", "*.csv"), ("All File", "*.*")), parent=self.root)
            with open(fin, mode="w", newline="") as myfile:
                exp_write = csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export", "Your data has been exported to " + os.path.basename(fin) + " successfully")
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_row = self.AttendanceReportTable.focus()
        content = self.AttendanceReportTable.item(cursor_row)
        rows = content['values']

        self.var_atten_name.set(rows[0])
        self.var_atten_prn.set(rows[1])
        self.var_atten_roll.set(rows[2])
        self.var_atten_class.set(rows[3])
        self.var_atten_mb.set(rows[4])
        self.var_atten_time.set(rows[5])
        self.var_atten_date.set(rows[6]) 
        self.var_atten_status.set(rows[7])

    def go_back(self): 
        self.root.destroy() # Close the current window 
        os.system('python main.py') # Open the main page    

if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
