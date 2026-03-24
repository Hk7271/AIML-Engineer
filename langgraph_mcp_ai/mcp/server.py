import sys
import json
import requests

FASTAPI = "http://127.0.0.1:8000"

while True:
    line = sys.stdin.readline()
    if not line:
        break

    req = json.loads(line)

    if req["method"] == "tools/list":
        res = {
            "jsonrpc":"2.0",
            "id" : req["id"],
            "result":{
                "tools":[
                    {
                        "name": "sentiment",
                        "description": "Analyze sentiment",
                        "inputSchema": {
                            "type": "object",
                            "properties": {"text": {"type": "string"}},
                            "required": ["text"]
                        }
                    },
                    {
                        "name": "risk",
                        "description": "Detect financial risk",
                        "inputSchema": {
                            "type": "object",
                            "properties": {"text": {"type": "string"}},
                            "required": ["text"]
                        }
                    }
                ]
            }
        }

    elif req["method"] == "tools/call":

        tool = req["params"]["name"]
        text = req["params"]["arguments"]["text"]

        result = requests.post(
            f"{FASTAPI}/{tool}",
            json={"text":text}
        ).json()

        res = {
            "jsonrpc": "2.0",
            "id": req["id"],
            "result": {
                "content": [
                    {"type": "text", "text": json.dumps(result)}
                ]
            }
        }

        
    print(json.dumps(res))
    sys.stdout.flush()
   