from fastapi import FastAPI
from pydantic import BaseModel
import requests
import logging
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins (for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class Alert(BaseModel):
    district: str
    disease: str
    cases: int

logging.basicConfig(filename="sms_alerts.log", level=logging.INFO)

FAST2SMS_API_KEY = "25FeuEBMUaB1poFnz6P1T9F7lK5mtxxzKrBq3l7Tdn12vYDT1nOtKZWoUssi"
FAST2SMS_URL = "https://www.fast2sms.com/dev/bulkV2" #apiurl

@app.post("/send-alert")
def send_sms(data: Alert):
        payload = {
            "route": "q",
            "message": (
                f"⚠ {data.disease} Alert in {data.district}. Recent100 cases reported. "
                f"Symptoms: High fever, joint pain, rashes. "
                f"Precautions: Avoid mosquito bites, keep surroundings clean. "
                f"Hospital: GH Madurai: 0452-123456. "
                f"From Smart Vision."
            ),
            "language": "english",
            "flash": 0,
            "schedule_time":  "",
            "numbers": "919345862155"
        }

        headers = {
            "authorization": FAST2SMS_API_KEY,
            "Content-Type": "application/json"
        }

        try:
            response = requests.post(FAST2SMS_URL, json=payload, headers=headers)
            logging.info(f"SMS Response: {response.text}")
            return {"status": "✅ SMS sent", "response": response.text}
        except Exception as e:
            logging.error(f"SMS Error: {str(e)}")
            return {"status": "❌ Request error", "error": str(e)}
   