import tkinter as tk
from tkinter import simpledialog
import json
import os

file_notes = "notes.json"

if os.path.exists(file_notes):
    with open(file_notes) as f:
        saved = json.load(f)
    notes = saved["notes"]
    categories = saved["categories"]
else:
    notes = []
    categories = ["General"]

def save_notes():
    with open(file_notes, "w") as f:
        json.dump({"notes": notes, "categories": categories}, f, indent=2)

def refresh_listbox():
    listbox.delete(0, tk.END)
    selected_cat = category_filter.get()
    for note in notes:
        if note["pinned"]:
            continue 
        if selected_cat == "All" or note["category"] == selected_cat:
            listbox.insert(tk.END, f"  [{note['category']}] {note['text']}")
            listbox.itemconfig(tk.END, bg="white")
    for note in notes:
        if not note["pinned"]:
            continue
        if selected_cat == "All" or note["category"] == selected_cat:
            listbox.insert(tk.END, f"📌 [{note['category']}] {note['text']}")
            listbox.itemconfig(tk.END, bg="#FDBEFF")

def get_real_index(display_index):
    selected_cat = category_filter.get()
    unpinned = [n for n in notes if not n["pinned"] and (selected_cat == "All" or n["category"] == selected_cat)]
    pinned = [n for n in notes if n["pinned"] and (selected_cat == "All" or n["category"] == selected_cat)]
    visible = unpinned + pinned
    target = visible[display_index]
    return notes.index(target)

def add_note():
    text = entry.get("1.0", tk.END).strip()
    if not text:
        return
    notes.append({"text": text, "category": cat_var.get(), "pinned": False})
    save_notes()
    refresh_listbox()
    entry.delete("1.0", tk.END)

def edit_note():
    selection = listbox.curselection()
    if not selection:
        return
    i = get_real_index(selection[0])
    new_text = simpledialog.askstring("Edit", "Edit note:", initialvalue=notes[i]["text"], parent=popup)
    if new_text:
        notes[i]["text"] = new_text.strip()
        save_notes()
        refresh_listbox()

def delete_note():
    selection = listbox.curselection()
    if not selection:
        return
    notes.pop(get_real_index(selection[0]))
    save_notes()
    refresh_listbox()

def pin_note():
    selection = listbox.curselection()
    if not selection:
        return
    i = get_real_index(selection[0])
    notes[i]["pinned"] = not notes[i]["pinned"]
    save_notes()
    refresh_listbox()

def add_category():
    name = simpledialog.askstring("New Category", "Category name:", parent=popup)
    if name and name.strip() not in categories:
        categories.append(name.strip())
        save_notes()
        cat_menu["menu"].add_command(label=name.strip(), command=lambda v=name.strip(): cat_var.set(v))
        filter_menu["menu"].add_command(label=name.strip(), command=lambda v=name.strip(): [category_filter.set(v), refresh_listbox()])

popup = tk.Tk()
popup.title("My Notebook")
popup.geometry("600x700")
popup.configure(bg="#C1CEFE")

tk.Label(popup, text="✨ My Notebook", font=("Times New Roman", 20, "bold"), bg="#C1CEFE", fg="#2D2D5E").pack(pady=(15, 2))
tk.Label(popup, text="your thoughts, organized", font=("Times New Roman", 9, "italic"), bg="#C1CEFE", fg="#758ECD").pack()

tk.Label(popup, text="Write a note:", font=("Times New Roman", 11), bg="#C1CEFE", fg="#2D2D5E").pack(pady=(12, 2))
entry = tk.Text(popup, width=50, height=5, font=("Times New Roman", 11), relief="flat", padx=8, pady=8)
entry.pack(padx=20)

cat_row = tk.Frame(popup, bg="#C1CEFE")
cat_row.pack(pady=6)
tk.Label(cat_row, text="Category:", font=("Times New Roman", 11), bg="#C1CEFE", fg="#2D2D5E").pack(side=tk.LEFT)
cat_var = tk.StringVar(value="General")
cat_menu = tk.OptionMenu(cat_row, cat_var, *categories)
cat_menu.config(bg="#A0DDFF", relief="flat", font=("Times New Roman", 10))
cat_menu.pack(side=tk.LEFT, padx=6)
tk.Button(cat_row, text="+ New Category", command=add_category, bg="#C5FFFC", relief="flat", font=("Times New Roman", 10), padx=6).pack(side=tk.LEFT)

btn_row = tk.Frame(popup, bg="#C1CEFE")
btn_row.pack(pady=8)
btn_style = {"relief": "flat", "padx": 12, "pady": 6, "font": ("Futura", 10, "bold")}
tk.Button(btn_row, text="➕ Add", command=add_note, bg="#758ECD", fg="white", **btn_style).pack(side=tk.LEFT, padx=4)
tk.Button(btn_row, text="✏️ Edit", command=edit_note, bg="#A0DDFF", fg="#2D2D5E", **btn_style).pack(side=tk.LEFT, padx=4)
tk.Button(btn_row, text="🗑️ Delete", command=delete_note, bg="#FF8FA3", fg="white", **btn_style).pack(side=tk.LEFT, padx=4)
tk.Button(btn_row, text="📌 Pin", command=pin_note, bg="#FDBEFF", fg="#2D2D5E", **btn_style).pack(side=tk.LEFT, padx=4)

filter_row = tk.Frame(popup, bg="#C1CEFE")
filter_row.pack(pady=(4, 0))
tk.Label(filter_row, text="Filter:", font=("Times New Roman", 10), bg="#C1CEFE", fg="#2D2D5E").pack(side=tk.LEFT)
category_filter = tk.StringVar(value="All")
filter_options = ["All"] + categories
filter_menu = tk.OptionMenu(filter_row, category_filter, *filter_options, command=lambda _: refresh_listbox())
filter_menu.config(bg="#C5FFFC", relief="flat", font=("Times New Roman", 10))
filter_menu.pack(side=tk.LEFT, padx=6)

listbox = tk.Listbox(popup, width=55, height=14, font=("Times New Roman", 11),
                      selectbackground="#758ECD", selectforeground="white", relief="flat", bd=0)
listbox.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

tk.Label(popup, text="📒 stay organized · stay inspired", font=("Times New Roman", 9, "italic"), bg="#C1CEFE", fg="#758ECD").pack(pady=(0, 10))

refresh_listbox()
popup.mainloop()