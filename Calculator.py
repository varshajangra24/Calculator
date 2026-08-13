import tkinter as tk
import math


# ============================================================
# WINDOW
# ============================================================

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("450x680")
root.resizable(False, False)
root.configure(bg="#101114")


# ============================================================
# COLORS
# ============================================================

BG = "#101114"
DISPLAY_BG = "#1a1c21"

NUMBER_COLOR = "#292c33"
OPERATOR_COLOR = "#ff9500"
SPECIAL_COLOR = "#3a3d45"
SCIENTIFIC_COLOR = "#252830"
EQUALS_COLOR = "#00a878"

TEXT = "#ffffff"
SUBTEXT = "#9ca3af"


# ============================================================
# HEADER
# ============================================================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=20, pady=(15, 0))

title = tk.Label(
    header,
    text="SCIENTIFIC CALCULATOR",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=SUBTEXT
)

title.pack(side="left")


mode_label = tk.Label(
    header,
    text="BASIC",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg="#00d084"
)

mode_label.pack(side="right")


# ============================================================
# DISPLAY
# ============================================================

display_frame = tk.Frame(
    root,
    bg=DISPLAY_BG,
    highlightthickness=1,
    highlightbackground="#2c2f36"
)

display_frame.pack(
    padx=20,
    pady=12,
    fill="x"
)

display = tk.Entry(
    display_frame,
    font=("Arial", 29),
    bg=DISPLAY_BG,
    fg=TEXT,
    insertbackground=TEXT,
    justify="right",
    bd=0
)

display.pack(
    padx=15,
    pady=18,
    fill="x"
)


# ============================================================
# BASIC FUNCTIONS
# ============================================================

def press(value):
    display.insert(tk.END, value)


def clear():
    display.delete(0, tk.END)


def backspace():
    current = display.get()

    display.delete(0, tk.END)
    display.insert(0, current[:-1])


# ============================================================
# CALCULATE
# ============================================================

def calculate():
    try:
        expression = display.get()

        expression = expression.replace("×", "*")
        expression = expression.replace("÷", "/")
        expression = expression.replace("^", "**")
        expression = expression.replace("%", "/100")

        result = eval(
            expression,
            {"__builtins__": None},
            {
                "pi": math.pi,
                "e": math.e,
                "sqrt": math.sqrt,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "log": math.log10,
                "ln": math.log
            }
        )

        # Remove unnecessary .0
        if isinstance(result, float) and result.is_integer():
            result = int(result)

        display.delete(0, tk.END)
        display.insert(0, result)

    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")


# ============================================================
# SCIENTIFIC FUNCTIONS
# ============================================================

def scientific_function(function):
    try:
        number = float(display.get())

        if function == "sin":
            result = math.sin(math.radians(number))

        elif function == "cos":
            result = math.cos(math.radians(number))

        elif function == "tan":
            result = math.tan(math.radians(number))

        elif function == "asin":
            result = math.degrees(math.asin(number))

        elif function == "acos":
            result = math.degrees(math.acos(number))

        elif function == "atan":
            result = math.degrees(math.atan(number))

        elif function == "sqrt":
            result = math.sqrt(number)

        elif function == "log":
            result = math.log10(number)

        elif function == "ln":
            result = math.log(number)

        elif function == "square":
            result = number ** 2

        elif function == "cube":
            result = number ** 3

        elif function == "inverse":
            result = 1 / number

        elif function == "factorial":
            if number < 0 or not number.is_integer():
                raise ValueError

            result = math.factorial(int(number))

        elif function == "abs":
            result = abs(number)

        else:
            result = number

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        display.delete(0, tk.END)
        display.insert(0, result)

    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")


# ============================================================
# BUTTON FRAME
# ============================================================

button_frame = tk.Frame(
    root,
    bg=BG
)

button_frame.pack(
    padx=15,
    pady=5,
    fill="both",
    expand=True
)


# ============================================================
# BUTTON CREATOR
# ============================================================

def create_button(
    text,
    row,
    column,
    command,
    color=NUMBER_COLOR,
    colspan=1,
    parent=button_frame
):

    button = tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 15, "bold"),
        bg=color,
        fg=TEXT,
        activebackground="#555963",
        activeforeground=TEXT,
        bd=0,
        relief="flat",
        cursor="hand2"
    )

    button.grid(
        row=row,
        column=column,
        columnspan=colspan,
        padx=4,
        pady=4,
        sticky="nsew"
    )

    # Hover effect
    def on_enter(event):
        if color == EQUALS_COLOR:
            button.configure(bg="#00c98e")
        elif color == OPERATOR_COLOR:
            button.configure(bg="#ffab2e")
        else:
            button.configure(bg="#3b3f48")

    def on_leave(event):
        button.configure(bg=color)

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)

    return button


# ============================================================
# SCIENTIFIC TOGGLE BUTTON
# ============================================================

scientific_visible = False


def toggle_scientific():
    global scientific_visible

    if scientific_visible:
        # Hide scientific panel
        scientific_frame.pack_forget()

        scientific_button.config(
            text="⌄  SCIENTIFIC",
            bg="#252830"
        )

        mode_label.config(
            text="BASIC",
            fg="#00d084"
        )

        scientific_visible = False

    else:
        # Show scientific panel
        scientific_frame.pack(
            before=button_frame,
            padx=15,
            pady=(0, 5),
            fill="x"
        )

        scientific_button.config(
            text="⌃  HIDE SCIENTIFIC",
            bg="#343840"
        )

        mode_label.config(
            text="SCIENTIFIC",
            fg="#ffb020"
        )

        scientific_visible = True


