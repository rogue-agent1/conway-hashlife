import argparse, random

class HashLife:
    def __init__(self):
        self.cache = {}

    def make_leaf(self, alive):
        return (0, 1 if alive else 0)

    def make_node(self, nw, ne, sw, se):
        node = (nw, ne, sw, se)
        return self.cache.setdefault(node, node)

    def level(self, node):
        if isinstance(node, tuple) and len(node) == 2: return 0
        return 1 + self.level(node[0])

    def population(self, node):
        if isinstance(node, tuple) and len(node) == 2: return node[1]
        return sum(self.population(q) for q in node)

    def to_grid(self, node, size=None):
        if isinstance(node, tuple) and len(node) == 2:
            return [[node[1]]]
        nw = self.to_grid(node[0])
        ne = self.to_grid(node[1])
        sw = self.to_grid(node[2])
        se = self.to_grid(node[3])
        top = [a + b for a, b in zip(nw, ne)]
        bot = [a + b for a, b in zip(sw, se)]
        return top + bot

def from_rle_simple(pattern, hl):
    cells = set()
    x, y = 0, 0
    for ch in pattern:
        if ch == 'b': x += 1
        elif ch == 'o': cells.add((x, y)); x += 1
        elif ch == '$': y += 1; x = 0
        elif ch == '!': break
    return cells

def display(cells, w=40, h=20):
    if not cells: print("Empty"); return
    min_x = min(x for x, y in cells)
    min_y = min(y for x, y in cells)
    for y in range(min_y, min_y + h):
        row = ""
        for x in range(min_x, min_x + w):
            row += "█" if (x, y) in cells else " "
        print(row)

def step(cells):
    from collections import Counter
    neighbors = Counter()
    for x, y in cells:
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx or dy: neighbors[(x+dx, y+dy)] += 1
    new = set()
    for pos, count in neighbors.items():
        if count == 3 or (count == 2 and pos in cells):
            new.add(pos)
    return new

def main():
    p = argparse.ArgumentParser(description="Hashlife / Game of Life")
    p.add_argument("--pattern", choices=["glider", "blinker", "rpentomino", "random"], default="glider")
    p.add_argument("-n", "--steps", type=int, default=20)
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()
    patterns = {
        "glider": {(1,0),(2,1),(0,2),(1,2),(2,2)},
        "blinker": {(0,1),(1,1),(2,1)},
        "rpentomino": {(1,0),(2,0),(0,1),(1,1),(1,2)},
    }
    if args.pattern == "random":
        random.seed(args.seed)
        cells = {(random.randint(0,30), random.randint(0,15)) for _ in range(80)}
    else:
        cells = patterns[args.pattern]
    for i in range(args.steps):
        if i % 5 == 0:
            print(f"--- Step {i} (pop: {len(cells)}) ---")
            display(cells)
        cells = step(cells)
    print(f"Final population: {len(cells)}")

if __name__ == "__main__":
    main()
