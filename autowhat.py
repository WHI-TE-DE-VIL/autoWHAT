
import sys
import time
import os
from pathlib import Path
from datetime import datetime, timedelta
from tkinter import *
from tkinter import messagebox, simpledialog
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

playwright_instance = None
browser_context = None
whatsapp_page = None

PROFILE_PATH = (
    Path.home()
    / "AppData"
    / "Local"
    / "autoWHAT"
    / "WhatsAppProfile"
)

def resource_path(filename):

    if getattr(sys, "frozen", False):
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).resolve().parent

    return base_path / filename

def start_browser():

    global playwright_instance
    global browser_context
    global whatsapp_page

    if browser_context is not None:

        if whatsapp_page is not None:

            try:
                if not whatsapp_page.is_closed():
                    return whatsapp_page

            except Exception:
                pass

    PROFILE_PATH.mkdir(parents=True, exist_ok=True)

    if getattr(sys, "frozen", False):
        os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(
            Path(sys._MEIPASS) / "playwright-browsers"
        )

    playwright_instance = sync_playwright().start()

    browser_context = playwright_instance.chromium.launch_persistent_context(
        user_data_dir=str(PROFILE_PATH),
        headless=False,
        no_viewport=True,
        args=["--start-maximized"]
    )

    if browser_context.pages:
        whatsapp_page = browser_context.pages[0]
    else:
        whatsapp_page = browser_context.new_page()

    whatsapp_page.goto(
        "https://web.whatsapp.com/",
        wait_until="domcontentloaded"
    )

    return whatsapp_page

def open_chat(phone):

    global whatsapp_page

    page = start_browser()

    phone = phone.replace("+", "")

    chat_url = f"https://web.whatsapp.com/send?phone={phone}"

    page.goto(
        chat_url,
        wait_until="domcontentloaded"
    )

    messagebox.showinfo(
        "AUTOWHAT",
        "WhatsApp Web has opened.\n\n"
        "If this is your first use, scan the QR code.\n"
        "The app will wait for WhatsApp to load."
    )

    composer = page.locator(
        'footer [contenteditable="true"]'
    ).first

    try:

        composer.wait_for(
            state="visible",
            timeout=180000
        )

    except PlaywrightTimeoutError:

        raise Exception(
            "WhatsApp message box was not found.\n\n"
            "Check your internet connection and WhatsApp login."
        )

    return page, composer

def send_message(phone, msg):

    page, composer = open_chat(phone)

    composer.click()

    composer.fill(msg)

    send_button = page.locator(
        'footer button[aria-label="Send"]'
    ).last

    try:

        send_button.wait_for(
            state="visible",
            timeout=15000
        )

    except PlaywrightTimeoutError:

        raise Exception(
            "WhatsApp Send button was not found.\n\n"
            "The message has not been automatically retried."
        )

    send_button.click()

    page.wait_for_timeout(1500)

    remaining_text = composer.evaluate(
        "(element) => element.innerText.trim()"
    )

    if remaining_text:

        raise Exception(
            "The message is still present in the input box.\n\n"
            "Please check WhatsApp Web manually before trying again."
        )

    return True

def schedule_message(phone, msg, hour, minute):

    now = datetime.now()

    target_time = now.replace(
        hour=hour,
        minute=minute,
        second=0,
        microsecond=0
    )

    if target_time <= now:
        target_time += timedelta(days=1)

    page, composer = open_chat(phone)

    messagebox.showinfo(
        "AUTOWHAT",
        f"Message scheduled for:\n\n"
        f"{target_time.strftime('%d-%m-%Y %I:%M %p')}\n\n"
        "Keep your computer and autoWHAT running."
    )

    while True:

        remaining = (
            target_time - datetime.now()
        ).total_seconds()

        if remaining <= 0:
            break

        time.sleep(min(remaining, 1))

    if page.is_closed():
        raise Exception("WhatsApp browser was closed before sending.")

    composer.click()
    composer.fill(msg)

    send_button = page.locator(
        'footer button[aria-label="Send"]'
    ).last

    send_button.wait_for(
        state="visible",
        timeout=15000
    )

    send_button.click()

    page.wait_for_timeout(1500)

    remaining_text = composer.evaluate(
        "(element) => element.innerText.trim()"
    )

    if remaining_text:

        raise Exception(
            "The scheduled message remains in the input box.\n"
            "Please check WhatsApp Web manually."
        )

    return True

