import streamlit as st
import pytesseract
from PIL import Image
import pandas as pd
import io
import shutil, os

# try to locate tesseract automatically
tesseract_path = shutil.which("tesseract")
if not tesseract_path:
    # common Windows default
    win_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.exists(win_path):
        tesseract_path = win_path

if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path

st.set_page_config(page_title="Urdu Image to Excel OCR", layout="centered")
st.title("📄 Urdu Image to Excel OCR Tool")

if not tesseract_path:
    st.warning("""Tesseract OCR سسٹم پر انسٹال یا PATH میں موجود نہیں ملا۔
اگر OCR کام نہ کرے تو درج ذیل کریں:
- Windows: Tesseract انسٹالر انسٹال کریں اور 'C:\\Program Files\\Tesseract-OCR' کو PATH میں شامل کریں۔
- Ubuntu/Debian: sudo apt-get install -y tesseract-ocr tesseract-ocr-urd
- Mac (brew): brew install tesseract && brew install tesseract-lang (یا urd traineddata دستی طور پر ڈاؤنلوڈ کریں)
اگر آپ Windows پر ہیں اور Tesseract انسٹال ہے مگر الگ فولڈر میں ہے تو pytesseract.pytesseract.tesseract_cmd = r'C:\\path\\to\\tesseract.exe' کی لائن ایپ میں شامل کریں۔""")

uploaded_file = st.file_uploader("تصویر اپ لوڈ کریں (jpg, png)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    try:
        image = Image.open(uploaded_file).convert("RGB")
    except Exception as e:
        st.error("فائل کھولنے میں مسئلہ: " + str(e))
        image = None

    if image is not None:
        st.image(image, caption="Uploaded Image", use_column_width=True)

        try:
            with st.spinner("📖 ٹیکسٹ پڑھا جا رہا ہے..."):
                extracted_text = pytesseract.image_to_string(image, lang="urd+eng")
        except pytesseract.TesseractNotFoundError:
            st.error("Tesseract executable نہیں ملا۔ براہِ کرم اوپر دی گئی ہدایات کے مطابق Tesseract انسٹال کریں۔")
            extracted_text = ""
        except Exception as e:
            st.error("OCR کے دوران خرابی: " + str(e))
            extracted_text = ""

        st.subheader("📜 Extracted Text")
        if extracted_text.strip():
            st.text(extracted_text)
            # prepare dataframe: one extracted line per row (empty lines removed)
            lines = [ln.strip() for ln in extracted_text.splitlines() if ln.strip()]
            if not lines:
                st.info("کوئی مفید لائن نہیں ملی — تصویر کی کوالٹی یا زبان سیٹ چیک کریں۔")
            df = pd.DataFrame(lines, columns=["Extracted Text"])

            # show small preview
            st.subheader("🔍 Preview (first 20 rows)")
            st.dataframe(df.head(20))

            # save to excel bytes
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
                df.to_excel(writer, index=False, sheet_name="OCR_Data")
            output.seek(0)

            st.download_button(
                label="📥 Download as Excel (xlsx)",
                data=output.getvalue(),
                file_name="ocr_output.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
        else:
            st.info("کوئی متن حاصل نہیں ہوا۔ اگر تصویر اردو ہے تو یقینی بنائیں کہ 'urd' traineddata انسٹال ہے۔")
