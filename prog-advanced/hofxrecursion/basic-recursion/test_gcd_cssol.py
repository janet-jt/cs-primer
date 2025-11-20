import time

def gcd(a, b):
    if a < b:
        return gcd(b, a)
    
    rem = a
    
    while rem >= b:
        rem -= b
    
    if rem == 0:
        return b
    
    return gcd(b, rem)

start_time = time.time()
gcd(100004, 10)
end_time = time.time()
elapsed_time = (end_time - start_time) * 1000
print(f"Elapsed time: {elapsed_time} ms")
