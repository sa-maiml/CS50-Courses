

class Symbol:

    def __init__(self, name):
        self.name = name

    def evaluate(self, model):
        return model[self.name]

    def __repr__(self):
        return self.name

    def symbols(self):
        return {self}

    def __eq__(self, other):
        return isinstance(other, Symbol) and self.name == other.name

    def __hash__(self):
        return hash(self.name)


class Not:

    def __init__(self, operand):
        self.operand = operand

    def evaluate(self, model):
        return not self.operand.evaluate(model)

    def __repr__(self):
        return f"¬{self.operand}"

    def symbols(self):
        return self.operand.symbols()

    def __eq__(self, other):
        return isinstance(other, Not) and self.operand == other.operand

    def __hash__(self):
        return hash(("Not", self.operand))


class And:

    def __init__(self, *operands):
        self.operands = operands

    def evaluate(self, model):
        return all(operand.evaluate(model) for operand in self.operands)

    def __repr__(self):
        return " ∧ ".join([str(operand) for operand in self.operands])

    def symbols(self):
        # NOTE: Run .symbols() for each operand and unite them
        set0 = set()
        for operand in self.operands:
            set1 = operand.symbols()
            set0 = set0.union(set1)
        return set0


class Or:

    def __init__(self, *operands):
        self.operands = operands

    def evaluate(self, model):
        return any(operand.evaluate(model) for operand in self.operands)

    def __repr__(self):
        return " ∨ ".join([str(operand) for operand in self.operands])

    def symbols(self):
        # NOTE: Run .symbols() for each operand and unite them
        set0 = set()
        for operand in self.operands:
            set1 = operand.symbols()
            set0 = set0.union(set1)
        return set0


class Implication:

    def __init__(self, left_operand, right_operand):
        self.left_operand = left_operand
        self.right_operand = right_operand

    def evaluate(self, model):
        if self.left_operand.evaluate(model) is True and self.right_operand.evaluate(model) is False:
            return False
        else:
            return True

    def __repr__(self):
        return f"{self.left_operand} → {self.right_operand}"

    def symbols(self):
        return set.union(self.left_operand.symbols(), self.right_operand.symbols())


class Biconditional:

    def __init__(self, left_operand, right_operand):
        self.left_operand = left_operand
        self.right_operand = right_operand

    def evaluate(self, model):
        if self.left_operand.evaluate(model) == self.right_operand.evaluate(model):
            return True
        return False

    def __repr__(self):
        return f"{self.left_operand} ↔ {self.right_operand}"

    def symbols(self):
        return set.union(self.left_operand.symbols(), self.right_operand.symbols())


def model_check(knowledge, query):

    # Gather symbols from query and knowledge each and combine them
    symbols = set.union(knowledge.symbols(), query.symbols())

    def check(symbols, model=None):
        if model is None:
            model = {}
        if len(symbols) == 0:
            if knowledge.evaluate(model):
                return query.evaluate(model)
            return True
        else:
            remaining = set(symbols)
            p = remaining.pop()
            check1 = check(remaining, {**model, p.name: True})
            check2 = check(remaining, {**model, p.name: False})
            return check1 and check2
    return check(symbols)


def negate(literal):
    if isinstance(literal, Not):
        return literal.operand
    else:
        return Not(literal)


def resolve(P, Q):
    results = list()
    for literal in P:
        for part in Q:
            if negate(literal) == part:
                new_clause = (P - {literal} | Q - {part})

                if new_clause not in results:
                    results.append(new_clause)

    return results


def to_cnf(sentence):
    if isinstance(sentence, Biconditional):
        return to_cnf(And(
            Implication(sentence.left_operand, sentence.right_operand),
            Implication(sentence.right_operand, sentence.left_operand)
        ))
    elif isinstance(sentence, Implication):
        return to_cnf(Or(Not(sentence.left_operand), sentence.right_operand))
    elif isinstance(sentence, Not):
        if isinstance(sentence.operand, Not):
            return to_cnf(sentence.operand.operand)
        elif isinstance(sentence.operand, And):
            return to_cnf(Or(*[Not(o) for o in sentence.operand.operands]))
        elif isinstance(sentence.operand, Or):
            return to_cnf(And(*[Not(o) for o in sentence.operand.operands]))
        else:
            return sentence
    elif isinstance(sentence, Or):
        operands = [to_cnf(o) for o in sentence.operands]
        for i, o in enumerate(operands):
            if isinstance(o, And):
                rest = operands[:i] + operands[i+1:]
                return to_cnf(And(*[Or(o_inner, *rest) for o_inner in o.operands]))
        return Or(*operands)
    elif isinstance(sentence, And):
        return And(*[to_cnf(o) for o in sentence.operands])
    else:
        return sentence


def resolution(KB, query):
    container = set()
    KB_cnf = to_cnf(KB)
    query_cnf = to_cnf(Not(query))

    # Preparation
    for clause in KB_cnf.operands:
        if isinstance(clause, Or):
            container.add(frozenset(clause.operands))
        else:
            container.add(frozenset({clause}))
    container.add(frozenset({query_cnf}))

    # Actual resolution
    while True:
        new_clauses = set()
        clauses = list(container)
        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                resolvents = resolve(clauses[i], clauses[j])
                for resolvent in resolvents:
                    if not resolvent:
                        return True
                    new_clauses.add(resolvent)
        if new_clauses.issubset(container):
            return False
        container.update(new_clauses)


# NOTE: TEST ZONE
P = Symbol("It is raining.")
Q = Symbol("The ground is wet.")
R = Symbol("The sprinkler is on.")


# For resolution function
KB = And(Implication(P, Q), Implication(R, Q), Or(P, R), Not(R))
query = R

print(resolution(KB, query))
