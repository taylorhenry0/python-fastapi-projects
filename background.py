from fastapi import FastAPI, BackgroundTasks
app = FastAPI()
def send_email(to: str):
    print(f"Sending email to {to}")
@app.post("/signup")
def signup(email: str, bg: BackgroundTasks):
    bg.add_task(send_email, email)
    return {"status": "queued"}
