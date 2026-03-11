#!/usr/bin/env python3
"""graph - Adjacency list graph operations. Zero deps."""
import sys,collections
def main():
    graph=collections.defaultdict(set)
    for line in sys.stdin:
        parts=line.strip().split();
        if len(parts)>=2:graph[parts[0]].add(parts[1]);graph[parts[1]].add(parts[0])
    if '--bfs' in sys.argv:
        start=sys.argv[sys.argv.index('--bfs')+1];visited=set();queue=[start]
        while queue:
            node=queue.pop(0)
            if node in visited:continue
            visited.add(node);print(node)
            queue.extend(sorted(graph[node]-visited))
    elif '--components' in sys.argv:
        visited=set();comps=0
        for node in graph:
            if node not in visited:
                comps+=1;stack=[node];comp=[]
                while stack:
                    n=stack.pop()
                    if n in visited:continue
                    visited.add(n);comp.append(n);stack.extend(graph[n])
                print(f'Component {comps}: {" ".join(sorted(comp))}')
    else:
        for node in sorted(graph):print(f'{node}: {", ".join(sorted(graph[node]))}')
if __name__=='__main__':main()
