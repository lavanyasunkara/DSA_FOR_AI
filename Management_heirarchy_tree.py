class TreeNode():
    def __init__(self, data, designation):
        self.data=data
        self.child=[]
        self.parent=None
        self.designation=designation

    def build_child(self,data):
        self.child.append(data)
        data.parent=self

    def get_level(self):
        level = 0
        p=self.parent
        while p:
            level+=1
            p=p.parent
        return level
    def print_tree(self,req):
        space = ' ' * self.get_level() * 3
        prefix = space + "|__" if self.parent else ""
        if req == "name":
            print(prefix+self.data)
        if req=="designation":
            print(prefix+self.designation)
        if req=="both":
            print(prefix+self.data + " (" + self.designation + ")")
        for child in self.child:
            child.print_tree(req)

def build_tree():
    ceo = TreeNode("Nilupul","CEO")

    cto = TreeNode("Chinmay","CTO")
    infra_head = TreeNode("Vishwa","Infrastructure head")
    cto.build_child(infra_head)
    infra_head.build_child(TreeNode("Dhaval","Cloud Manager"))
    infra_head.build_child(TreeNode("Abhijit","App Manager"))
    cto.build_child(TreeNode("Amir","Application head"))

    hr_head = TreeNode("Gels","HR Head")
    hr_head.build_child(TreeNode("Peter","Recruitment manager"))
    hr_head.build_child(TreeNode("Waqas","Policy Manager"))

    ceo.build_child(cto)
    ceo.build_child(hr_head)

    return ceo


if __name__ == '__main__':
    root_node = build_tree()
    root_node.print_tree("name") # prints only name hierarchy
    root_node.print_tree("designation") # prints only designation hierarchy
    root_node.print_tree("both") # prints both (name and designation) hierarchy