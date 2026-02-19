class Node:

    def __init__(self, data):
        self.data = data  # храним информацию
        self.pref = None  # ссылка на предыдущий узел


class Stack:

    def __init__(self):
        self.end = None  # ссылка на конец стека

    def pop(self):

        if self.end is None:
            raise IndexError("извлечь из пустого стека")
        val = self.end.data
        self.end = self.end.pref
        return val

    def push(self, val):

        new_node = Node(val)
        new_node.pref = self.end
        self.end = new_node

    def print(self):

        current = self.end
        values = []
        while current is not None:
            values.append(current.data)
            current = current.pref
        print(" ".join(map(str, reversed(values))) if values else "Стек пуст")