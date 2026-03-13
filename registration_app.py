import tkinter as tk
from tkinter import messagebox
import json
import os

class RegistrationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Регистрация")
        self.root.geometry("400x350")
        self.root.resizable(False, False)
        
        # Файл для хранения данных пользователей
        self.users_file = "users.json"
        
        # Создание виджетов
        self.create_widgets()
    
    def create_widgets(self):
        # Заголовок
        title_label = tk.Label(
            self.root, 
            text="Регистрация пользователя", 
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=20)
        
        # Фрейм для полей ввода
        frame = tk.Frame(self.root)
        frame.pack(pady=10)
        
        # Логин
        login_label = tk.Label(frame, text="Логин:", font=("Arial", 12))
        login_label.grid(row=0, column=0, sticky="w", pady=5)
        self.login_entry = tk.Entry(frame, width=30, font=("Arial", 12))
        self.login_entry.grid(row=0, column=1, pady=5, padx=10)
        
        # Email
        email_label = tk.Label(frame, text="Email:", font=("Arial", 12))
        email_label.grid(row=1, column=0, sticky="w", pady=5)
        self.email_entry = tk.Entry(frame, width=30, font=("Arial", 12))
        self.email_entry.grid(row=1, column=1, pady=5, padx=10)
        
        # Пароль
        password_label = tk.Label(frame, text="Пароль:", font=("Arial", 12))
        password_label.grid(row=2, column=0, sticky="w", pady=5)
        self.password_entry = tk.Entry(frame, width=30, font=("Arial", 12), show="*")
        self.password_entry.grid(row=2, column=1, pady=5, padx=10)
        
        # Подтверждение пароля
        confirm_password_label = tk.Label(frame, text="Подтвердите пароль:", font=("Arial", 12))
        confirm_password_label.grid(row=3, column=0, sticky="w", pady=5)
        self.confirm_password_entry = tk.Entry(frame, width=30, font=("Arial", 12), show="*")
        self.confirm_password_entry.grid(row=3, column=1, pady=5, padx=10)
        
        # Кнопки
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=20)
        
        register_button = tk.Button(
            button_frame, 
            text="Зарегистрироваться", 
            command=self.register, 
            font=("Arial", 12),
            bg="#4CAF50",
            fg="white",
            width=20,
            height=2
        )
        register_button.grid(row=0, column=0, padx=10)
        
        clear_button = tk.Button(
            button_frame, 
            text="Очистить", 
            command=self.clear_fields, 
            font=("Arial", 12),
            bg="#f44336",
            fg="white",
            width=10,
            height=2
        )
        clear_button.grid(row=0, column=1, padx=10)
    
    def load_users(self):
        """Загрузка данных пользователей из файла"""
        if os.path.exists(self.users_file):
            with open(self.users_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def save_user(self, user_data):
        """Сохранение данных пользователя в файл"""
        users = self.load_users()
        users[user_data['login']] = user_data
        with open(self.users_file, 'w', encoding='utf-8') as f:
            json.dump(users, f, ensure_ascii=False, indent=2)
    
    def validate_email(self, email):
        """Простая валидация email"""
        return '@' in email and '.' in email
    
    def register(self):
        """Обработка регистрации"""
        login = self.login_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        
        # Проверка заполнения всех полей
        if not login or not email or not password or not confirm_password:
            messagebox.showerror("Ошибка", "Все поля должны быть заполнены!")
            return
        
        # Проверка длины логина
        if len(login) < 3:
            messagebox.showerror("Ошибка", "Логин должен содержать минимум 3 символа!")
            return
        
        # Проверка email
        if not self.validate_email(email):
            messagebox.showerror("Ошибка", "Введите корректный email адрес!")
            return
        
        # Проверка пароля
        if len(password) < 6:
            messagebox.showerror("Ошибка", "Пароль должен содержать минимум 6 символов!")
            return
        
        # Проверка совпадения паролей
        if password != confirm_password:
            messagebox.showerror("Ошибка", "Пароли не совпадают!")
            return
        
        # Проверка существования пользователя
        users = self.load_users()
        if login in users:
            messagebox.showerror("Ошибка", "Пользователь с таким логином уже существует!")
            return
        
        # Сохранение пользователя
        user_data = {
            'login': login,
            'email': email,
            'password': password
        }
        self.save_user(user_data)
        
        messagebox.showinfo("Успех", f"Пользователь {login} успешно зарегистрирован!")
        self.clear_fields()
    
    def clear_fields(self):
        """Очистка всех полей"""
        self.login_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.confirm_password_entry.delete(0, tk.END)
        self.login_entry.focus()

def main():
    root = tk.Tk()
    app = RegistrationApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
