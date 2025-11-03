import tkinter as tk
def convert():
    try:
        inches = float(entry_inch.get())
        cm = inches * 2.54
        result_label.config(text=f"{inches} inches = {cm:.2f} cm")
    except ValueError:
        result_label.config(text="Please enter a valid number")
root = tk.Tk()
root.title("Inch to Centimeter Converter")
root.geometry("350x200")
title_label = tk.Label(root, text="Inch to Centimeter Converter", font=("Arial", 16, "bold"))
title_label.pack(pady=10)
frame = tk.Frame(root)
frame.pack(pady=5)
entry_label = tk.Label(frame, text="Enter length in inches:")
entry_label.grid(row=0, column=0, padx=5)
entry_inch = tk.Entry(frame, width=10)
entry_inch.grid(row=0, column=1, padx=5)
convert_button = tk.Button(root, text="Convert", command=convert)
convert_button.pack(pady=10)
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)
root.mainloop()
