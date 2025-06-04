from ramanujan import ramanujan_pi
import math
    
if __name__=="__main__":
    approx_pi =ramanujan_pi(5)
    print("Approximation of pi using Ramanujan's method:",approx_pi)
    print("Actual value of pi:",math.pi)
    print("Difference:",abs(math.pi - approx_pi))
 

