def get_nums():
    inputs = []
    done = False
    while done == False:
        input1 = input("Number or DONE:")
        if input1 != 'DONE':
            inputs.append(int(input1))
        else:
            done = True
    return inputs

def get_dict():
    times_found = {}
    inputs = get_nums()

    for num in inputs:
        times_found[num] = (times_found.get(num, 0))+1
    
    return times_found

def find_lowest():
    times_found = get_dict()
    
    lowest_ids = [0, 0, 0]
    lowest_num = 99999999999999
    i = 0
    while i <= 2:
        for item in times_found:
            if times_found[item] < lowest_num:
                lowest_ids[i] = item
                lowest_num = times_found[item]
        del times_found[lowest_ids[i]]
        lowest_num = 99999999999999
        i+=1
    return lowest_ids

def multiply_lowest_3():   
    three = find_lowest()
    total = 1
    for num in three:
        print(num)
        total = total * num
    return total

if __name__ == "__main__":
    print(f"lowest: {multiply_lowest_3()}")