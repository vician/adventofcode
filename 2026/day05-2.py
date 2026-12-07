def press_button(value, button):
    if button == "[oct]":
        return int(format(value,'o'))
    if button == "[bksp]":
        if value < 10:
            return 0
        return int(str(value)[0:-1])
    if button[1] == "*":
        return int(value*int(button[2:-1]))
    if button[1] == "/":
        return int(value/int(button[2:-1]))
    if button[2] == "-":
        return int(str(value).replace(button[1], button[4]))
    if value == 0:
        return int(button[1:-1])
    else:
        return int(str(value)+button[1:-1])

def inter(buttons, found):
    pending = [0]
    found.add(0)

    while pending:
        total = pending.pop()
        for button in buttons:
            value = press_button(total, button)
            if value < 0 or value > 9999:
                continue
            if value not in found:
                found.add(value)
                pending.append(value)

def parse(buttons, result=None):
    found = set()
    inter(buttons, found)
    together = sum(found)
    print("result", together)
    if result is not None:
        assert together == result

def main():
    parse("[9] [*9] [/2] [1->9] [oct] [bksp]".split(), 35332647)

    with open('day05-1.txt') as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))
    for line in lines:
        parse(line.split())

if __name__ == "__main__":
    main()

