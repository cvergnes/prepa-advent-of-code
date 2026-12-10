def sample() :
    seed = ""
    passwordStart = ""
    passwordLength = ""
    with open("./2026/D8Y2026/sample", "r") as sample : 
        for line in sample :
            if line.startswith("Seed:") :
                seed = line.strip().replace("Seed: ", "")
            elif line.startswith("Password start:") :
                passwordStart = int(line.strip().replace("Password start: ", ""))
            elif line.startswith("Password length:") :
                passwordLength = int(line.strip().replace("Password length: ", ""))

    process(seed, passwordStart, passwordLength)
            
def process(seed, passwordStart, passwordLength) :
    temp = seed
    counter = 1
    while len(temp) < passwordStart + passwordLength :
        temp += temp[counter-1:counter+counter-1][::-1]
        counter+=1
    print(temp[passwordStart-1:passwordStart+passwordLength-1])

    
sample()