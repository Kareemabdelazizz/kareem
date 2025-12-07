import time
import threading

resource_1=threading.Lock()
resource_2=threading.Lock()

def thread_1():
    with resource_1:
        print("use res 1")
        time.sleep(3)
        print("wating res 2")
    with resource_2:
       print("use res 2")

def thread_2():
    with resource_2:
        print("use it")
        time.sleep(3)
        print("wating res 1")
        with resource_1:
            print("use it")



a=threading.Thread(target=thread_1)
b=threading.Thread(target=thread_2)
a.start()
b.start()