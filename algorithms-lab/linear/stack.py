from typing import Any, Iterator

class Stack:
    def __init__(self) -> None:
        self._items: list[Any] = []

    def push(self, value: Any) -> None:
        self._items.append(value) 

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("pop from an empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("peek from an empty stack") 
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    # Dunder methods
    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)

    def __iter__(self) -> Iterator[Any]:
        return iter(reversed(self._items))

    def __repr__(self) -> str:
        return f"Stack({list(self)})"


if __name__ == "__main__":
    stack = Stack()
    for value in ["a", "b", "c"]:
        stack.push(value)


    print(stack)              # Stack(['c', 'b', 'a'])
    print(stack.peek())       # c
    print(stack.pop())        # c
    print(len(stack))         # 2

    