import os


def solve(data):
    values = list(map(int, data.split()))
    vertex_count = values[0]
    edge_count = values[1]

    if vertex_count == 1:
        return 0

    weights = values[4::3]
    us = values[2::3]
    vs = values[3::3]
    edges = [(weight, first, second) for weight, first, second in zip(weights, us, vs) if first != second]
    edges.sort()

    parent = [-1] * vertex_count
    needed = vertex_count - 1
    accepted = 0
    total = 0

    for weight, first, second in edges:
        while parent[first] >= 0:
            parent_of_first = parent[first]
            if parent[parent_of_first] >= 0:
                parent[first] = parent[parent_of_first]
            first = parent[first]
        while parent[second] >= 0:
            parent_of_second = parent[second]
            if parent[parent_of_second] >= 0:
                parent[second] = parent[parent_of_second]
            second = parent[second]

        if first == second:
            continue
        if parent[first] > parent[second]:
            first, second = second, first
        parent[first] += parent[second]
        parent[second] = first
        total += weight
        accepted += 1
        if accepted == needed:
            return total

    return -1


input_name = os.listdir("/input")[0]
with open("/input/" + input_name, "rb") as input_file:
    answer = solve(input_file.read())

output_name = input_name[:-3] + ".out"
with open("/output/" + output_name, "w", encoding="ascii") as output_file:
    output_file.write(str(answer) + "\n")
