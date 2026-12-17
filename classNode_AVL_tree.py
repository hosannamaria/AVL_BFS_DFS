class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1            # a new node is a leaf


def height(node):
    return node.height if node else 0


def balance_factor(node):
    return height(node.left) - height(node.right)


def update_height(node):
    node.height = 1 + max(height(node.left), height(node.right))


def rotate_right(z):
    y = z.left                     # y moves up
    z.left = y.right               # y's right subtree moves to z
    y.right = z                    # z moves down to the right
    update_height(z)               # lower node first
    update_height(y)
    return y                       # new root of this subtree


def rotate_left(z):
    y = z.right
    z.right = y.left
    y.left = z
    update_height(z)
    update_height(y)
    return y


def insert(node, key):
    # Step 1: ordinary binary search tree insertion
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        print(f"  {key} already exists, ignored")
        return node

    # Step 2: update height and check the balance factor
    update_height(node)
    bf = balance_factor(node)

    # Step 3: correct the imbalance, if any
    if bf > 1:                                  # left heavy
        if key < node.left.key:                 # LL case
            print(f"  Imbalance at {node.key} (BF={bf}), LL: "
                  f"right rotate {node.key}")
            return rotate_right(node)
        print(f"  Imbalance at {node.key} (BF={bf}), LR: "   # LR case
              f"left rotate {node.left.key}, right rotate {node.key}")
        node.left = rotate_left(node.left)
        return rotate_right(node)

    if bf < -1:                                 # right heavy
        if key > node.right.key:                # RR case
            print(f"  Imbalance at {node.key} (BF={bf}), RR: "
                  f"left rotate {node.key}")
            return rotate_left(node)
        print(f"  Imbalance at {node.key} (BF={bf}), RL: "   # RL case
              f"right rotate {node.right.key}, left rotate {node.key}")
        node.right = rotate_right(node.right)
        return rotate_left(node)

    return node                                 # already balanced


def show(node, indent="", label="Root"):
    """Print the tree; each child is indented under its parent."""
    if node:
        print(f"{indent}{label}: {node.key} (BF={balance_factor(node)})")
        show(node.left, indent + "    ", "L")
        show(node.right, indent + "    ", "R")


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.key] + inorder(node.right)


def main():
    root = None
    for key in [30, 20, 10, 40, 50, 25, 5, 7]:
        print(f"Insert {key}")
        root = insert(root, key)

    print("\nFinal tree:")
    show(root)
    print("In-order:", inorder(root))

    while True:
        text = input("\nNew integer to insert (Enter to stop): ").strip()
        if not text:
            break
        try:
            key = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        root = insert(root, key)
        show(root)


if __name__ == "__main__":
    main()