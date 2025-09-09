# Model: 管理待办事项数据和业务逻辑
class TodoModel:
    def __init__(self):
        self.todos = []
        self.next_id = 1

    def add_todo(self, description):
        todo = {"id": self.next_id, "description": description, "completed": False}
        self.todos.append(todo)
        self.next_id += 1
        return todo

    def toggle_todo(self, todo_id):
        for todo in self.todos:
            if todo["id"] == todo_id:
                todo["completed"] = not todo["completed"]
                return True
        return False

    def delete_todo(self, todo_id):
        for i, todo in enumerate(self.todos):
            if todo["id"] == todo_id:
                del self.todos[i]
                return True
        return False

    def get_all_todos(self):
        return self.todos.copy()

    def get_pending_todos(self):
        return [t for t in self.todos if not t["completed"]]

    def get_completed_todos(self):
        return [t for t in self.todos if t["completed"]]


# View: 处理用户界面和输入输出
class TodoView:
    def display_menu(self):
        print("\n=== 待办事项管理器 ===")
        print("1. 添加待办事项")
        print("2. 标记/取消完成")
        print("3. 删除待办事项")
        print("4. 查看所有事项")
        print("5. 查看未完成事项")
        print("6. 查看已完成事项")
        print("7. 退出")
        return input("请选择操作 (1-7): ")

    def get_todo_description(self):
        return input("请输入待办事项内容: ")

    def get_todo_id(self, action):
        return int(input(f"请输入要{action}的事项ID: "))

    def display_todos(self, todos, title):
        print(f"\n=== {title} ===")
        if not todos:
            print("没有事项")
            return
        for todo in todos:
            status = "✓" if todo["completed"] else "□"
            print(f"[{status}] ID: {todo['id']}, 内容: {todo['description']}")

    def display_message(self, message):
        print(f"\n{message}")


# Controller: 协调Model和View
class TodoController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def run(self):
        while True:
            choice = self.view.display_menu()
            if choice == "1":
                self._handle_add()
            elif choice == "2":
                self._handle_toggle()
            elif choice == "3":
                self._handle_delete()
            elif choice == "4":
                self._handle_display_all()
            elif choice == "5":
                self._handle_display_pending()
            elif choice == "6":
                self._handle_display_completed()
            elif choice == "7":
                self.view.display_message("感谢使用，再见！")
                break
            else:
                self.view.display_message("无效选择，请重试")

    def _handle_add(self):
        desc = self.view.get_todo_description()
        if desc.strip():
            todo = self.model.add_todo(desc)
            self.view.display_message(
                f"已添加: {todo['description']} (ID: {todo['id']})"
            )
        else:
            self.view.display_message("事项内容不能为空")

    def _handle_toggle(self):
        try:
            todo_id = self.view.get_todo_id("标记")
            success = self.model.toggle_todo(todo_id)
            if success:
                self.view.display_message(f"已更新ID为 {todo_id} 的事项状态")
            else:
                self.view.display_message(f"未找到ID为 {todo_id} 的事项")
        except ValueError:
            self.view.display_message("ID必须是数字")

    def _handle_delete(self):
        try:
            todo_id = self.view.get_todo_id("删除")
            success = self.model.delete_todo(todo_id)
            if success:
                self.view.display_message(f"已删除ID为 {todo_id} 的事项")
            else:
                self.view.display_message(f"未找到ID为 {todo_id} 的事项")
        except ValueError:
            self.view.display_message("ID必须是数字")

    def _handle_display_all(self):
        todos = self.model.get_all_todos()
        self.view.display_todos(todos, "所有待办事项")

    def _handle_display_pending(self):
        todos = self.model.get_pending_todos()
        self.view.display_todos(todos, "未完成待办事项")

    def _handle_display_completed(self):
        todos = self.model.get_completed_todos()
        self.view.display_todos(todos, "已完成待办事项")


# 运行应用
if __name__ == "__main__":
    model = TodoModel()
    view = TodoView()
    controller = TodoController(model, view)
    controller.run()
