
def main():
    ids = []
    dico = {}
    with open("./2026/D1Y2026/puzzle", "r") as sample : 
        for line in sample :
            ids.append(int(line.strip()))
    for id in ids:
        dico[id] = ( dico[id] if id in dico else 0) + 1
    result = sorted(dico.items(), key =lambda kvp : kvp[1])
    print(result[0][0] * result[1][0] * result[2][0])

main()
