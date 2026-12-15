# 출처: Udemy "Python Data Structures & Algorithms + LEETCODE Exercises" (Scott Barrett) 실습
# 직접 구현: binary_to_decimal
# 강의 제공 코드: Node, __init__, append, 실행 예시

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

    def binary_to_decimal(self):
        current = self.head
        total = 0
        while current:
            total += current.value
            if current.next:
                total *= 2
            current = current.next

        return total


# 1 -> 1 -> 0   (binary 110)
my_linked_list = LinkedList(1)
my_linked_list.append(1)
my_linked_list.append(0)

print( my_linked_list.binary_to_decimal() )


# 1 -> 1 -> 0 -> 1   (binary 1101)
my_linked_list = LinkedList(1)
my_linked_list.append(1)
my_linked_list.append(0)
my_linked_list.append(1)

print( my_linked_list.binary_to_decimal() )



"""
    EXPECTED OUTPUT:
    ----------------
    6
    13

"""
