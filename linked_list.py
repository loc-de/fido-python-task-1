from node import Node


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def get_two_thirds_node(self):
        if not self.head or not self.head.next:
            return None

        cur, res = self.head, self.head
        n, inx = 1, 0

        while cur.next:
            n += 1
            new_inx = 2 * n // 3 - 1
            res = res.next if new_inx != inx else res
            inx = new_inx
            cur = cur.next

        return res
