
def parse(character):
    match character:
        case 'r' :
            return 0
        case 'o' :
            return 1
        case 'y' :
            return 2
        case 'g' :
            return 3
        case 'b':
            return 4
        case 'v':
            return 5

def distance(position, instruction):
    return 6 if position == instruction else (instruction - position) % 6

def main():
    instructionsLines = []
    with open("./2026/D2Y2026/puzzle", "r") as sample : 
        for line in sample :
            instructionsLines.append(map( parse, list(line.strip())))
    for instructionsLine in instructionsLines : 
        position = 0
        moves = 0
        dico = {}
        for instruction in instructionsLine :
            dico[instruction] = 1 if instruction not in dico else dico[instruction] + 1
        while len(dico) > 0 : 
            next = max(dico.items(), key = lambda tuple : distance(position, tuple[0]))
            moves += distance(position, next[0])
            position = next[0]
            dico[position] -= 1
            if dico[position] <= 0 :
                del dico[position]
        print(moves)


main()
