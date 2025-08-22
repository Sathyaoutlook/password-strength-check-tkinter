import tkinter as tk
import re


class PasswordStrengthChecker(tk.Tk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Password Strength Checker")
        self.geometry("400x250")
        self.resizable(False, False)

        # Frame for grouping form elements
        self.top_frame = tk.Frame(self, padx=20, pady=20)
        self.top_frame.pack(expand=True)

        # ---------- Widgets ----------
        tk.Label(self.top_frame, text="Enter Password:", font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=10)
        self.password_entry = tk.Entry(self.top_frame, width=30, font=("Arial", 11), show="*")
        self.password_entry.grid(row=0, column=1, pady=10)

        # Bind key release for real-time checking
        self.password_entry.bind("<KeyRelease>", self.check_strength)

        # Strength label
        self.strength_label = tk.Label(self.top_frame, text="Password Strength: ", font=("Arial", 11, "bold"))
        self.strength_label.grid(row=1, column=0, columnspan=2, pady=10)

        # Buttons
        btn_frame = tk.Frame(self.top_frame)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=20)

        submit_btn = tk.Button(btn_frame, text="Submit", width=12, command=self.submit_password)
        clear_btn = tk.Button(btn_frame, text="Clear", width=12, command=self.clear_password)
        submit_btn.grid(row=0, column=0, padx=5)
        clear_btn.grid(row=0, column=1, padx=5)

    # ---------- Password Strength Logic ----------
    def check_strength(self, event=None):
        password = self.password_entry.get()
        strength, color = self.evaluate_password(password)
        self.strength_label.config(text=f"Password Strength: {strength}", fg=color)
        self.title(f"Checking: {strength}")

    def evaluate_password(self, password):
        """Return (strength, color) based on password rules"""
        if len(password) == 0:
            return ("", "black")
        if len(password) < 6:
            return ("Weak", "red")
        if re.search(r"[A-Z]", password) and re.search(r"[0-9]", password) and re.search(r"[@$!%*?&]", password):
            if len(password) >= 10:
                return ("Strong", "green")
            return ("Medium", "orange")
        return ("Weak", "red")

    # ---------- Button Actions ----------
    def submit_password(self):
        password = self.password_entry.get()
        if password:
            self.strength_label.config(text="Password submitted!", fg="blue")
        else:
            self.strength_label.config(text="Please enter a password.", fg="red")

    def clear_password(self):
        self.password_entry.delete(0, tk.END)
        self.strength_label.config(text="Password Strength: ", fg="black")
        self.title("Password Strength Checker")


# ---------- Run ----------
if __name__ == "__main__":
    app = PasswordStrengthChecker()
    app.mainloop()
