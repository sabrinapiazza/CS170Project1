import numpy as np
import heapq



class EightPuzzle:
    def __init__(self, start):
        self.start = start
        self.goal = np.array(([1,2,3], [4,5,6], [7,8,0])) #goal state that will be compared with popped children 

    def is_goal(self, state):
        return np.array_equal(state, self.goal) 
    
    def get_children(self, state):
        print("--------------------")
        #move blank tile up, down, left, right
        children = []
        for i in range(0, 3):
            for j in range(0, 3):
                if state[i][j] == 0:
                    blank_row = i
                    blank_col = j
                    if blank_row > 0: #can move up because blank is not at the top of the matrix
                        child = np.copy(state)
                        child[blank_row][blank_col], child[blank_row - 1][blank_col] = child[blank_row - 1][blank_col], child[blank_row][blank_col]
                        children.append(tuple(map(tuple, child)))
                    if blank_row < 2: #can move down because blank is not at the bottom of the matrix
                        child = np.copy(state)
                        child[blank_row][blank_col], child[blank_row + 1][blank_col] = child[blank_row + 1][blank_col], child[blank_row][blank_col]
                        children.append(tuple(map(tuple, child)))
                    if blank_col > 0: #can move left because blank is not at the very left of the matrix 
                        child = np.copy(state)
                        child[blank_row][blank_col], child[blank_row][blank_col-1] = child[blank_row][blank_col-1], child[blank_row][blank_col]
                        children.append(tuple(map(tuple, child)))
                    if blank_col < 2: #can move right because blank is not at the very right of the matrix 
                        child = np.copy(state)
                        child[blank_row][blank_col], child[blank_row][blank_col+1] = child[blank_row][blank_col+1], child[blank_row][blank_col]
                        children.append(tuple(map(tuple, child)))
        return children
                
    def mis_tile_dist(self, state): #misplaced tile algorithm 
        distance = 0 #distance = number of tiles misplaced 
        for i in range(0,3): #iterate through each row 
            for j in range(0,3): #iterate through each column 
                if state[i][j] != self.goal[i][j] and state[i][j] !=0:
                    distance += 1 #count each time a tile is not it's appropriate place 
        return distance
    
    def manhattan_distance(self, state):
        distance = 0 #distance is the distance the node is from it's goal state 
        for i in range(0,3): #iterate through each row
            for j in range(0,3): #iterate through each row 
                if state[i][j] !=0: #check if the position is in the right space and ignore blank 
                    value = state[i][j] 
                    goal_row = (value - 1) // 3 #integer division to find the row of the goal state for the current value 
                    goal_col = (value - 1) % 3 #modulo to find the column of the goal state for the current value 
                    distance += abs(i - goal_row) + abs(j- goal_col) #calculate the sum between the amount of spaces the tile needs to move vertically and horizontally 
        return distance



def uniform_cost_search(puzzle):
    queue = [] #start with an empty queue 
    start_puzzle = tuple(map(tuple, puzzle.start)) #convert to a tuple to make it be able to go on the queue 
    cummulative_cost = 0 #how much it took to get to our current state our g(n)
    heapq.heappush(queue, (cummulative_cost, start_puzzle)) #push g(n) and start puzzle to minheap 
    seen = []  #do not want any repeated states
    max_queue_size = 1
    nodes_expanded = 0

    while queue: 
        max_queue_size = max(len(queue), max_queue_size) #copied from sample psuedocode but needed for comparison data 
        cummulative_cost, current_state = heapq.heappop(queue) #pops node with smallest value since it is in a minheap 
        seen.append(current_state) #add the child to seen so you don't add it to the queue again
        current_state = np.array(current_state) #convert the child to np.array so you can manipulate it again 
        print(current_state) 
        print("g(n):", cummulative_cost)
        if puzzle.is_goal(current_state):
            print("Max queue size:", max_queue_size)
            print("Nodes expanded:", nodes_expanded)
            print("Goal state reached!")
            return
        
        nodes_expanded += 1 #how many children are you popping?
        for child in puzzle.get_children(current_state): #if the child is not in seen, then add to queue
            if child not in seen:
                child_cost = cummulative_cost + 1 #increment cost by 1 for each child because each move has an equal cost of 1 for ucs 
                heapq.heappush(queue, (child_cost, child))
    return None

