# Task 5 — Test with a Photo

## What is this task?

Now we test the live service. We send the lab test photo to the service API, and the service tells us what is in the photo.

## How to do it

1. Take the API URL of the service `service-35e8` from Task 4.
2. Send the test photo to the service. The request must be signed with the account AK/SK (Access Key and Secret Key) and the Project ID.
3. The service reads the photo and sends back the answer with scores.
4. Check the answer. The HTTP status must be **200** (success).

The code is in [code/test_prediction.py](code/test_prediction.py).

## Result

The test photo was a banana. The service answered:

| Label | Score |
|-------|-------|
| **Banana** | **0.994** |
| Lemon | 0.001 |
| Alpro-Blueberry-Soyghurt | 0.000 |
| Alpro-Fresh-Soy-Milk | 0.000 |
| Alpro-Shelf-Soy-Milk | 0.000 |

- HTTP status: **200**
- The answer is correct: **Banana**, with score 0.994 (99.4%).
- Lab progress went to **100%** — "Congratulations! You have completed the exercise."
