# 출처: Udemy "Python Data Structures & Algorithms + LEETCODE Exercises" (Scott Barrett) 실습
# 직접 구현: Node.__init__, DoublyLinkedList.__init__, append
# 강의 제공 코드: print_list, 실행 예시

class Node:
    def __init__(self, value):
        self.prev = None
        self.next = None
        self.value = value


class DoublyLinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def print_list(self):
        values = []
        temp = self.head

        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next

        print(" <-> ".join(values) if values else "empty list")

    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

        self.length += 1
        return True


my_doubly_linked_list = DoublyLinkedList(1)
my_doubly_linked_list.append(2)

print('Append 3 returns:', my_doubly_linked_list.append(3))
print('Head:', my_doubly_linked_list.head.value)
print('Tail:', my_doubly_linked_list.tail.value)
print('Tail prev:', my_doubly_linked_list.tail.prev.value)
print('Length:', my_doubly_linked_list.length, '\n')

print('Doubly Linked List:')
my_doubly_linked_list.print_list()
