# Urdu OCR to Excel — Quick Setup (URDU)

یہ پیکج آپ کے لیے ایک سادہ Streamlit ایپ رکھتا ہے جو تصویر سے اردو (اور انگریزی) متن پڑھ کر اسے Excel میں ایک لائن فی رو میں ایکسپورٹ کرتی ہے۔

---
## فائلیں
- `Urdu_OCR_Streamlit_App.py` — Streamlit ایپ
- `requirements.txt` — Python پیکجز (pip install -r requirements.txt)
- `packages.txt` — سسٹم پیکجز (Streamlit Cloud کیلئے یا Debian/Ubuntu ـ پر apt)

---
## لوکل (Windows) چلانے کے لیے

1. Python 3.8+ انسٹال کریں اور "Add Python to PATH" منتخب کریں۔
2. فولڈر unzip کریں اور ٹرمینل/Command Prompt کھولیں:
   ```bash
   cd path\to\urdu_ocr_streamlit
   python -m venv venv
   .\\venv\\Scripts\\activate     # Windows
   pip install --upgrade pip
   pip install -r requirements.txt
   ```
3. **Tesseract OCR** انسٹال کریں:
   - Windows: Tesseract Windows انسٹالر انسٹال کریں (عام طور پر `C:\\Program Files\\Tesseract-OCR\\tesseract.exe`) اور PATH میں شامل کریں۔
   - اگر `urd` زبان دستی طور پر چاہیے تو `tessdata` فولڈر میں `urd.traineddata` ڈالیں (Tesseract کے tessdata فولڈر میں)۔
4. ایپ چلائیں:
   ```bash
   streamlit run Urdu_OCR_Streamlit_App.py
   ```

---
## Streamlit Cloud پر ڈپلائے کرنے کے لیے (GitHub ریپوزٹری ضروری)

1. اس فولڈر کو GitHub ریپوزٹری میں ڈالیں (commit & push) یا ریپوزٹری بنائیں اور فائلز اپلوڈ کریں۔
2. Streamlit Cloud میں نئی اپ بنائیں، GitHub ریپو منتخب کریں، branch منتخب کریں، اور **Main file path** میں `Urdu_OCR_Streamlit_App.py` لکھیں۔
3. Streamlit Cloud `packages.txt` کو پڑھ کر `tesseract-ocr` اور `tesseract-ocr-urd` انسٹال کر دے گا (اگر پیکیجز دستیاب ہوں) — اس سے Urdu OCR کام کرنے کے امکانات بڑھ جاتے ہیں۔

---
## Troubleshooting
- اگر "Tesseract not found" آتا ہے تو سسٹم پر Tesseract انسٹال کریں اور PATH درست کریں۔
- اگر اردو نتائج ناقص آئیں تو تصویر کی کوالٹی بہتر کریں یا `urd.traineddata` اپڈیٹ کریں۔

اگر آپ چاہیں تو میں آپ کی GitHub پر یہ repo خود اپلوڈ کر کے Streamlit Cloud deploy کرنے کے مراحل بھی لکھ دوں۔
