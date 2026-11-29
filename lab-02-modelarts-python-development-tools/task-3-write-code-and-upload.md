# Task 3 — Write the Python Code and Upload the Notebook

## What is this task?

We rename the notebook, write Python code for three topics, run all the cells, and then upload the notebook file to the OBS `input` folder.

## How to do it

1. Open the notebook `notebook-1221`.
2. Rename the notebook file to `numpy.ipynb`.
3. Write and run the code cells (11 cells in total). The code has three parts:
   - **Multi-threading** — two threads add numbers to one global number `g_num` until it is 2000000. A lock is used so the two threads do not make a mistake.
   - **Regular expressions (regex)** — find and change text with the `re` module: `re.match`, `re.search`, `re.sub`, `re.compile`, `re.split`.
   - **Magic methods** — a class with the special methods `__init__`, `__str__` and `__repr__`.
4. Run every cell. All cells must run with no error.
5. In the last cell, upload the notebook file to OBS with MoXing:

```python
import moxing as mox
mox.file.copy_parallel('numpy.ipynb', 'obs://python-code-7eff/input/numpy.ipynb')
```

6. Go to OBS, open file system `python-code-7eff` and the `input` folder.
7. Check that `numpy.ipynb` is there.

The full code is in [code/python_lab.py](code/python_lab.py).

## Result

- All 11 cells ran with no error.
- `numpy.ipynb` (8.13 KB) was uploaded to the OBS `input` folder and checked there.
- Lab progress went to **100%**.
