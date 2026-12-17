from collections import deque
from pathlib import Path

WORD_FILE = Path(__file__).with_name("words.txt")


def load_words(filename=WORD_FILE):
    """Load valid words from a text file (one word per line)."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return {
                line.strip().lower()
                for line in file
                if line.strip().isalpha()
            }
    except FileNotFoundError:
        print(f"Error: Could not find {filename}.")
        return set()


def get_neighbors(word, word_set):
    """Return words that differ from 'word' by exactly one letter."""
    neighbors = []
    alphabet = "abcdefghijklmnopqrstuvwxyz"

    for i in range(len(word)):
        for letter in alphabet:
            if letter == word[i]:
                continue
            candidate = word[:i] + letter + word[i + 1:]
            if candidate in word_set:
                neighbors.append(candidate)

    return neighbors


def find_word_ladder(start, target, word_set):
    """
    Find the shortest word ladder using Breadth-First Search (BFS).
    Each step changes exactly one letter.
    """
    start = start.lower().strip()
    target = target.lower().strip()

    if len(start) != len(target):
        return None, "The start and target words must have the same length."

    if start == target:
        return [start], None

    # Add the start word so the search can begin even if it is not in the list.
    word_set = set(word_set)
    word_set.add(start)

    if target not in word_set:
        return None, "The target word is not in the word list."

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        for neighbor in get_neighbors(current, word_set):
            if neighbor not in visited:
                new_path = path + [neighbor]

                if neighbor == target:
                    return new_path, None

                visited.add(neighbor)
                queue.append(new_path)

    return None, "No valid word ladder was found."


def main():
    print("=" * 42)
    print("           WORD LADDER GAME")
    print("=" * 42)
    print("Change one letter at a time to reach the target word.")
    print("Every intermediate word must be valid.\n")

    words = load_words()
    if not words:
        print("The word list is empty or could not be loaded.")
        return

    start = input("Enter the start word: ").lower().strip()
    target = input("Enter the target word: ").lower().strip()

    if not start.isalpha() or not target.isalpha():
        print("Please enter letters only.")
        return

    if len(start) != len(target):
        print("Start and target words must have the same length.")
        return

    if target not in words:
        print("The target word is not included in words.txt.")
        return

    ladder, error = find_word_ladder(start, target, words)

    if error:
        print("\n" + error)
    else:
        print("\nShortest word ladder:")
        print(" -> ".join(ladder))
        print(f"Number of changes: {len(ladder) - 1}")


if __name__ == "__main__":
    main()
