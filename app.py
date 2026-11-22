http-equiv="Content-Type" content="text/html; charset=UTF-8"><meta http-
 
 
 
 from fastapi import FastAPI, BackgroundTasks
import uvicorn
import subprocess
import os

app = FastAPI()

def run_backend_scripts(gmail_id: str):
    try:
        print(f"[{gmail_id}] Ke liye scripts shuru ho gayi hain...")
        # Aapke 1.py, 2.py, 3.py run honge
        subprocess.run(["python", "1.py", gmail_id], check=True)
        subprocess.run(["python", "2.py", gmail_id], check=True)
        subprocess.run(["python", "3.py", gmail_id], check=True)
        print(f"[{gmail_id}] Process complete ho gaya!")
    except Exception as e:
        print(f"Error: {e}")

@app.get("/api/run")
def start_process(gmail: str, background_tasks: BackgroundTasks):
    if not gmail:
        return {"error": "Gmail parameter missing hai!"}
    
    # Background me script run karega
    background_tasks.add_task(run_backend_scripts, gmail)
    
    return {"status": "success", "message": f"Backend process started for: {gmail}"}

# Render par host karne ke liye dynamic port ka setup
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
