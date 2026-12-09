
def fol_to_cnf():
    print("FOL TO CNF CONVERSION")

    print("\nOriginal FOL:")
    print("For all x: Student(x) -> (Studies(x) AND Passes(x))")

    print("\nStep 1: Remove implication")
    print("~Student(x) OR (Studies(x) AND Passes(x))")

    print("\nStep 2: Apply distributive law")

    print("(~Student(x) OR Studies(x))")
    print("AND")
    print("(~Student(x) OR Passes(x))")

    print("\nStep 3: Remove universal quantifier")

    clauses = [
        ["~Student(x)", "Studies(x)"],
        ["~Student(x)", "Passes(x)"]
    ]

    print("\nFinal CNF Clauses:")

    for i, clause in enumerate(clauses, 1):
        print("Clause", i, ":", " OR ".join(clause))

    print("\nCNF Conversion Completed!")


fol_to_cnf()
