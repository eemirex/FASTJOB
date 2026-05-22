class BPlusTreeNode:
    def __init__(self, leaf=False):
        self.leaf = leaf
        self.keys = []
        self.children = []
        self.next = None


class BPlusTree:
    def __init__(self, order):
        self.root = BPlusTreeNode(True)
        self.order = order

    def search(self, key, node=None):
        if node is None:
            node = self.root

        if node.leaf:
            return key in node.keys

        i = 0

        while i < len(node.keys) and key >= node.keys[i]:
            i += 1

        return self.search(key, node.children[i])

    def insert(self, key):
        root = self.root

        if len(root.keys) == self.order - 1:
            new_root = BPlusTreeNode(False)
            new_root.children.append(root)
            self.split_child(new_root, 0)
            self.root = new_root

        self.insert_non_full(self.root, key)

    def insert_non_full(self, node, key):
        if node.leaf:
            node.keys.append(key)
            node.keys.sort()
        else:
            i = 0

            while i < len(node.keys) and key >= node.keys[i]:
                i += 1

            child = node.children[i]

            if len(child.keys) == self.order - 1:
                self.split_child(node, i)

                if key >= node.keys[i]:
                    i += 1

            self.insert_non_full(node.children[i], key)

    def split_child(self, parent, index):
        child = parent.children[index]
        new_child = BPlusTreeNode(child.leaf)

        mid = len(child.keys) // 2

        if child.leaf:
            new_child.keys = child.keys[mid:]
            child.keys = child.keys[:mid]

            new_child.next = child.next
            child.next = new_child

            parent.keys.insert(index, new_child.keys[0])
            parent.children.insert(index + 1, new_child)
        else:
            parent.keys.insert(index, child.keys[mid])

            new_child.keys = child.keys[mid + 1:]
            child.keys = child.keys[:mid]

            new_child.children = child.children[mid + 1:]
            child.children = child.children[:mid + 1]

            parent.children.insert(index + 1, new_child)

    def display_leaves(self):
        node = self.root

        while not node.leaf:
            node = node.children[0]

        result = []

        while node:
            result.append(node.keys)
            node = node.next

        return result
