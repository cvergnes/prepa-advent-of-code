from collections import deque
import re

def main() :
    instructions = []
    with open("./2026/D5Y2026/puzzle", "r") as sample : 
        for line in sample :
            instructions += line.split(" ")
    bfs(instructions, 2000)

def compute(value, instruction) : 
    if re.match(r"\[(\d+)\]", instruction) : 
        temp = (value *10) + int(re.match(r"\[(\d+)\]", instruction).group(1))
        if temp >= 10000 : 
            return value
        else :
            return temp
    if re.match(r"\[\*(\d+)\]", instruction) : 
        temp= value * int(re.match(r"\[\*(\d+)\]", instruction).group(1))
        if temp >= 10000 : 
            return value
        else :
            return temp
    if re.match(r"\[/(\d+)\]", instruction) : 
        return value // int(re.match(r"\[/(\d+)\]", instruction).group(1))
    if re.match(r"\[(\d+)->(\d+)\]", instruction) : 
        temp = re.match(r"\[(\d+)->(\d+)\]", instruction)
        return int(str(value).replace(temp.group(1), temp.group(2)))
    if re.match(r"\[oct\]", instruction) : 
        temp = int("".join(list(oct(value))[2:]))
        if temp >= 10000 : 
            return value
        else :
            return temp
    if re.match(r"\[bksp\]", instruction) : 
        return value // 10
                               
def bfs(instructions, maxDepth):
    queue = deque()
    queue.append( (0, "[0]", 0))
    results = set()
    depth = 0
    while len(queue) > 0: 
        (value, instruction, depth) = queue.popleft()
        newValue = compute(value, instruction)
        if newValue not in results :
            results.add(newValue)
            for next in instructions : 
                if depth < maxDepth : 
                    queue.append( (newValue, next, depth+1))
    print(results)
    print(sum(list(results)))
main()
