peers = {
    "A": {"part1"},
    "B": {"part2"},
    "C": {"part3"},
    "D": {"part4"}
}

print("Начало:")
for name, parts in peers.items():
    print(name, sorted(parts))

for sender in peers:
    for receiver in peers:
        if sender != receiver:
            missing = peers[sender] - peers[receiver]
            if missing:
                peers[receiver].update(missing)
                print(sender, "->", receiver, sorted(missing))

print("Конец:")
for name, parts in peers.items():
    print(name, sorted(parts))
