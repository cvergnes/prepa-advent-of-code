


def main():
    
    grids = []
    with open("./2026/D3Y2026/puzzle", "r") as sample : 
        grid = []
        for line in sample :
            str = line.strip()
            if str == "" :
                grids.append(grid)
                grid = []
            else : 
                grid.append(list(line.strip()))
    sets = []
    for grid in grids : 
        s = set()
        for i in range(len(grid)) : 
            for j in range(len(grid[0])) :
                if grid[i][j] == "#" : 
                    s.add( (i, j))
        sets.append(s)

    
    for aSet in sets : 
        maximum = max ( max(aSet, key=lambda item : item[0] )[0], max(aSet, key=lambda item : item[1] )[1] )
        nbSquare = 0
        for (treeX, treeY) in aSet :
            for i in range(1, maximum - treeX+1) :
                for rotation in range(treeY+1) :
                    if (treeX+i, treeY-rotation) in aSet and (treeX+i+rotation, treeY+i-rotation) in aSet and (treeX+rotation, treeY+i) in aSet : 
                        nbSquare += 1
        print("nb squares rotated", nbSquare)




main()
