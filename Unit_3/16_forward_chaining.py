# Each node stores outgoing (relation, target) edges.
network = {
    "Mithu": {("is_a", "Parrot")},
    "Parrot": {("is_a", "Bird")},
    "Bird": {("is_a", "Animal"), ("has", "feathers")},
    "Animal": {("needs", "food")}
}


def forward_chain(graph):
    facts = {(x, r, y) for x in graph for r, y in graph[x]}
    while True:
        inferred = set()
        for x, relation, parent in facts:
            if relation == "is_a":
                for node, r, y in facts:
                    if node == parent:
                        inferred.add((x, r, y))
        if inferred <= facts:
            return facts
        facts.update(inferred)


for x, relation, value in sorted(forward_chain(network)):
    if x == "Mithu" and (relation, value) not in network[x]:
        print(x, relation, value)
