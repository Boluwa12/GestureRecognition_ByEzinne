import cv2
import tkinter as tk
from tkinter import filedialog, messagebox
import numpy as np
from PIL import Image, ImageTk


def find_face(frame):
    face_cascade = cv2.CascadeClassifier('c:/Users/CHIDIMA/ezinne/haarcascade_frontalface_default (1).xml')
    grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(grey, scaleFactor=1.1, minNeighbors=10, minSize=(30, 30))

    for (x, y, w, h) in faces:
            roi = frame[y:y+h, x:x+w]
            blurred_face = cv2.GaussianBlur(roi, (35, 35), 0)
            frame[y:y+h, x:x+w] = blurred_face  # Replace the face region with blurred one
     


def upload_vid():
    file = filedialog.askopenfilename(title="Select a working Video", filetypes=[('Video files', '*.mp4 *.avi *.mov')])
    
    if not file:
        messagebox.showerror("Error", "File not seen")

    cap = cv2.VideoCapture(file)
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    video_writer = cv2.VideoWriter("blurred.mp4", fourcc, fps, (frame_width, frame_height))


    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        """grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(grey, scaleFactor=1.1, minNeighbors=10, minSize=(30, 30))

        for (x, y, w, h) in faces:
            roi = frame[y:y+h, x:x+w]
            blurred_face = cv2.GaussianBlur(roi, (35, 35), 0)
            frame[y:y+h, x:x+w] = blurred_face  # Replace the face region with blurred one"""
        
        find_face(frame)
        video_writer.write(frame)
        messagebox.showinfo("Success", "Your file has been blurred and saved as 'blurred.mp4'")

        if cv2.waitKey(1) & 0xFF == 32:  
            break



def upload_img():
    file = filedialog.askopenfilename(title="Select a working Image", filetypes=[('Image files', '*.jpg *.png *.jpeg')])
    if file:
        #Here, you will detect faces with orb, sift or one of those stuff
        #Then, you will blur it with something more powerful than filter2D
        img = cv2.imread(file)
        blurred = find_face(img)
        
        img_pil = Image.fromarray(img)
        img_tk = ImageTk.PhotoImage(img_pil)
        img_label = tk.Label(root, image=img_tk)
        img_label.image = img_tk
        img_label.pack(padx=200, pady=200)

        if blurred is None:
            messagebox.showwarning("No face Detected", "The file chosen has no image detected, please choose another file with a valid human face")
        else:
            cv2.imwrite("blurred.png", blurred)
            messagebox.showinfo("Success", "Your file has been blurred and saved as 'blurred.png'")


root = tk.Tk()
root.title("Blurred faces")
root.geometry("800x800")

upload_label = tk.Label(root, text="Upload a video or image file", font=("Arial", 14))
upload_label.pack(pady=20)

image_button = tk.Button(root, text="Choose Image File", command=upload_img, bg="blue", fg="white", font=("Arial", 14))
video_button = tk.Button(root, text="Choose Video File", command=upload_vid, bg="blue", fg="white", font=("Arial", 14))

image_button.pack(pady=10)
video_button.pack(pady=10)

root.mainloop()


