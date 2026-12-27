import sys
sys.setrecursionlimit(10000)

def solve_one(U, sets):
    full = (1 << U) - 1
    # dedupe, drop empty
    masks = list({m for m in sets if m})
    if not masks:
        return -1 if U else 0
    union = 0
    for m in masks: union |= m
    if union != full:
        return -1
    # remove dominated sets: m dominated if another covers superset
    masks.sort(key=lambda m: -bin(m).count('1'))
    keep = []
    for m in masks:
        if any(m | k == k for k in keep):
            continue
        keep.append(m)
    masks = keep
    # element -> sets covering it
    cover = [[] for _ in range(U)]
    for i, m in enumerate(masks):
        mm = m
        while mm:
            b = mm & -mm
            cover[b.bit_length() - 1].append(i)
            mm ^= b
    # greedy upper bound
    uncovered, greedy = full, 0
    while uncovered:
        best = max(masks, key=lambda m: bin(m & uncovered).count('1'))
        uncovered &= ~best
        greedy += 1
    best = [greedy]
    maxcov = max(bin(m).count('1') for m in masks)
    from functools import lru_cache

    def search(uncovered, chosen):
        if not uncovered:
            if chosen < best[0]: best[0] = chosen
            return
        # lower bound: ceil(bits / max new coverage)
        bits = bin(uncovered).count('1')
        lb = -(-bits // maxcov)
        if chosen + lb >= best[0]:
            return
        # pick uncovered element with fewest covering sets (that add something)
        mm, pick = uncovered, None
        while mm:
            b = mm & -mm
            e = b.bit_length() - 1
            cands = [i for i in cover[e] if masks[i] & uncovered]
            if pick is None or len(cands) < len(pick):
                pick = cands
                if len(cands) <= 1:
                    break
            mm ^= b
        # try candidates covering most first
        pick.sort(key=lambda i: -bin(masks[i] & uncovered).count('1'))
        for i in pick:
            search(uncovered & ~masks[i], chosen + 1)

    search(full, 0)
    return best[0]

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        U = next(it); M = next(it)
        sets = []
        for _ in range(M):
            k = next(it)
            m = 0
            for _ in range(k):
                m |= 1 << next(it)
            sets.append(m)
        out.append(str(solve_one(U, sets)))
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
