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

def find_highest():
    times_found = get_dict()
    
    highest_ids = [0, 0, 0]
    highest_num = 0
    i = 0
    while i <= 2:
        for item in times_found:
            if times_found[item] > highest_num:
                highest_ids[i] = item
                highest_num = times_found[item]
        del times_found[highest_ids[i]]
        highest_num = 0
        i+=1
    return highest_ids

def multiply_highest_3():   
    three = find_highest()
    total = 1
    for num in three:
        print(num)
        total = total * num
    return total

if __name__ == "__main__":
    print(f"highest: {multiply_highest_3()}")
