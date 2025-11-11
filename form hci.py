import tkinter as tk
from tkinter import ttk

def submit():
    prefs = [o for o, v in zip(["Option 1","Option 2","Option 3"], [v1,v2,v3]) if v.get()]
    info = f"Name:{e1.get()}\nAge:{e2.get()}\nGender:{g.get()}\nPrefs:{', '.join(prefs)}"
    status.config(text=f"Submitted!\n{info}")

root = tk.Tk()
root.title("Redesigned GUI"); root.geometry("350x300")

nb = ttk.Notebook(root); nb.pack(fill='both', expand=True)
tab = ttk.Frame(nb); nb.add(tab, text="User Info")

f = ttk.Frame(tab, padding=10); f.pack(fill='both', expand=True)
for i, txt in enumerate(["Name:", "Age:", "Gender:", "Preferences:"]):
    ttk.Label(f, text=txt).grid(row=i, column=0, padx=5, pady=5, sticky='w')

e1, e2 = ttk.Entry(f), ttk.Entry(f)
e1.grid(row=0, column=1); e2.grid(row=1, column=1)

g = tk.StringVar()
for i, val in enumerate(["Male", "Female"], 1):
    ttk.Radiobutton(f, text=val, variable=g, value=val).grid(row=2, column=i, sticky='w')

v1, v2, v3 = tk.BooleanVar(), tk.BooleanVar(), tk.BooleanVar()
for i, (txt, var) in enumerate(zip(["Option 1","Option 2","Option 3"], [v1,v2,v3]), 1):
    ttk.Checkbutton(f, text=txt, variable=var).grid(row=3, column=i, sticky='w')

ttk.Button(f, text="Submit", command=submit).grid(row=4, column=0, columnspan=3, pady=10)
status = ttk.Label(root, text="Fill the form and submit", anchor='center', padding=5)
status.pack(side='bottom', fill='x')

root.mainloop()

