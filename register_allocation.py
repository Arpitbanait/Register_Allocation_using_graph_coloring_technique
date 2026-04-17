from collections import defaultdict


class Instruction:
    def __init__(self, op, dest=None, src1=None, src2=None):
        self.op = op
        self.dest = dest
        self.src1 = src1
        self.src2 = src2

    def uses(self):
        return {v for v in [self.src1, self.src2] if v is not None}

    def defines(self):
        return {self.dest} if self.dest else set()


def liveness_analysis(instructions):
    n = len(instructions)
    IN = [set() for _ in range(n)]
    OUT = [set() for _ in range(n)]

    changed = True
    while changed:
        changed = False
        for i in reversed(range(n)):
            old_in = IN[i].copy()
            old_out = OUT[i].copy()

            
            if i < n - 1:
                OUT[i] = IN[i + 1]

            # IN[i] = USE[i] ∪ (OUT[i] - DEF[i])
            IN[i] = instructions[i].uses().union(
                OUT[i] - instructions[i].defines()
            )

            if old_in != IN[i] or old_out != OUT[i]:
                changed = True

    return IN, OUT


def build_interference_graph(instructions, OUT):
    graph = defaultdict(set)

    for i, instr in enumerate(instructions):
        live = OUT[i]
        for d in instr.defines():
            for l in live:
                if l != d:
                    graph[d].add(l)
                    graph[l].add(d)

    return graph


def graph_coloring(graph, K):
    stack = []
    graph_copy = {node: set(neigh) for node, neigh in graph.items()}
    spilled = set()

    
    while graph_copy:
        removed = False
        for node in list(graph_copy.keys()):
            if len(graph_copy[node]) < K:
                stack.append(node)
                for neigh in graph_copy[node]:
                    graph_copy[neigh].remove(node)
                del graph_copy[node]
                removed = True
                break

        if not removed:
            
            spill_node = next(iter(graph_copy))
            spilled.add(spill_node)
            for neigh in graph_copy[spill_node]:
                graph_copy[neigh].remove(spill_node)
            del graph_copy[spill_node]

    
    colors = {}
    available_regs = [f"R{i}" for i in range(K)]

    while stack:
        node = stack.pop()
        used = {colors.get(neigh) for neigh in graph[node] if neigh in colors}
        for reg in available_regs:
            if reg not in used:
                colors[node] = reg
                break

    return colors, spilled


instructions = [
    Instruction("add", "t1", "a", "b"),
    Instruction("mul", "t2", "t1", "c"),
    Instruction("add", "t3", "t2", "d"),
    Instruction("sub", "t4", "t3", "e"),
]


IN, OUT = liveness_analysis(instructions)

print("Liveness Analysis:")
for i in range(len(instructions)):
    print(f"Instr {i}: IN = {IN[i]}, OUT = {OUT[i]}")

graph = build_interference_graph(instructions, OUT)

print("\nInterference Graph:")
for node in graph:
    print(f"{node}: {graph[node]}")

K = 3  # Number of registers
colors, spilled = graph_coloring(graph, K)

print("\nRegister Allocation:")
for var in colors:
    print(f"{var} -> {colors[var]}")

if spilled:
    print("\nSpilled Variables:", spilled)
else:
    print("\nNo Spilling Needed")