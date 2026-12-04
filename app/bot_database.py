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
    def __init__(self, db_name):
        super().__init__(db_name)
    
    def create_table(self) -> None:
        self.c.execute("""CREATE TABLE IF NOT EXISTS tasks (
            name text,
            is_active boolean,
            priority integer
)""")
        self.db.commit()
    def add_to_table(self, name: str, is_active: bool, priority: int) -> None:
        print("database:", name, is_active, priority)
        self.c.execute("INSERT INTO tasks VALUES (?, ?, ?)", (name, is_active, priority))
        self.db.commit()

    def get_from_table(self, selected: str) -> list:
        self.c.execute(f"SELECT {selected} FROM tasks")
        res = self.c.fetchall()
        return res

    def get_from_table_sorted(self, selected: str, filter: str):
        self.c.execute(f"SELECT {selected} FROM tasks ORDER BY {filter}")
        res = self.c.fetchall()
        return res

    def delete_from_table(self, arg: str) -> None:
        self.c.execute(f"DELETE FROM tasks WHERE {arg}")
        self.db.commit()

taskdatabase = TaskDataBase("app/databases/tasklist.db")