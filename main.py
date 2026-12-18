# ==========================================
# MODEL (Модель) — дані та бізнес-логіка
# ==========================================
class TaskModel:
    def __init__(self):
        self.tasks = []

    def add_task(self, title: str):
        self.tasks.append({"title": title, "done": False})

    def complete_task(self, index: int):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = True
            return True
        return False

    def get_all_tasks(self):
        return self.tasks


# ==========================================
# VIEW (Подання) — відображення даних користувачу
# ==========================================
class TaskView:
    def show_tasks(self, tasks):
        print("\n=== Список завдань ===")
        if not tasks:
            print("Поки що немає завдань.")
            return
        for i, task in enumerate(tasks):
            status = "[✓]" if task["done"] else "[ ]"
            print(f"{i}. {status} {task['title']}")

    def show_message(self, message: str):
        print(f"-> {message}")


# ==========================================
# CONTROLLER (Контролер) — зв'язок між Model і View
# ==========================================
class TaskController:
    def __init__(self, model: TaskModel, view: TaskView):
        self.model = model
        self.view = view

    def add_task(self, title: str):
        if not title.strip():
            self.view.show_message("Помилка: назва завдання не може бути порожньою.")
            return
        self.model.add_task(title)
        self.view.show_message(f"Додано: '{title}'")

    def complete_task(self, index: int):
        if self.model.complete_task(index):
            self.view.show_message(f"Завдання #{index} виконано.")
        else:
            self.view.show_message("Помилка: завдання з таким номером не знайдено.")

    def display_tasks(self):
        tasks = self.model.get_all_tasks()
        self.view.show_tasks(tasks)


# ==========================================
# ДЕМОНСТРАЦІЯ РОБОТИ
# ==========================================
if __name__ == "__main__":
    model = TaskModel()
    view = TaskView()
    controller = TaskController(model, view)

    controller.add_task("Створити UML-діаграми")
    controller.add_task("Завантажити код на GitHub")
    controller.display_tasks()

    controller.complete_task(0)
    controller.display_tasks()
