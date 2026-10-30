import os
from tkinter import *

root = Tk()
root.title("Image Editor")

# المسار كما هو في كودك الأصلي
image_path = os.path.abspath("1.png")
image = PhotoImage(file=image_path)

# --- الجهة اليسرى (Original Image + الأدوات) ---
if1 = Frame(root, bg="skyblue", bd=2, relief="groove")
if1.pack(side="left", fill="both", expand=True, padx=5, pady=5)

Label(if1, text="Original Image", bg="skyblue", fg="navy", font=("Arial", 11, "bold")).pack(pady=5)
lbl1 = Label(if1, image=image, bg="skyblue")
lbl1.image = image
lbl1.pack(pady=5)

Label(if1, text="Tools   Filters", bg="skyblue", font=("Arial", 10, "bold")).pack(anchor="w", padx=10, pady=(10, 2))
Radiobutton(if1, text="Resizing", bg="skyblue", value=1).pack(anchor="w", padx=15)
Radiobutton(if1, text="Rotating", bg="skyblue", value=2).pack(anchor="w", padx=15)

# --- الجهة اليمنى (Edited Image) ---
if2 = Frame(root, bg="lightgrey", bd=2, relief="groove")
if2.pack(side="right", fill="both", expand=True, padx=5, pady=5)

Label(if2, text="Edited Image", bg="lightgrey", fg="black", font=("Arial", 11, "bold")).pack(pady=5)
lbl2 = Label(if2, image=image, bg="lightgrey")
lbl2.image = image
lbl2.pack(expand=True, pady=10)

mainloop()
