import threading
import time as t
import re

def worker(i):
    """thread worker function"""
    print(f"worker{i}")
def worker2(i):
    """thread worker function"""
    print(f"worker2{i}")
def worker3(i):
    """thread worker function"""
    print(f"worker3{i}")

for i in range(5):
    t = threading.Thread(target=worker, args=(i,))
    t2 = threading.Thread(target=worker2, args=(i,))
    t3 = threading.Thread(target=worker3, args=(i,))

t.start()
t3.start()
t2.start()
t.join()
t2.join()
t3.join()


xx = "guru99, education is fun"
r1 = re.findall(r"^\w+",xx)
print(r1)