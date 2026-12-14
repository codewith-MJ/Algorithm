# 출처: Udemy "Python Data Structures & Algorithms + LEETCODE Exercises" (Scott Barrett) 실습
# 직접 구현: Node.__init__, DoublyLinkedList.__init__
# 강의 제공 코드: 실행 예시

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


my_doubly_linked_list = DoublyLinkedList(7)

print('Head:', my_doubly_linked_list.head.value)
print('Tail:', my_doubly_linked_list.tail.value)
print('Length:', my_doubly_linked_list.length)
print('Head and tail are the same node:', my_doubly_linked_list.head is my_doubly_linked_list.tail)
print('Head next:', my_doubly_linked_list.head.next)
print('Head prev:', my_doubly_linked_list.head.prev)
