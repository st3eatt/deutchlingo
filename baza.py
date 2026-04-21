import tkinter as tk
import random
import json
import os
from tkinter import filedialog
from PIL import Image, ImageTk

# ---------------- WÖRTER ----------------
words = {
    "wie gehts": "wie gohts",
    "buch": "Buech",
    "mier gehts gut": "mier gohts guet",
    "gehen": "gönnt",
    "hause": "Huus",
    "trinken": "trinkä",
    "banane": "Bananä",
    "wie heist du": "wie heissisch du",
    "Hallo": "Sali",
}

DATA_FILE = "user.json"

correct_answer = ""
question_count = 0

skip_unlocked = False
SECRET_CODE = "4226"

# ---------------- USER ----------------
def load_user():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return None


def save_user(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)


user = load_user()

# ---------------- SCREEN ----------------
def clear_screen():
    for w in root.winfo_children():
        w.destroy()

# ---------------- START ----------------
def start_screen():
    clear_screen()

    tk.Label(root, text="Deutschlingo", font=("Arial", 26, "bold")).pack(pady=20)

    tk.Button(root, text="Registrieren", command=register_screen).pack(pady=10)
    tk.Button(root, text="Login", command=login_screen).pack(pady=10)

# ---------------- REGISTER ----------------
def register_screen():
    clear_screen()

    tk.Label(root, text="Registrieren", font=("Arial", 22)).pack(pady=10)

    name_entry = tk.Entry(root)
    name_entry.pack(pady=5)

    pass_entry = tk.Entry(root, show="*")
    pass_entry.pack(pady=5)

    def speichern():
        global user
        user = {
            "name": name_entry.get(),
            "pass": pass_entry.get(),
            "avatar": None
        }
        save_user(user)
        show_menu()

    tk.Button(root, text="Weiter", command=speichern).pack(pady=10)

# ---------------- LOGIN ----------------
def login_screen():
    clear_screen()

    tk.Label(root, text="Login", font=("Arial", 22)).pack(pady=10)

    name_entry = tk.Entry(root)
    name_entry.pack(pady=5)

    pass_entry = tk.Entry(root, show="*")
    pass_entry.pack(pady=5)

    def einloggen():
        global user
        saved = load_user()

        if saved and saved["name"] == name_entry.get() and saved["pass"] == pass_entry.get():
            user = saved
            show_menu()

    tk.Button(root, text="Einloggen", command=einloggen).pack(pady=10)

# ---------------- PROFILE ----------------
def open_profile():
    clear_screen()

    tk.Label(root, text="Profil", font=("Arial", 24, "bold")).pack(pady=10)
    tk.Label(root, text=user.get("name", ""), font=("Arial", 18)).pack(pady=5)

    def logout():
        global user
        user = None
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)
        start_screen()

    tk.Button(root, text="Ausloggen", fg="red", command=logout).pack(pady=10)
    tk.Button(root, text="Zurück", command=show_menu).pack(pady=10)

# ---------------- MENU ----------------
def show_menu():
    clear_screen()

    tk.Button(root, text="Profil", command=open_profile).place(x=380, y=10)

    name = user["name"] if user else "Gast"
    tk.Label(root, text=f"Hallo {name}", font=("Arial", 20)).pack(pady=20)

    tk.Button(root, text="Lernmodus", width=20, command=start_learning).pack(pady=10)
    tk.Button(root, text="Testmodus", width=20, command=start_quiz).pack(pady=10)

# ---------------- LEARNING ----------------
def start_learning():
    clear_screen()

    tk.Label(root, text="Lernen", font=("Arial", 24)).pack(pady=10)

    for de, ch in words.items():
        tk.Label(root, text=f"{de} — {ch}").pack(anchor="w", padx=20)

    tk.Button(root, text="Zurück", command=show_menu).pack(pady=20)

# ---------------- QUIZ ----------------
def start_quiz():
    global question_count, skip_unlocked
    question_count = 0
    skip_unlocked = False

    clear_screen()
    setup_quiz_ui()
    next_word()


def setup_quiz_ui():
    global word_label, result_label
    global b1, b2, b3, b4, skip_btn

    word_label = tk.Label(root, text="", font=("Arial", 22))
    word_label.pack(pady=20)

    result_label = tk.Label(root, text="")
    result_label.pack(pady=10)

    b1 = tk.Button(root, font=("Arial", 14), width=25)
    b1.pack(pady=5)

    b2 = tk.Button(root, font=("Arial", 14), width=25)
    b2.pack(pady=5)

    b3 = tk.Button(root, font=("Arial", 14), width=25)
    b3.pack(pady=5)

    b4 = tk.Button(root, font=("Arial", 14), width=25)
    b4.pack(pady=5)

    skip_btn = tk.Button(root, text="Skip ⤼", font=("Arial", 12),
                         command=open_skip_window)
    skip_btn.pack(pady=10)

# ---------------- SKIP WINDOW ----------------
def open_skip_window():
    win = tk.Toplevel(root)
    win.title("Skip Code")
    win.geometry("250x150")

    tk.Label(win, text="Enter code").pack(pady=10)

    entry = tk.Entry(win, show="*")
    entry.pack(pady=5)

    msg = tk.Label(win, text="")
    msg.pack()

    def check():
        global skip_unlocked
        if entry.get() == SECRET_CODE:
            skip_unlocked = True
            msg.config(text="Unlocked ✔", fg="green")
            win.destroy()
        else:
            msg.config(text="Wrong code ✖", fg="red")

    tk.Button(win, text="OK", command=check).pack(pady=10)

# ---------------- QUIZ LOGIC ----------------
def next_word():
    global correct_answer

    word = random.choice(list(words.keys()))
    correct_answer = words[word]

    word_label.config(text=word)
    result_label.config(text="")

    all_answers = list(words.values())
    all_answers.remove(correct_answer)

    wrong = random.sample(all_answers, 3)
    options = wrong + [correct_answer]
    random.shuffle(options)

    b1.config(text=options[0], command=lambda: check(options[0]))
    b2.config(text=options[1], command=lambda: check(options[1]))
    b3.config(text=options[2], command=lambda: check(options[2]))
    b4.config(text=options[3], command=lambda: check(options[3]))


def check(ans):
    if ans == correct_answer:
        result_label.config(text="Richtig ✔", fg="green")
    else:
        result_label.config(text=f"Falsch ✖ {correct_answer}", fg="red")


def skip_word():
    if not skip_unlocked:
        result_label.config(text="Code required 🔒", fg="orange")
        return
    next_word()

# ---------------- START ----------------
root = tk.Tk()
root.geometry("450x500")
root.title("Deutschlingo")

if user is None:
    start_screen()
else:
    show_menu()

root.mainloop()