# A literal is (positive, predicate, argument).
# Unify a unary term with the constant in a ground unit.
def unify(term, constant):
    if term.startswith("?"):
        return {term: constant}
    return {} if term == constant else None


def resolve(clause, unit):
    sign, name, value = unit
    for i, (s, pred, arg) in enumerate(clause):
        if s == sign or pred != name:
            continue
        sub = unify(arg, value)
        if sub is None:
            continue
        rest = clause[:i] + clause[i + 1:]
        result = [(p, n, sub.get(a, a)) for p, n, a in rest]
        return result, sub
    raise ValueError("No complementary pair unifies")


# All humans are mortal. Socrates is human.
rule = [(False, "Human", "?x"), (True, "Mortal", "?x")]
fact = (True, "Human", "Socrates")
negated_goal = (False, "Mortal", "Socrates")

derived, substitution = resolve(rule, fact)
print("Substitution =", substitution)
print("Resolvent =", derived)
final, _ = resolve(derived, negated_goal)
print("Final clause =", final)
print("Mortal(Socrates) proved =", final == [])
