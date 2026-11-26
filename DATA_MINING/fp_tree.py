import math


class FPNode:
    def __init__(self, item, count=1, parent=None):
        self.item = item
        self.count = count
        self.parent = parent
        self.children = {}
        self.next = None  # byshawer 3ala el node elly ba3do men nafs el item
def get_frequent_items(freq, min_count):
    items = [item for item, count in freq.items() if count >= min_count]

    # tartib men el kbeer lel soghayar, w law etsawo ben-rateb alphabetical
    items.sort(key=lambda x: (-freq[x], x))
    return items

def insert_path(items, count, root, header_table):
    curr = root
    for item in items:
        if item in curr.children:

            curr.children[item].count += count
        else:
            new_node = FPNode(item, count, curr)
            curr.children[item] = new_node

            if header_table[item]["head"] is None:
                header_table[item]["head"] = new_node
                header_table[item]["tail"] = new_node
            else:
                header_table[item]["tail"].next = new_node
                header_table[item]["tail"] = new_node
        curr = curr.children[item]

def build_tree(weighted_paths, min_count):
    freq = {}
    for path, weight in weighted_paths:
        for item in path:
            freq[item] = freq.get(item, 0) + weight

    frequent_items = get_frequent_items(freq, min_count)
    freq_set = set(frequent_items)

    root = FPNode("ROOT", 0)
    header_table = {
        item: {"support": freq[item], "head": None, "tail": None}
        for item in frequent_items
    }

    for path, weight in weighted_paths:

        filtered = [item for item in path if item in freq_set]
        filtered.sort(key=lambda x: (-freq[x], x))

        if filtered:
            insert_path(filtered, weight, root, header_table)
    return root, header_table, frequent_items


def create_fp_tree(transactions, min_support):
    # ben-7awel el min_support men nesba le raqam sa7ee7
    min_count = math.ceil(min_support * len(transactions))
    weighted_paths = [(list(t), 1) for t in transactions]
    return build_tree(weighted_paths, min_count)

def print_tree(node, indent=0):
    for child in node.children.values():
        print(f"{'    ' * indent}{child.item} ({child.count})")
        print_tree(child, indent + 1)

def print_header_table(header_table):
    print("\nHEADER TABLE")
    print("-" * 24)
    for item, info in header_table.items():
        print(f"{item} | Support: {info['support']}")

        # ben-emshy 3ala el node links 3alashan netba3hom
        links = []
        curr = info["head"]
        while curr:
            links.append(str(curr.count))
            curr = curr.next
        print("Node links:", " -> ".join(links) + " -> None")