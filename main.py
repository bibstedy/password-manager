from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
from random import randint, choice, shuffle
import pyperclip


def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l',
               'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x',
               'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
               'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V',
               'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for _ in range(randint(8,10))]
    password_symbols = [choice(symbols) for _ in range(randint(2,4))]
    password_numbers = [choice(numbers) for _ in range(randint(2,4))]

    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)
    password = "".join(password_list)
    password_entry.insert(0, password)
    pyperclip.copy(password)


def save():
    # Получает данные из введденных в UI с помощью get и сохраняет в новые переменные для функции
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    # Проверка на то что нет пустых полей и уже после этого только двигаемся дальше
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Please enter all required information")
    else:
        # Проверка на то что введены корректные данные, при отмене будет возможность корректировки данных
        is_ok = messagebox.askokcancel(title=website, message=f"These are the details entered: \nEmail: {email}"
                                                              f"\nPassword: {password} \nIs it ok to save?")
        if is_ok:
            # Сохраняет данные в файл
            with open("data_password", "a") as data_file:
                data_file.write(f'{website} : {email} : {password}\n')
                # Отчищает поля ввода
                website_entry.delete(0, END)
                password_entry.delete(0, END)


window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(window, width=200, height=200)

# открываем изображение
img = Image.open("logo (1).png")

# конвертируем для tkinter
logo_img = ImageTk.PhotoImage(img)

# ВАЖНО: сохраняем ссылку!
canvas.image = logo_img

# добавляем на canvas
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

# Labels
website_label = Label(window, text="Website:")
website_label.grid(row=1, column=0)
email_label = Label(window, text="Email/Username:")
email_label.grid(row=2, column=0)
password_label = Label(window, text="Password:")
password_label.grid(row=3, column=0)

# Entries
website_entry = Entry(width=35)
website_entry.grid(row=1, column=1, columnspan=2,sticky="ew")
website_entry.focus()
email_entry = Entry(width=35)
email_entry.insert(0,"plotnikov.egor20122@gmail.com")
email_entry.grid(row=2, column=1 , columnspan=2,sticky="ew")
password_entry = Entry(width=23)
password_entry.grid(row=3, column=1)

# Stretching the grid
window.columnconfigure(1, weight=1)
window.columnconfigure(2, weight=1)
window.columnconfigure(3, weight=1)

# Buttons
generate_password_button = Button(text="Generate Password", command=generate_password)
generate_password_button.grid(row=3, column=2)
add_button = Button(text="Add", width=38, command=save)
add_button.grid(row=4, column=1, columnspan=2)



window.mainloop()