scientific_button = tk.Button(
    root,
    text="⌄  SCIENTIFIC",
    command=toggle_scientific,
    font=("Arial", 11, "bold"),
    bg="#252830",
    fg=TEXT,
    activebackground="#343840",
    activeforeground=TEXT,
    bd=0,
    relief="flat",
    cursor="hand2"
)

scientific_button.pack(
    padx=20,
    pady=(0, 8),
    fill="x",
    ipady=7
)


# ============================================================
# HIDDEN SCIENTIFIC PANEL
# ============================================================

scientific_frame = tk.Frame(
    root,
    bg=BG
)

# NOTE:
# This frame is NOT packed initially.
# Therefore scientific buttons are hidden when program starts.

for i in range(5):
    scientific_frame.columnconfigure(i, weight=1)


# Row 1
create_button(
    "sin",
    0, 0,
    lambda: scientific_function("sin"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "cos",
    0, 1,
    lambda: scientific_function("cos"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "tan",
    0, 2,
    lambda: scientific_function("tan"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "asin",
    0, 3,
    lambda: scientific_function("asin"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "acos",
    0, 4,
    lambda: scientific_function("acos"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)


# Row 2
create_button(
    "atan",
    1, 0,
    lambda: scientific_function("atan"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "√",
    1, 1,
    lambda: scientific_function("sqrt"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "log",
    1, 2,
    lambda: scientific_function("log"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "ln",
    1, 3,
    lambda: scientific_function("ln"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "x²",
    1, 4,
    lambda: scientific_function("square"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)


# Row 3
create_button(
    "x³",
    2, 0,
    lambda: scientific_function("cube"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "1/x",
    2, 1,
    lambda: scientific_function("inverse"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "x!",
    2, 2,
    lambda: scientific_function("factorial"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "π",
    2, 3,
    lambda: press("pi"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)

create_button(
    "e",
    2, 4,
    lambda: press("e"),
    SCIENTIFIC_COLOR,
    parent=scientific_frame
)


# ============================================================
# BASIC BUTTON GRID
# ============================================================

for i in range(5):
    button_frame.columnconfigure(i, weight=1)

for i in range(5):
    button_frame.rowconfigure(i, weight=1)


# ============================================================
# BASIC CALCULATOR
# ============================================================

# Row 0
create_button(
    "C",
    0, 0,
    clear,
    SPECIAL_COLOR
)

create_button(
    "⌫",
    0, 1,
    backspace,
    SPECIAL_COLOR
)

create_button(
    "(",
    0, 2,
    lambda: press("("),
    SPECIAL_COLOR
)

create_button(
    ")",
    0, 3,
    lambda: press(")"),
    SPECIAL_COLOR
)

create_button(
    "%",
    0, 4,
    lambda: press("%"),
    OPERATOR_COLOR
)


# Row 1
create_button(
    "7",
    1, 0,
    lambda: press("7")
)

create_button(
    "8",
    1, 1,
    lambda: press("8")
)

create_button(
    "9",
    1, 2,
    lambda: press("9")
)

create_button(
    "÷",
    1, 3,
    lambda: press("÷"),
    OPERATOR_COLOR
)

create_button(
    "^",
    1, 4,
    lambda: press("^"),
    OPERATOR_COLOR
)


# Row 2
create_button(
    "4",
    2, 0,
    lambda: press("4")
)

create_button(
    "5",
    2, 1,
    lambda: press("5")
)

create_button(
    "6",
    2, 2,
    lambda: press("6")
)

create_button(
    "×",
    2, 3,
    lambda: press("×"),
    OPERATOR_COLOR
)

create_button(
    "-",
    2, 4,
    lambda: press("-"),
    OPERATOR_COLOR
)


# Row 3
create_button(
    "1",
    3, 0,
    lambda: press("1")
)

create_button(
    "2",
    3, 1,
    lambda: press("2")
)

create_button(
    "3",
    3, 2,
    lambda: press("3")
)

create_button(
    "+",
    3, 3,
    lambda: press("+"),
    OPERATOR_COLOR
)

create_button(
    "=",
    3, 4,
    calculate,
    EQUALS_COLOR
)


# Row 4
create_button(
    "0",
    4, 0,
    lambda: press("0"),
    colspan=2
)

create_button(
    ".",
    4, 2,
    lambda: press(".")
)

create_button(
    "±",
    4, 3,
    lambda: press("-"),
    SPECIAL_COLOR
)

create_button(
    "ABS",
    4, 4,
    lambda: scientific_function("abs"),
    SPECIAL_COLOR
)


# ============================================================
# KEYBOARD SUPPORT
# ============================================================

def keyboard_input(event):

    key = event.char

    if key in "0123456789.+-*/()":
        display.insert(tk.END, key)

    elif key == "*":
        display.insert(tk.END, "×")

    elif key == "/":
        display.insert(tk.END, "÷")

    elif event.keysym == "Return":
        calculate()

    elif event.keysym == "BackSpace":
        backspace()

    elif event.keysym == "Escape":
        clear()


root.bind("<Key>", keyboard_input)


# ============================================================
# START
# ============================================================

root.mainloop()