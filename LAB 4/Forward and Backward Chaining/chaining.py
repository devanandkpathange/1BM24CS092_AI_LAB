
# FORWARD AND BACKWARD CHAINING

facts = [
    ("Infection", "Ravi"),
    ("SoreThroat", "Ravi")
]

rules = [
    ([("Infection", "x")], ("Fever", "x")),
    ([("SoreThroat", "x")], ("Cough", "x")),
    ([("Fever", "x"), ("Cough", "x")], ("Flu", "x"))
]

query = ("Flu", "Ravi")


# UNIFICATION
def unify(pattern, fact, theta=None):
    if theta is None:
        theta = {}

    if pattern[0] != fact[0]:
        return None

    var = pattern[1]
    value = fact[1]

    if var[0].islower():
        if var in theta:
            if theta[var] != value:
                return None
        else:
            theta[var] = value

    elif var != value:
        return None

    return theta


# FORWARD CHAINING
def forward_chaining():

    current_facts = facts.copy()

    print("\nFORWARD CHAINING")

    while True:

        new_facts = []

        for premises, conclusion in rules:

            # Find matching facts for all premises
            substitutions = [{}]

            for premise in premises:

                next_substitutions = []

                for theta in substitutions:

                    for fact in current_facts:

                        result = unify(premise, fact, theta.copy())

                        if result is not None:
                            next_substitutions.append(result)

                substitutions = next_substitutions

            # Apply substitutions to conclusion
            for theta in substitutions:

                new_fact = (
                    conclusion[0],
                    theta.get(conclusion[1], conclusion[1])
                )

                if new_fact not in current_facts and new_fact not in new_facts:
                    new_facts.append(new_fact)
                    print("Inferred:", new_fact)

        if not new_facts:
            break

        current_facts.extend(new_facts)

    result = query in current_facts

    print("Result:", result)
    return result


# BACKWARD CHAINING
def backward_chaining(goal, visited=None):

    if visited is None:
        visited = set()

    if goal in facts:
        return True

    if goal in visited:
        return False

    visited = visited | {goal}

    for premises, conclusion in rules:

        theta = unify(conclusion, goal)

        if theta is None:
            continue

        success = True

        for premise in premises:

            new_goal = (
                premise[0],
                theta.get(premise[1], premise[1])
            )

            if not backward_chaining(new_goal, visited):
                success = False
                break

        if success:
            return True

    return False


# MAIN
forward_result = forward_chaining()

print("\nBACKWARD CHAINING")

backward_result = backward_chaining(query)

print("Result:", backward_result)

print("\nFINAL RESULT")
print("Forward Chaining:", forward_result)
print("Backward Chaining:", backward_result)
