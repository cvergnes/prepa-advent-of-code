def main():
    barCodes = []
    barCode = ""
    with open("./2026/D4Y2026/puzzle", "r") as sample : 
        for line in sample :
            barCode += line.strip()

    barCodes.append(barCode)
    counter = 0
    for barCode in barCodes : 
        i = 1
        success = False
        while i < len(barCode) + 1 and not success:
            success = True
            for j in range(0, i) :
                character = '?'
                k = j
                while k < len(barCode) : 
                    if barCode[k] != '?' and barCode[k] != character and character != "?"  :
                        success = False
                    character = barCode[k] if barCode[k] != '?' else character 
                    k += i
            i += 1
        counter += i-1
        # print(i-1)
    print(counter)
                
main()
