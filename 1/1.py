def main():
    with open('inp', 'r') as f:
        lines = f.read().splitlines()
        res = 1
        st = []
        counts = [0 for i in range(1000)]
        for line in lines:
            counts[int(line)] = counts[int(line)]+1
        coll = []
        for i in range(3):
            m = max(counts)
            f = counts.index(m)
            counts[f] = 0
            print(f"{f}")
            coll.append(f)
            res = res * f

        print(f"Part 1: {res}")
            

if __name__ == "__main__":
    main()
