import customtkinter as ctk
import threading
from email.utils import parseaddr
from list_messages import get_messages

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("📬 Gmail Reader")
app.geometry("1920x1080")


title = ctk.CTkLabel(app, text="📬 Gmail Monitor", font=("Arial", 26), text_color = "black")
title.pack(pady=15)

scroll_frame = ctk.CTkScrollableFrame(app, width=1020, height=750)
scroll_frame.pack(pady=10)

app.configure(fg_color="#d7d7d7")
scroll_frame.configure(fg_color="#f4f4f4")

def threaded_refresh():
    threading.Thread(target=refresh_ui).start()

def refresh_ui():
    for widget in scroll_frame.winfo_children():
        widget.destroy()

    data = get_messages()

    ACCOUNT_EMOJIS = {
    # fill with alias : emoji
    # example "Work" : "💼"
    }


    for account, messages in data.items():

        emoji = ACCOUNT_EMOJIS.get(account, "📧")

        account_label = ctk.CTkLabel(
            scroll_frame,
            text=f"{emoji} {account} ({len(messages)} nuevos)",
            font=("Arial", 18, "bold")
        )
        account_label.pack(anchor="w",padx = 5, pady=(15, 5))

        if not messages:
            empty_label = ctk.CTkLabel(
                scroll_frame,
                text="Sin mensajes nuevos",
                font=("Arial", 14)
            )
            empty_label.pack(anchor="w", padx=20, pady =(6))
            continue

        for msg in messages:
            frame = ctk.CTkFrame(
                scroll_frame,
                corner_radius=12
            )
            frame.configure(fg_color="#ffffff")
            frame.pack(fill="x", padx=20, pady=6)

            name, email = parseaddr(msg['from'])
            display_name = name if name else email

            from_label = ctk.CTkLabel(
                frame,
                text=display_name,
                font=("Arial", 15, "bold"),
                anchor="w"
            )
            from_label.pack(anchor="w", padx=12, pady=(8, 2))

            subject_label = ctk.CTkLabel(
                frame,
                text=msg['subject'],
                font=("Arial", 14, "bold"),
                anchor="w"
            )
            subject_label.pack(anchor="w", padx=25, pady=2)

            date_label = ctk.CTkLabel(
                frame,
                text=msg['date'],
                font=("Arial", 12),
                text_color="gray",
                anchor="w"
            )
            date_label.pack(anchor="w", padx=25, pady=(2, 8))

app.after(50, threaded_refresh)

refresh_button = ctk.CTkButton(
    app,
    text="Actualizar",
    command=threaded_refresh
)
refresh_button.pack(pady=10)

app.mainloop()