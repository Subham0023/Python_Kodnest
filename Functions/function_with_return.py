# Function with return type
def simple_interest():
    p = 1000
    r = 2.5
    t = 1.5
    si = (p * r * t) / 100
    return si

res = simple_interest()
print("Simple Interest =",res)