import pytest

from linear.stack import Stack


@pytest.fixture
def empty() -> Stack:
    return Stack()


@pytest.fixture
def populated() -> Stack:
    stack = Stack()
    for value in [1, 2, 3]:
        stack.push(value)
    return stack


class TestEmpty:
    def test_length_is_zero(self, empty: Stack) -> None:
        assert len(empty) == 0

    def test_is_falsy(self, empty: Stack) -> None:
        assert not empty

    def test_is_empty_reports_true(self, empty: Stack) -> None:
        assert empty.is_empty()

    def test_pop_raises(self, empty: Stack) -> None:
        with pytest.raises(IndexError):
            empty.pop()

    def test_peek_raises(self, empty: Stack) -> None:
        with pytest.raises(IndexError):
            empty.peek()


class TestSingleElement:
    def test_push_then_length_is_one(self, empty: Stack) -> None:
        empty.push("only")
        assert len(empty) == 1

    def test_peek_returns_without_removing(self, empty: Stack) -> None:
        empty.push("only")
        assert empty.peek() == "only"
        assert len(empty) == 1

    def test_pop_returns_to_empty(self, empty: Stack) -> None:
        empty.push("only")
        assert empty.pop() == "only"
        assert empty.is_empty()


class TestOrdering:
    def test_pops_in_reverse_order(self, populated: Stack) -> None:
        assert populated.pop() == 3
        assert populated.pop() == 2
        assert populated.pop() == 1

    def test_iterates_from_top_down(self, populated: Stack) -> None:
        assert list(populated) == [3, 2, 1]

    def test_iteration_does_not_consume(self, populated: Stack) -> None:
        list(populated)
        assert len(populated) == 3


class TestEdgeCases:
    def test_allows_duplicates(self, empty: Stack) -> None:
        empty.push("x")
        empty.push("x")
        assert len(empty) == 2

    def test_none_is_a_valid_value(self, empty: Stack) -> None:
        empty.push(None)
        assert len(empty) == 1
        assert empty.pop() is None

    def test_holds_mixed_types(self, empty: Stack) -> None:
        for value in [1, "two", [3], {"four": 4}]:
            empty.push(value)
        assert len(empty) == 4
