
# Propositional Resolution

# U = Valid username and password
# A = Authentication succeeds
# O = OTP verified
# G = Access granted
# T = Transaction performed

# Convert knowledge base into CNF

clauses = [
    {"~U", "A"},       # U -> A
    {"~A", "~O", "G"}, # A AND O -> G
    {"~G", "T"},       # G -> T
    {"U"},             # U is true
    {"O"},             # O is true
    {"~T"}             # Negated query
]


def resolve(c1, c2):
    resolvents = set()

    for literal in c1:
        opposite = literal[1:] if literal.startswith("~") else "~" + literal

        if opposite in c2:
            new_clause = (c1 - {literal}) | (c2 - {opposite})

            # Remove tautological clauses
            if not any(
                (x[1:] if x.startswith("~") else "~" + x) in new_clause
                for x in new_clause
            ):
                resolvents.add(frozenset(new_clause))

    return resolvents


def resolution(clauses):
    clauses = [frozenset(c) for c in clauses]

    print("Initial Clauses:")
    for c in clauses:
        print(c)

    while True:
        new_clauses = set()

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                results = resolve(clauses[i], clauses[j])

                for result in results:
                    if not result:
                        print("\nEmpty clause obtained!")
                        print("Contradiction found.")
                        return True

                    new_clauses.add(result)

        if new_clauses.issubset(set(clauses)):
            return False

        clauses.extend(
            c for c in new_clauses if c not in clauses
        )

        print("\nNew clauses:")
        for c in new_clauses:
            print(c)


result = resolution(clauses)

print("\nFinal Result:")

if result:
    print("Query is PROVED using Resolution.")
else:
    print("Query could not be proved.")
