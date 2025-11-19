import tkinter as tk
from tkinter import ttk

# Данные проектов
projects = [
    {
        "id": 1,
        "name": "Прогноз спроса",
        "client": "Ритейл ООО",
        "industry": "Retail",
        "stages": {
            "data_collection": "Done",
            "model_training": "In Progress",
            "integration": "Not Started",
            "monitoring": "Not Started"
        }
    },
    {
        "id": 2,
        "name": "Чат-бот поддержки",
        "client": "Банк 'Финанс'",
        "industry": "Finance",
        "stages": {
            "data_collection": "Done",
            "model_training": "Done",
            "integration": "In Progress",
            "monitoring": "Not Started"
        }
    }
]

class AIProjectManager:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 AI Project Manager")
        self.root.geometry("900x550")
        self.root.minsize(800, 500)

        # Настройка стилей
        self.setup_styles()

        # Текущий проект
        self.current_project = None

        # Главный контейнер
        main_frame = ttk.Frame(root, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Левая панель — список проектов
        list_frame = ttk.LabelFrame(main_frame, text="Проекты", padding=(10, 10))
        list_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))

        self.listbox = tk.Listbox(
            list_frame,
            width=35,
            height=25,
            font=("Segoe UI", 10),
            bg="#f9f9f9",
            selectbackground="#4A90E2",
            selectforeground="white",
            relief="flat",
            highlightthickness=0,
            bd=0
        )
        self.listbox.pack(fill=tk.Y, expand=True)
        self.listbox.bind('<<ListboxSelect>>', self.on_project_select)

        # Правая панель — детали
        self.detail_frame = ttk.Frame(main_frame)
        self.detail_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Заполняем список
        for p in projects:
            self.listbox.insert(tk.END, f"{p['name']}")

        self.show_placeholder()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")  # более современная тема

        # Цвета
        bg_color = "#f5f7fa"
        accent_color = "#4A90E2"
        button_color = "#5A9BFF"
        hover_color = "#357ABD"

        # Основной фон
        self.root.configure(bg=bg_color)

        # Стиль для LabelFrame
        style.configure("TLabelframe", background=bg_color)
        style.configure("TLabelframe.Label", background=bg_color, font=("Segoe UI", 10, "bold"))

        # Стиль для кнопки
        style.configure(
            "Accent.TButton",
            font=("Segoe UI", 10, "bold"),
            background=button_color,
            foreground="white",
            borderwidth=0,
            padding=(10, 6)
        )
        style.map(
            "Accent.TButton",
            background=[("active", hover_color)],
            foreground=[("active", "white")]
        )

        # Стиль для Combobox
        style.configure("TCombobox", fieldbackground="white", background="white")

    def show_placeholder(self):
        for widget in self.detail_frame.winfo_children():
            widget.destroy()
        placeholder = ttk.Label(
            self.detail_frame,
            text="Выберите проект\nиз списка слева",
            font=("Segoe UI", 14, "italic"),
            foreground="#888"
        )
        placeholder.place(relx=0.5, rely=0.5, anchor="center")

    def on_project_select(self, event):
        selection = event.widget.curselection()
        if selection:
            index = selection[0]
            self.current_project = projects[index]
            self.show_project_details()

    def show_project_details(self):
        for widget in self.detail_frame.winfo_children():
            widget.destroy()

        p = self.current_project

        # Заголовок
        header_frame = ttk.Frame(self.detail_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        ttk.Label(header_frame, text=p["name"], font=("Segoe UI", 16, "bold")).pack(anchor="w")
        ttk.Label(header_frame, text=f"Клиент: {p['client']}", font=("Segoe UI", 11)).pack(anchor="w", pady=(2, 0))
        ttk.Label(header_frame, text=f"Отрасль: {p['industry']}", font=("Segoe UI", 10, "italic"), foreground="#666").pack(anchor="w", pady=(2, 0))

        # Этапы
        stages_info = [
            ("📥 Сбор данных", "data_collection"),
            ("🧠 Обучение модели", "model_training"),
            ("🔌 Интеграция", "integration"),
            ("📊 Мониторинг", "monitoring")
        ]

        self.stage_vars = {}
        for label, key in stages_info:
            stage_frame = ttk.Frame(self.detail_frame)
            stage_frame.pack(fill=tk.X, pady=8)

            ttk.Label(stage_frame, text=label, font=("Segoe UI", 11), width=20, anchor="w").pack(side=tk.LEFT)

            var = tk.StringVar(value=p["stages"][key])
            self.stage_vars[key] = var

            combo = ttk.Combobox(
                stage_frame,
                textvariable=var,
                values=["Not Started", "In Progress", "Done"],
                state="readonly",
                width=15,
                font=("Segoe UI", 10)
            )
            combo.pack(side=tk.LEFT)

        # Кнопка сохранения
        save_btn = ttk.Button(
            self.detail_frame,
            text="💾 Сохранить изменения",
            style="Accent.TButton",
            command=self.save_project
        )
        save_btn.pack(pady=(30, 0))

    def save_project(self):
        if self.current_project:
            for key, var in self.stage_vars.items():
                self.current_project["stages"][key] = var.get()
            print("✅ Проект обновлён:", self.current_project["name"])
            # Здесь можно добавить уведомление или запись в файл

# Запуск
if __name__ == "__main__":
    root = tk.Tk()
    app = AIProjectManager(root)
    root.mainloop()