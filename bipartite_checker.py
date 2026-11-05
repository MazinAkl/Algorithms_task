
def buildGraph(people, conflicts):
    graph = {}
    for p in people:
        graph[p] = []
    for a, b in conflicts:             
        graph[a].append(b)
        graph[b].append(a)
    return graph

def splitTeams(graph):
    color = {}                         
    for start in graph:                
        if start in color:
            continue
        color[start] = 0
        queue = [start]
        front = 0                      
        while front < len(queue):
            person = queue[front]
            front += 1
            for other in graph[person]:
                if other not in color:
                    color[other] = 1 - color[person]      
                    queue.append(other)
                elif color[other] == color[person]:
                    return None, (person, other)          
    return color, None

def check(people, conflicts):
    teams, problem = splitTeams(buildGraph(people, conflicts))
    if teams is None:
        print("Impossible! Conflict between", problem[0], "and", problem[1], "cannot be separated.")
        return
    teamA = []
    teamB = []
    for p in people:
        if teams[p] == 0:
            teamA.append(p)
        else:
            teamB.append(p)
    print("Team A:", teamA)
    print("Team B:", teamB)

people = ["Ali", "Sara", "Omar", "Mona", "Hany", "Nour", "Lina"]

print("Example 1: possible")
check(people, [("Ali", "Sara"), ("Ali", "Omar"), ("Sara", "Mona"), ("Omar", "Mona"), ("Hany", "Nour")])

print()
print("Example 2: Ali, Sara and Omar all dislike each other")
check(people, [("Ali", "Sara"), ("Sara", "Omar"), ("Omar", "Ali"), ("Hany", "Nour")])
