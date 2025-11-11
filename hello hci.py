import tkinter as tk

# Function to update label when button is pressed
def update_label():
    user_input = entry.get()  # Get the text from the entry field
    label.config(text=f"Hello, {user_input}!")  # Update label text

# Create the main window
root = tk.Tk()
root.title("Simple UI Example")  # Title of the window
root.geometry("300x200")  # Size of the window

# Create a label
label = tk.Label(root, text="Enter your name:", font=("Helvetica", 12))
label.pack(pady=10)  # Pack the label into the window with padding

# Create an entry field (text box)
entry = tk.Entry(root, font=("Helvetica", 12))
entry.pack(pady=10)  # Pack the entry box into the window with padding

# Create a button
button = tk.Button(root, text="Say Hello", command=update_label, font=("Helvetica", 12))
button.pack(pady=10)  # Pack the button into the window with padding

# Run the Tkinter event loop
root.mainloop()

