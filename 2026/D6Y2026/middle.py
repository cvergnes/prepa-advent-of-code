from collections import deque
import math

def main() :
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
            
    max = math.inf
    result = None
    for node in graph.items() : 
        nodeMaxDistance = maxDistance(node[0], graph)
        if nodeMaxDistance < max : 
            result = node
            max = nodeMaxDistance
    print(result[0])
                               
def maxDistance(node, graph):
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
    return max(distance.values())
            
main()
