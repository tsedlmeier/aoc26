def main():
    with open('inp', 'r') as f:
        lines = f.read().splitlines()
        res = 1
        st = []
        counts = [0 for i in range(1000)]
        for line in lines:
            counts[int(line)] = counts[int(line)]+1
        coll = []
        f = 1
        while True:
            m = max(counts)
            f = counts.index(m)
            if(f == 0):
                break
            counts[f] = 0
            coll.append(f)

        res = coll[-1] * coll[-2] * coll[-3]
        print(f"Part 1: {res}")
            

if __name__ == "__main__":
    main()
