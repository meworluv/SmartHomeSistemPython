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
            name text,
            is_active boolean,
            priority integer
)""")
        self.db.commit()

    def add_to_table(self, name: str, is_active: bool, priority: int) -> None:
        """Добавляет в таблицу строчку с полученными данными о задаче
        Args:
            name (str): название устройства
            is_active (bool): статус активности задачи
            priority (int): приоритет задачи"""
        self.c.execute("INSERT INTO tasks VALUES (?, ?, ?)", (name, is_active, priority))
        self.db.commit()

    def get_from_table(self, selected: str) -> list:
        """Получает данные из таблицы по запросу"""
        self.c.execute("SELECT ? FROM tasks", (selected,))
        res = self.c.fetchall()
        return res

    def get_from_table_sorted(self, selected: str, filter: str):
        """Получает данные из таблицы по запросу с указанной сортировкой"""
        self.c.execute("SELECT ? FROM tasks ORDER BY ?", (selected, filter))
        res = self.c.fetchall()
        return res

    def delete_from_table(self, arg: str) -> None:
        """Удаляет указанные данные из таблицы"""
        self.c.execute("DELETE FROM tasks WHERE ?", (arg,))
        self.db.commit()

taskdatabase = TaskDataBase("app/databases/tasklist.db")