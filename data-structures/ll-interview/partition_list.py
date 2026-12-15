# 출처: Udemy "Python Data Structures & Algorithms + LEETCODE Exercises" (Scott Barrett) 실습
# 직접 구현: partition_list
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

    def partition_list(self, x):
        dummy1 = Node(0)
        dummy2 = Node(0)

        prev1 = dummy1
        prev2 = dummy2

        current = self.head

        while current:
            if current.value < x:
                prev1.next = current
                prev1 = prev1.next
            else:
                prev2.next = current
                prev2 = prev2.next
            current = current.next

        prev2.next = None
        prev1.next = dummy2.next
        self.head = dummy1.next



# 3 -> 8 -> 5 -> 10 -> 2 -> 1,  x = 5
my_linked_list = LinkedList(3)
for value in [8, 5, 10, 2, 1]:
    my_linked_list.append(value)

my_linked_list.partition_list(5)
my_linked_list.print_list()


# 1 -> 4 -> 3 -> 2 -> 5 -> 2,  x = 3   (3 equals x)
my_linked_list = LinkedList(1)
for value in [4, 3, 2, 5, 2]:
    my_linked_list.append(value)

my_linked_list.partition_list(3)
my_linked_list.print_list()



"""
    EXPECTED OUTPUT:
    ----------------
    3 -> 2 -> 1 -> 8 -> 5 -> 10
    1 -> 2 -> 2 -> 4 -> 3 -> 5

"""
