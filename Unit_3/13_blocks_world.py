def valid(blocks, on, clear, on_table):
    # on contains pairs (upper block, lower block).
    below = dict(on)
    supports = set(below.values())
    if len(below) != len(on) or len(supports) != len(on):
        return False  # Two supports or two blocks on one support
    if not supports <= blocks or set(below) & on_table:
        return False
    if set(below) | on_table != blocks:
        return False  # Every block needs exactly one base.
    if clear != blocks - supports:
        return False

    for block in blocks:
        seen = set()
        while block in below:
            if block in seen:
                return False
            seen.add(block)
            block = below[block]
    return True


blocks = {"A", "B", "C"}
stack = [("A", "B"), ("B", "C")]
cycle = [("A", "B"), ("B", "A")]
print("A on B on C =", valid(blocks, stack, {"A"}, {"C"}))
print("Wrong clear set =", valid(blocks, stack, {"B"}, {"C"}))
print("Cycle =", valid(blocks, cycle, {"C"}, {"C"}))
