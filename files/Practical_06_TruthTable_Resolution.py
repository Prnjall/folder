
from itertools import product

def kb(r,w):
    return (not r or w) and r

e=True
for r,w in product([True,False],repeat=2):
    k=kb(r,w)
    print(f"R={r}, W={w} | KB: {k}, Query: {w}")
    if k and not w: e=False

print("KB entails Query (W is always true if KB is true)" if e else "KB does NOT entail Query")

print("\nResolution Example (hand-simulated):")
print("KB: (~R V W), R")
print("Query: W, so use ~W for resolution")
print("Resolution Steps:")
print("1. (~R V W) and ~W resolve to ~R")
print("2. R and ~R resolve to empty clause (contradiction)")
print("=> KB entails Query using resolution.")
