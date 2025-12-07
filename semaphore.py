import threading
import time

reception=threading.Semaphore(1)
def enter_room(n):
    print(f"patient {n} wating")
    reception.acquire()
    print(f"patient {n} is in the room")
    time.sleep(2)
    print(f"patient {n} out")
    reception.release()


patients=[]
for i in range(10):
    patient=threading.Thread(target=enter_room,args=(i,))
    patients.append(patient)
    patient.start()