import os
from fastapi import FastAPI, Request


app = FastAPI()


@app.post("/webhook")
async def handle_webhook(request: Request):
    body = await request.json()

    # Extracting the fulfillment info
    fulfillment_info = body.get("fulfillmentInfo", {})
    # Extracting the tag from the fulfillment info
    tag = fulfillment_info.get("tag")

    # Below is the logic based on the tag
    if tag == "testing":
        message = "This is a webhook testing. Testing is successful!"
    elif tag == "testing_two":
        message = "Testing two successful!"
    else:
        message = "Sorry! we didn't find anything for you. Please try again."


    return {
        "fulfillmentResponse": {
            "messages": [
                {
                    "text": {
                        "text": [message]
                    }
                }
            ]
        }
    }

    if __name__ == "__main__":
        import uvicorn
        port = int(os.environ.get("PORT", 8080))
        uvicorn.run(app, host="0.0.0.0", port=port)