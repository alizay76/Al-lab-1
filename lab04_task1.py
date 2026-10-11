# Lab 04 - Home Task 1 : Tracking infected device with BFS
# Roll No: 2025cys_79

network = {
"N01": ["N02"],
"N02": ["N01", "N03", "N04", "N30"],
"N03": ["N02", "N04", "N05", "N06", "N07", "N12", "N13"],
"N04": ["N02", "N03", "N08", "N09", "N10", "N11", "N14", "N15"],
"N05": ["N03"], "N06": ["N03"], "N07": ["N03"],
"N08": ["N04", "N09", "N18", "N23"],
"N09": ["N04", "N08"],
"N10": ["N04", "N11", "N17"],
"N11": ["N04", "N10"],
"N12": ["N03", "N16", "N17"],
"N13": ["N03", "N18", "N19", "N20"],
"N14": ["N04", "N21", "N22", "N23"],
"N15": ["N04", "N24", "N25", "N26", "N27"],
"N16": ["N12"], "N17": ["N10", "N12"],
"N18": ["N08", "N13"], "N19": ["N13"], "N20": ["N13"],
"N21": ["N14"], "N22": ["N14"],
"N23": ["N08", "N14"],
"N24": ["N15"], "N25": ["N15"], "N26": ["N15"],
"N27": ["N15", "N28", "N29"],
"N28": ["N27"], "N29": ["N27"], "N30": ["N02"],
}
device_names = {
"N01": "Internet-Gateway", "N02": "Firewall-Main", "N03": "Core-Switch-1",
"N04": "Core-Switch-2", "N05": "Web-Server", "N06": "Mail-Server",
"N07": "DNS-Server", "N08": "Database-Server", "N09": "Auth-Server",
"N10": "File-Server", "N11": "Backup-Server", "N12": "Switch-HR",
"N13": "Switch-Finance", "N14": "Switch-Dev", "N15": "Switch-Lab",
"N16": "HR-PC-1", "N17": "HR-PC-2", "N18": "Finance-PC-1",
"N19": "Finance-PC-2", "N20": "Finance-Printer", "N21": "Dev-PC-1",
"N22": "Dev-PC-2", "N23": "Build-Server", "N24": "Lab-PC-1",
"N25": "Lab-PC-2", "N26": "Lab-PC-3", "N27": "WiFi-AP",
"N28": "Guest-Laptop-1", "N29": "Guest-Laptop-2", "N30": "IDS-Sensor",
}


# ---------------- BFS function ----------------
def bfs(graph, start, goal=None, blocked=None):
    if blocked is None:
        blocked = []
    visited = [start]          # devices jo dekh liye
    queue = [start]            # queue (pehle aya pehle jaye)
    parent = {start: None}     # kis device ne discover kiya
    hop = {start: 0}           # start se kitne hops door
    order = []                 # reach hone ka order

    while len(queue) > 0:
        node = queue.pop(0)    # queue ka pehla element
        order.append(node)
        if node == goal:
            break
        for nb in graph[node]:
            if nb not in visited and nb not in blocked:
                visited.append(nb)
                parent[nb] = node
                hop[nb] = hop[node] + 1
                queue.append(nb)
    return order, parent, hop


# ---------------- path wapas banane ka function ----------------
def build_path(parent, goal):
    if goal not in parent:
        return None
    path = []
    while goal is not None:
        path.append(goal)
        goal = parent[goal]
    path.reverse()             # start se goal tak
    return path


# ---------------- DFS function (manual 4.5) ----------------
def dfs(graph, start, goal=None):
    visited = []
    stack = [(start, None)]
    parent = {}
    order = []
    while len(stack) > 0:
        node, par = stack.pop()
        if node in visited:
            continue
        visited.append(node)
        parent[node] = par
        order.append(node)
        if node == goal:
            break
        for nb in reversed(graph[node]):
            if nb not in visited:
                stack.append((nb, node))
    return order, parent


# ---------------- hop number ke hisab se group banana ----------------
def make_levels(hop):
    levels = {}
    for dev in hop:
        h = hop[dev]
        if h not in levels:
            levels[h] = []
        levels[h].append(dev)
    return levels


def devices_within(graph, start, max_hours):
    order, parent, hop = bfs(graph, start)
    result = []
    for dev in order:
        if hop[dev] <= max_hours:
            result.append(dev)
    return result


def path_names(path):
    names = []
    for d in path:
        names.append(device_names[d])
    return " -> ".join(names)


# =================== PART A ===================
START = "N28"
order, parent, hop = bfs(network, START)

print("Q1: BFS order")
print(" ".join(order))

print("\nQ2: Level by level")
levels = make_levels(hop)
total = 0
for h in sorted(levels):
    print("Hop", h, "| Count", len(levels[h]), "|", levels[h])
    total = total + len(levels[h])
print("Total devices =", total)

print("\nQ3: Devices infected within hours")
for t in [2, 3, 4]:
    print("After", t, "hours:", devices_within(network, START, t))

print("\nQ4:")
print("Database-Server (N08) infected at hour", hop["N08"])
last_hour = max(hop.values())
print("Last devices infected at hour", last_hour, ":", levels[last_hour])

# =================== PART B ===================
print("\nQ5: Shortest paths (BFS)")
for goal in ["N08", "N16"]:
    o, p, h = bfs(network, START, goal)
    path = build_path(p, goal)
    print(path_names(path), "| hops =", len(path) - 1)

print("\nQ6: DFS path to N08")
o, p = dfs(network, START, "N08")
dpath = build_path(p, "N08")
print(path_names(dpath), "| hops =", len(dpath) - 1)

# =================== PART C ===================
print("\nQ7: BFS from Internet-Gateway N01")
o, p, h1 = bfs(network, "N01")
lv1 = make_levels(h1)
far = max(lv1)
print("Farthest devices are", lv1[far], "at", far, "hops")

def unreachable_without(graph, start, removed):
    o, p, h = bfs(graph, start, None, [removed])
    lost = []
    for dev in graph:
        if dev not in h and dev != removed:
            lost.append(dev)
    return lost

print("\nQ8: Single point of failure")
for dev in ["N04", "N03", "N02"]:
    lost = unreachable_without(network, "N01", dev)
    print("Remove", device_names[dev], "->", len(lost), "unreachable:", lost)

print("\nQ9: Isolate one device, spread from N28")
for dev in ["N27", "N15", "N04", "N03", "N02"]:
    o, p, h = bfs(network, START, None, [dev])
    print("Isolate", device_names[dev], "-> infected devices =", len(h))
