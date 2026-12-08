from fractions import Fraction
import re

# RHTC is between QNCRK and X 
# RHTC is between WFFG and QNCRK

def sample() :
    graph = []
    positions = {}
    with open("./2026/D7Y2026/puzzle", "r") as sample : 
        for line in sample :
            instruction = line.strip()
            if not instruction :
                continue
            isAt = re.match(r"(\w+) is at (.+),(.+)", instruction)
            isFrom = re.match(r"(\w+) is (.+),(.+) from (\w+)", instruction)
            isBetween = re.match(r"(\w+) is between (\w+) and (\w+)", instruction)
            if isAt : 
                positions[isAt.group(1)] = ( int(isAt.group(2)), int(isAt.group(3)))
            elif isFrom : 
                vert = ( (isFrom.group(4), None), isFrom.group(1),  (int(isFrom.group(2)), int(isFrom.group(3))))
                graph.append(vert)
            elif isBetween :
                vert = ( (isBetween.group(2), isBetween.group(3)), isBetween.group(1), (None, None)) 
                graph.append(vert)
            else :
                print("Ligne ignorée :", instruction)

    process(graph, positions)
            
def process(graph, positions) :
    # Conversion de positions et graph en équations linéaires : ({noeud: coeff}, x, y)
    eqs = [({node: Fraction(1)}, Fraction(x), Fraction(y)) for node, (x, y) in positions.items()]
    for (a, b), target, (dx, dy) in graph :
        if b is None :
            eqs.append(({target: Fraction(1), a: Fraction(-1)}, Fraction(dx), Fraction(dy)))
        else :
            coeffs = {}
            for node, c in [(target, 2), (a, -1), (b, -1)] :
                coeffs[node] = coeffs.get(node, Fraction(0)) + Fraction(c)
            eqs.append((coeffs, Fraction(0), Fraction(0)))

    # Substitution de chaque variable dans toutes les autres équations
    for i in range(len(eqs)) :
        eq, x, y = eqs[i]
        if not eq :
            continue
        var, c = next(iter(eq.items()))
        eq = {v: k / c for v, k in eq.items()}
        x, y = x / c, y / c
        eqs[i] = (eq, x, y)

        for j in range(len(eqs)) :
            if i != j and var in eqs[j][0] :
                eq2, x2, y2 = eqs[j]
                factor = eq2.pop(var)
                for v, k in eq.items() :
                    if v != var :
                        eq2[v] = eq2.get(v, Fraction(0)) - factor * k
                        if eq2[v] == 0 :
                            del eq2[v]
                eqs[j] = (eq2, x2 - factor * x, y2 - factor * y)

    # Récupération de toutes les positions résolues
    for eq, x, y in eqs :
        if len(eq) == 1 :
            var = next(iter(eq))
            positions[var] = (int(x) if x.denominator == 1 else float(x),
                              int(y) if y.denominator == 1 else float(y))

    print(positions)
    print("X =", positions.get("X"))
    if "X" not in positions :
        print("Équations restantes avec X :", [e for e in eqs if "X" in e[0]])

sample()