# Task 3 — Create the AI Application (Model)

## What is this task?

The project files have a trained model inside the `model` folder. In this task we tell ModelArts: "this is my model". Then ModelArts can run it as a service in Task 4.

## How to do it

1. In the console, open **ModelArts**.
2. Go to **AI Applications** and click **Create**.
3. Use these settings from the lab:
   - Name: `model-21c3`
   - Version: `0.0.1`
   - Model source: Meta Model from OBS
   - Model path: `/superecognition-9965/Superstore_Recognition/model/`
4. Click **Create**.
5. Wait until the model status is **Normal**.

## Result

- Model `model-21c3`, version `0.0.1`, was created.
- Status: **Normal**. The model is ready for Task 4.
