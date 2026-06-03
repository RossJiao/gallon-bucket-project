from collections import deque

def water_jug_problem():
    jug_a = 3
    jug_b = 5
    target = 4
    
    start = (0, 0)
    queue = deque([(start, [])])
    visited = set()
    visited.add(start)
    
    while queue:
        (a, b), path = queue.popleft()
        
        if a == target or b == target:
            return path + [f"Goal reached: ({a}, {b})"]
        
        actions = []
        
        # Fill jugs
        actions.append(((3, b), "Fill 3-gallon jug"))
        actions.append(((a, 5), "Fill 5-gallon jug"))
        
        # Empty jugs
        actions.append(((0, b), "Empty 3-gallon jug"))
        actions.append(((a, 0), "Empty 5-gallon jug"))
        
        # Pour from 3 to 5
        pour = min(a, 5 - b)
        if pour > 0:
            actions.append(((a - pour, b + pour), f"Pour {pour} gal from 3G to 5G"))
        
        # Pour from 5 to 3
        pour = min(b, 3 - a)
        if pour > 0:
            actions.append(((a + pour, b - pour), f"Pour {pour} gal from 5G to 3G"))
        
        for (new_a, new_b), action in actions:
            if (new_a, new_b) not in visited:
                visited.add((new_a, new_b))
                queue.append(((new_a, new_b), path + [(action, (new_a, new_b))]))
    
    return None


# Run the program
solution = water_jug_problem()

if solution:
    print("Solution found!\n")
    print(f"Start: (0, 0)")
    for i, step in enumerate(solution):
        if isinstance(step, tuple) and len(step) == 2:
            action, state = step
            print(f"Step {i + 1}: {action} -> {state}")
        elif isinstance(step, str):
            print(f"\n{step}")
    print(f"\nTotal steps: {len([s for s in solution if isinstance(s, tuple)])}")
else:
    print("No solution found.")