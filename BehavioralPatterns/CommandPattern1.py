# 命令模式示例：文档编辑器

# 文档编辑器命令模式特点：
#   细粒度的命令封装：每个编辑操作（插入、删除、选择）都被封装为独立命令
#   完善的撤销机制：通过记录操作前状态实现精准撤销
#   选择性历史记录：只记录修改文档的命令（忽略选择操作）
#   状态恢复：撤销时不仅恢复内容，还恢复光标/选择状态

from abc import ABC, abstractmethod
from typing import List


# 接收者：文档
class Document:
    def __init__(self):
        self.content = ""
        self.selection = (0, 0)  # (start, end)

    def insert_text(self, text: str) -> str:
        start, end = self.selection
        self.content = self.content[:start] + text + self.content[end:]
        return f"插入文本: {text}"

    def delete_text(self) -> str:
        start, end = self.selection
        if start >= end:  # 无选中文本时删除光标前一个字符
            if start == 0:
                return "无法删除"
            start -= 1
        deleted = self.content[start:end]
        self.content = self.content[:start] + self.content[end:]
        self.selection = (start, start)
        return f"删除文本: {deleted}"

    def set_selection(self, start: int, end: int) -> str:
        if start < 0 or end > len(self.content):
            return "选择范围无效"
        self.selection = (start, end)
        return f"选择文本: {self.content[start:end]}"

    def get_content(self) -> str:
        return self.content


# 抽象命令
class EditCommand(ABC):
    @abstractmethod
    def execute(self) -> str:
        pass

    @abstractmethod
    def undo(self) -> str:
        pass


# 具体命令：插入文本
class InsertCommand(EditCommand):
    def __init__(self, document: Document, text: str):
        self.document = document
        self.text = text
        self.start_pos = 0
        self.end_pos = 0

    def execute(self) -> str:
        self.start_pos, self.end_pos = self.document.selection
        return self.document.insert_text(self.text)

    def undo(self) -> str:
        # 保存当前选择以便恢复
        current_selection = self.document.selection
        # 选择之前插入的文本
        self.document.set_selection(self.start_pos, self.start_pos + len(self.text))
        # 删除该文本
        result = self.document.delete_text()
        # 恢复选择
        self.document.selection = current_selection
        return f"撤销插入: {result}"


# 具体命令：删除文本
class DeleteCommand(EditCommand):
    def __init__(self, document: Document):
        self.document = document
        self.deleted_text = ""
        self.start_pos = 0
        self.end_pos = 0

    def execute(self) -> str:
        self.start_pos, self.end_pos = self.document.selection
        self.deleted_text = self.document.content[self.start_pos : self.end_pos]
        if self.start_pos >= self.end_pos:  # 处理退格情况
            if self.start_pos > 0:
                self.start_pos -= 1
                self.deleted_text = self.document.content[self.start_pos : self.end_pos]
        return self.document.delete_text()

    def undo(self) -> str:
        # 保存当前选择以便恢复
        current_selection = self.document.selection
        # 移动到删除位置
        self.document.set_selection(self.start_pos, self.start_pos)
        # 重新插入删除的文本
        result = self.document.insert_text(self.deleted_text)
        # 恢复选择
        self.document.selection = current_selection
        return f"撤销删除: {result}"


# 具体命令：选择文本（无需撤销）
class SelectCommand(EditCommand):
    def __init__(self, document: Document, start: int, end: int):
        self.document = document
        self.old_selection = (0, 0)
        self.new_selection = (start, end)

    def execute(self) -> str:
        self.old_selection = self.document.selection
        return self.document.set_selection(*self.new_selection)

    def undo(self) -> str:
        return self.document.set_selection(*self.old_selection)


# 调用者：编辑器
class Editor:
    def __init__(self):
        self.document = Document()
        self.command_history: List[EditCommand] = []

    def execute_command(self, command: EditCommand) -> str:
        result = command.execute()
        # 只有修改文档的命令才加入历史记录
        if not isinstance(command, SelectCommand):
            self.command_history.append(command)
        return result

    def undo_last_command(self) -> str:
        if self.command_history:
            last_command = self.command_history.pop()
            return last_command.undo()
        return "无可撤销操作"

    def get_document_content(self) -> str:
        return self.document.get_content()


# 客户端代码
if __name__ == "__main__":
    editor = Editor()

    # 执行一系列编辑操作
    print(editor.execute_command(InsertCommand(editor.document, "Hello ")))
    print(editor.execute_command(InsertCommand(editor.document, "World!")))
    print(f"文档内容: {editor.get_document_content()}")

    # 选择文本
    print(editor.execute_command(SelectCommand(editor.document, 6, 11)))
    # 删除选中的文本
    print(editor.execute_command(DeleteCommand(editor.document)))
    print(f"文档内容: {editor.get_document_content()}")

    # 撤销操作
    print(editor.undo_last_command())
    print(f"文档内容: {editor.get_document_content()}")

    # 再插入新文本
    print(editor.execute_command(InsertCommand(editor.document, "Python!")))
    print(f"文档内容: {editor.get_document_content()}")

    # 再撤销
    print(editor.undo_last_command())
    print(f"文档内容: {editor.get_document_content()}")
