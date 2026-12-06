import sqlite3

class DataBase():
    """Класс-абстракция для работы с базами данных"""
    def __init__(self, db_name: str):
        self.db = sqlite3.connect(db_name)
        self.c = self.db.cursor()

    def create_table(self):
        pass

    def add_to_table(self):
        pass

    def get_from_table(self):
        pass

    def get_from_table_sorted(self):
        pass

    def delete_from_table(self):
        pass

class TaskDataBase(DataBase):
    """Класс для работы с базой данных задач"""
    def __init__(self, db_name):
        super().__init__(db_name)
    
    def create_table(self) -> None:
        """Создает таблицу"""
        self.c.execute("""CREATE TABLE IF NOT EXISTS tasks (
            id integer PRIMARY KEY,
            user_id text,
            name text,
            is_active boolean,
            priority integer
)""")
        self.db.commit()

    def add_to_table(self, user_id: str, name: str, is_active: bool, priority: int) -> None:
        """Добавляет в таблицу строчку с полученными данными о задаче
        Args:
            user_id (str): ID пользователя
            name (str): название устройства
            is_active (bool): статус активности задачи
            priority (int): приоритет задачи"""
        self.c.execute("INSERT INTO tasks (user_id, name, is_active, priority) VALUES (?, ?, ?, ?)", (user_id, name, is_active, priority))
        self.db.commit()

    def get_from_table(self, selected: str, user_id: str) -> list:
        """Получает данные из таблицы по запросу"""
        allowed_collumns = ("name", "is_active", "priority")
        if selected not in allowed_collumns:
            raise ValueError("Недопустимое значение столбца")
        
        self.c.execute(f"SELECT {selected} FROM tasks WHERE user_id = ?", (user_id,))
        res = self.c.fetchall()
        return res

    def get_from_table_sorted(self, selected: str, filter: str, user_id: str):
        """Получает данные из таблицы по запросу с указанной сортировкой"""
        self.c.execute("SELECT ? FROM tasks ORDER BY ? WHERE user_id = ?", (selected, filter, user_id))
        res = self.c.fetchall()
        return res

    def delete_from_table(self, arg: str, user_id: str) -> None:
        """Удаляет указанные данные из таблицы"""
        self.c.execute("DELETE FROM tasks WHERE ? AND WHERE user_id = ?", (arg, user_id))
        self.db.commit()

taskdatabase = TaskDataBase("app/databases/tasklist.db")