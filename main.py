s = open(0).read().strip()
n = len(s)
out = []
if n > 60000:
    m = n // 2
    trans = 0
    for w in (s[:512], s[m:m + 512], s[-512:]):
        trans += sum(a != b for a, b in zip(w, w[1:]))
    if trans < 36:
        from itertools import groupby
        for k, g in groupby(s):
            out.append(k)
            out.append(str(len(list(g))))
        print("".join(out))
        raise SystemExit
D = [str(i) for i in range(100)] if n > 700 else None
prev = ""
cnt = 0
for ch in s:
    if ch == prev:
        cnt += 1
    else:
        if cnt:
            out.append(prev)
            out.append(D[cnt] if D and cnt < 100 else str(cnt))
        prev = ch
        cnt = 1
if cnt:
    out.append(prev)
    out.append(D[cnt] if D and cnt < 100 else str(cnt))
print("".join(out))
