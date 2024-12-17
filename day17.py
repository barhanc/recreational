"""
Disassembled input

0: bst 4 :: B = A % 8       
1: bxl 1 :: B = B ^ 1
2: cdv 5 :: C = A >> B  
3: bxl 5 :: B = B ^ 5 
4: bxc 0 :: B = B ^ C      
5: adv 3 :: A = A >> 3        
6: out 5 :: print B % 8          
7: jnz 0 :: if A > 0: goto 0

Reduction

B = A % 8
B = B ^ 1  = (A % 8) ^ 1
C = A >> B = A >> ((A % 8) ^ 1)
B = B ^ 5  = ((A % 8) ^ 1) ^ 5
B = B ^ C  = (((A % 8) ^ 1) ^ 5) ^ (A >> ((A % 8) ^ 1))
"""

from math import inf
from itertools import product

out = lambda reg: ((((reg % 8) ^ 1) ^ 5) ^ (reg >> ((reg % 8) ^ 1))) % 8

# Part 1
reg, ans = 64196994, []
while reg > 0:
    ans.append(out(reg))
    reg >>= 3
print(ans)


# Part 2
def f(prg: list[int], reg: str) -> int:
    if len(prg) == 0:
        return int(reg, base=8)
    return min([f(prg[1:], n + reg) for n in "01234567" if prg[0] == out(int(n + reg[:3], base=8))], default=inf)


prg = [2, 4, 1, 1, 7, 5, 1, 5, 4, 0, 0, 3, 5, 5, 3, 0]
print(min(f(prg, "".join(reg)) for reg in product("01234567", repeat=3)))
