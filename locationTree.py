class TreeNode:
    def __init__(self,data):
        self.data=data
        self.parent=None
        self.child=[]
    def add_child(self,data):
        data.parent=self
        self.child.append(data)
    def get_level(self):
        level= 0
        p= self.parent
        while p:
            level= level+1
            p= p.parent
        return level

    def print_tree(self,l):
        if self.get_level()>l:
            return
        spaces= " "* self.get_level()*3
        prefix=spaces + "|__" if self.parent else ""
        print(prefix+self.data)
        if self.child:
            for child in self.child:
                child.print_tree(l)


def build_tree():
    root = TreeNode("Global")
    India = TreeNode("India")
    Gujarat = TreeNode("Gujarat")
    Gujarat.add_child(TreeNode("Ahmedabad"))
    Gujarat.add_child(TreeNode("Baroda"))

    Karnataka = TreeNode("Karnataka")
    Karnataka.add_child(TreeNode("Benguluru"))
    Karnataka.add_child(TreeNode("Mysore"))
    India.add_child(Gujarat)
    India.add_child(Karnataka)
    usa = TreeNode("USA")
    NJ = TreeNode("New Jersey")
    NJ.add_child(TreeNode("Princeton"))
    NJ.add_child(TreeNode("Trenton"))

    cal = TreeNode("California")
    cal.add_child(TreeNode("San Francisco"))
    cal.add_child(TreeNode("Mountain view"))
    cal.add_child(TreeNode("Palo Alto"))

    usa.add_child(NJ)
    usa.add_child(cal)

    root.add_child(India)
    root.add_child(usa)
    return root

if __name__ == "__main__":
    root = build_tree()
    #root.print_tree(1)
    root.print_tree(2)