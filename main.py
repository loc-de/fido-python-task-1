from linked_list import LinkedList


def main():
    for i in range(100):
        lst = LinkedList()
        for num in range(i):
            lst.append(num)

        result = lst.get_two_thirds_node()
        expected = None if i < 2 else 2 * i // 3 - 1

        assert((result.data if result else None) == expected)


if __name__ == "__main__":
    main()
