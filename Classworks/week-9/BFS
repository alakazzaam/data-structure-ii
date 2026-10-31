web = {c: [] for c in "ABCDEFG"}
for duo in ["AB", "AC", "BD", "BE", "CF", "EF", "FG"]:
    web[duo[0]].append(duo[1])
    web[duo[1]].append(duo[0])
for c in web:
    web[c].sort()                  
 
 
def bfs_walk(src):
    pipe = [src]                     
    head = 0
    seen = {src}                    
    hops = {src: 0}
    dad = {src: None}
    order = []
    while head < len(pipe):
        cur = pipe[head]              
        head += 1
        order.append(cur)
        for nb in web[cur]:
            if nb not in seen:
                seen.add(nb)
                hops[nb] = hops[cur] + 1
                dad[nb] = cur
                pipe.append(nb)     
    return order, hops, dad
 
 
def short_path(src, dst):
    order, hops, dad = bfs_walk(src)
    if dst not in hops:
        print("Shortest " + src + " -> " + dst + ": no path")
        return
    trail = []
    x = dst
    while x is not None:              
        trail.append(x)
        x = dad[x]
    trail.reverse()
    print("Shortest " + src + " -> " + dst + ": distance " + str(hops[dst])
          + ", path " + " -> ".join(trail))
 
 
print("BFS order from A:", " ".join(bfs_walk("A")[0]))
short_path("A", "G")
short_path("D", "G")
print()
