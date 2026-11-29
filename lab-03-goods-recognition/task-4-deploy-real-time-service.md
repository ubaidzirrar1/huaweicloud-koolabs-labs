# Task 4 — Deploy a Real-Time Service

## What is this task?

Now we start the model as a live service. A live service means: we can send a photo to it at any time, and it answers at once what is in the photo.

## How to do it

1. In **ModelArts**, open the model `model-21c3` (version `0.0.1`).
2. Click **Deploy** and choose **Real-Time Service**.
3. Use these settings from the lab:
   - Service name: `service-35e8`
   - Resource pool: Public pool
4. Click **Submit** and wait.
5. Wait until the service status is **Running**.
6. Open the service and copy its **API URL**. We need this URL in Task 5.

## Result

- Service `service-35e8` was deployed.
- Status: **Running**, with an API URL ready for the test.
