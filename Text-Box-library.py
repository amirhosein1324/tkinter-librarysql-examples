import LibraryDataAdapter
import model
import sqlite3
import tkinter as tk


connection = sqlite3.connect("NewLibrary.db")
cursor = connection.cursor()

model.Book.books = LibraryDataAdapter.BookDataAdapter.get_all()
s = LibraryDataAdapter.AuthorDataAdapter.search("")
st1 = ""
for i in s:
    st1 += "id: {}, name: {}, birthdate: {}, nationality: {} \n".format(
        i.id, i.name, i.birthdate, i.nationality)


root = tk.Tk()
root.geometry("500x600")


def save():
    v1 = input1.get()
    v2 = input2.get()
    v3 = input3.get()
    a1 = model.Author(None, v1, v2, v3)
    a2 = LibraryDataAdapter.AuthorDataAdapter.insert(a1)
    s = LibraryDataAdapter.AuthorDataAdapter.search("")
    st1 = ""
    for i in s:
        st1 += "id: {}, name: {}, birthdate: {}, nationality: {} \n".format(
            i.id, i.name, i.birthdate, i.nationality)
    ar2.config(state=tk.NORMAL)

    ar2.delete('1.0', tk.END)
    ar2.insert(tk.END, st1)
    ar2.config(state=tk.DISABLED)

    input1.delete(0, tk.END)
    input2.delete(0, tk.END)
    input3.delete(0, tk.END)


root.grid_rowconfigure(0, weight=1)
root.grid_rowconfigure(1, weight=1)
root.grid_rowconfigure(2, weight=1)
root.grid_rowconfigure(3, weight=1)
root.grid_rowconfigure(4, weight=1)
root.grid_rowconfigure(5, weight=1)
root.grid_rowconfigure(6, weight=1)
root.grid_rowconfigure(7, weight=1)
root.grid_rowconfigure(8, weight=1)
root.grid_rowconfigure(9, weight=1)
root.grid_rowconfigure(10, weight=20)
root.grid_rowconfigure(11, weight=20)
root.grid_rowconfigure(12, weight=1)
root.grid_rowconfigure(13, weight=1)


root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=3)
root.grid_columnconfigure(3, weight=1)

text1 = tk.Label(root, text="name :",)
text1.grid(row=2, column=1)
input1 = tk.Entry(root)
input1.grid(row=2, column=2, sticky="nsew")
#
text2 = tk.Label(root, text="birthdate :",)
text2.grid(row=4, column=1)
input2 = tk.Entry(root)
input2.grid(row=4, column=2, sticky="nsew")

text3 = tk.Label(root, text="nationality :",)
text3.grid(row=6, column=1)
input3 = tk.Entry(root)
input3.grid(row=6, column=2, sticky="nsew")

buuton1 = tk.Button(root, text="save", bg="#1b5fc4", fg="white", command=save)
buuton1.grid(row=9, column=1, sticky="nsew",)

text_frame = tk.Frame(root)

text_frame.grid(row=10, column=1, columnspan=4, sticky="nsew", padx=5, pady=5)


scrollbar = tk.Scrollbar(text_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)


ar2 = tk.Text(
    text_frame,
    wrap=tk.WORD,
    font=("Courier New", 8),
    yscrollcommand=scrollbar.set
)
ar2.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)


scrollbar.config(command=ar2.yview)


ar2.insert(tk.END, st1)

ar2.config(state=tk.DISABLED)

root.mainloop()
