import threading
import time
def intense():
    print(f"Intense task started")
    time.sleep(2)
    print(f"Intense task completed")



t1 =  threading.Thread(target=intense)
t2 = threading.Thread(target=intense)

t1.start()
t2.start()

t1.join()
t2.join()

print(f"main thread finished execution")