from tkinter import *
from tkinter import ttk, messagebox
import csv
import os

class StudentMS:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("800x400")
        self.root.minsize(800, 400)  # Minimum size
        self.root.maxsize(1200, 600) # Maximum expandable size

        # Variables
        self.id_var = StringVar()
        self.name_var = StringVar()
        self.age_var = StringVar()
        self.course_var = StringVar()
        self.search_var = StringVar()

        # ===== Left Frame =====
        form_frame = Frame(root, bd=2, relief=RIDGE, padx=10, pady=10)
        form_frame.place(x=10, y=10, width=300, height=350)

        Label(form_frame, text="ID").grid(row=0, column=0, pady=5, sticky=W)
        Entry(form_frame, textvariable=self.id_var).grid(row=0, column=1)

        Label(form_frame, text="Name").grid(row=1, column=0, pady=5, sticky=W)
        Entry(form_frame, textvariable=self.name_var).grid(row=1, column=1)

        Label(form_frame, text="Age").grid(row=2, column=0, pady=5, sticky=W)
        Entry(form_frame, textvariable=self.age_var).grid(row=2, column=1)

        Label(form_frame, text="Course").grid(row=3, column=0, pady=5, sticky=W)
        Entry(form_frame, textvariable=self.course_var).grid(row=3, column=1)

        Button(form_frame, text="Add", width=12, command=self.add_data, bg="green", fg="white").grid(row=4, column=0, pady=10)
        Button(form_frame, text="Update", width=12, command=self.update_data, bg="orange").grid(row=4, column=1, pady=10)
        Button(form_frame, text="Delete", width=12, command=self.delete_data, bg="red", fg="white").grid(row=5, column=0, pady=5)
        Button(form_frame, text="Clear", width=12, command=self.clear).grid(row=5, column=1, pady=5)

        # ===== Right Frame =====
        table_frame = Frame(root, bd=2, relief=RIDGE)
        table_frame.place(x=320, y=50, width=460, height=310)

        # Search
        Label(root, text="Search Name:").place(x=320, y=20)
        Entry(root, textvariable=self.search_var).place(x=420, y=20)
        Button(root, text="Search", command=self.search).place(x=600, y=16)

        # Table with Scrollbars
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)

        self.table = ttk.Treeview(table_frame, columns=("ID", "Name", "Age", "Course"),
                                  show="headings",
                                  yscrollcommand=scroll_y.set,
                                  xscrollcommand=scroll_x.set)
        scroll_y.config(command=self.table.yview)
        scroll_x.config(command=self.table.xview)

        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.pack(side=BOTTOM, fill=X)
        self.table.pack(fill=BOTH, expand=1)

        for col in ("ID", "Name", "Age", "Course"):
            self.table.heading(col, text=col)
            self.table.column(col, width=100)

        self.table.bind("<ButtonRelease-1>", self.get_cursor)

        # Load CSV Data
        self.load_data()

    # ===== CSV Functions =====
    def load_data(self):
        if os.path.exists("students.csv"):
            with open("students.csv", "r") as f:
                for row in csv.reader(f):
                    self.table.insert("", END, values=row)

    def save_data(self):
        with open("students.csv", "w", newline="") as f:
            writer = csv.writer(f)
            for row in self.table.get_children():
                writer.writerow(self.table.item(row)['values'])

    # ===== CRUD =====
    def add_data(self):
        if self.id_var.get() and self.name_var.get():
            self.table.insert("", END, values=(self.id_var.get(), self.name_var.get(),
                                               self.age_var.get(), self.course_var.get()))
            self.save_data()
            self.clear()
        else:
            messagebox.showerror("Error", "ID and Name are required!")

    def update_data(self):
        selected = self.table.focus()
        if selected:
            self.table.item(selected, values=(self.id_var.get(), self.name_var.get(),
                                              self.age_var.get(), self.course_var.get()))
            self.save_data()
            self.clear()
        else:
            messagebox.showwarning("Warning", "Select a row to update")

    def delete_data(self):
        selected = self.table.focus()
        if selected:
            self.table.delete(selected)
            self.save_data()
            self.clear()

    def get_cursor(self, event):
        row = self.table.item(self.table.focus())['values']
        if row:
            self.id_var.set(row[0])
            self.name_var.set(row[1])
            self.age_var.set(row[2])
            self.course_var.set(row[3])

    def clear(self):
        self.id_var.set("")
        self.name_var.set("")
        self.age_var.set("")
        self.course_var.set("")

    def search(self):
        name = self.search_var.get().lower()
        for row in self.table.get_children():
            values = self.table.item(row)['values']
            if name in str(values[1]).lower():
                self.table.selection_set(row)
                self.table.focus(row)
                break

# ===== Run =====
if __name__ == "__main__":
    root = Tk()
    app = StudentMS(root)
    root.mainloop()