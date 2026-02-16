import tkinter as tk

try:
    root = tk.Tk()
    root.title("Test Window")
    print("Tkinter is working correctly!")
    root.destroy()
except Exception as e:
    print(f"Tkinter is broken: {e}")