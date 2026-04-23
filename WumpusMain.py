from pyswip import Prolog

prolog = Prolog()

# load prolog file
prolog.consult("WumpusFact.pl")

# query
results = list(prolog.query("grandparent(john, X)"))

for r in results:
    print(r["X"])