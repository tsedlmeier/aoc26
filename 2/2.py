# roygbv
# 123456
# rybryb
# 135135
def main():
    with open('inp', 'r') as f:
        res = 0
        cur = 1
        line = f.read()
        prog = []
        for c in line:
            if c == '\n':
                break
            prog.append(int(c))
        # 553311
        prog.sort(reverse=True)
        # 11
        one = prog[prog.index(min(prog)):]
        # 3355
        two = prog[:prog.index(min(prog))]
        # 115533
        prog = one + two
        for c in prog:
            c = int(c)
            if(c > cur):
                res += c-cur
            elif(c < cur):
                res += (c - cur) % 6
            elif(c == cur):
                res += 6
            else:
                print("ERROR")
            cur = int(c)
        print(res)

if __name__ == "__main__":
    main()
