d = {2: [54,46,48], 1: [2,3,4], 3: [323,244,566]}
for k, v in sorted(d.items(), key=lambda item: item[1]):
    print((k, v), end=" ")