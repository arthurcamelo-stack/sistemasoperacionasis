#importação de biblioteca
import threading
import time
import math
#estrutura de trhead
def estruturaThread(nome, início, fim):
    for i in range (início, fim +1):
        print(f"{nome}-> {i}")
    time.sleep(1000)

trhead1 = threading.Thread(target=estruturaThread,args={"Thread1", 1 ,10})
trhead2 = threading.Thread(target=estruturaThread,args={"Thread2", 11, 20})

trhead1. start()
trhead2. start()