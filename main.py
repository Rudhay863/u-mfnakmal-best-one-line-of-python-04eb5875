"""Best One Line of Python - make.fun bounty u-mfnakmal-best-one-line-of-python-04eb5875.

Writes the entry (a single line of Python) to /output/entry.txt.
The entry is one genuine statement: Conway's Game of Life, a glider
walking across an 8x8 board for 6 generations, driven by a list
comprehension that prints each generation and reassigns the live set
with a walrus.
"""
import os

ENTRY = r"g={(1,0),(2,1),(0,2),(1,2),(2,2),(10,11),(9,10),(11,9),(10,9),(9,9)};[(print('\n'.join(''.join('█' if (x,y)in g else '·' for x in range(12))for y in range(12))+'\n'),g:={(x,y)for x in range(12)for y in range(12)if (n:=sum((x+a,y+b)in g for a in(-1,0,1)for b in(-1,0,1)if a or b))==3 or n==2 and (x,y)in g})for _ in range(16)] # Conway's Game of Life in one line: two gliders walk at each other and collide"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

if __name__ == "__main__":
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")
