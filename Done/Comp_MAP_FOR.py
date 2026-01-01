import time
import File_Handler
print("_______________________________________________________________")
from num import num
# num = ["3", "34", "64", "52", "41", "63", "74"]  # USE # AS SWITCH
t1 = time.time()
print(time.asctime(time.localtime(t1)))
print(type(num[0]))
for i in range(len(num)):
    num[i] = int(num[i])
print(type(num[0]))
t2 = time.time()
t_for = t2 - t1
print(f"Total Time Taken By FOR Loop: {t_for}")
File_Handler.file_creator('Time_FOR.txt', t_for)
print(File_Handler.file_reader('Time_FOR.txt'))
print("_______________________________________________________________")
print(time.asctime(time.localtime(t2)))
num = list(map(str, num))
t3 = time.time()
print(type(num[0]))
num = list(map(int, num))
print(type(num[0]))
t4 = time.time()
t_map = t4 - t3
print(f"Total Time Taken By MAP Function: {t_map}")
File_Handler.file_creator('Time_MAP.txt', t_map)
print(File_Handler.file_reader('Time_MAP.txt'))
print("_______________________________________________________________")
print(time.asctime(time.localtime(t4)))
x = t_for / t_map
print(f"MAP Function Is Faster Than FOR Loop By {x} Times")
File_Handler.file_creator('Time_Avg.txt', x)
print(File_Handler.file_reader('Time_Avg.txt'))
print("_______________________________________________________________")
print(time.asctime(time.localtime(time.time())))
print("!DONE!")
print("_______________________________________________________________")
