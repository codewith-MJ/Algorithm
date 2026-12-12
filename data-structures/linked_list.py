# 출처: Udemy "Python Data Structures & Algorithms + LEETCODE Exercises" (Scott Barrett) 실습
# 직접 구현: print_list, append, pop
# 강의 제공 코드: Node, __init__, make_empty

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next

    def make_empty(self):
        self.head = None
        self.tail = None
        self.length = 0

    def append(self, value):
        # b -> new. 기존 tail이 new를 가리켜야하고, new는 None을 가리켜야함.
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1

    def pop(self):
        if self.length == 0:
            return None
        temp = self.head
        pre = self.head
        while(temp.next):
            pre = temp
            temp = temp.next
        self.tail = pre
        self.tail.next = None
        self.length -= 1
        if self.length == 0:
            self.head = None
            self.tail = None

        return temp


my_linked_list = LinkedList(1)
my_linked_list.append(2)
my_linked_list.append(3)

print('Popped:', my_linked_list.pop().value)
print('Tail:', my_linked_list.tail.value)
print('Length:', my_linked_list.length)
my_linked_list.print_list()

my_linked_list.pop()
print('Popped:', my_linked_list.pop().value)
print('Head:', my_linked_list.head)
print('Tail:', my_linked_list.tail)
print('Pop on empty list:', my_linked_list.pop())
