s = "the cat and the hat"
words = s.split()

count = {}
for w in words:
    count[w] = count.get(w, 0) + 1

print(count)
