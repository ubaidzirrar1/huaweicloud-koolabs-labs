# Task 2 — Create a Notebook and Upload the Code

## What is this task?

We create a ModelArts notebook. Then we download the project code of the lab, open the package, and copy the project to the OBS bucket with MoXing.

## How to do it

1. In the console, open **ModelArts** and go to **Notebooks**.
2. Click **Create** and use these settings from the lab:
   - Image: `pytorch_1.12.1-cuda_10.2-py_3.9.11-ubuntu_20.04-x86_64`
   - Resources: 2 vCPUs, 8 GB memory
   - Disk: 10 GiB
   - Resource pool: Public pool
3. Wait until the notebook status is **Running**, then open it.
4. In the notebook, download the project package of the lab:

   `Superstore_Recognition.tar.gz`

5. Open (extract) the package. A folder `Superstore_Recognition` comes out.
6. Copy the folder to the OBS bucket with MoXing:

```python
import moxing as mox
mox.file.copy_parallel('Superstore_Recognition',
                       'obs://superecognition-9965/Superstore_Recognition')
```

The code file is in [code/upload_project_to_obs.py](code/upload_project_to_obs.py).

## Result

- The notebook was created and **Running**.
- The project was copied to `obs://superecognition-9965/Superstore_Recognition`.
