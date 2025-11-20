import urllib.request

def cached(func):
    cachedDict = {}

    def wrap(x):
        print(cachedDict)
        if x in cachedDict:
            return cachedDict[x]
        else:
            result = func(x)
            cachedDict[x] = result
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
    print(fetch('http://google.com')[80:160])
    print(fetch('http://google.com')[160:240])
    print(fetch('http://google.com')[240:360])

    print(fib(20))
    print(fib(10))
    print(fib(4))