# Lab 3 — Goods Recognition in Shopping Malls and Supermarkets

**Lab number:** 2031
**Date:** 30 Nov 2026
**Lab time:** 2 hours — the lab finished with 35 minutes 38 seconds still left
**Result:** 100% complete — "Congratulations! You have completed the exercise."
**Sandbox account:** es_edu_sandbox_2171
**Region:** AP-Singapore

## What is this lab?

In this lab we build an AI service that can see a photo of a shopping good and tell what it is. For example, we send a photo of a banana, and the service answers: "Banana".

We use OBS for storage and ModelArts to make the model and run it as a live service.

## Tasks in this lab

1. [Task 1 — Create an OBS bucket](task-1-create-obs-bucket.md)
2. [Task 2 — Create a notebook and upload the code](task-2-create-notebook-and-upload-code.md)
3. [Task 3 — Create the AI application (model)](task-3-create-ai-application.md)
4. [Task 4 — Deploy a real-time service](task-4-deploy-real-time-service.md)
5. [Task 5 — Test with a photo](task-5-test-prediction.md)

## Code

- [code/upload_project_to_obs.py](code/upload_project_to_obs.py) — copy the project files to the OBS bucket (recreated from the lab steps)
- [code/test_prediction.py](code/test_prediction.py) — call the live service with the test photo (recreated from the lab steps)

## Main things we made

- OBS bucket: `superecognition-9965` (the first name was taken, so the console gave this name)
- Project folder in the bucket: `Superstore_Recognition` with `model` and `data` folders
- Model: `model-21c3`, version `0.0.1`, status Normal
- Real-time service: `service-35e8`, status Running
- Final test result: the photo was a **Banana**, score **0.994**
