from bubble_sort import sort_list

data = [9, 4, 7, 2, 8, 5, 1]

def search(num):
    left = 0
    right = len(data) - 1

    while left <= right:
        print("slice", data[left:right + 1])
        mid = (left + right) // 2
        if data[mid] == num:
            return mid
        if data[mid] < num:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def search_recursive(num, left=0, right=None):
    if right is None:
        right = len(data) - 1

    if left > right:
        return -1

    mid = (left + right) // 2
    if data[mid] == num:
        return mid
    if data[mid] < num:
        return search_recursive(num, mid + 1, right)
    else:
        return search_recursive(num, left, mid - 1)



def main():
    sort_list(data)
    print(data)
    print(search(2) == 1)
    print(search(1) == 0)
    print(search(100) == -1)
    print(search_recursive(2) == 1)
    print(search_recursive(1) == 0)
    print(search_recursive(100) == -1)

if __name__ == "__main__":
    main()