@echo off

echo ======================================
echo Starting Atlas Backend...
echo ======================================

uvicorn app.main:app --reload

pause