def send():

    phone = numval.get().strip()
    msg = msgval.get().strip()
    selected_option = rb.get()

    if not phone:

        messagebox.showwarning(
            "Input Error",
            "Please enter a phone number."
        )
        return

    if not phone.startswith("+") or not phone[1:].isdigit():

        messagebox.showwarning(
            "Input Error",
            "Enter a valid phone number with country code.\n"
            "Example: +919876543210"
        )
        return

    if not msg:

        messagebox.showwarning(
            "Input Error",
            "Please enter a message."
        )
        return

    if selected_option not in (1, 2):

        messagebox.showwarning(
            "Input Error",
            "Please select a sending option."
        )
        return

    if selected_option == 2:

        hr = simpledialog.askinteger(
            title="Information Fetchment",
            prompt="Enter the hour of sending time (24-hour format):",
            minvalue=0,
            maxvalue=23,
            parent=root
        )

        if hr is None:
            return

        minute = simpledialog.askinteger(
            title="Information Fetchment",
            prompt="Enter the minutes of sending time:",
            minvalue=0,
            maxvalue=59,
            parent=root
        )

        if minute is None:
            return

    b.config(state=DISABLED)
    root.update_idletasks()

    try:

        if selected_option == 1:

            send_message(phone, msg)

        elif selected_option == 2:

            schedule_message(
                phone,
                msg,
                hr,
                minute
            )

        messagebox.showinfo(
            "AUTOWHAT",
            "WhatsApp accepted the send action and the "
            "message input box is clear.\n\n"
            "Please verify the outgoing message in WhatsApp Web.\n\n"
            "The browser will remain open."
        )

    except Exception as e:

        messagebox.showerror(
            "Sending Error",
            f"Something went wrong:\n\n{str(e)}\n\n"
            "Check WhatsApp Web before retrying to avoid duplicates."
        )

    finally:

        b.config(state=NORMAL)

def clear():

    numval.set("")
    msgval.set("")
    rb.set(0)

def maxi():

    x = root.attributes("-fullscreen")
    root.attributes("-fullscreen", not x)

def close_app():

    global browser_context
    global playwright_instance

    try:

        if browser_context is not None:
            browser_context.close()

        if playwright_instance is not None:
            playwright_instance.stop()

    except Exception:
        pass

    root.destroy()

root = Tk()

root.geometry("550x600")
root.title("AUTOWHAT")

try:

    root.wm_iconbitmap(
        str(resource_path("autowhat.ico"))
    )

except TclError:
    pass

root.configure(bg="light green")

main_frame = Frame(
    root,
    bg="light grey"
)

f = Frame(
    main_frame,
    bg="light green",
    relief="ridge"
)

x = Label(
    f,
    text="Enter reciever's number: ",
    anchor="w",
    font="Algerian 14 bold",
    bg="light grey",
    fg="green",
    borderwidth=3
)

x.pack(side="left", padx=10)

numval = StringVar()
numval.set("")

number = Entry(
    f,
    textvariable=numval,
    font="Algerian 14 bold",
    bg="light grey",
    fg="green",
    borderwidth=3
)

number.pack(pady=10)

f.pack(fill="x")

f = Frame(
    main_frame,
    bg="light green",
    relief="ridge"
)

x = Label(
    f,
    text="Enter message: ",
    anchor="w",
    font="Algerian 11 bold",
    bg="light grey",
    fg="green",
    borderwidth=3
)

x.pack(side="left", padx=10)

msgval = StringVar()
msgval.set("")

message = Entry(
    f,
    textvariable=msgval,
    font="Lucida 9 bold",
    bg="light grey",
    fg="green",
    borderwidth=3
)

message.pack(pady=10, padx=10)

f.pack(fill="x")

f = Frame(
    main_frame,
    bg="light green",
    relief="ridge"
)

rb = IntVar()
rb.set(0)

Radiobutton(
    f,
    text="Send Instantly",
    variable=rb,
    font="Algerian 12 bold",
    value=1,
    bg="light grey",
    fg="green",
    borderwidth=3
).pack(side="left", padx=10)

Radiobutton(
    f,
    text="Send At Fixed Time",
    variable=rb,
    font="Algerian 12 bold",
    value=2,
    bg="light grey",
    fg="green",
    borderwidth=3
).pack(pady=10, padx=10)

f.pack(fill="x")

f = Frame(
    main_frame,
    bg="light green",
    relief="ridge"
)

b = Button(
    f,
    text="Send ->",
    font="Algerian 10 bold",
    command=send,
    bg="light grey",
    fg="green",
    borderwidth=3
)

b.pack(
    padx=10,
    side="left",
    pady=10
)

q = Button(
    f,
    text="Close",
    font="Algerian 10 bold",
    command=close_app,
    bg="light grey",
    fg="green",
    borderwidth=3
)

q.pack(
    padx=10,
    side="left",
    pady=10
)

c = Button(
    f,
    text="Clear",
    font="Algerian 10 bold",
    command=clear,
    bg="light grey",
    fg="green",
    borderwidth=3
)

c.pack(
    side="left",
    padx=10,
    pady=10
)

m = Button(
    f,
    text="Maximize",
    font="Algerian 10 bold",
    command=maxi,
    bg="light grey",
    fg="green",
    borderwidth=3
)

m.pack(
    padx=10,
    pady=10
)

f.pack(fill="x")

main_frame.pack(
    anchor="center",
    expand=True
)

root.protocol("WM_DELETE_WINDOW", close_app)
root.mainloop()
