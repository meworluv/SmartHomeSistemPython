import json
class TaskList():
    def __init__(self, json_file: str) -> None:
        self.file = json_file
        self.tasks = []

    def get_tasks(self):
        try:
            with open(self.file, "r") as f:
                self.tasks = json.load(f)
        except FileNotFoundError:
            with open(self.file, "w") as f:
                json.dump([], f, ensure_ascii=False, indent=2)
        return self.tasks

    def add_tasks(self, items: dict):
        self.tasks.append(items)
        with open(self.file, "w") as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=2)


tasks = TaskList("tasks.json")
