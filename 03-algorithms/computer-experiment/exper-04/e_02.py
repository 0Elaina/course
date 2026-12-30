n, m = map(int, input().split())
adj = [[] for _ in range(n)]
for _ in range(m):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

dfn = [0] * n
low = [0] * n
is_ap = [False] * n
timer = 0


def dfs(u, parent):
    global timer
    timer += 1
    dfn[u] = low[u] = timer
    children = 0

    for v in adj[u]:
        if v == parent:
            continue
        if dfn[v] == 0:
            children += 1
            dfs(v, u)
            low[u] = min(low[u], low[v])
            if parent != -1 and low[v] >= dfn[u]:
                is_ap[u] = True
        else:
            low[u] = min(low[u], dfn[v])

    if parent == -1 and children >= 2:
        is_ap[u] = True


dfs(0, -1)

aps = [i for i in range(n) if is_ap[i]]
print(len(aps))
print(" ".join(map(str, aps)))
