def intersect(interval, lower=None, upper=None):
    lo, hi = interval
    if lower is not None:
        lo = max(lo, lower)
    if upper is not None:
        hi = min(hi, upper)
    return (lo, hi) if lo <= hi else None


def inverse_update(left, operator, right, interval):
    lo, hi = interval
    if left == "acc" and right != "acc":
        constant = int(right)
        if operator == "+":
            return lo - constant, hi - constant
        if operator == "-":
            return lo + constant, hi + constant
    elif right == "acc" and left != "acc":
        constant = int(left)
        if operator == "+":
            return lo - constant, hi - constant
        if operator == "-":
            return constant - hi, constant - lo

    raise ValueError(f"Cannot reverse instruction: acc = {left} {operator} {right}")


def merge_intervals(intervals):
    merged = []
    for lo, hi in sorted(intervals):
        if merged and lo <= merged[-1][1] + 1:
            previous_lo, previous_hi = merged[-1]
            merged[-1] = previous_lo, max(previous_hi, hi)
        else:
            merged.append((lo, hi))
    return merged


def find_initial_values(program, target):
    intervals = [(target, target)]

    for line in reversed(program):
        ops = line.split()
        if len(ops) not in (5, 9) or ops[:2] != ["acc", "="]:
            raise ValueError(f"Unrecognized instruction: {line.rstrip()}")

        left, operator, right = ops[2:5]
        if operator not in ("+", "-"):
            raise ValueError(f"Unrecognized operator: {operator}")

        next_intervals = []
        if len(ops) == 5:
            next_intervals.extend(
                inverse_update(left, operator, right, interval)
                for interval in intervals
            )
        else:
            if ops[5:7] != ["if", "acc"] or ops[7] not in ("<", ">"):
                raise ValueError(f"Unrecognized condition: {line.rstrip()}")
            comparison = ops[7]
            threshold = int(ops[8])

            for interval in intervals:
                if comparison == "<":
                    skipped = intersect(interval, lower=threshold)
                    applied = intersect(
                        inverse_update(left, operator, right, interval),
                        upper=threshold - 1,
                    )
                else:
                    skipped = intersect(interval, upper=threshold)
                    applied = intersect(
                        inverse_update(left, operator, right, interval),
                        lower=threshold + 1,
                    )

                if skipped is not None:
                    next_intervals.append(skipped)
                if applied is not None:
                    next_intervals.append(applied)

        intervals = merge_intervals(next_intervals)

    return intervals


def main():
    with open("day11-1.txt", encoding="utf-8") as fp:
        program = fp.readlines()

    intervals = find_initial_values(program, 2026)
    count = sum(hi - lo + 1 for lo, hi in intervals)
    print(f"Found {count} valid initial values in {len(intervals)} intervals")
    print(f"Range: {intervals[0][0]} to {intervals[-1][1]}")


if __name__ == "__main__":
    main()
