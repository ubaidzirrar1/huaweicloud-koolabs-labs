# Task 2 — Create a ModelArts Notebook

## What is this task?

We create the ModelArts notebook where the Python code of this lab will run.

> Tip from our lab: open the console in a **separate browser tab**, not inside the exercise desktop. In the exercise desktop the screen is cut, and some buttons go out of the screen.

## How to do it

1. In the console, open **ModelArts**.
2. Go to **Notebooks** and click **Create**.
3. Use the settings from the lab:
   - Name: `notebook-1221`
   - Image: PyTorch `1.12.1-cuda_10.2-py_3.9.11`
   - Resource pool: Public pool
   - Resources: 2 vCPUs, 8 GB memory
4. Click **Next**, check the settings, and click **Submit**.
5. Wait until the notebook status is **Running**.

> Note: a small message "Permission denied." can come when the notebook opens. The lab tutorial says this is normal. The notebook still works.

## Result

- Notebook `notebook-1221` was created.
- Status: **Running**.
