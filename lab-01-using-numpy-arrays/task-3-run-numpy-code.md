# Task 3 — Run the NumPy Code

## What is this task?

Now we open the notebook, connect it to the OBS storage of Task 1, and run the NumPy code cells one by one.

## How to do it

1. Open the notebook `notebook-1221`.
2. Add **dynamic storage** (mount) in the notebook:
   - Storage path: `obs://python-code-7ab2/input/`
   - Local path in the notebook: `/data/input`
   - Now the notebook can read and write files in the OBS `input` folder.
3. Run the code cells in order (Steps 3 to 7 of the lab). The code does these things:
   - Make arrays with `np.array`
   - Take parts of an array (indexing and slicing)
   - Make number ranges with `np.arange` and `np.linspace`
   - Make a diagonal array with `np.diag`
   - Check conditions with `np.all`, `np.any` and `np.where`
   - Save arrays as `.npy` files with `np.save`
4. After the code runs, go back to OBS and open the `input` folder.
5. Check that the new `.npy` files are there (for example `task_02_arr1`, `diag`, `arr9`).

The full code is in [code/numpy_arrays.py](code/numpy_arrays.py).

## Result

- All 10 code cells ran with no error.
- The `.npy` files were saved in the OBS `input` folder.
- Lab progress went to **100%**.
