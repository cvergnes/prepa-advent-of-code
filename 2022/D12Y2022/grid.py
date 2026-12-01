from collections import deque

grid = []
end = ()

def parse(s) :
    if s == 'S' : 
        return 1
    if s == 'E' : 
        return 27
    return ord(s)-96

def start() : 
    result = []
    for i in range(len(grid)) :
        for j in range(len(grid[0])) :
            if grid[i][j] == 1 :
                result.append((i,j))
    return result

def main() :
    with open("./2022/D12Y2022/puzzle", "r") as sample : 
        for line in sample :
            temp = list(line.strip())
            grid.append(list(map(parse, temp)))
    starts = start()
    results = []
    for (startX, startY) in starts :  
        results.append(dfs( startX, startY))
    temp = list(filter(lambda x : x is not None , results))
    print(temp)
    print(min(temp))

def isOk(i, j, k, l, distance) : 
    return l >= 0 and l < len(grid[0]) and k >= 0 and k < len(grid) and (grid[k][l] - grid[i][j]) <= 1 and (k, l) not in distance

def dfs( startX, startY):
    distance = {}
    queue = deque()
    queue.append((startX, startY))
    distance[(startX, startY)] = 0
    while len(queue) > 0 : 
        (i, j) = queue.popleft()
        if grid[i][j] == 27 :     
            return distance[i ,j]
        if isOk(i, j, i-1, j, distance) :
            distance [(i-1, j)] = distance[(i,j)] + 1
            queue.append( (i-1, j))
        if isOk(i, j, i+1, j, distance) :
            distance [(i+1, j)] = distance[(i,j)] + 1
            queue.append( (i+1, j))
        if isOk(i, j, i, j-1, distance) :
            distance [(i, j-1)] = distance[(i,j)] + 1
            queue.append( (i, j-1))
        if isOk(i, j, i, j+1, distance) :
            distance [(i, j+1)] = distance[(i,j)] + 1
            queue.append(( i, j+1))
main()
