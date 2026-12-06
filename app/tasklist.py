from app.bot_database import taskdatabase as TDB


class TaskList():
    """Класс взаимодействия списка задач между БД и интерфейсом бота"""
    def __init__(self) -> None:
        TDB.create_table()

    def get_tasks_names(self, user_id: str) -> list:
        """Возвращает список из названий устройств"""
        tasks = TDB.get_from_table("name", user_id)
        return list(tasks)

    def get_tasks_sorted(self, sort: str) -> list:
        """Возвращает все задачи с заданным аргументом сортировки"""
        tasks = TDB.get_from_table_sorted("*", sort)
        return tasks

    def add_task(self, user_id: str, data:dict) -> None:
        """Добавляет задачу в базу данных"""
        name = data.get("name")
        is_active = data.get("is_active")
        priority = data.get("priority")
        TDB.add_to_table(user_id, name, is_active, priority)

tasks = TaskList()
