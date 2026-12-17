from collections import deque

# Campus map: each building is connected to its nearby buildings.
# Each connection represents one equal-distance walking segment.
CAMPUS_MAP = {
    "Gate": ["Library", "Cafeteria"],
    "Library": ["Gate", "Science Building", "Administration"],
    "Cafeteria": ["Gate", "Student Center"],
    "Science Building": ["Library", "Engineering Building"],
    "Administration": ["Library", "Student Center"],
    "Student Center": ["Cafeteria", "Administration", "Engineering Building"],
    "Engineering Building": ["Science Building", "Student Center", "Sports Hall"],
    "Sports Hall": ["Engineering Building"]
}


def shortest_path(campus_map, start, target):
    """Find the shortest route using Breadth-First Search (BFS)."""
    if start not in campus_map:
        return None
    if target not in campus_map:
        return None

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == target:
            return path

        for neighbor in campus_map[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


def show_locations(campus_map):
    print("\nAvailable campus locations:")
    for location in campus_map:
        print("-", location)


def main():
    print("=" * 45)
    print("             CAMPUS NAVIGATOR")
    print("=" * 45)
    print("Find the shortest route between two campus buildings.")

    show_locations(CAMPUS_MAP)
    start = input("\nEnter start location: ").strip()
    target = input("Enter target location: ").strip()

    route = shortest_path(CAMPUS_MAP, start, target)

    if route is None:
        print("\nInvalid location or no route was found.")
        print("Please choose locations from the list above.")
        return

    distance = len(route) - 1

    print("\nShortest path:")
    print(" -> ".join(route))
    print("Distance:", distance, "walking segment(s)")


if __name__ == "__main__":
    main()
