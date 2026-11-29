# Lab 3 (2031) - Goods Recognition - Task 5
# Recreated from the lab steps.
# Send the test photo to the real-time service and print the answer.
#
# The request is signed with AK/SK. Write your own AK, SK and
# Project ID in the three lines below. Never share your SK with anyone.

import requests
from huaweicloudsdkcore.signer import Signer

AK = "YOUR_ACCESS_KEY"
SK = "YOUR_SECRET_KEY"
PROJECT_ID = "YOUR_PROJECT_ID"

# API URL of the service service-35e8 (from Task 4)
SERVICE_URL = "https://infer-modelarts-ap-southeast-3.modelarts-infer.com/v1/infers/<service-id>"

# Test photo of the lab
IMAGE_URL = "https://edu-res.hc-cdn.cn/sharedata/hdinnovation/sandbox/2031/a75c431567c64c69814f37318f400475.png"

# Sign the request with AK/SK
signer = Signer()
signer.Key = AK
signer.Secret = SK

request = requests.Request(
    "POST",
    SERVICE_URL,
    data='{"image_url": "%s"}' % IMAGE_URL,
    headers={"Content-Type": "application/json", "X-Project-Id": PROJECT_ID},
)
signed = signer.Sign(request.prepare())

response = requests.post(SERVICE_URL, data=signed.body, headers=signed.headers)
print("HTTP status:", response.status_code)
print(response.text)

# Result of the lab test:
# HTTP status: 200
# Predicted label: Banana, score 0.994