def misplaced_tile(puzzle):
    queue = []
    start_puzzle = tuple(map(tuple, puzzle.start))
    cummulative_cost = 0
    distance_to_goal = puzzle.mis_tile_dist(start_puzzle) #added the h(n) hueristic 
    combined_cost = 0 + distance_to_goal #basically f(n) = g(n) + h(n)
    print("combined_cost:", combined_cost)
    max_queue_size = 1
    nodes_expanded = 0
    heapq.heappush(queue, (combined_cost, distance_to_goal, cummulative_cost, start_puzzle)) 
    seen = []
   
    while queue:
        max_queue_size = max(len(queue), max_queue_size)
        combined_cost, distance_to_goal, cummulative_cost, current_state = heapq.heappop(queue) #pops node with smallest value 
        seen.append(current_state)
        current_state = np.array(current_state) 
        print(current_state)
        print("g(n):", cummulative_cost)
        print("h(n):", distance_to_goal)
        print("a_star:", combined_cost)
        if puzzle.is_goal(current_state):
            print("Max queue size:", max_queue_size)
            print("Nodes expanded:", nodes_expanded)
            print("Goal state reached!")
            return
        
        nodes_expanded += 1
        for child in puzzle.get_children(current_state):
            if child not in seen:
                child_cost = cummulative_cost + 1 #increment cost by 1 for each child because each move has an equal cost of 1 for ucs 
                distance_to_goal = puzzle.mis_tile_dist(child)
                heapq.heappush(queue, (child_cost + distance_to_goal, distance_to_goal, child_cost, child))

def manhattan(puzzle):
    queue = []
    start_puzzle = tuple(map(tuple, puzzle.start))
    cummulative_cost = 0
    distance_to_goal = puzzle.manhattan_distance(start_puzzle) #added the h(n) huersitic 
    combined_cost = 0 
    max_queue_size = 1
    nodes_expanded = 0
    heapq.heappush(queue, (combined_cost, distance_to_goal, cummulative_cost, start_puzzle)) 
    seen = []

    while queue:
        max_queue_size = max(len(queue), max_queue_size)
        combined_cost, distance_to_goal, cummulative_cost, current_state = heapq.heappop(queue) #pops node with smallest value 
        print("distance:", distance_to_goal)
        seen.append(current_state)
        current_state = np.array(current_state)
        print(current_state)
        print("g(n):", cummulative_cost)
        print("h(n):", distance_to_goal)
        print("a_star:", combined_cost)
        if puzzle.is_goal(current_state):
            print("Max queue size:", max_queue_size)
            print("Nodes expanded:", nodes_expanded)
            print("Goal state reached!")
            return
        nodes_expanded += 1
        for child in puzzle.get_children(current_state): #if the child is not in seen or if the cummulative cost is less than the child cost, then add to queue
            if child not in seen:
                child_cost = cummulative_cost + 1 #increment cost by 1 for each child because each move has an equal cost of 1 for ucs 
                distance_to_goal = puzzle.manhattan_distance(child)
                heapq.heappush(queue, (child_cost + distance_to_goal, distance_to_goal, child_cost, child))
    return None





        
    
def pick_algorithm(puzzle):
    algorithm = input("Select algorithm. (1) for Uniform Cost Search, (2) for the Misplaced Tile Heuristic, or (3) the Manhattan Distance Heuristic." + '\n')
    if algorithm == "1":
        uniform_cost_search(puzzle)
    if algorithm == "2":
        misplaced_tile(puzzle)
    if algorithm == "3":
        manhattan(puzzle)


def user_puzzle():
    print("Enter your puzzle, using a zero to represent the blank. " + "Please only enter valid 8-puzzles. Enter the puzzle demilimiting " + "the numbers with a space. RET only when finished." + '\n')
    row_one = []
    row_two = []
    row_three = []

    for i in range(0,3):
        row_one.append(int(input("Enter the first row & " + "column " + str(i + 1) + ": ")))

    for i in range(0,3):
        row_two.append(int(input("Enter the second row & " + "column " + str(i + 1) + ": ")))
        
    for i in range(0,3):
        row_three.append(int(input("Enter the third row & " + "column " + str(i + 1) + ": ")))
     
    user_puzzle = np.array([row_one, row_two, row_three])
    return user_puzzle
        
    

