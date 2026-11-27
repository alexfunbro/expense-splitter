import json, os, tempfile, traceback
from expense_splitter.models import Expense
from expense_splitter.calculator import split_expense, balances
from expense_splitter import storage
print("R1 equal split 100/3:", split_expense(Expense("x",100.0,"a",["a","b","c"])))
b = balances([Expense("x",100.0,"a",["a","b","c"])]); print("R1 balances:", b, "sum =", round(sum(b.values()),2))
print("R8 33.3+33.3+33.4 =", repr(33.3+33.3+33.4))
try:
    split_expense(Expense("x",90.0,"a",["a","b","c"],mode="percent",weights={"a":33.3,"b":33.3,"c":33.4})); print("R8 accepted")
except ValueError as ex: print("R8 rejected:", ex)
print("R11 percent weight for unknown name:", split_expense(Expense("x",100.0,"a",["a","b"],mode="percent",weights={"a":50,"zz":50})))
d = tempfile.mkdtemp(); p = os.path.join(d,"out.csv")
storage.export_csv([Expense('=HYPERLINK("http://evil.example","click")',10.0,"a",["a"])], p)
print("R2 raw CSV:"); print(open(p).read())
bad = os.path.join(d,"bad.json"); open(bad,"w").write('[{"description": "x", "amount": 1')
try: storage.load(bad)
except Exception as ex: print("R4 corrupt JSON ->", type(ex).__name__, ex)
extra = os.path.join(d,"extra.json"); json.dump([{"description":"x","amount":1,"payer":"a","participants":["a"],"note":"hi"}], open(extra,"w"))
try: storage.load(extra)
except Exception as ex: print("R4b unknown key ->", type(ex).__name__, ex)
