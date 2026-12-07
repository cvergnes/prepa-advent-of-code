from collections import deque
import math

def sample() :
    graph = {}
    with open("./2026/D6Y2026/sample", "r") as sample : 
        for line in sample :
            temp = line.strip().split("-")
            node = temp[0]
            neighbors = temp[1].split(",")
            if temp[0] in graph:
                graph[temp[0]] += neighbors
            else : 
                graph[temp[0]] = neighbors
            for neighbor in neighbors : 
                if neighbor in graph:
                    graph[neighbor] += [node]
                else : 
                    graph[neighbor] = [node]
            
    distance = allDistance('7', graph)
    print(distance['1'], distance['2'], distance['3'])

    for i in range(100): 
        for j in range(100):  
            d1 = abs(i-11)+abs(j-20)
            d2 = abs(i-10)+abs(j-22)
            d3 = abs(i-12)+abs(j-20)
            if d1 == distance['1'] and d2 == distance['2'] and d3 == distance['3']:
                print(i,j)


def puzzle() :
    graph = {}
    with open("./2026/D6Y2026/puzzle", "r") as sample : 
        for line in sample :
            temp = line.strip().split("-")
            node = temp[0]
            neighbors = temp[1].split(",")
            if temp[0] in graph:
                graph[temp[0]] += neighbors
            else : 
                graph[temp[0]] = neighbors
            for neighbor in neighbors : 
                if neighbor in graph:
                    graph[neighbor] += [node]
                else : 
                    graph[neighbor] = [node]

    borders = []
    for (node, adj) in graph.items(): 
        if len(adj) == 2 : 
            borders.append(node)

    for border in borders : 
        distance = allDistance(border, graph)
        print("distance 1, 2 et 3 de ", border, distance[borders[0]], distance[borders[1]], distance[borders[2]], distance[borders[3]])

    # 1306, 60, 26

    coordBorders = []
    for border in borders : 
        distance = allDistance(border, graph)
        print("Borders : distance 1, 2 et 3 de ", border, distance['1'], distance['2'], distance['3'])
        coords = []
        for i in range(100): 
            for j in range(100):  
                d1 = abs(i-47)+abs(j-30)
                d2 = abs(i-29)+abs(j-59)
                d3 = abs(i-56)+abs(j-35)
                if d1 == distance['1'] and d2 == distance['2'] and d3 == distance['3']:
                    # print(border, i,j)
                    coords.append((i, j))
        coordBorders.append(coords)

    results = set()
    for i in range(len(coordBorders[0])) :
        for j in range(len(coordBorders[1])) :
            for k in range(len(coordBorders[2])) :
                    for l in range(len(coordBorders[3])) :
                        d1 = abs(coordBorders[1][j][0]-coordBorders[0][i][0])+abs(coordBorders[1][j][1]-coordBorders[0][i][1])
                        d2 = abs(coordBorders[2][k][0]-coordBorders[0][i][0])+abs(coordBorders[2][k][1]-coordBorders[0][i][1])
                        d3 = abs(coordBorders[3][l][0]-coordBorders[0][i][0])+abs(coordBorders[3][l][1]-coordBorders[0][i][1])
                        if (d1==40 and d2==40) or (d1==40 and d3==40) or (d2==40 and d3==40) :
                            results.add((i,j,k ,l))

    for result in results :
        print(result)

    
    distance = allDistance('2026', graph)
    print("distance 1, 2, 3 et 1306 de 2026", distance['1'], distance['2'], distance['3'], distance['1306'])

    for i in range(100): 
        for j in range(100):  
            d1 = abs(i-47)+abs(j-30)
            d2 = abs(i-29)+abs(j-59)
            d3 = abs(i-56)+abs(j-35)
            d4 = abs(i-60)+abs(j-26)
            if d1 == distance['1'] and d2 == distance['2'] and d3 == distance['3'] and d4 == distance['1306']:
                print(i,j)

    i, j, k, l = next(iter(results))
    coins_coords = {
        borders[0]: coordBorders[0][i],
        borders[1]: coordBorders[1][j],
        borders[2]: coordBorders[2][k],
        borders[3]: coordBorders[3][l],
    }

    # Sélectionner le coin Bas-Gauche (20, 26) (ou Haut-Droite (60, 66))
    coin_id, (cx, cy) = next(
        (cid, pos) for cid, pos in coins_coords.items() if pos == (20, 26)
    )

    distance = allDistance('2026', graph)
    for i in range(100):
        for j in range(100):
            d1 = abs(i - 47) + abs(j - 30)
            d2 = abs(i - 29) + abs(j - 59)
            d3 = abs(i - 56) + abs(j - 35)
            d4 = abs(i - cx) + abs(j - cy)
            if d1 == distance['1'] and d2 == distance['2'] and d3 == distance['3'] and d4 == distance[coin_id]:
                print("Réponse :", i, j)
                               
def allDistance(node, graph):
    queue = deque()
    distance = { node : 0}
    queue.append(node)
    while len(queue) > 0 and len(distance) < len(graph): 
        currentNode = queue.popleft()
        if currentNode in graph : 
            for adj in graph[currentNode] : 
                if not adj in distance : 
                    distance[adj] = distance[currentNode]+1
                    queue.append(adj)
    return distance
            
# sample()
puzzle()
