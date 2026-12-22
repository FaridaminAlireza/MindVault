---
type: snippet
subject: Linked lists
---
# Linked list

Index: [[Programming/Linked lists/index|Linked lists]]

> [!abstract] ⁂
> A **linked list** stores a sequence as separate nodes, each holding a value and a pointer `next` to the following node; the list itself only remembers the `head`. Inserting or deleting at the front is $O(1)$ (no shifting, unlike a Python list), but reaching the $k$-th element means walking $k$ nodes: $O(n)$. The code implements a singly linked list with insert, delete and print. Related: [[Floyd cycle detection]].

![[linked_list.png|620]]
*Figure: A singly linked list: each node holds a value and a pointer to the next node, and the list only stores head. Inserting at the front creates one node and changes two pointers, O(1); reaching the k-th node needs k steps, O(n).*

## Key idea

### Node of a linked list



## Code

```python
# Node of a Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Singly Linked List
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    # Search for a key
    def search(self, key):
        curr = self.head
        while curr:
            if curr.data == key:
                return True
            curr = curr.next
        return False

    # Delete by value
    def delete(self, key):
        curr = self.head

        # If head node holds the key
        if curr and curr.data == key:
            self.head = curr.next
            return

        prev = None
        while curr and curr.data != key:
            prev = curr
            curr = curr.next

        if curr is None:
            return  # key not found

        prev.next = curr.next

    # Count nodes
    def count(self):
        count = 0
        curr = self.head
        while curr:
            count += 1
            curr = curr.next
        return count

    # Print the linked list
    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")


# ✅ Example Usage
if __name__ == "__main__":
    ll = LinkedList()

    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_beginning(5)
    ll.insert_at_end(30)

    print("Linked List: ", end="")
    ll.print_list()   # 5 -> 10 -> 20 -> 30 -> None

    print("Search 20:", ll.search(20))  # True
    print("Search 99:", ll.search(99))  # False

    print("Count:", ll.count())         # 4

    ll.delete(10)
    print("After deleting 10: ", end="")
    ll.print_list()                     # 5 -> 20 -> 30 -> None
```
