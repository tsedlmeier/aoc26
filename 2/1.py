# roygbv
# 123456
# obbvb
# 25565
def main():
    with open('inp', 'r') as f:
        res = 0
        cur = 1
        line = f.read()
        print(line)
        for c in line:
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
