from hashlib import sha1

nodes = {i: {} for i in [5, 12, 19, 27, 36, 44, 52, 58]}

def key_id(key):
    return int(sha1(key.encode()).hexdigest(), 16) % 64

def find_node(key):
    number = key_id(key)
    for node in sorted(nodes):
        if node >= number:
            return node
    return min(nodes)

def put(key, value):
    node = find_node(key)
    nodes[node][key] = value
    print(key, "-> ID", key_id(key), "-> узел", node)

def get(key):
    return nodes[find_node(key)].get(key)

put("file1", "peer A")
put("file2", "peer B")
put("file3", "peer C")
print("Поиск file2:", get("file2"))
print("Поиск file4:", get("file4"))
for node, values in nodes.items():
    print(node, values)
