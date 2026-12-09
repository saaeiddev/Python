import threading
import time as t

def Worker(i):
    """ thread Worker function"""
    print(f" Worker{i}")

def Worker2(i):
    """ thread Worker function"""
    print(f" Worker2 {i}")

def Worker3(i):
    """ thread Worker function"""
    print(f" Worker3 {i}")

for x in range(5):
    t = threading.Thread(target=Worker, args=(i,))
    t2 = threading.Thread(target=Worker2, args=(i,))
    t3 = threading.Thread(target=Worker3, args=(i,))
t.start()
t2.start()
t3.start()

t.join()
t3.join()



