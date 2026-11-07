raw_list = [9, 4, 7, 2, 8, 5, 1]

def test_loop():
    for elem in raw_list:
        print(elem)
    
    for index, elem in enumerate(raw_list):
        print(index, elem)
    
    index = 0
    while index < len(raw_list):
        print(raw_list[index])
        index += 1
    
    for i in range(len(raw_list)):
        print(raw_list[i])