def trivial():
    puzzle = np.array([[1, 2, 3], [4, 5, 0], [7, 8, 6]])
    return puzzle

def easy():
    puzzle = np.array([[1,2,0], [4,5,3], [7,8,6]])
    return puzzle

def okay():
    puzzle = np.array([[1,2,3], [5,0,6], [4,7,8]])
    return puzzle


def difficult():
    puzzle = np.array([[1,3,6], [5,0,2], [4,7,8]])
    return puzzle 

def umm():
    puzzle = np.array([[1,3,6], [5,0,7], [4,8,2]])
    return puzzle 

def oh():
    puzzle = np.array([[1,6,7], [5,0,3], [4,8,2]])
    return puzzle

def ahh():
    puzzle = np.array([[7,1,2], [4,8,5], [6,3,0]])
    return puzzle

def impossible():
    puzzle = np.array([[0,7,2], [4,6,1], [3,5,8]])
    return puzzle

def test3():
    puzzle = np.array([[1,0,2], [4, 5, 3], [7, 8, 6]])
    return puzzle

def test4():
    puzzle = np.array([[0,1,2], [4, 5, 3], [7, 8, 6]])
    return puzzle

def test5():
    puzzle = np.array([[4,1,2], [0, 5, 3], [7, 8, 6]])
    return puzzle

def test6():
    puzzle = np.array([[4,1,2], [5, 0, 3], [7, 8, 6]])
    return puzzle

def test7():
    puzzle = np.array([[4,1,2], [5, 3, 0], [7, 8, 6]])
    return puzzle




def init_default_puzzle_mode():
    difficulty = input("You selected default puzzle. How difficult are we talking? 0 (easy) to 7 (basically impossible)" + '\n')

    if difficulty == "0":
        print("Difficulty of 'Trivial' selected:" + '\n' + str(trivial()))
        return trivial() 
    
    if difficulty == "1":
        print("Difficulty of 'easy' selected:" + '\n' + str(easy()))
        return easy()

    if difficulty == "2":
        print("Difficulty of 'okay' selected:" + '\n' + str(okay()))
        return okay() 
    
    if difficulty == "3":
        print("Difficulty of 'difficult' selected:" + '\n' + str(difficult()))
        return difficult() 
    
    if difficulty == "4":
        print("Difficulty of 'umm' selected:" + '\n' + str(umm()))
        return umm() 
    
    if difficulty == "5":
        print("Difficulty of 'oh' selected:" + '\n' + str(oh()))
        return oh()
    
    if difficulty == "6":
        print("Difficulty of 'ahh' selected:" + '\n' + str(ahh()))
        return ahh()
    
    if difficulty == "7":
        print("Difficulty of impossible selected:" + '\n' + str(impossible()))
        return impossible()
    
    if difficulty == "test3":
        print("Difficulty of test3 selected:" + '\n' + str(test3()))
        return test3()
    
    if difficulty == "test4":
        print("Difficulty of test4 selected:" + '\n' + str(test4()))
        return test4()
    
    if difficulty == "test5":
        print("Difficulty of test5 selected:" + '\n' + str(test5()))
        return test5()
    
    if difficulty == "test6":
        print("Difficulty of test6 selected:" + '\n' + str(test6()))
        return test6()
    
    if difficulty == "test7":
        print("Difficulty of test7 selected:" + '\n' + str(test7()))
        return test7()

    
    

def main():
    puzzle_mode = input("Welcome to an 8-Puzzle Solver. Type '1' to use a default puzzle, or '2' to create your own." + '\n')
    if puzzle_mode == "1":
        puzzle = EightPuzzle(init_default_puzzle_mode())
        pick_algorithm(puzzle)
    if puzzle_mode == "2":
        puzzle = EightPuzzle(user_puzzle())
        pick_algorithm(puzzle)
    return 

if __name__ == "__main__":
    main()