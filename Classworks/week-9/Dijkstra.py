roads = [("A", "B", 4), ("A", "C", 2), ("B", "C", 1), ("B", "D", 5),
         ("C", "D", 8), ("C", "E", 10), ("D", "E", 2), ("D", "F", 6),
         ("E", "F", 3)]
INF = 10 ** 9
names = "ABCDEF"

def show(label, cost):
    line = " ".join(n + "=" + ("INF" if cost[n] == INF else str(cost[n])) for n in names)
    print(label + " | " + line)
 
 
cost = {n: INF for n in names}
before = {n: None for n in names}
locked = set()
cost["A"] = 0
show("init", cost)
 
while True:
    pick = None
    for n in names:                   
        if n not in locked and cost[n] < INF:
            if pick is None or cost[n] < cost[pick]:
                pick = n
    if pick is None:
        break
    locked.add(pick)                   
    for (p, q, w) in roads:         
        for (u, v) in ((p, q), (q, p)):
            if u == pick and v not in locked:
                if cost[u] + w < cost[v]:   
                    cost[v] = cost[u] + w
                    before[v] = u
    show("settle " + pick + " (" + str(cost[pick]) + ")", cost)
 
for n in names[1:]:
    trail = []
    x = n
    while x is not None:
        trail.append(x)
        x = before[x]
    trail.reverse()
    print("A to " + n + ": cost " + str(cost[n]) + ": " + " -> ".join(trail))
