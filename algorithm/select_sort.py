from utils import is_sorted

data = [9, 4, 7, 2, 8, 5, 1]

def main():
    sort_list()
    print(is_sorted(data))
    print(data)

def sort_list():
    for i in range(len(data)):
        min_index = i
        min_value = data[i]
        for j in range(i, len(data)):
           if (min_value > data[j]):
               min_index = j
               min_value = data[j]
        
        # swap
        temp = data[i]
        data[i] = min_value
        data[min_index] = temp       
                
if __name__ == "__main__":
    main()