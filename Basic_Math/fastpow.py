import sys
class Sol:
 @staticmethod 
 def fastpow(base:int, exp:float) -> float:
   isneg = False
   if exp < 0:
     isneg = True
     exp = abs(exp)
   res = 1.0
   while exp > 0:
    if exp & 1:
     res = res * base

    base *= base
    exp >>= 1
   if isneg: return 1.0/res
   return res

if __name__=="__main__":
 base = int(sys.argv[1])
 exp = int(sys.argv[2])
 print(f"{base}^{exp}: {Sol.fastpow(base, exp)}")
