# It's time to see one of the ways python handles GUIs. We are going to spend a bit of time playing with a python package called tkinter for building GUIs

# Create a new python script
# Import tkinter
import tkinter as tk
# First Task
# Pack an entry, button and two label widgets into your script
# When the button is clicked, put the current text in the Entry into the 2nd Label widget

# Create the main window
root = tk.Tk()
root.title("Tkinter Assignment")
root.geometry("500x400")

# first label
label1 = tk.Label(root, text="Enter text:", font=("Arial", 12))

# entry widget
entry = tk.Entry(root, font=("Arial", 12), width=30)

# button that copies entry text to label2
def copy_to_label():
    label2.config(text=entry.get())

button = tk.Button(root, text="Copy Text", command=copy_to_label, font=("Arial", 10), padx=10)

# second label to display the copied text
label2 = tk.Label(root, text="Copied text will appear here", font=("Arial", 12), fg="blue")

# Second Task
# There are many tkinter widgets
# Discover and add 3 more tkinter controls to your window
# See the link below for some examples of widgets
# Add functionality to each widget that shows off it's proper usage in some way
# i.e. Maybe you add a slider widget with a button that prints it's current value

# Widget 1: Scale (Slider that displays current value)
scale_label = tk.Label(root, text="Slider (0-100):", font=("Arial", 11))
scale = tk.Scale(root, from_=0, to=100, orient=tk.HORIZONTAL, length=200)
scale.set(50)
scale_value_label = tk.Label(root, text="Value: 50", font=("Arial", 10), fg="green")

def update_scale_label(value):
    scale_value_label.config(text=f"Value: {value}")

scale.config(command=update_scale_label)

# Widget 2: Checkbutton (tgggles a label visibility)
check_var = tk.BooleanVar(value=False)
checkbutton = tk.Checkbutton(root, text="Show Extra Info", variable=check_var, font=("Arial", 10))
extra_info_label = tk.Label(root, text="✓ Extra information is now visible!", font=("Arial", 10), fg="purple")

def toggle_extra_info():
    if check_var.get():
        extra_info_label.grid(row=11, column=0, columnspan=2, pady=5)
    else:
        extra_info_label.grid_remove()

checkbutton.config(command=toggle_extra_info)

# widget 3 : listbox (displays selectable items)
listbox_label = tk.Label(root, text="Select a color:", font=("Arial", 11))
colors = ["Red", "Green", "Blue", "Yellow", "Orange"]
listbox = tk.Listbox(root, height=3, width=15, font=("Arial", 10))
for color in colors:
    listbox.insert(tk.END, color)
listbox.select_set(0)

selected_color_label = tk.Label(root, text="Selected: Red", font=("Arial", 10), fg="red")

def update_selected_color():
    # Get the current selection tuple; if empty, do nothing
    sel = listbox.curselection()
    if sel:
        # sel is a tuple of selected indices/strings
        index = sel[0]
        selected = listbox.get(index)
        # used copilot to help me debug changing the color for the selected color, I didnt have a fallback
        # to black and I wasnt lowercasing the color.
        # Use a lowercase color name for the foreground; Tk accepts simple color names like 'red'
        color_name = str(selected).lower()
        # Protect against invalid color names by falling back to black
        try:
            selected_color_label.config(text=f"Selected: {selected}", fg=color_name)
        except tk.TclError:
            selected_color_label.config(text=f"Selected: {selected}", fg="black")


listbox.bind("<<ListboxSelect>>", lambda e: update_selected_color())

# Third Task
# Adding widgets with .pack only gets you so far
# Update your layout by calling .grid on each element to place them in a way that makes sense using rows and columns

# First Task widgets grid layout
label1.grid(row=0, column=0, sticky="w", padx=10, pady=5)
entry.grid(row=0, column=1, padx=10, pady=5)
button.grid(row=1, column=0, columnspan=2, pady=5)
label2.grid(row=2, column=0, columnspan=2, pady=5)

# Second Task widgets grid layout
scale_label.grid(row=3, column=0, sticky="w", padx=10, pady=10)
scale.grid(row=3, column=1, padx=10, pady=10)
scale_value_label.grid(row=4, column=0, columnspan=2, pady=5)

checkbutton.grid(row=5, column=0, columnspan=2, sticky="w", padx=10, pady=10)

listbox_label.grid(row=7, column=0, sticky="w", padx=10, pady=10)
listbox.grid(row=8, column=0, columnspan=2, padx=10, pady=5)
selected_color_label.grid(row=9, column=0, columnspan=2, pady=5)

# Start the main event loop
root.mainloop()

# Submit just the text of your python script for this assignment
