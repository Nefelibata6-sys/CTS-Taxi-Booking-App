import tkinter as tk
from tkinter import ttk


THEME_BG = "#2b2b2b"
THEME_FG = "#e8e8e8"
THEME_ACCENT = "#4a9eff"
THEME_ACCENT_FG = "#ffffff"
THEME_FIELD_BG = "#3c3c3c"
THEME_FONT = ("Verdana", 10)


def apply_theme(root):
    root.configure(bg=THEME_BG)
    root.option_add("*background", THEME_BG)
    root.option_add("*foreground", THEME_FG)
    root.option_add("*font", THEME_FONT)
    root.option_add("*Entry.background", THEME_FIELD_BG)
    root.option_add("*Text.background", THEME_FIELD_BG)
    root.option_add("*Listbox.background", THEME_FIELD_BG)
    root.option_add("*Button.background", THEME_ACCENT)
    root.option_add("*Button.foreground", THEME_ACCENT_FG)

    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    style.configure(".", background=THEME_BG, foreground=THEME_FG,
                    fieldbackground=THEME_FIELD_BG, font=THEME_FONT)


destinations = ["Couva", "San Fernando", "Port Of Spain", "St. Augustine", "Sangre Grande", "Rio Claro", "Mayaro", "Toco", "Diego Martin"]
class Dashboard(tk.Frame):
    def __init__(self, master, email, username, password, phone):
        super().__init__(master, bg=THEME_BG)
        self.saved_username = username
        self.saved_phone = phone
        self.saved_email = email
        self.saved_password = password

        self.root = master
        apply_theme(master)

        self.Dashboard_TTTS = tk.Label(self, text="TTTS", font=("Helvetica", 17))
        self.Dashboard_TTTS.place(x=225, y=10, width=350, height=50)

        self.Booking_history_button = tk.Button(self, text="Booking History", command=self.on_Booking_history_button, bg="#2e3033")
        self.Booking_history_button.place(x=129, y=260, width=96, height=32)

        self.My_Profile_button = tk.Button(self, text="My Profile", command=self.on_My_Profile_button, bg="#2e3033")
        self.My_Profile_button.place(x=690, y=19, width=96, height=32)

        self.Dashboard_order_but = tk.Button(self, text="Oder Taxi", command=self.on_Dashboard_order_but, bg="#2e3033")
        self.Dashboard_order_but.place(x=7, y=260, width=96, height=32)

        self.Dashboard_Wel_Text = tk.Label(self, text="Welcome Back!", font=("Helvetica", 11))
        self.Dashboard_Wel_Text.place(x=295, y=60, width=210, height=40)

        self.Line = ttk.Separator(self, orient="horizontal")
        self.Line.place(x=0, y=100, width=800, height=20)

        self.Dashboard_Account_Text = tk.Label(self, text="Your Account", font=("Helvetica", 14))
        self.Dashboard_Account_Text.place(x=0, y=120, width=380, height=30)

        self.Current_location_text = tk.Label(self, text="Current Location")
        self.Current_location_text.place(x=19, y=150, width=250, height=20)

        self.Destinations_text = tk.Label(self, text="Destinations")
        self.Destinations_text.place(x=50, y=174, width=190, height=26)

        self.Logout_Button = tk.Button(self, text="Logout", command=self.on_Logout_Button, bg="#2e3033", font=("Helvetica", 12))
        self.Logout_Button.place(x=680, y=330, width=96, height=32)

        self.Location_menu = ttk.Combobox(self, values= destinations, state='readonly')
        self.Location_menu.place(x=17, y=210, width=160, height=28)


        self.Location_Selector = tk.Button(self, text="Select Destination?", command=self.on_Location_Selector, bg="#2e3033")
        self.Location_Selector.place(x=190, y=210, width=140, height=30)

    def on_Booking_history_button(self):
        pass

    def on_My_Profile_button(self):
        self.pack_forget()
        self.Profile_window = Profile(self.master, self.saved_username, self.saved_email, self.saved_password, self.saved_phone)
        self.Profile_window.pack(fill="both", expand=True)

    def on_Dashboard_order_but(self):
        pass

    def on_Logout_Button(self):
        from Login import Login_win

        self.root.withdraw()
        self.login_window = Login_win(self.root)

    def on_Location_Selector(self):
        def show(event):
            self.Location_menu.bind("<<ComboboxSelected>>", show)
        location = self.Location_menu.get()
        self.Destinations_text.config(text=f"Destination: {location}")

        location = self.Location_menu.get()
        print(location)

class Profile(tk.Frame):
    def __init__(self, master, username, email, password, phone):
        super().__init__(master, bg=THEME_BG)

        self.username = username
        self.email = email
        self.phone = phone
        self.password = password

        self.Profile_Text = tk.Label(self, text="Profile", font=("Helvetica", 18))
        self.Profile_Text.place(x=10, y=11, width=150, height=50)

        self.Pro_User_Text = tk.Label(self, text="Username", font=("Helvetica", 12))
        self.Pro_User_Text.place(x=30, y=120, width=160, height=30)
        self.Pro_User_Text.config(text=f"Username: {username}")

        self.Pro_Email_Text = tk.Label(self, text="Email", font=("Helvetica", 12))
        self.Pro_Email_Text.place(x=30, y=170, width=180, height=30)
        self.Pro_Email_Text.config(text=f"Email: {email}")

        self.Pro_Phone_Text = tk.Label(self, text="Phone Number", font=("Helvetica", 12))
        self.Pro_Phone_Text.place(x=30, y=210, width=180, height=30)
        self.Pro_Phone_Text.config(text=f"Phone Number: {phone}")

        self.Pro_Password_Text = tk.Label(self, text="Password", font=("Helvetica", 12))
        self.Pro_Password_Text.place(x=30, y=260, width=180, height=30)
        self.Pro_Password_Text.config(text=f"Password: {password}")

        self.Balance_Text = tk.Label(self, text="Balance", font=("Helvetica", 11))
        self.Balance_Text.place(x=309, y=23, width=160, height=26)
        self.Balance_Text.config(text=f"Balance: {username}")


        self.Profile_Back_Button = tk.Button(self, text="Back", command=self.on_Profile_Back_Button, bg="#2e3033", font=("Helvetica", 14))
        self.Profile_Back_Button.place(x=354, y=330, width=96, height=32)

    def on_Profile_Back_Button(self):
        self.pack_forget()
        self.dashboard =  Dashboard(self.master, self.username, self.email, self.password, self.phone)
        self.dashboard.pack(fill="both", expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("470x380")
    apply_theme(root)

    dashboard = Dashboard(root)
    dashboard.pack(fill="both", expand=True)

    root.mainloop()
