def read_positions(filename: str) -> dict:
    """
    Reads vertex positions from a file and returns a dictionary: {vertex: (x, y)}
    Expected file format (one vertex per line):
        <vertex> <x> <y>
    """
    positions = {}
    with open(filename,  'r') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) != 3:
                raise ValueError(f"Invalid line format: '{line}'")
            vertex = parts[0]
            x, y = float(parts[1]), float(parts[2])
            positions[vertex] = (x, y)
    return positions


