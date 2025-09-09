# Model: 负责数据管理和业务逻辑
class StudentModel:
    def __init__(self):
        self.students = []
        self.current_id = 1

    def add_student(self, name, age):
        student = {"id": self.current_id, "name": name, "age": age}
        self.students.append(student)
        self.current_id += 1
        return student

    def get_all_students(self):
        return self.students


# View: 负责用户界面展示
class StudentView:
    @classmethod
    def display_students(cls, students):
        print("\n=== 学生列表 ===")
        if not students:
            print("没有学生记录")
            return
        for student in students:
            print(
                f"ID: {student['id']}, 姓名: {student['name']}, 年龄: {student['age']}"
            )
        print("================")

    @classmethod
    def get_student_input(cls):
        name = input("请输入学生姓名: ")
        age = input("请输入学生年龄: ")
        return name, age

    @classmethod
    def show_menu(cls):
        print("1. 添加学生")
        print("2. 查看所有学生")
        print("3. 退出")
        return input("请选择操作: ")


# Controller: 负责协调Model和View
class StudentController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def add_student(self):
        name, age = self.view.get_student_input()
        try:
            age = int(age)
            student = self.model.add_student(name, age)
            print(f"添加成功: {student['name']}")
        except ValueError:
            print("输入错误: 年龄必须是数字")

    def show_all_students(self):
        students = self.model.get_all_students()
        self.view.display_students(students)

    def run(self):
        while True:
            choice = self.view.show_menu()
            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.show_all_students()
            elif choice == "3":
                print("程序退出")
                break
            else:
                print("无效选择，请重试")


# 客户端代码
if __name__ == "__main__":
    model = StudentModel()
    view = StudentView()
    controller = StudentController(model, view)
    controller.run()
