from readFromExcell import ExcelTransactionReader
from fpGrowth import run_fp_growth, print_frequent_itemsets
from fp_tree import print_tree, print_header_table
from association_rules import AssociationRules


def main():
    filename = "dataminingtest.xlsx"


    support = float(input("Min supp in percentage : "))
    confidence = float(input("Min conf in percentage : "))

    if not (0 < support <= 100 and 0 < confidence <= 100):
        print("Please enter valid percentages between 0 and 100.")
        return

    # ba3d kda hena benhwelha le percentage
    support /= 100
    confidence /= 100

    # bneqra2 el  transactions men el Excel file
    transactions = ExcelTransactionReader(filename).read_transactions()
    print(f"\nNumber of transactions: {len(transactions)}")


    tree, header, levels = run_fp_growth(transactions, support)

    print("\nFP Tree is:")
    print_tree(tree)
    print_header_table(header)

    print_frequent_itemsets(levels)

    # generate el assocaition rule
    rules = AssociationRules(levels, len(transactions), confidence)
    all_rules = rules.generate_rules()
    strong_rules = rules.get_strong_rules()

    rules.print_rules(all_rules, "ALL ASSOCIATION RULES")
    rules.print_rules(strong_rules, "STRONG ASSOCIATION RULES")

    total_itemsets = 0
    for level in sorted(levels):
        count = len(levels[level])
        print(f"L{level} itemsets: {count}")
        total_itemsets += count

    print(f"Total frequent itemsets: {total_itemsets}")
    print(f"Total association rules: {len(all_rules)}")
    print(f"Total strong rules: {len(strong_rules)}")


if __name__ == "__main__":
    main()
