# Lab 2 - Using Development Tools in ModelArts to Learn Python
# Recreated from the lab steps. This code ran in the notebook numpy.ipynb.

import threading
import re

# ---------------------------------------------------------------
# Part 1 - Multi-threading
# Two threads add 1 to one global number until it is 2000000.
# A lock keeps the number correct.
# ---------------------------------------------------------------
g_num = 0
lock = threading.Lock()


def add_numbers(times):
    global g_num
    for _ in range(times):
        lock.acquire()
        g_num += 1
        lock.release()


t1 = threading.Thread(target=add_numbers, args=(1000000,))
t2 = threading.Thread(target=add_numbers, args=(1000000,))
t1.start()
t2.start()
t1.join()
t2.join()
print("g_num =", g_num)   # 2000000

# ---------------------------------------------------------------
# Part 2 - Regular expressions (regex) with the re module
# ---------------------------------------------------------------
text = "Huawei Cloud KooLabs lab 2026"

# re.match - check the start of the text
print(re.match(r"Huawei", text).group())

# re.search - find a word anywhere in the text
print(re.search(r"KooLabs", text).group())

# re.sub - replace text
print(re.sub(r"2026", "2027", text))

# re.compile - save a pattern and use it again
pattern = re.compile(r"\d+")
print(pattern.findall(text))

# re.split - cut the text into parts
print(re.split(r"\s", text))

# ---------------------------------------------------------------
# Part 3 - Magic methods in a class
# __init__ runs when we make an object.
# __str__ and __repr__ show the object as text.
# ---------------------------------------------------------------
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def __str__(self):
        return f"Student: {self.name}"

    def __repr__(self):
        return f"Student(name='{self.name}', score={self.score})"


s = Student("Ubaid", 95)
print(str(s))
print(repr(s))

# ---------------------------------------------------------------
# Part 4 - Upload the notebook file to OBS (run in the notebook)
# ---------------------------------------------------------------
# import moxing as mox
# mox.file.copy_parallel('numpy.ipynb',
#                        'obs://python-code-7eff/input/numpy.ipynb')
# print("numpy.ipynb uploaded to OBS")
