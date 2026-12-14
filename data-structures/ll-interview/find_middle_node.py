# 출처: Udemy "Python Data Structures & Algorithms + LEETCODE Exercises" (Scott Barrett) 실습
# 직접 구현: find_middle_node
# 강의 제공 코드: Node, __init__, append, 실행 예시

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node


    def append(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        return True


    def find_middle_node(self):
        if self.head == None:
            return None
        slow = self.head
        fast = self.head

        while(fast != None and fast.next != None):
            slow = slow.next
            fast = fast.next.next

        return slow




# Odd number of nodes: 1 -> 2 -> 3 -> 4 -> 5
odd_list = LinkedList(1)
odd_list.append(2)
odd_list.append(3)
odd_list.append(4)
odd_list.append(5)

print( odd_list.find_middle_node().value )


# Even number of nodes: 1 -> 2 -> 3 -> 4 -> 5 -> 6
even_list = LinkedList(1)
even_list.append(2)
even_list.append(3)
even_list.append(4)
even_list.append(5)
even_list.append(6)

print( even_list.find_middle_node().value )



"""
    EXPECTED OUTPUT:
    ----------------
    3
    4

"""
