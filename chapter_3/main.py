import threading

counter1 = 0


def add10000():
    global counter1
    counter1 += 10000

def subtract10000():
    global counter1
    counter1 -= 10000


t1 =threading.Thread(target=add10000)
t2 =threading.Thread(target=subtract10000)

t1.start()
t2.start()

t1.join()
t2.join()

print(counter1)