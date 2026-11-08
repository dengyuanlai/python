data = [9, 4, 7, 2, 8, 5, 1]

def search(num):
    for i in range(len(data)):
        if data[i] == num:
            return i
    return -1

def main():
    print(search(2) == 3)
    print(search(1) == 6)
    print(search(100) == -1)

if __name__ == "__main__":
    main()