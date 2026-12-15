# 출처: Udemy "Python Data Structures & Algorithms + LEETCODE Exercises" (Scott Barrett) 실습
# 직접 구현: reverse_between (정답 참고)
# 강의 제공 코드: Node, __init__, append, print_list, 실행 예시

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.length = 1

    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.length += 1

    def print_list(self):
        values = []
        temp = self.head

        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next

        print(" -> ".join(values) if values else "empty list")

    def reverse_between(self, start_index, end_index):
        dummy = Node(0)
        dummy.next = self.head
        prev = dummy

        for _ in range(start_index):
            prev = prev.next

        current = prev.next

        for _ in range(end_index - start_index):
            to_move = current.next
            current.next = to_move.next
            to_move.next = prev.next
            prev.next = to_move

        self.head = dummy.next



# 1 -> 2 -> 3 -> 4 -> 5,  reverse indexes 2 to 4
my_linked_list = LinkedList(1)
for value in [2, 3, 4, 5]:
    my_linked_list.append(value)

my_linked_list.reverse_between(2, 4)
my_linked_list.print_list()


# 1 -> 2 -> 3 -> 4 -> 5,  reverse indexes 0 to 2   (the head changes)
my_linked_list = LinkedList(1)
for value in [2, 3, 4, 5]:
    my_linked_list.append(value)

my_linked_list.reverse_between(0, 2)
my_linked_list.print_list()



"""
    EXPECTED OUTPUT:
    ----------------
    1 -> 2 -> 5 -> 4 -> 3
    3 -> 2 -> 1 -> 4 -> 5

"""
