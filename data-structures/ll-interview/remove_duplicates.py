# 출처: Udemy "Python Data Structures & Algorithms + LEETCODE Exercises" (Scott Barrett) 실습
# 직접 구현: remove_duplicates (정답 참고)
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

    def remove_duplicates(self):
        values = set()
        previous = None
        current = self.head

        while current:
            if current.value in values:
                previous.next = current.next
                self.length -= 1
            else:
                values.add(current.value)
                previous = current
            current = current.next



# 1 -> 2 -> 3 -> 1 -> 4 -> 2 -> 5
my_linked_list = LinkedList(1)
for value in [2, 3, 1, 4, 2, 5]:
    my_linked_list.append(value)

my_linked_list.remove_duplicates()
my_linked_list.print_list()
print(my_linked_list.length)


# 3 -> 3 -> 3 -> 1 -> 3   (duplicates in a row)
my_linked_list = LinkedList(3)
for value in [3, 3, 1, 3]:
    my_linked_list.append(value)

my_linked_list.remove_duplicates()
my_linked_list.print_list()
print(my_linked_list.length)



"""
    EXPECTED OUTPUT:
    ----------------
    1 -> 2 -> 3 -> 4 -> 5
    5
    3 -> 1
    2

"""
