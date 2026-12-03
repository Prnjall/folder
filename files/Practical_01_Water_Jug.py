steps = [
    ("Fill Jug1", (4, 0)),
    ("Pour Jug1 → Jug2", (1, 3)),
    ("Empty Jug2", (1, 0)),
    ("Pour Jug1 → Jug2", (0, 1)),
    ("Fill Jug1", (4, 1)),
    ("Pour Jug1 → Jug2", (2, 3))
]

print("Initial State: (0, 0)")
for action, state in steps:
    print(action + ":", state)
print("Goal reached:", steps[-1][1])
