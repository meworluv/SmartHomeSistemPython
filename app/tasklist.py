from app.bot_database import taskdatabase as TDB


class TaskList():
    def __init__(self) -> None:
        TDB.create_table()

    def get_tasks_names(self) -> list:
        tasks = TDB.get_from_table("name")
        return list(tasks)

    def get_tasks_sorted(self, sort: str) -> list:
        tasks = TDB.get_from_table_sorted("name", sort)
        return tasks

    def add_task(self, data:dict) -> None:
        name = data.get("name")
        is_active = data.get("is_active")
        priority = data.get("priority")
        print("Tasklist:", name, is_active, priority)
        TDB.add_to_table(name, is_active, priority)

tasks = TaskList()
