import math
from fp_tree import build_tree


def get_prefix_path(node):

    path = []
    curr = node.parent
    while curr is not None and curr.item != "ROOT":
        path.append(curr.item)
        curr = curr.parent
    path.reverse()
    return path


def get_conditional_base(header_item_info):

    weighted_paths = []
    curr = header_item_info["head"]

    while curr is not None:
        prefix = get_prefix_path(curr)
        if prefix:

            weighted_paths.append((prefix, curr.count))
        curr = curr.next

    return weighted_paths

def mine_tree(header_table, min_count, prefix, frequent_itemsets):
    # benebda2 men el a2al tekrar fel header table (men ta7t le fo2)
    items_bottom_up = list(header_table.keys())[::-1]

    for item in items_bottom_up:

        new_itemset = prefix + [item]
        support = header_table[item]["support"]
        frequent_itemsets.append((new_itemset, support))
        cond_paths = get_conditional_base(header_table[item])

        cond_root, cond_header, _ = build_tree(cond_paths, min_count)

        if cond_header:
            mine_tree(cond_header, min_count, new_itemset, frequent_itemsets)

def run_fp_growth(transactions, min_support):
    min_count = math.ceil(min_support * len(transactions))
    weighted_paths = [(list(t), 1) for t in transactions]

    root, header_table, _ = build_tree(weighted_paths, min_count)

    frequent_itemsets = []
    mine_tree(header_table, min_count, [], frequent_itemsets)

    levels = {}
    for itemset, support in frequent_itemsets:
        k = len(itemset)
        if k not in levels:
            levels[k] = []
        levels[k].append((sorted(itemset), support))

    return root, header_table, levels

def print_frequent_itemsets(levels):
    print("\nFREQUENT ITEMSETS (L1, L2, ...)")
    print("-" * 32)
    for k in sorted(levels.keys()):
        print(f"L{k}:")
        for itemset, support in levels[k]:
            print(f"  {itemset} -> support: {support}")
