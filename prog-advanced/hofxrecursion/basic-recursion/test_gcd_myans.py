import time

def gcd(a, b):
    
    if a < b:
        gcd(b, a)
        
    if a % b == 0:
        return b
    
    return gcd(a % b, (b % (a % b)))

start_time = time.time()
gcd(100004, 10)
end_time = time.time()
elapsed_time = (end_time - start_time) * 1000
print(f"Elapsed time: {elapsed_time} ms")
