from pathlib import Path
from heapq import heappush, heappop
import re, sys

def summarize(grid, rooms, span):
    n = len(grid)
    graph = {}
    outer = {}
    for y,row in enumerate(grid):
        for x,c in enumerate(row):
            for (side,pos),edges in rooms[c].items():
                node = (x,y,side,pos)
                graph[node] = [((x,y,s,p),w) for (s,p),w in edges]
                a = x + (-1,1,0,0)[side]
                b = y + (0,0,-1,1)[side]
                if 0<=a<n and 0<=b<n:
                    if (side^1,pos) in rooms[grid[b][a]]:
                        graph[node].append(((a,b,side^1,pos),1))
                else:
                    outer[node] = (side,(y if side<2 else x)*span+pos)
    result = {}
    for start,port in outer.items():
        dist = {start:0}
        queue = [(0,start)]
        while queue:
            cost,u = heappop(queue)
            if cost != dist[u]:
                continue
            if u in outer and u!=start:
                result.setdefault(port,[]).append((outer[u],cost))
            for v,w in graph[u]:
                new = cost+w
                if v not in dist or new<dist[v]:
                    dist[v] = new
                    heappush(queue,(new,v))
    return result

def solve(data, expansions=8):
    parts = re.split(r'Room "(.)":',data)
    grids,rooms = {},{}
    floor = {(s,0):[((t,0),0) for t in range(4) if t!=s] for s in range(4)}
    for c,body in zip(parts[1::2],parts[2::2]):
        rows = body.split()
        k = len(rows[0])
        grid,tiles = rows[:k],rows[k:]
        if not tiles or any(len(r)!=k for r in grid) or any(len(r)!=len(tiles) for r in tiles):
            raise ValueError('Malformed room '+c)
        grids[c] = grid
        rooms[c] = summarize(tiles,{'#':{},'.':floor},1)
    missing = set('T'+''.join(''.join(g) for g in grids.values()))-rooms.keys()
    if missing:
        raise ValueError('Missing rooms: '+str(sorted(missing)))
    span = len(tiles)
    for level in range(expansions+1):
        names = grids if level<expansions else ['T']
        rooms = {c:summarize(grids[c],rooms,span) for c in names}
        span *= k
        print('Expansion',level,'| max connected ports:',max(map(len,rooms.values())),flush=True)
    return min(d for (s,_),edges in rooms['T'].items() if s==0 for (t,_),d in edges if t==1)

if __name__=='__main__':
    path = Path(sys.argv[1] if len(sys.argv)>1 else 'inputday12.txt')
    print('Fewest steps:',solve(path.read_text(encoding='utf-8-sig')))
