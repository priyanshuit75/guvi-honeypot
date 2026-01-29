from fastapi import FastAPI, Request, HTTPException
import google.generativeai as genai
import uvicorn

app = FastAPI()

# 1. PASTE YOUR KEY HERE
GOOGLE_API_KEY = "AIzaSyDXSooKeVnDZiRUNk_GZKYz_v8KmxsreOU"
MY_SECRET_KEY = "abhimanyu_secret_123"

# Setup Gemini
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-pro')

@app.post("/chat")
async def chat_endpoint(request: Request):
    # 1. Check Password Manually
    api_key = request.headers.get("x-api-key")
    if api_key != MY_SECRET_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    # 2. Get the data (Universal Method)
    data = await request.json()
    
    # Try to find the message text in different possible formats
    user_text = "Hello"
    if "message" in data:
        if isinstance(data["message"], dict):
            user_text = data["message"].get("text", "Hello")
        else:
            user_text = str(data["message"])
    elif "input" in data:
        user_text = data["input"]
    elif "text" in data:
        user_text = data["text"]

    # 3. Ask Ramesh Uncle (Gemini)
    prompt = f"Act as Ramesh Uncle (a confused Indian uncle). The user said: '{user_text}'. Reply briefly and confusingly."
    
    try:
        response = model.generate_content(prompt)
        bot_reply = response.text
    except:
        bot_reply = "Beta, your voice is breaking. Hello?"

    # 4. Send Response
    return {"response": bot_reply}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)