from itertools import combinations


class AssociationRules:

    def __init__(self, levels, num_transactions, min_confidence):

        self.levels = levels
        self.num_transactions = num_transactions
        self.min_confidence = min_confidence

        self.support_counts = {}
        self.rules = []

        # Hena ben5azen el support count beta3 kol itemset
        for level in self.levels.values():
            for itemset, count in level:
                self.support_counts[frozenset(itemset)] = count

    # De btegeb 3adad marat zohoor el itemset
    def get_count(self, itemset):

        return self.support_counts.get(frozenset(itemset), 0)


    # Hena han3mel kol el association rules el momkena
    def generate_rules(self):

        self.rules = []

        for level in self.levels.values():

            for itemset, count in level:

                # Law el itemset feha 3onsor wa7ed mesh han3raf ne3mel rule
                if len(itemset) < 2:
                    continue

                itemset = sorted(itemset)
                itemset = frozenset(itemset)

                # Benegib kol el subsets el momkena
                for i in range(1, len(itemset)):

                    for part in combinations(sorted(itemset), i):

                        # El part da howa el taraf el shemal (X)
                        X = frozenset(part)

                        # El ba2y howa el taraf el yemeen (Y)
                        Y = itemset - X

                        # Benegib el counts elly han7tagha fel 7esabat
                        xy_count = self.get_count(itemset)
                        x_count = self.get_count(X)
                        y_count = self.get_count(Y)

                        # 7esab el support
                        if self.num_transactions > 0:
                            support = xy_count / self.num_transactions
                        else:
                            support = 0

                        # 7esab el confidence
                        if x_count > 0:
                            confidence = xy_count / x_count
                        else:
                            confidence = 0

                        # 7esab support beta3 el consequent
                        if self.num_transactions > 0:
                            support_y = y_count / self.num_transactions
                        else:
                            support_y = 0

                        # 7esab el lift
                        if support_y > 0:
                            lift = confidence / support_y
                        else:
                            lift = 0

                        # Ben7ot el natayeg fel list
                        rule = {
                            "antecedent": sorted(X),
                            "consequent": sorted(Y),
                            "support": support,
                            "confidence": confidence,
                            "lift": lift
                        }

                        self.rules.append(rule)

        return self.rules


    # Hena ben5tar el strong rules bas
    def get_strong_rules(self):

        strong_rules = []

        for rule in self.rules:

            # Ben2aren el confidence bel minimum el matloob
            if rule["confidence"] >= self.min_confidence:
                strong_rules.append(rule)

        return strong_rules


    # De 3ashan netba3 el rules fel terminal
    def print_rules(self, rules, title):

        print("\n", title)
        print("-" * 55)

        if len(rules) == 0:
            print("No rules found.")
            return

        for rule in rules:

            left = ", ".join(rule["antecedent"])
            right = ", ".join(rule["consequent"])

            print(left, "->", right)

            print("Support:", round(rule["support"] * 100, 2), "%")
            print("Confidence:", round(rule["confidence"] * 100, 2), "%")
            print("Lift:", round(rule["lift"], 2))

            print("-" * 55)


    # De el function elly hanechaghal menha kol el code
    def run(self):

        all_rules = self.generate_rules()

        strong_rules = self.get_strong_rules()

        self.print_rules(all_rules, "ALL ASSOCIATION RULES")

        self.print_rules(strong_rules, "STRONG ASSOCIATION RULES")

        return all_rules, strong_rules