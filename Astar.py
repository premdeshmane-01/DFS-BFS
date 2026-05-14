from heapq import * 


def heuristic (state, goal ):
    dist = 0 
    for i in range(3):
        for j in range(3):
            if state[i][j]!= '_':
                x,y = [(a,b) for a in range(3)
                for b in range (3)
                if goal[a][b] == state[i][j]][0]
                dist += abs(i-x)+(j-y)

    return dist 


def genrate_moves(state):
    x,y = [(i,j) for i in range(3)
    for j in range(3)
    if state[i][j] == '_'][0]

    child = []

    for dx, dy in [(0,1),(0,-1),(1,0),(-1,0)]:
        nx, ny = x+dx, y+dy 
        if 0<= nx < 3 and 0<= ny < 3:
            new_state = [row[:] for row in state]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            child.append(new_state)

    return child


def solve_puzzle(start, goal ):
    pq = [(heuristic(start, goal), 0 , start)]
    visited = set()

    

    while pq:
        f_value,level,current_state = heappop(pq)

        if current_state == goal:
            print("goal reached")
            for row in current_state:
                print(*row)

        return 

    visited.add(str(current_state))

    for child in genrate_moves(current_state):
        if str(child) not in visited:
            heappush(pq, (level+1+ heuristic(child, goal),level+1,child))


