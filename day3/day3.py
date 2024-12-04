import re

with open("input.txt", "r") as f:
    s = f.read()

# Ex.1.
ans = 0
for match in re.findall(r"mul\(\d+,\d+\)", s):
    a, b = match[4:-1].split(",")
    a, b = int(a), int(b)
    ans += a * b

print(ans)

# Ex.2.
ans = 0
enabled = True

for match in re.findall(r"(mul\(\d+,\d+\))|(do\(\))|(don't\(\))", s):
    mul, do, dont = match
    if enabled and mul != "":
        a, b = mul[4:-1].split(",")
        a, b = int(a), int(b)
        ans += a * b
    if do != "":
        enabled = True
    if dont != "":
        enabled = False

print(ans)
