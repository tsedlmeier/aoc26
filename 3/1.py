# ....
# n.i.
# ...
# m.j
def main():
    with open('inp', 'r') as f:
        res = 0
        lines = f.read().splitlines()
        for m in range(len(lines)):
            print(lines[m])
            for n in range(len(lines)):
                if lines[m][n] == '#':
                    for i in range(n+1, len(lines)):
                        if lines[m][i] == '#':
                            dx = i - n
                            if m+dx >= len(lines) or n+dx >= len(lines):
                                break
                            if lines[m+dx][n+dx] == '#' and lines[m+dx][n] == '#':
                                res+=1

        print(f"Part 1: {res}")
            

if __name__ == "__main__":
    main()
