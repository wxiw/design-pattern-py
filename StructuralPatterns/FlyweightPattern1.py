# 新增：游戏场景树木享元实现
class TreeType:
    """具体享元类：树木类型"""

    def __init__(self, name, texture, color):
        self.name = name  # 内部状态：树木名称
        self.texture = texture  # 内部状态：纹理资源
        self.color = color  # 内部状态：颜色

    def render(self, x, y, z, scale):
        """渲染树木，位置和缩放是外部状态"""
        print(
            f"Rendering {self.name} at ({x},{y},{z}) with scale {scale}, texture: {self.texture}, color: {self.color}"
        )


class TreeFactory:
    """享元工厂：管理树木类型的创建和复用"""

    _tree_types = {}

    @classmethod
    def get_tree_type(cls, name, texture, color):
        key = (name, texture, color)
        if key not in cls._tree_types:
            cls._tree_types[key] = TreeType(name, texture, color)
            print(f"Creating new TreeType: {key}")
        return cls._tree_types[key]

    @classmethod
    def list_tree_types(cls):
        print(f"\nTotal Tree Types: {len(cls._tree_types)}")
        for key in cls._tree_types:
            print(key)


class Tree:
    """非享元类：具体树木实例，包含外部状态"""

    def __init__(self, x, y, z, scale, tree_type):
        self.x = x
        self.y = y
        self.z = z
        self.scale = scale
        self.tree_type = tree_type  # 引用享元对象

    def render(self):
        self.tree_type.render(self.x, self.y, self.z, self.scale)


class Forest:
    """森林场景：管理所有树木"""

    def __init__(self):
        self.trees = []
        self.tree_factory = TreeFactory()

    def plant_tree(self, x, y, z, scale, name, texture, color):
        tree_type = self.tree_factory.get_tree_type(name, texture, color)
        tree = Tree(x, y, z, scale, tree_type)
        self.trees.append(tree)

    def render(self):
        print(f"\nRendering forest with {len(self.trees)} trees...")
        for tree in self.trees:
            tree.render()
        TreeFactory.list_tree_types()


def game_forest_demo():
    """客户端演示：创建森林场景"""
    forest = Forest()

    # 种植1000棵树，但只有3种类型
    for i in range(1000):
        if i % 3 == 0:
            forest.plant_tree(i * 2, 0, i * 3, 1.0, "Pine", "pine_texture.jpg", "Green")
        elif i % 3 == 1:
            forest.plant_tree(
                i * 2 + 1, 0, i * 3 + 2, 1.2, "Oak", "oak_texture.jpg", "Brown"
            )
        else:
            forest.plant_tree(
                i * 2 + 2, 0, i * 3 + 4, 0.8, "Birch", "birch_texture.jpg", "White"
            )

    forest.render()


if __name__ == "__main__":
    # text_editor_demo()
    game_forest_demo()  # 新增：运行游戏森林示例
