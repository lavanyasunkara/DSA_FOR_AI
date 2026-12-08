class BinarySearchTree:
    def __init__(self,data):
        self.data = data
        self.left=None
        self.right=None


    def add_node(self,data):
        if self.data == data:
            return
        if data<self.data:
            if self.left:
                self.left.add_node(data)
            else:
                self.left = BinarySearchTree(data)
        else:
            if data>self.data:
                if self.right:
                    self.right.add_node(data)
                else:
                    self.right = BinarySearchTree(data)
    def search(self,val):
        if self.data == val:
            return True
        if val < self.data:
            if self.left:
                return self.left.search(val)
            else:
                return False
        if val > self.data:
            if self.right:
                return self.right.search(val)
            else:
                return False

    def delete(self, val):
        if val<self.data:
            if self.left:
                self.left = self.left.delete(val)
        elif val>self.data:
                self.right = self.right.delete(val)
        else:
            if self.left is None and self.right is None:
                    return None
            if self.left is None:
                    return self.right
            if self.right is None:
                    return self.left

            max_val = self.left.find_max()
            self.data = max_val
            self.left = self.left.delete(max_val)
        return self
    def inorder_traversal(self):
        elements=[]
        if self.left:
            elements  =elements+ self.left.inorder_traversal()
        elements.append(self.data)
        if self.right:
            elements =elements+ self.right.inorder_traversal()
        return elements

    def find_min(self):
        if self.left is None:
            return self.data
        return self.left.find_min()
    def find_max(self):
        if self.right is None:
            return self.data
        return self.right.find_max()
    def calculate_sum(self):
        left_sum = self.left.calculate_sum() if self.left else 0
        right_sum = self.right.calculate_sum() if self.right else 0
        return left_sum + right_sum+self.data

    def preorder_traversal(self):
        elements=[self.data]
        if self.left:
            elements = elements + self.left.preorder_traversal()
        if self.right:
            elements = elements + self.right.preorder_traversal()
        return elements
    def postorder_traversal(self):
        elements=[]
        if self.left:
            elements = elements+self.left.postorder_traversal()
        if self.right:
            elements = elements+self.right.postorder_traversal()
        elements.append(self.data)
        return elements



def build_tree(numbers):
    root = BinarySearchTree(numbers[0])

    for i in range(1,len(numbers)):
        root.add_node(numbers[i])
    return root


if __name__ == '__main__':
    countries = ["India","Pakistan","Germany", "USA","China","India","UK","USA"]
    country_tree = build_tree(countries)

    print("UK is in the list? ", country_tree.search("UK"))
    print("Sweden is in the list? ", country_tree.search("Sweden"))

    numbers_tree = build_tree([17, 4, 1, 20, 9, 23, 18, 34])
    print("In order traversal gives this sorted list:",numbers_tree.inorder_traversal())
    print("In pre traversal gives this sorted list:", numbers_tree.preorder_traversal())
    print("In post traversal gives this sorted list:", numbers_tree.postorder_traversal())

    print(numbers_tree.find_min())
    print(numbers_tree.find_max())
    print(numbers_tree.calculate_sum())
    numbers_tree.delete(20)
    print("After deleting 20 ", numbers_tree.inorder_traversal())  # this should print [1, 4, 9, 17, 18, 23, 34]

    numbers_tree = build_tree([17, 4, 1, 20, 9, 23, 18, 34])
    numbers_tree.delete(9)
    print("After deleting 9 ", numbers_tree.inorder_traversal())  # this should print [1, 4, 17, 18, 20, 23, 34]

    numbers_tree = build_tree([17, 4, 1, 20, 9, 23, 18, 34])
    numbers_tree.delete(17)
    print("After deleting 17 ", numbers_tree.inorder_traversal())  # this should print [1, 4, 9, 18, 20, 23, 34]

