def solve(numheads, numlegs):
    for chickens in range(numheads + 1):
        rabbits = numheads - chickens
        if 2 * chickens + 4 * rabbits == numlegs:
            return chickens, rabbits
    return None, None


heads = 35
legs = 94
c, r = solve(heads, legs)

if c is not None:
    print(f"Chickens: {c}, Rabbits: {r}")
else:
    print("No solution found")
