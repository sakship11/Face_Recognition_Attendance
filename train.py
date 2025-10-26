
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np

class Train:
    def __init__(self, root):
        self.root = root  # root initialize
        self.root.geometry("1540x790+0+0")  # width, height, x-axis, y-axis
        self.root.title("Train Data")
        
        title_lbl = Label(self.root, text="TRAIN DATA SET", font=("times new roman", 45, "bold"), fg="blue")
        title_lbl.place(x=0, y=0, width=1530, height=45)

        train_btn = Button(self.root, text="Train Data", command=self.train_classifier, width=18, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        train_btn.place(x=670, y=600)

        img = Image.open(r"D:\FaceDetection_attendance\Img\pvpit.jpg")
        img = img.resize((1000, 500), Image.ANTIALIAS)  # antilias convert image high level to low level
        self.photoimg1 = ImageTk.PhotoImage(img)  # set image
        label1 = Label(self.root, image=self.photoimg1)
        label1.place(x=300, y=55, width=1000, height=500)

        back_img = Image.open(r"D:\FaceDetection_attendance\Img\back.png") # Replace with your image path
        back_img = back_img.resize((35, 35), Image.ANTIALIAS)
        self.photoimage_back = ImageTk.PhotoImage(back_img)
        back_label_img = Label(image=self.photoimage_back, bg="white", cursor="hand2")
        back_label_img.place(x=10, y=10, width=35, height=35)
        back_label_img.bind("<Button-1>", lambda e: self.go_back())

    def train_classifier(self):
        data_dir = "Data"
        faces = []
        ids = []

        for person in os.listdir(data_dir):
            person_path = os.path.join(data_dir, person)
            if os.path.isdir(person_path):
                for image in os.listdir(person_path):
                    img_path = os.path.join(person_path, image)
                    try:
                        img = Image.open(img_path).convert('L')  # Grayscale image
                        imageNp = np.array(img, 'uint8')
                        id = int(person.split('_')[1])  # Extract numeric ID from folder name like "user_3013"
                        faces.append(imageNp)
                        ids.append(id)
                        cv2.imshow("Training", imageNp)
                        cv2.waitKey(1)
                    except Exception as e:
                        print(f"Error opening image {img_path}: {e}")

        ids = np.array(ids)

        # Train the classifier
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.yml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed!")

    def go_back(self): 
        self.root.destroy() # Close the current window 
        os.system('python main.py') # Open the main page


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()


