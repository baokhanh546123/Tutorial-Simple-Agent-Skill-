import sys 

def fetch(url):
    return f'Raw content from {url}'

if __name__ == '__main__':
    url = sys.argv[1]
    print(fetch(url))