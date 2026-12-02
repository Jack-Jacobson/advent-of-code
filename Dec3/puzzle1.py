def get_matrix():
    matrix = []
    
    while True:
        line = input("input the grid or DONE!:" )
        
        if line == "DONE":
            break
        
        matrix.append(list(line))
    
    return matrix

    
if __name__ == "__main__":
    print(find_squares(get_matrix()))