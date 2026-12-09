
import re

def is_variable(x):
    return isinstance(x, str) and x[0].islower()

def substitute(term, subst):
    if isinstance(term, str):
        while term in subst:
            term = subst[term]
        return term

    name, args = term
    return (name, tuple(substitute(a, subst) for a in args))

def occurs(var, term, subst):
    term = substitute(term, subst)

    if var == term:
        return True

    if isinstance(term, tuple):
        return any(occurs(var, a, subst) for a in term[1])

    return False

def unify(x, y, subst):
    x = substitute(x, subst)
    y = substitute(y, subst)

    if x == y:
        return subst

    if is_variable(x):
        if occurs(x, y, subst):
            return None
        subst[x] = y
        return subst

    if is_variable(y):
        if occurs(y, x, subst):
            return None
        subst[y] = x
        return subst

    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x[1]) != len(y[1]):
            return None

        for a, b in zip(x[1], y[1]):
            subst = unify(a, b, subst)

            if subst is None:
                return None

        return subst

    return None

def parse(expression):
    tokens = re.findall(
        r'[A-Za-z_][A-Za-z0-9_]*|[(),]',
        expression
    )

    pos = [0]

    def parse_term():
        name = tokens[pos[0]]
        pos[0] += 1

        if pos[0] < len(tokens) and tokens[pos[0]] == '(':
            pos[0] += 1
            args = []

            while True:
                args.append(parse_term())

                if tokens[pos[0]] == ',':
                    pos[0] += 1
                else:
                    break

            pos[0] += 1
            return (name, tuple(args))

        return name

    return parse_term()

def display(term):
    if isinstance(term, str):
        return term

    name, args = term
    return name + "(" + ",".join(display(a) for a in args) + ")"

def solve(a, b):
    subst = unify(parse(a), parse(b), {})

    if subst is None:
        print("MGU: FAILURE")
    elif not subst:
        print("MGU: NIL")
    else:
        print("MGU:", {
            k: display(substitute(v, subst))
            for k, v in subst.items()
        })

print("UNIFICATION ALGORITHM")

print("\nQuestion 1:")
solve("Knows(x,y)", "Knows(Ram,Sita)")

print("\nQuestion 2:")
solve("P(f(x),y)", "P(f(Ram),Sita)")

print("\nQuestion 3:")
solve("P(x,x)", "P(Ram,y)")

print("\nQuestion 4:")
solve("P(f(x),g(y))", "P(f(Ram),g(Sita))")

print("\nQuestion 5:")
solve("P(x)", "P(f(x))")
