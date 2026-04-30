import tkinter as tk
from tkinter import messagebox

books = [
    {"title": "Зов Ктулху", "author": "Говард Лавкрафт", "year": "1928", "pages": "120"},
    {"title": "Хребты безумия", "author": "Говард Лавкрафт", "year": "1936", "pages": "180"},
    {"title": "Траун", "author": "Тимоти Зан", "year": "2017", "pages": "400"},
    {"title": "Траун: Союзники", "author": "Тимоти Зан", "year": "2018", "pages": "350"},
    {"title": "Дарт Бейн: Путь разрушения", "author": "Дрю Карпишин", "year": "2006", "pages": "450"},
    {"title": "Дарт Бейн: Правило двух", "author": "Дрю Карпишин", "year": "2007", "pages": "420"},
    {"title": "Война и мир", "author": "Лев Толстой", "year": "1869", "pages": "1200"},
    {"title": "Преступление и наказание", "author": "Фёдор Достоевский", "year": "1866", "pages": "600"},
    {"title": "Мастер и Маргарита", "author": "Михаил Булгаков", "year": "1967", "pages": "480"},
    {"title": "Евгений Онегин", "author": "Александр Пушкин", "year": "1833", "pages": "200"}
]

def add_book():
    title = entry_title.get()
    author = entry_author.get()
    year = entry_year.get()
    pages = entry_pages.get()

    if title and author and year and pages:
        book = {
            "title": title,
            "author": author,
            "year": year,
            "pages": pages
        }
        books.append(book)
        update_list(books)

        entry_title.delete(0, tk.END)
        entry_author.delete(0, tk.END)
        entry_year.delete(0, tk.END)
        entry_pages.delete(0, tk.END)
    else:
        messagebox.showwarning("Ошибка", "Заполните все поля")

def delete_book():
    selected = listbox.curselection()
    if selected:
        books.pop(selected[0])
        update_list(books)
    else:
        messagebox.showwarning("Ошибка", "Выберите книгу")

def update_list(data):
    listbox.delete(0, tk.END)
    for book in data:
        text = f"{book['title']} | {book['author']} | {book['year']} | {book['pages']} стр."
        listbox.insert(tk.END, text)

def search_books():
    query = entry_search.get().lower()
    filtered = [b for b in books if query in b["title"].lower() or query in b["author"].lower()]
    update_list(filtered)

def sort_books():
    sorted_list = sorted(books, key=lambda x: x["title"])
    update_list(sorted_list)

# Окно
root = tk.Tk()
root.title("Библиотека")
root.geometry("700x500")  # увеличили окно

# ===== Поля ввода =====
frame_inputs = tk.Frame(root)
frame_inputs.pack(pady=10)

tk.Label(frame_inputs, text="Название").grid(row=0, column=0)
tk.Label(frame_inputs, text="Автор").grid(row=0, column=1)
tk.Label(frame_inputs, text="Год").grid(row=0, column=2)
tk.Label(frame_inputs, text="Страницы").grid(row=0, column=3)

entry_title = tk.Entry(frame_inputs, width=20)
entry_author = tk.Entry(frame_inputs, width=20)
entry_year = tk.Entry(frame_inputs, width=10)
entry_pages = tk.Entry(frame_inputs, width=10)

entry_title.grid(row=1, column=0, padx=5)
entry_author.grid(row=1, column=1, padx=5)
entry_year.grid(row=1, column=2, padx=5)
entry_pages.grid(row=1, column=3, padx=5)

# ===== Кнопки =====
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

tk.Button(frame_buttons, text="Добавить книгу", command=add_book).grid(row=0, column=0, padx=5)
tk.Button(frame_buttons, text="Удалить книгу", command=delete_book).grid(row=0, column=1, padx=5)
tk.Button(frame_buttons, text="Сортировать по названию", command=sort_books).grid(row=0, column=2, padx=5)

# ===== Поиск =====
frame_search = tk.Frame(root)
frame_search.pack(pady=10)

tk.Label(frame_search, text="Поиск").pack(side=tk.LEFT)
entry_search = tk.Entry(frame_search, width=30)
entry_search.pack(side=tk.LEFT, padx=5)
tk.Button(frame_search, text="Найти", command=search_books).pack(side=tk.LEFT)

# ===== Список =====
listbox = tk.Listbox(root, width=90, height=15)
listbox.pack(pady=10)

# 👉 ВАЖНО: сразу отображаем книги
update_list(books)

root.mainloop()