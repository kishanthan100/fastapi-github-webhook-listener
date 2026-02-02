# final_working_webhook.py
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
import uvicorn
import json
from datetime import datetime
from dateutil import parser


app = FastAPI()
templates = Jinja2Templates(directory="templates")
webhook_logs = []

@app.post("/github-webhook")
async def handle_github_webhook(request: Request):
    """Handle GitHub webhooks - WITH PROPER ERROR HANDLING"""
    
    # Get request details
    event_type = request.headers.get("X-GitHub-Event", "unknown")
    delivery_id = request.headers.get("X-GitHub-Delivery", "unknown")
    timestamp = datetime.now().isoformat()
    
    # Try to parse body
    payload = None
    body_error = None
    
    try:
        payload = await request.json()
    except json.JSONDecodeError:
        # GitHub ping might have empty body
        try:
            raw_body = await request.body()
            if raw_body:
                payload = {"raw": raw_body.decode('utf-8', errors='ignore')}
        except:
            body_error = "Could not read body"
    except Exception as e:
        body_error = str(e)
    
    # Log the webhook
    log_entry = {
        "time": timestamp,
        "event": event_type,
        "delivery_id": delivery_id,
        "method": "POST",
        "payload": payload,
        "error": body_error
    }
    webhook_logs.append(log_entry)

    # Write the updated list to a JSON file 
    with open("web_hook.json", "w") as f: 
        json.dump(webhook_logs, f, indent=4)
    
    if event_type == "ping":
        print("   ✅ PING RECEIVED - WEBHOOK IS WORKING!")
        
    
    # ALWAYS return 200 to GitHub
    return JSONResponse(
        status_code=200,
        content={
            "status": "success",
            "event": event_type,
            "received_at": timestamp,
            "note": "Webhook processed successfully"
        }
    )


@app.get("/github-webhook")
async def view_webhook_info():
    """View webhook information and logs"""
    return {
        "message": "GitHub WebHook Endpoint",
        "note": "GitHub sends POST requests to this URL",
        "total_webhooks_received": len(webhook_logs),
        "recent_webhooks": webhook_logs[-5:] if webhook_logs else [],
        "test_command": 'curl -X POST this-url -H "X-GitHub-Event: ping" -H "Content-Type: application/json"'
    }
    


@app.get("/")
@app.get("/html_response")
def all_view_webhook_last(request:Request):
        with open("web_hook.json", "r") as f: 
            webhook_logs = json.load(f)
            for i in webhook_logs:
                name=i["payload"]["repository"]["name"]
                owner = i["payload"]["repository"]["owner"]["name"]
                all_commit = i["payload"]["commits"]
                commit_message = all_commit[0].get("message")
                time = all_commit[0].get("timestamp")
                dt = parser.isoparse(time)
                dt = dt.strftime("%d-%b-%Y %I:%M %p")

                posts = [{
                "repository_name":name,
                "owner": owner,
                "commit_message":commit_message,
                "time": dt
            }]
        return templates.TemplateResponse(request, "base.html",{"posts":posts})



if __name__ == "__main__":    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info",
        access_log=True
    )