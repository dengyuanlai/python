raw_list = [9, 4, 7, 2, 8, 5, 1]

def main():
    sort_list()
    print(check_sorted())
    print(raw_list)

def check_sorted():
    for i in range(len(raw_list) - 1):
        if raw_list[i] > raw_list[i+1]:
            return False
    return True

def sort_list():
    temp = None
    for j in range(len(raw_list) - 1):
        for i in range(len(raw_list) - j - 1):
            if raw_list[i] > raw_list[i+1]:
                temp = raw_list[i+1]
                raw_list[i+1] = raw_list[i]
                raw_list[i] = temp

if __name__ == "__main__":
    main()