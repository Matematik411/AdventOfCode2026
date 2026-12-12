import sys


def sol1(data,acc):
    for row in data:
        words = row.split(" ")
        if "if" in row:
            if ">" in row:
                if int(words[-1]) >= acc:
                    continue
            elif "<" in row:
                if int(words[-1]) <= acc:
                    continue

        if "+" in row:
            acc += int(words[4])
        if " - " in row:
            acc = int(words[2]) - acc

    return acc

def apply(row, lo, hi):
    # apply the operation to every acc in [lo, hi]
    words = row.split(" ")
    if "+" in row:
        return lo + int(words[4]), hi + int(words[4])
    if " - " in row:
        return int(words[2]) - hi, int(words[2]) - lo


def merge(ranges):
    # merge ranges

    # changing points
    cuts = set()
    for lo, hi, count in ranges:
        cuts.add(lo)
        cuts.add(hi + 1)
    cuts = sorted(cuts)


    merged = []
    for i in range(len(cuts) - 1):
        piece_lo = cuts[i]
        piece_hi = cuts[i + 1] - 1

        total = 0
        for lo, hi, count in ranges:
            if lo <= piece_lo and piece_hi <= hi:
                total += count

        if total > 0:
            merged.append((piece_lo, piece_hi, total))
    return merged


def sol2(data, target):
    big = 10**30
    # (lo, hi, how many starting values are here)
    ranges = [(-big, big, 1)]  

    for row in data:
        words = row.split(" ")
        new_ranges = []

        for lo, hi, count in ranges:

            if "if" in row:
                t = int(words[-1])

                # yes = part where the condition holds, no = the rest
                if ">" in row:
                    yes_lo, yes_hi = max(lo, t + 1), hi
                    no_lo, no_hi = lo, min(hi, t)
                elif "<" in row:
                    yes_lo, yes_hi = lo, min(hi, t - 1)
                    no_lo, no_hi = max(lo, t), hi

                if yes_lo <= yes_hi:
                    new_lo, new_hi = apply(row, yes_lo, yes_hi)
                    new_ranges.append((new_lo, new_hi, count))
                if no_lo <= no_hi:
                    new_ranges.append((no_lo, no_hi, count))
            else:
                new_lo, new_hi = apply(row, lo, hi)
                new_ranges.append((new_lo, new_hi, count))

        ranges = merge(new_ranges)

    total = 0
    for lo, hi, count in ranges:
        if lo <= target <= hi:
            total += count
    return total



if __name__ == "__main__":
    file = sys.stdin.read().split("\n")
    if file[-1] == "":
        file.pop()

    # part1
    s1 = sol1(file, 2026)

    # part2
    s2 = sol2(file, 2026)
    print(f"Part one: {s1}")
    print(f"Part two: {s2}")