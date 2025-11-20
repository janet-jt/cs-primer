import urllib.request

cachedDict = {}

def cached(func):
    if func.__name__ not in cachedDict:
        cachedDict[func.__name__] = {}
    def wrap(x):
        if x in cachedDict[func.__name__].keys():
            result = cachedDict[func.__name__][x]
        else:
            result = func(x)
            cachedDict[func.__name__][x] = result
        return result
    return wrap

@cached
def fetch(url):
    with urllib.request.urlopen(url) as response:
        content = response.read().decode('utf-8')
        return content

@cached
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

if __name__ == '__main__':
    print(fetch('http://google.com')[:80])
    print(fetch('http://google.com')[:80])
    print(fib(4))
    print(fib(1))
    print(fib(4))