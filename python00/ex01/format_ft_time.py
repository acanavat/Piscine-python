import time as t
from datetime import datetime

actualDate = t.time()
print(f"Seconds since January 1, 1970: {actualDate:,.4f} or {actualDate:.2e} in scientific notation")
printDate = datetime.today()

d4 = printDate.strftime("%b %d %Y")
print(d4)
