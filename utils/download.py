from fpdf import FPDF
from datetime import datetime
import logging
import re
import os
import platform
import requests

# ───────────────────────────────
# Logging setup
# ───────────────────────────────
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logging.getLogger("fontTools.subset").setLevel(logging.WARNING)


# ───────────────────────────────
# Text sanitization (for fallback fonts)
# ───────────────────────────────
def sanitize_text(text: str) -> str:
    """Remove problematic Unicode characters for non-Unicode fonts."""
    if not text:
        return ""

    replacements = {
        "\u2013": "-",  # en dash
        "\u2014": "--",  # em dash
        "\u2018": "'",  # left single quote
        "\u2019": "'",  # right single quote
        "\u201c": '"',  # left double quote
        "\u201d": '"',  # right double quote
        "\u2022": "*",  # bullet point
        "\u2026": "...",  # ellipsis
        "\u00a0": " ",  # non-breaking space
        "ṣ": "s",
        "Ṣ": "S",
        "ṭ": "t",
        "Ṭ": "T",
        "ḍ": "d",
        "Ḍ": "D",
        "ṅ": "n",
        "Ṅ": "N",
        "ṃ": "m",
        "Ṃ": "M",
        "ẹ": "e",
        "Ẹ": "E",
        "ọ": "o",
        "Ọ": "O",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


# ───────────────────────────────
# Font setup — Streamlit-safe Google Noto Sans (Unicode)
# ───────────────────────────────
def setup_pdf_font(pdf: FPDF):
    """
    Streamlit-safe Unicode font loader using Google Noto Sans.
    Downloads missing fonts automatically and registers all variants.
    Returns (font_name, uses_unicode)
    """
    try:
        font_dir = os.path.join(os.path.dirname(__file__), "fonts")
    except NameError:
        # In Streamlit cloud __file__ may not be defined
        font_dir = os.path.join(os.getcwd(), "fonts")

    os.makedirs(font_dir, exist_ok=True)

    base_url = (
        "https://github.com/googlefonts/noto-fonts/raw/main/hinted/ttf/NotoSans/"
    )
    font_files = {
        "": "NotoSans-Regular.ttf",
        "B": "NotoSans-Bold.ttf",
        "I": "NotoSans-Italic.ttf",
        "BI": "NotoSans-BoldItalic.ttf",
    }

    try:
        for style, filename in font_files.items():
            path = os.path.join(font_dir, filename)
            if not os.path.exists(path):
                logger.info(f"⬇️ Downloading {filename} ...")
                r = requests.get(base_url + filename, timeout=20)
                r.raise_for_status()
                with open(path, "wb") as f:
                    f.write(r.content)

            pdf.add_font("NotoSans", style, path, uni=True)

        logger.info("✅ NotoSans fonts loaded successfully.")
        return "NotoSans", True

    except Exception as e:
        logger.warning(f"⚠️ Failed to load NotoSans fonts: {e}")
        return "Times", False


# ───────────────────────────────
# PDF generator
# ───────────────────────────────
def generate_response_pdf(response_content, user_question=None):
    """
    Generate a TeachPal PDF with full Unicode (Yoruba/Hausa/Igbo) support.
    """
    try:
        logger.info("Starting PDF generation...")

        pdf = FPDF()
        pdf.add_page()

        # Setup font with fallback
        font_name, uses_unicode = setup_pdf_font(pdf)

        # Sanitize text if not using Unicode font
        if not uses_unicode:
            response_content = sanitize_text(response_content)
            if user_question:
                user_question = sanitize_text(user_question)

        pdf.set_auto_page_break(auto=True, margin=15)

        # ── Title ────────────────────────────
        pdf.set_font(font_name, "B", 16)
        pdf.cell(0, 10, "TeachPal Response", ln=True, align="C")

        pdf.set_font(font_name, "", 10)
        pdf.cell(
            0,
            10,
            f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}",
            ln=True,
            align="C",
        )
        pdf.ln(10)

        # ── User question ────────────────────
        if user_question:
            pdf.set_font(font_name, "B", 12)
            pdf.set_text_color(203, 120, 92)
            pdf.cell(0, 8, "Your Question:", ln=True)

            pdf.set_font(font_name, "", 11)
            pdf.set_text_color(0, 0, 0)
            pdf.multi_cell(0, 6, user_question)
            pdf.ln(8)

        # ── Response ─────────────────────────
        pdf.set_font(font_name, "B", 12)
        pdf.set_text_color(31, 41, 55)
        pdf.cell(0, 8, "TeachPal Response:", ln=True)

        pdf.set_font(font_name, "", 11)
        pdf.set_text_color(0, 0, 0)

        lines = response_content.split("\n")
        for line in lines:
            line = line.strip()
            if not line:
                pdf.ln(3)
                continue

            # Numbered list spacing
            if re.match(r"^\d+\.", line):
                pdf.ln(2)

            # Inline bold handling (**text**)
            parts = re.split(r"(\*\*[^*]+\*\*)", line)
            for part in parts:
                if part.startswith("**") and part.endswith("**"):
                    pdf.set_font(font_name, "B", 11)
                    pdf.write(6, part[2:-2])
                    pdf.set_font(font_name, "", 11)
                elif part:
                    pdf.write(6, part)
            pdf.ln(6)

        # ── Footer ───────────────────────────
        pdf.ln(10)
        pdf.set_font(font_name, "I", 8)
        pdf.set_text_color(128, 128, 128)
        pdf.cell(
            0,
            10,
            "Powered by TeachPal AI – Supporting Nigerian Teachers",
            ln=True,
            align="C",
        )

        logger.info("✅ PDF generation successful.")
        pdf_output = pdf.output()
        return bytes(pdf_output) if isinstance(pdf_output, bytearray) else pdf_output

    except Exception as e:
        logger.error(f"Error generating PDF: {e}", exc_info=True)
        raise Exception(f"PDF Generation Error: {e}")
