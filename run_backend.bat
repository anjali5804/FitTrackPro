@echo off
cd /d C:\Users\Anjali guddad\OneDrive\Desktop\java programs\FitTrackPro\backend_python
echo Starting FitTrackPro Backend...
"C:\Users\Anjali guddad\AppData\Local\Programs\Python\Python312\python.exe" -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000