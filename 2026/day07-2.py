from fractions import Fraction


def parse(lines):
    equations = []
    names = set()

    for line_number, line in enumerate(lines, start=1):
        words = line.split()
        name = words[0]
        instruction = words[2:]
        names.add(name)

        if instruction[0] == "at":
            x, y = map(int, instruction[1].split(","))
            terms = [(name, 1)]
            rhs = (x, y)
        elif instruction[0] == "between":
            left, right = instruction[1], instruction[3]
            names.update((left, right))
            terms = [(name, 2), (left, -1), (right, -1)]
            rhs = (0, 0)
        else:
            dx, dy = map(int, instruction[0].split(","))
            reference = instruction[2]
            names.add(reference)
            terms = [(name, 1), (reference, -1)]
            rhs = (dx, dy)

        coefficients = {}
        for term_name, coefficient in terms:
            coefficients[term_name] = (
                coefficients.get(term_name, 0) + coefficient
            )
        equations.append((line_number, coefficients, rhs))

    columns = {name: index for index, name in enumerate(sorted(names))}
    pivots = {}

    for line_number, coefficients, (x, y) in equations:
        row = {}
        for name, coefficient in coefficients.items():
            column = columns[name]
            row[column] = row.get(column, Fraction(0)) + coefficient
        row = {column: value for column, value in row.items() if value}
        rhs = (Fraction(x), Fraction(y))

        while row:
            pivot = min(row)
            factor = row[pivot]
            if pivot not in pivots:
                row = {column: value / factor for column, value in row.items()}
                rhs = (rhs[0] / factor, rhs[1] / factor)
                pivots[pivot] = (row, rhs)
                break

            pivot_row, pivot_rhs = pivots[pivot]
            for column, value in pivot_row.items():
                remainder = row.get(column, Fraction(0)) - factor * value
                if remainder:
                    row[column] = remainder
                else:
                    row.pop(column, None)
            rhs = (
                rhs[0] - factor * pivot_rhs[0],
                rhs[1] - factor * pivot_rhs[1],
            )
        else:
            if rhs != (0, 0):
                raise ValueError(f"Inconsistent instruction on line {line_number}")

    free_columns = set(range(len(columns))) - pivots.keys()
    coordinates = {
        column: ({column: Fraction(1)}, (Fraction(0), Fraction(0)))
        for column in free_columns
    }

    for pivot in sorted(pivots, reverse=True):
        row, (x, y) = pivots[pivot]
        free_terms = {}
        for column, coefficient in row.items():
            if column == pivot:
                continue
            terms, (term_x, term_y) = coordinates[column]
            for free_column, term_coefficient in terms.items():
                free_terms[free_column] = (
                    free_terms.get(free_column, Fraction(0))
                    - coefficient * term_coefficient
                )
            x -= coefficient * term_x
            y -= coefficient * term_y

        free_terms = {
            column: coefficient
            for column, coefficient in free_terms.items()
            if coefficient
        }
        coordinates[pivot] = (free_terms, (x, y))

    if "X" not in columns:
        raise ValueError("No instructions define X")

    x_column = columns["X"]
    free_terms, coordinate = coordinates[x_column]
    if free_terms:
        raise ValueError("The instructions do not uniquely determine X")

    return coordinate


def main():
    with open("day07-2.txt") as fp:
        coordinates = parse(fp.read().splitlines())
    print(f"X coordinates: {coordinates[0]}, {coordinates[1]}")


if __name__ == "__main__":
    main()
