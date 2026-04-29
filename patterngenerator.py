from tkinter import *

def generate_pattern():
    output.delete("1.0", END)
    rows = 5
    choice = pattern.get()
    result = ""

    if choice == "Star Triangle":
        for i in range(1, rows + 1):
            for j in range(i):
                result += "* "
            result += "\n"

    elif choice == "Inverted Star":
        for i in range(rows, 0, -1):
            for j in range(i):
                result += "* "
            result += "\n"

    elif choice == "Number Triangle":
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                result += str(j) + " "
            result += "\n"

    elif choice == "Same Number Pattern":
        for i in range(1, rows + 1):
            for j in range(i):
                result += str(i) + " "
            result += "\n"

    elif choice == "Pyramid Star":
        for i in range(1, rows + 1):
            result += " " * (rows - i) + "* " * i + "\n"

    output.insert(END, result)

# Main window
root = Tk()
root.title("Pattern Generator")
root.geometry("400x400")

# Title
Label(root, text="Pattern Generator", font=("Arial", 16, "bold")).pack(pady=10)

# Dropdown menu
pattern = StringVar()
pattern.set("Star Triangle")

options = ["Star Triangle", "Inverted Star", "Number Triangle",
           "Same Number Pattern", "Pyramid Star"]

OptionMenu(root, pattern, *options).pack(pady=10)

# Button
Button(root, text="Generate", command=generate_pattern).pack(pady=10)

# Output box
output = Text(root, height=12, width=35)
output.pack(pady=10)

root.mainloop()