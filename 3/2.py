# ....
# n.i.
# ...
# m.j
def main():
    with open('test', 'r') as f:
        res = 0
        lines = f.read().splitlines()
        for m in range(len(lines)):
            print(lines[m])
            for n in range(len(lines)):
                if lines[m][n] == '#':
                    for i in range(n+1, len(lines)):
                        for j in range(m, len(lines)):
                            if lines[j][i] == '#':
                                dx = i - n
                                dy = j - m
                                if m+dx >= len(lines) or n+dx >= len(lines):
                                    break
                                if lines[m+dx][n+dx] == '#' and lines[m+dx][n] == '#':
                                    res+=1
                                if j+dy >= len(lines) or i+dx >= len(lines) or j-dy < 0 or i-dx < 0:
                                    break
                                if lines[j+dy][i-dy] == '#' and lines[j-dy][i+dx] == '#':
                                    res+=1
        print(f"Part 2: {res}")
            

if __name__ == "__main__":
    main()
