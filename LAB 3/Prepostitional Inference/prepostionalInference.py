
from itertools import product

def implies(p, q):
    return (not p) or q

def evaluate(p, q):
    return {
        "AND": p and q,
        "OR": p or q,
        "NOT P": not p,
        "P -> Q": implies(p, q),
        "Q -> P": implies(q, p),
        "P <-> Q": p == q
    }

def truth_table():
    print("P\tQ\tAND\tOR\tNOT P\tP->Q\tQ->P\tP<->Q")

    for p, q in product([False, True], repeat=2):
        result = evaluate(p, q)

        print(
            int(p), int(q),
            int(result["AND"]),
            int(result["OR"]),
            int(result["NOT P"]),
            int(result["P -> Q"]),
            int(result["Q -> P"]),
            int(result["P <-> Q"]),
            sep="\t"
        )

def entails(kb, query, symbols):
    for values in product([False, True], repeat=len(symbols)):
        model = dict(zip(symbols, values))

        if kb(model) and not query(model):
            return False

    return True


truth_table()

# Example 1: Rain -> Wet Road
# Wet Road -> Accident
# Rain is true

def kb1(m):
    return (
        implies(m['P'], m['Q'])
        and implies(m['Q'], m['R'])
        and m['P']
    )

def query1(m):
    return m['R']

print("\nRain example:")
print("KB entails Accident:",
      entails(kb1, query1, ['P', 'Q', 'R']))

# Example 2: Student studies -> Passes
# Passes -> Gets degree
# Student studies

def kb2(m):
    return (
        implies(m['P'], m['Q'])
        and implies(m['Q'], m['R'])
        and m['P']
    )

def query2(m):
    return m['R']

print("\nStudent example:")
print("KB entails Degree:",
      entails(kb2, query2, ['P', 'Q', 'R']))
