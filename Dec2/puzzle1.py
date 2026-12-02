def get_distance_to_letter(cur_pos = 'r', goal_pos = 'r'):
    sequence = ['r', 'o', 'y', 'g', 'b', 'v']

    starting_i = 0
    dist = 1
    checking_i = 0
    found_dist = False

    for i in range(len(sequence)):
        if sequence[i] == cur_pos:
            starting_i = i

    checking_i = starting_i + 1
    while True:
        try:
            if sequence[checking_i] != goal_pos:
                checking_i += 1
                dist+=1
            else:
                break
        except IndexError:
            checking_i = 0

    return dist

def string_to_list(string):
    array = ['r']
    for char in string:
        array.append(char)
    return array

def get_total_distance():
    total_dist = 0
    instructions = string_to_list(input("What are the instructions?: "))
    for i in range(len(instructions)-1):
        cur_pos = instructions[i]
        goal_pos = instructions[i+1]
        total_dist += get_distance_to_letter(cur_pos, goal_pos)
    return total_dist

if __name__ == "__main__":
    print(get_total_distance())
