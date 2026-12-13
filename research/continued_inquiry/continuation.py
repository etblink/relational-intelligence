"""Plans use only remaining positions and the P records consistent with replies."""

VISIBLE = 65534


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


class State:
    __slots__ = ("size", "regular", "fits", "choices", "action", "cost", "hits")

    def __init__(self, free, survivors):
        self.size = 2 << free.bit_count()  # two values of the hidden entry
        self.regular = len(survivors)
        self.fits = len(set(survivors))  # distinct visible suffixes
        self.choices = []
        self.action = None
        self.cost = self.hits = 0


class Planner:
    def __init__(self, free, compatible):
        # Drop the target immediately. Multiplicity counts P tables per record.
        # Equivalent suffixes share a state. Children precede parents in order.
        cache, self.order = {}, []

        def make(unread, surviving):
            key = unread, surviving
            if key in cache:
                return cache[key]
            s = State(unread, surviving)
            if 0 < 2*s.fits < s.size:
                for bit in bits(unread):
                    lo = tuple(x for x in surviving if not x & bit)
                    hi = tuple(x ^ bit for x in surviving if x & bit)
                    s.choices.append((bit, make(unread ^ bit, lo), make(unread ^ bit, hi)))
            cache[key] = s
            self.order.append(s)
            return s

        if free & 1:
            raise ValueError("hidden target")
        self.root = make(free, tuple(sorted(w & free for w in compatible)))

    def plan(self, mode, weight=1, reward=0, unit=1):
        # Weighted total benefit minus cost, in integer units. Refutation is
        # mandatory when already proved, and the other decisions may abstain.
        for s in self.order:
            s.action = None
            if not s.choices:
                s.hits = s.size if not s.fits else 0
                s.cost = 0
                continue
            price = s.size + (weight-1)*s.regular
            if mode in ("complete", "priced"):
                best = None if mode == "complete" else (0, 0)
                s.cost = s.hits = 0
                for edge in s.choices:
                    _, lo, hi = edge
                    cost = price + lo.cost + hi.cost
                    hits = lo.hits + hi.hits
                    score = (reward*hits-unit*cost, -cost)
                    if best is None or score > best:
                        best = score
                        s.action, s.cost, s.hits = edge, cost, hits
            elif mode == "order":
                s.action = s.choices[0]
            elif mode in ("consensus", "split"):
                def minority(edge):
                    return min(edge[1].fits, edge[2].fits)
                choose = min if mode == "consensus" else max
                s.action = choose(s.choices, key=minority)
            elif mode in ("immediate", "single"):
                if mode == "immediate" or reward*(s.size//2) > unit*price:
                    s.action = next((e for e in s.choices if not e[1].fits or not e[2].fits), None)
            elif mode != "stop":
                raise ValueError(mode)

    def threshold(self):
        # Start with one feasible ratio. A strict gain at that ratio proves
        # there is a cheaper policy per exposed case. All comparisons are exact.
        self.plan("complete")
        s = self.root
        if not s.hits:
            return None
        cost, hits = s.cost, s.hits
        while True:
            self.plan("priced", reward=cost, unit=hits)
            if not s.hits:
                return cost, hits
            if s.cost*hits >= cost*s.hits:
                raise ValueError("nondecreasing update")
            cost, hits = s.cost, s.hits

    def ask(self, reply):
        s = self.root
        read = 0
        while s.action is not None:
            bit, lo, hi = s.action
            if not bit & VISIBLE or bit & read:
                raise ValueError("unavailable position")
            read |= bit
            s = hi if reply(bit) else lo
        return not s.fits, read
