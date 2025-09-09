# 过滤器模式（Filter Pattern） 是一种结构型设计模式，它允许通过一系列条件（过滤器）逐步筛选数据，最终得到符合所有条件的结果。
# 这种模式的核心思想是将筛选逻辑拆分为独立的 “过滤器” 组件，通过组合多个过滤器实现复杂的筛选需求，同时保持代码的灵活性和可复用性。
# 一、过滤器模式的核心概念
#   目标：从一组数据中筛选出符合特定条件的元素。
# 核心组件：
#   数据集合：需要被筛选的原始数据（如列表、字典、对象等）。
#   过滤器（Filter）：独立的筛选规则，每个过滤器负责判断元素是否满足某一条件（返回 True 或 False）。
#   过滤器组合：将多个过滤器按逻辑（如 “与”“或”）组合，实现复杂筛选。

# 二、过滤器模式的优势
#   单一职责：每个过滤器只负责一种筛选逻辑，便于维护和复用。
#   灵活组合：通过组合不同过滤器，快速实现复杂筛选（无需修改原有过滤器代码）。
#   可扩展性：新增筛选条件时，只需添加新的过滤器，不影响已有逻辑。

# 三、实现示例：筛选用户数据
#   场景：筛选符合条件的员工数据
#   假设有员工列表，需按 “部门”“薪资”“入职年份” 等条件筛选：

# 原始数据：员工字典列表
from typing import Any


employees = [
    {"name": "张三", "dept": "技术部", "salary": 15000, "hire_year": 2020},
    {"name": "李四", "dept": "市场部", "salary": 12000, "hire_year": 2021},
    {"name": "王五", "dept": "技术部", "salary": 18000, "hire_year": 2019},
    {"name": "赵六", "dept": "技术部", "salary": 9000, "hire_year": 2022},
]


# 一、基础实现：函数式过滤器
#   适合简单筛选逻辑，用函数封装单个条件，通过组合函数实现多条件筛选。
#   场景：筛选符合条件的员工数据
#   假设有员工列表，需按 “部门”“薪资”“入职年份” 等条件筛选
# 1. 定义基础过滤器（单个条件）
def filter_dept_tech(emp):
    """筛选技术部员工"""
    return emp["dept"] == "技术部"


def filter_salary_gt10k(emp):
    """筛选薪资>10000的员工"""
    return emp["salary"] > 10000


def filter_hire_before_2021(emp):
    """筛选2021年前入职的员工"""
    return emp["hire_year"] < 2021


# 2. 定义过滤器组合器（逻辑运算）
def and_filters(*filters):
    """逻辑与：所有过滤器都满足才通过"""

    def wrapper(emp):
        return all(f(emp) for f in filters)

    return wrapper


def or_filters(*filters):
    """逻辑或：至少一个过滤器满足就通过"""

    def wrapper(emp):
        return any(f(emp) for f in filters)

    return wrapper


# 3. 组合筛选：技术部 + 薪资>10k + 2021年前入职
combined_filter = and_filters(
    filter_dept_tech, filter_salary_gt10k, filter_hire_before_2021
)

# 4. 执行筛选
result = [emp for emp in employees if combined_filter(emp)]
print("符合条件的员工：", result)


# 二、进阶实现：类封装过滤器
#   适合带参数的复杂筛选逻辑（如 “薪资大于 N”“入职年份在 X-Y 之间”），用类封装条件和参数，更灵活可配置。
class Filter:
    """过滤器基类，所有过滤器继承此类"""

    def filter(self, item):
        raise NotImplementedError("子类需实现filter方法")


# 1. 定义具体过滤器（继承基类）
class DeptFilter(Filter):
    """按部门筛选（支持指定部门）"""

    def __init__(self, dept):
        self.dept = dept  # 参数：目标部门

    def filter(self, emp):
        return emp["dept"] == self.dept


class SalaryFilter(Filter):
    """按薪资范围筛选（支持最小/最大薪资）"""

    def __init__(self, min_salary, max_salary=None):
        self.min_salary = min_salary
        self.max_salary = max_salary

    def filter(self, emp):
        if self.max_salary:
            return self.min_salary < emp["salary"] < self.max_salary
        return emp["salary"] > self.min_salary  # 仅指定最小薪资


class HireYearFilter(Filter):
    """按入职年份筛选（支持年份范围）"""

    def __init__(self, start_year, end_year=None):
        self.start_year = start_year
        self.end_year = end_year

    def filter(self, emp):
        if self.end_year:
            return self.start_year <= emp["hire_year"] <= self.end_year
        return emp["hire_year"] >= self.start_year  # 仅指定起始年份


# 2. 定义过滤器组合器（类版本）
class AndFilter(Filter):
    """逻辑与组合器：接收多个过滤器，全部满足才通过"""

    def __init__(self, *filters):
        self.filters = filters

    def filter(self, emp):
        return all(f.filter(emp) for f in self.filters)


class OrFilter(Filter):
    """逻辑或组合器：接收多个过滤器，满足任意一个即通过"""

    def __init__(self, *filters):
        self.filters = filters

    def filter(self, emp):
        return any(f.filter(emp) for f in self.filters)


# 3. 组合筛选：技术部 + 薪资12k-20k + 2019-2021年入职
filter_tech = DeptFilter("技术部")
filter_salary_range = SalaryFilter(12000, 20000)
filter_hire_range = HireYearFilter(2019, 2021)

combined_filter = AndFilter(filter_tech, filter_salary_range, filter_hire_range)

# 4. 执行筛选
result = [emp for emp in employees if combined_filter.filter(emp)]
print("符合条件的员工：", result)
# 输出：
# [{'name': '张三', 'dept': '技术部', 'salary': 15000, 'hire_year': 2020},
#  {'name': '王五', 'dept': '技术部', 'salary': 18000, 'hire_year': 2019}]


# 组合筛选

filter_marketing_or_high_salary = OrFilter(DeptFilter("市场部"), SalaryFilter(16000))


# 4. 执行筛选
result = [emp for emp in employees if filter_marketing_or_high_salary.filter(emp)]
print("符合条件的员工：", result)


class FilterChain:
    """过滤器链，支持链式调用"""

    def __init__(self, items):
        self.items = items  # 原始数据
        self.filters = []  # 存储添加的过滤器

    def add_filter(self, filter_obj):
        """添加一个过滤器"""
        self.filters.append(filter_obj)
        return self  # 返回自身，支持链式调用

    def execute(self):
        """执行所有过滤器，返回结果"""
        result = self.items
        for f in self.filters:
            result = [item for item in result if f.filter(item)]
        return result


# 使用链式调用筛选
chain = FilterChain(employees)
result = chain
