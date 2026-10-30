import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.geometry("500x350")

# 1. مدخلات البيانات
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="ID:").grid(row=0, column=0)
e_id = tk.Entry(frame, width=8)
e_id.grid(row=0, column=1)

tk.Label(frame, text="Name:").grid(row=0, column=2)
e_name = tk.Entry(frame, width=12)
e_name.grid(row=0, column=3)

tk.Label(frame, text="Dept:").grid(row=0, column=4)
e_dept = tk.Entry(frame, width=10)
e_dept.grid(row=0, column=5)

# 2. إنشاء الجدول
tree = ttk.Treeview(root, columns=("id", "name", "dept"), show="headings", height=8)
for col in ("id", "name", "dept"):
    tree.heading(col, text=col.upper())
    tree.column(col, width=120, anchor="center")
tree.pack(pady=10)

# 3. الدوال البرمجية للعمليات
def add():
    # إضافة صف جديد للجدول
    tree.insert("", "end", values=(e_id.get(), e_name.get(), e_dept.get()))

def update():
    # تعديل الصف المحدد
    selected = tree.selection()
    if selected:
        tree.item(selected[0], values=(e_id.get(), e_name.get(), e_dept.get()))

def delete():
    # حذف الصف المحدد
    selected = tree.selection()
    if selected:
        tree.delete(selected[0])

# عند الضغط على أي عنصر بالجدول، يتم تعبئة الحقول تلقائياً
def select_row(e):
    selected = tree.selection()
    if selected:
        vals = tree.item(selected[0], "values")
        e_id.delete(0, 'end'); e_id.insert(0, vals[0])
        e_name.delete(0, 'end'); e_name.insert(0, vals[1])
        e_dept.delete(0, 'end'); e_dept.insert(0, vals[2])

tree.bind("<<TreeviewSelect>>", select_row)

# 4. أزرار التحكم
btn_frame = tk.Frame(root)
btn_frame.pack()

tk.Button(btn_frame, text="إضافة", bg="green", fg="white", command=add).pack(side="left", padx=5)
tk.Button(btn_frame, text="تعديل", bg="blue", fg="white", command=update).pack(side="left", padx=5)
tk.Button(btn_frame, text="حذف", bg="red", fg="white", command=delete).pack(side="left", padx=5)

root.mainloop()
