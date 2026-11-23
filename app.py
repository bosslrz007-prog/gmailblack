from fastapi import FastAPI, BackgroundTasks
import uvicorn
import subprocess
import sys
import os

app = FastAPI()

def run_backend_scripts(gmail_id: str):
    scripts = ["1.py", "2.py", "3.py"]
    print(f"[{gmail_id}] Ke liye scripts shuru ho gayi hain...", flush=True)

    for script in scripts:
        if not os.path.exists(script):
            print(f"File nahi mili: {script}", flush=True)
            continue
        try:
            print(f"--- Running {script} for {gmail_id} ---", flush=True)
            subprocess.run(
                [sys.executable, "-u", script, gmail_id],
                check=False
            )
            print(f"--- Finished {script} ---", flush=True)
        except Exception as e:
            print(f"Error in {script}: {e}", flush=True)

    print(f"[{gmail_id}] Sabhi scripts complete ho gayi!", flush=True)

@app.get("/")
def home():
    return {"status": "online", "message": "API live hai. Use /api/run?gmail=your@gmail.com"}

@app.get("/api/run")
def start_process(gmail: str, background_tasks: BackgroundTasks):
    if not gmail or not gmail.strip():
        return {"status": "error", "message": "Gmail parameter missing hai!"}
    
    clean_gmail = gmail.strip()
    background_tasks.add_task(run_backend_scripts, clean_gmail)
    
    return {
        "status": "success",
        "message": f"Backend process started for: {clean_gmail}"
    }

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("api:app", host="0.0.0.0", port=port)
