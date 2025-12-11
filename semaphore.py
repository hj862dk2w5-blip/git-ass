import threading
import time

semaphore = threading.Semaphore(2)

def access_resource(id):
    print(f"Thread {id} is waiting...")
    with semaphore:
        print(f"Thread {id} entered the resource.")
        time.sleep(1)
        print(f"Thread {id} leaving the resource.")

threads = []

for i in range(5):
    t = threading.Thread(target=access_resource, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Semaphore example done.")