import requests, time
import uuid
import json

BASE = "http://localhost:3773/"

def analyze(company: str):
    # Send
    resp = requests.post(BASE, json={
        "jsonrpc": "2.0", "method": "message/send", "id": str(uuid.uuid4()),
        "params": {
            "message": {
                "role": "user",
                "parts": [{"kind": "text", "text": company}],
                "kind": "message",
                "messageId": str(uuid.uuid4()), "contextId": str(uuid.uuid4()), "taskId": str(uuid.uuid4())
            },
            "configuration": {"acceptedOutputModes": ["application/json"]}
        }
    }).json()
    
    
    print(resp)
    task_id = resp["result"]["id"]

    # Poll until done
    while True:
        result = requests.post(BASE, json={
            "jsonrpc": "2.0", "method": "tasks/get",
            "params": {"taskId": task_id}, "id": str(uuid.uuid4())
        }).json()["result"]
        
        state = result["status"]["state"]

        if state == "completed":
            return result["artifacts"][0]["parts"][0]["text"]
        time.sleep(1)


print(analyze("Zerodha"))