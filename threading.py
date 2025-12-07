import threading
import time

def print_1():
    print("start of thread",threading.current_thread().name)
    time.sleep(2)
    print("end of thread",threading.current_thread().name)




a=threading.Thread(target=print_1,name="thread1")
b=threading.Thread()
a.start()