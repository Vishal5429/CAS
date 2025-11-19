nums = [2, 4, 3, 5, 7, 8, -1]
target = 6
pairs = []
seen = []
for n in nums:
    diff = target - n
    if diff in seen and (diff, n) not in pairs and (n, diff) not in pairs:
        pairs.append((diff, n))
    seen.append(n)
print(pairs)
