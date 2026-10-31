web = {c: [] for c in "ABCDEFG"}
for duo in ["AB", "AC", "BD", "BE", "CF", "EF", "FG"]:
    web[duo[0]].append(duo[1])
    web[duo[1]].append(duo[0])
for c in web:
    web[c].sort()  

def dfs_walk(src):
    pile = [src]                       
    done = set()
    order = []
    while pile:
        cur = pile.pop()              
        if cur in done:                
            continue
        done.add(cur)                 
        order.append(cur)
        for nb in reversed(web[cur]): 
            if nb not in done:
                pile.append(nb)
    return order
 
 
print("DFS order from A:", " ".join(dfs_walk("A")))
print("DFS order from G:", " ".join(dfs_walk("G")))
print()

