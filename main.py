class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def build_example_tree():
    root = Node(8)
    root.left = Node(3)
    root.right = Node(10)
    root.left.left = Node(1)
    root.left.right = Node(6)
    root.right.right = Node(14)
    root.left.right.left = Node(4)
    root.left.right.right = Node(7)
    root.right.right.left = Node(13)
    return root

def preorder(node, result):
    if node:
        result.append(str(node.val))
        preorder(node.left, result)
        preorder(node.right, result)

def inorder(node, result):
    if node:
        inorder(node.left, result)
        result.append(str(node.val))
        inorder(node.right, result)

def postorder(node, result):
    if node:
        postorder(node.left, result)
        postorder(node.right, result)
        result.append(str(node.val))

def build_from_pre_in(preorder, inorder):
    if not preorder or not inorder:
        return None
    root = Node(preorder[0])
    i = inorder.index(preorder[0])
    root.left = build_from_pre_in(preorder[1:1+i], inorder[:i])
    root.right = build_from_pre_in(preorder[1+i:], inorder[i+1:])
    return root

def build_from_post_in(postorder, inorder):
    if not postorder or not inorder:
        return None
    root = Node(postorder[-1])
    i = inorder.index(postorder[-1])
    root.left = build_from_post_in(postorder[:i], inorder[:i])
    root.right = build_from_post_in(postorder[i:-1], inorder[i+1:])
    return root

def print_tree(node, indent="", last=True):
    if node is None:
        return
    print(indent, end="")
    if last:
        print("└── ", end="")
        indent += "    "
    else:
        print("├── ", end="")
        indent += "│   "
    print(node.val)
    children = [child for child in [node.left, node.right] if child]
    for i, child in enumerate(children):
        print_tree(child, indent, i == len(children) - 1)

def main():
    root = build_example_tree()

    pre = []
    preorder(root, pre)
    print("1. Preorder Traversal Solution:")
    print("   ", " → ".join(pre))
    print()

    ino = []
    inorder(root, ino)
    print("2. Inorder Traversal Solution:")
    print("   ", " → ".join(ino))
    print()

    post = []
    postorder(root, post)
    print("3. Postorder Traversal Solution:")
    print("   ", " → ".join(post))
    print()

    pre_list = ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I']
    in_list = ['E', 'W', 'T', 'R', 'Q', 'Y', 'U', 'I']
    tree1 = build_from_pre_in(pre_list, in_list)
    print("4. Reconstruct the binary tree given the preorder and inorder traversals.")
    print("   Preorder: Q W E R T Y U I")
    print("   Inorder:  E W T R Q Y U I")
    print("   Reconstructed tree:")
    print_tree(tree1)
    print()

    post_list = ['J', 'I', 'L', 'M', 'N', 'K', 'H']
    in_list2 = ['J', 'I', 'H', 'L', 'K', 'M', 'N']
    tree2 = build_from_post_in(post_list, in_list2)
    print("5. Reconstruct the binary tree given the postorder and inorder transversals.")
    print("   Postorder: J I L M N K H")
    print("   Inorder:   J I H L K M N")
    print("   Reconstructed tree:")
    print_tree(tree2)

if __name__ == "__main__":
    main()