import tkinter as tk
from tkinter import filedialog
import cv2
from PIL import Image, ImageTk
from image_processing import (
    grayscale, blur, median_blur, edges,
    threshold, adaptive_threshold,
    dilation, erosion, sharpen,
    laplacian, sobel, invert,
    histogram_equalization
)
IMAGE_W = 180
IMAGE_H = 120
window = tk.Tk()
window.title("Image Processing Application")
window.geometry("800x520")
window.resizable(False, False)
tk.Label(
    window,
    text="Image Processing Application",
    font=("Arial", 16, "bold")
).pack(pady=6)
images_frame = tk.Frame(window)
images_frame.pack(pady=5)
tk.Label(images_frame, text="Before", font=("Arial", 11, "bold"))\
    .grid(row=0, column=0, padx=30)
tk.Label(images_frame, text="After", font=("Arial", 11, "bold"))\
    .grid(row=0, column=1, padx=30)
before_label = tk.Label(images_frame, relief="solid")
before_label.grid(row=1, column=0, padx=10, pady=5)
after_label = tk.Label(images_frame, relief="solid")
after_label.grid(row=1, column=1, padx=10, pady=5)
img = None
processed_img = None
filter_buttons = []
def upload_image():
    global img, processed_img
    path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.png *.jpeg")]
    )
    if path:
        img = cv2.imread(path)
        processed_img = None
        show_image(img, before_label)
def show_image(image, label):
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    image = cv2.resize(image, (IMAGE_W, IMAGE_H))
    image = Image.fromarray(image)
    image = ImageTk.PhotoImage(image)
    label.config(image=image)
    label.image = image
def apply_filter(func, active_btn):
    global processed_img
    if img is None:
        return
    for b in filter_buttons:
        b.config(bg="SystemButtonFace")
    active_btn.config(bg="light green")
    processed_img = func(img)
    show_image(processed_img, after_label)
def save_image():
    if processed_img is None:
        return
    path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[
            ("PNG Image", "*.png"),
            ("JPEG Image", "*.jpg")
        ]
    )
    if path:
        cv2.imwrite(path, processed_img)
buttons_frame = tk.Frame(window)
buttons_frame.pack(pady=10)

tk.Button(
    buttons_frame,
    text="Upload Image",
    width=16,
    command=upload_image
).grid(row=0, column=0, columnspan=5, pady=6)
def make_filter_button(text, func, row, col):
    btn = tk.Button(buttons_frame, text=text, width=14)
    btn.config(command=lambda: apply_filter(func, btn))
    btn.grid(row=row, column=col, padx=4, pady=4)
    filter_buttons.append(btn)
make_filter_button("Grayscale", grayscale, 1, 0)
make_filter_button("Blur", blur, 1, 1)
make_filter_button("Median Blur", median_blur, 1, 2)
make_filter_button("Edges", edges, 1, 3)
make_filter_button("Sobel", sobel, 2, 0)
make_filter_button("Laplacian", laplacian, 2, 1)
make_filter_button("Sharpen", sharpen, 2, 2)
make_filter_button("Threshold", threshold, 3, 0)
make_filter_button("Adaptive Th", adaptive_threshold, 3, 1)
make_filter_button("Dilation", dilation, 3, 2)
make_filter_button("Erosion", erosion, 3, 3)
make_filter_button("Invert", invert, 4, 1)
make_filter_button("Histogram EQ", histogram_equalization, 4, 2)
tk.Button(
    buttons_frame,
    text="Save Image",
    width=20,
    bg="#d9ead3",
    command=save_image
).grid(row=5, column=0, columnspan=5, pady=10)
window.mainloop()

