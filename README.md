# Register App (Frontend + FastAPI Backend)

مشروع بسيط لإنشاء حساب مستخدم (اسم المستخدم، كلمة المرور، الصف الدراسي).

## محتويات المشروع
- `index.html` — واجهة إنشاء الحساب
- `script.js` — إرسال البيانات إلى الـ API
- `main.py` — سيرفر FastAPI محلي
- `requirements.txt` — مكتبات Python المطلوبة

## التشغيل محليًا
1. تثبيت المكتبات:
   ```bash
   pip install -r requirements.txt
   ```
2. تشغيل السيرفر:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
3. افتح `index.html` باستخدام Live Server في VS Code.
