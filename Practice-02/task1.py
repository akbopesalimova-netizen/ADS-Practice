labels = ["A", "B", "C", "D"]
labels.insert(1, "X")
labels.pop(3)
labels.append("E")
print("Final labels:", labels)

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def insert_after(self, target, value):
        current = self.head

        while current is not None:
            if current.data == target:
                new_node = Node(value)

                new_node.next = current.next
                current.next = new_node

                if current == self.tail:
                    self.tail = new_node

                return True

            current = current.next

        return False

    def to_list(self):
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result


linked = SinglyLinkedList()
for value in ["A", "B", "C"]:
    linked.append(value)
print(linked.insert_after("B", "X"))
print(linked.to_list())
print(linked.insert_after("Z", "Y"))
