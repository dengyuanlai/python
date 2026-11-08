from utils import is_sorted

data = [9, 4, 7, 2, 8, 5, 1]

def main():
    sort_list(data)
    print(is_sorted(data))
    print(data)

def sort_list(data):
    temp = None
    for j in range(len(data) - 1):
        for i in range(len(data) - j - 1):
            if data[i] > data[i+1]:
                temp = data[i+1]
                data[i+1] = data[i]
                data[i] = temp

if __name__ == "__main__":
    main()