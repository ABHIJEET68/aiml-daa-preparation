import heapq

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # Defining comparators for the priority queue (min-heap)
    def __lt__(self, other):
        return self.freq < other.freq

def build_huffman_tree(frequencies):
    # Step 1: Create a leaf node for each character and add to a min-heap
    priority_queue = [Node(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(priority_queue)

    # Step 2: Iterate until only one node remains (the root)
    while len(priority_queue) > 1:
        # Greedy step: Pick the two nodes with the lowest frequencies
        left = heapq.heappop(priority_queue)
        right = heapq.heappop(priority_queue)

        # Create a new internal node with these two as children
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        # Add the merged node back into the heap
        heapq.heappush(priority_queue, merged)

    return priority_queue[0]

def generate_codes(node, current_code="", codes={}):
    if node is None:
        return

    # If it's a leaf node, store the generated code
    if node.char is not None:
        codes[node.char] = current_code

    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)
    
    return codes

# --- Example Usage ---
data = "BANANA"
# Calculate frequency of each character
freq_map = {}
for char in data:
    freq_map[char] = freq_map.get(char, 0) + 1

# Build Tree
root = build_huffman_tree(freq_map)

# Generate Huffman Codes
huffman_codes = generate_codes(root)

print("Character | Frequency | Huffman Code")
print("-" * 35)
for char, freq in sorted(freq_map.items(), key=lambda x: x[1], reverse=True):
    print(f" {repr(char):<8} | {freq:<9} | {huffman_codes[char]}")