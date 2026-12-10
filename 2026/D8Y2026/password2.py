def sample() :
    seed = ""
    passwordStart = ""
    passwordLength = ""
    with open("./2026/D8Y2026/puzzle", "r") as sample : 
        for line in sample :
            if line.startswith("Seed:") :
                seed = line.strip().replace("Seed: ", "")
            elif line.startswith("Password start:") :
                passwordStart = int(line.strip().replace("Password start: ", ""))
            elif line.startswith("Password length:") :
                passwordLength = int(line.strip().replace("Password length: ", ""))

    print(process(seed, passwordStart, passwordLength))
        
def find_n_and_k(lzero, pos):
    target = pos - lzero
    low = 0          
    high = target + 1
    while high - low > 1:
        mid = (low + high) // 2
        if mid * (mid + 1) // 2 >= target:
            high = mid
        else:
            low = mid
    n = high
    k = n * (n + 1) // 2 - target
    return n, k

def process(seed: str, password_start: int, password_length: int) -> str:
    lzero = len(seed)
    result = []
    for i in range(password_length):
        pos = password_start + i  # base 1
        while pos > lzero:
            n, k = find_n_and_k(lzero, pos)
            pos = n + k
        result.append(seed[pos - 1])  # conversion base 0 uniquement à la lecture
    return "".join(result)

sample()