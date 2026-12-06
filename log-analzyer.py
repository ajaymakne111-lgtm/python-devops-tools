from collections import Counter

with open("app.log") as f:

    lines=f.readlines()

errors=[line for line in lines if "ERROR" in line]

print("Errors:",len(errors))
