import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from apply import split, V
for rel in sys.argv[1:]:
    print(f"\n######## {rel}\n" + split(open(f"{V}/second_brain/{rel}").read())[1])
