def get_distance_to_letter(cur_pos = 'r', goal_pos = 'r'):
    sequence = ['r', 'o', 'y', 'g', 'b', 'v']

    starting_i = 0
    dist = 1
    checking_i = 0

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

def find_farthest_distance(instructions):
    i = 0
    for i in range(len(instructions)-1):
        farthest_dist = get_distance_to_letter(instructions[i], instructions[i+1])
        checking_i = i+2
        while checking_i in range(len(instructions)):
            if get_distance_to_letter(instructions[i], instructions[checking_i]) > farthest_dist:
                farthest_dist = get_distance_to_letter(instructions[i], instructions[checking_i])
                item = instructions.pop(checking_i)
                instructions.insert(i+1, item)
                checking_i += 1
            else:
                checking_i += 1
    return instructions

def instructions_to_list():
    array = ['r']
    for char in input("What are the instructions?: "):
        array.append(char)
    return array

def get_total_distance():
    total_dist = 0
    instructions = find_farthest_distance(instructions_to_list())
    for i in range(len(instructions)-1):
        cur_pos = instructions[i]
        goal_pos = instructions[i+1]
        total_dist += get_distance_to_letter(cur_pos, goal_pos)
    return total_dist

if __name__ == "__main__":
    print(get_total_distance())
