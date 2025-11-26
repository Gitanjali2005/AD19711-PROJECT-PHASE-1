import tkinter as tk
from tkinter import messagebox
import os

# ======================================================
# Load or create user database file
# ======================================================
USER_DB = "users.txt"

# Ensure file exists
if not os.path.exists(USER_DB):
    with open(USER_DB, "w") as f:
        f.write("admin:admin123\n")   # default admin


# ======================================================
# Helper functions
# ======================================================
def load_users():
    users = {}
    with open(USER_DB, "r") as f:
        for line in f:
            if ":" in line:
                username, password = line.strip().split(":")
                users[username] = password
    return users


def save_user(username, password):
    with open(USER_DB, "a") as f:
        f.write(f"{username}:{password}\n")


# ======================================================
# Dashboard after Login
# ======================================================
def open_dashboard(user):
    dash = tk.Tk()
    dash.title("Business Analyst System")
    dash.geometry("400x250")
    dash.configure(bg="#f0f0f0")

    tk.Label(dash, text=f"Welcome {user}", font=("Arial", 16), bg="#f0f0f0").pack(pady=20)
    tk.Label(dash, text="You are logged into the Business Analysis System.",
             font=("Arial", 11), bg="#f0f0f0").pack()

    dash.mainloop()


# ======================================================
# Registration Window
# ======================================================
def open_registration():
    reg = tk.Toplevel(window)
    reg.title("Employee Registration")
    reg.geometry("350x300")
    reg.configure(bg="#e8e8e8")

    tk.Label(reg, text="Register New Employee", font=("Arial", 16, "bold"),
             bg="#e8e8e8").pack(pady=10)

    tk.Label(reg, text="Enter Username:", bg="#e8e8e8", font=("Arial", 12)).pack()
    reg_user = tk.Entry(reg, width=25)
    reg_user.pack(pady=5)

    tk.Label(reg, text="Enter Password:", bg="#e8e8e8", font=("Arial", 12)).pack()
    reg_pass = tk.Entry(reg, width=25, show="*")
    reg_pass.pack(pady=5)

    tk.Label(reg, text="Confirm Password:", bg="#e8e8e8", font=("Arial", 12)).pack()
    reg_pass2 = tk.Entry(reg, width=25, show="*")
    reg_pass2.pack(pady=5)

    def register_user():
        username = reg_user.get().strip()
        password = reg_pass.get().strip()
        confirm = reg_pass2.get().strip()

        users = load_users()

        if username == "" or password == "":
            messagebox.showerror("Error", "Please fill all fields.")
            return

        if username in users:
            messagebox.showerror("Error", "Username already exists!")
            return

        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match!")
            return

        save_user(username, password)
        messagebox.showinfo("Success", "Registration successful!")
        reg.destroy()

    tk.Button(reg, text="Register", width=15, font=("Arial", 12),
              command=register_user).pack(pady=15)


# ======================================================
# Login Function
# ======================================================
def login():
    username = username_entry.get()
    password = password_entry.get()

    users = load_users()

    if username in users and users[username] == password:
        messagebox.showinfo("Success", "Login Successful!")
        window.destroy()
        open_dashboard(username)
    else:
        messagebox.showerror("Login Failed", "Invalid username or password!")


# ======================================================
# Main Login Window
# ======================================================
window = tk.Tk()
window.title("Employee Login")
window.geometry("350x300")
window.configure(bg="#e8e8e8")

tk.Label(window, text="Employee Login", font=("Arial", 18, "bold"),
         bg="#e8e8e8").pack(pady=10)

# Username
tk.Label(window, text="Username:", bg="#e8e8e8", font=("Arial", 12)).pack()
username_entry = tk.Entry(window, width=25)
username_entry.pack(pady=5)

# Password
tk.Label(window, text="Password:", bg="#e8e8e8", font=("Arial", 12)).pack()
password_entry = tk.Entry(window, width=25, show="*")
password_entry.pack(pady=5)

# Login button
tk.Button(window, text="Login", width=15, height=1,
          font=("Arial", 12), command=login).pack(pady=15)

# Registration button
tk.Button(window, text="Register New Employee", width=20,
          font=("Arial", 10), command=open_registration).pack()

window.mainloop()
