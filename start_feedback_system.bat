@echo off
echo Starting XAMPP Services...
start /B C:\xampp\xampp_start.exe

echo Running Python Scripts...
cd /d "C:\xampp\htdocs\Student-Feedback-System"
start /B python feedback.py
start /B python hegade.py

echo Opening Browser...
start http://localhost/Student-Feedback-System/login.html



