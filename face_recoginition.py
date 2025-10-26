
from tkinter import *
from tkinter import ttk
import cv2
import os
import numpy as np
from PIL import Image, ImageTk
from tkinter import Label, Button, messagebox
import mysql.connector
from datetime import datetime, timedelta

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1540x790+0+0")
        self.root.title("Face recognition")

        self.last_marked_time = None

        title_lbl = Label(text="FACE RECOGNITION", font=("times new roman", 30, "bold"), bg="white", fg="blue")
        title_lbl.place(x=0, y=0, width=1540, height=45)

        img_1 = Image.open(r"D:\FaceDetection_attendance\Img\face_detect.png")
        img_1 = img_1.resize((400, 400), Image.ANTIALIAS)
        self.photoimg1 = ImageTk.PhotoImage(img_1)
        label1 = Label(self.root, image=self.photoimg1)
        label1.place(x=600, y=100, width=400, height=400)

        save_btn = Button(text="Face Recognition", command=self.face_recog, width=18, font=("times new roman", 12, "bold"), bg="red", fg="white")
        save_btn.place(x=700, y=570, width=200, height=40)

        back_img = Image.open(r"D:\FaceDetection_attendance\Img\back.png") # Replace with your image path
        back_img = back_img.resize((35, 35), Image.ANTIALIAS)
        self.photoimage_back = ImageTk.PhotoImage(back_img)
        back_label_img = Label(image=self.photoimage_back, bg="white", cursor="hand2")
        back_label_img.place(x=10, y=10, width=35, height=35)
        back_label_img.bind("<Button-1>", lambda e: self.go_back())


        # Bind the window close event to the on_closing method 
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing) 
    def on_closing(self): 
        print("Closing the application...")  
        self.root.destroy()
    
    # Attendance
    '''def mark_attendance(self, n, p, r, c, m):
        with open("Pvpit.csv", "r+", newline="\n") as f:
            myDataList = f.readlines()
            name_list = [line.strip().split(",") for line in myDataList]
            if all([n != entry[0] or p != entry[1] or r != entry[2] or c != entry[3] or m != entry[4] for entry in name_list]):
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")
                f.writelines(f"\n{n},{p},{r},{c},{m},{dtString},{d1},Present")'''
    def mark_attendance(self, n, p, r, c, m): 
        current_time = datetime.now() #fetches the current date and time.
        if not self.last_marked_time or (current_time - self.last_marked_time) > timedelta(hours=1): 
            try: 
                with open("Pvpit.csv", "a+", newline="\n") as f: 
                    d1 = current_time.strftime("%d/%m/%Y") 
                    dtString = current_time.strftime("%H:%M:%S") 
                    f.write(f"\n{n},{p},{r},{c},{m},{dtString},{d1},Present") 
                    self.last_marked_time = current_time # Update the last marked time 
            except Exception as e: 
                print(f"Error marking attendance: {e}")

    def draw_boundary(self, img, classifier, scaleFactor, minNeighbors, color, text, clf):
        gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors) # scaleFactor & minNeighbors parameters control the accuracy and performance of the face detection.
        coord = []

        for (x, y, w, h) in features:
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
            id, predict = clf.predict(gray_image[y:y + h, x:x + w])
            confidence = int((100 * (1 - predict / 300)))

            conn = mysql.connector.connect(host="localhost", user="system", password="sakshipawar", database="face_recoginition")
            my_cursor = conn.cursor()

            def fetch_field(query, id):
                try:
                    my_cursor.execute(query, (str(id),))
                    result = my_cursor.fetchone()
                    return result[0] if result else "Not Available"
                except Exception as e:
                    print(f"Error fetching field: {e}")
                    return "Not Available"

            n = fetch_field("select Name from student_details where `Roll No`=%s", id)
            r = fetch_field("select `Roll No` from student_details where `Roll No`=%s", id)
            p = fetch_field("select `PRN No` from student_details where `Roll No`=%s", id)
            c = fetch_field("select Class from student_details where `Roll No`=%s", id)
            m = fetch_field("select `Mobile No` from student_details where `Roll No`=%s", id)

            conn.close()

            if confidence > 80:  
                cv2.putText(img, f"Name:{n}", (x, y - 105), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                cv2.putText(img, f"PRN No:{p}", (x, y - 85), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                cv2.putText(img, f"Roll No:{r}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                cv2.putText(img, f"Class:{c}", (x, y - 25), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                cv2.putText(img, f"Mobile No:{m}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                self.mark_attendance(n, p, r, c, m)
            else:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                cv2.putText(img, "Unknown Face", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)

            coord = [x, y, w, h]
        return coord

    def recognize(self, img, clf, faceCascade):
        coord = self.draw_boundary(img, faceCascade, 1.1, 10, (255, 25, 255), "Face", clf)
        return img

    def face_recog(self):
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml") # Load the Haar Cascade classifier
        clf = cv2.face.LBPHFaceRecognizer_create() # Initialize the Local Binary Patterns Histogram (LBPH)
        clf.read("classifier.yml")
        video_cap = cv2.VideoCapture(0)

        while True:
            ret, img = video_cap.read()
            if not ret:
                print("Failed to grab frame")
                break
            img = self.recognize(img, clf, faceCascade)
            cv2.imshow("Welcome To Face Recognition", img)
            if cv2.waitKey(1) == 13:
                break

        video_cap.release()
        cv2.destroyAllWindows()

    def go_back(self): 
        self.root.destroy() # Close the current window 
        os.system('python main.py') # Open the main page


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()



