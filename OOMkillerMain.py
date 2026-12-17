import random as r
import time as t

pid={"pid1":"SystemInit","pid2":"ordinary"}
def func():
    k=r.randint(0,101)
    return k
i=0
while i<=200:
    res = func()
    res_T = func()
    libRequst=func()
    libRequst_TWO=func()
    core={"pid1 fraction":res_T+libRequst,"pid2 fraction":res+libRequst_TWO}
    i+=1
    memory={"pid1":res_T,"pid2":res}
    if (memory["pid1"] <= memory["pid2"]) and (core["pid1 fraction"] <= core["pid2 fraction"]):
        t.sleep(10)
        print("pid:2 is ending")
        memory["pid2"] = "Null"
        print(f"memory usage:{memory}")
    else:
        print("cmd:can't ending pid1(system) or pid2")
    print(memory)

