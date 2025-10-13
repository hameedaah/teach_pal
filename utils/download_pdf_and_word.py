from fpdf import FPDF
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime
import logging
import re
import os
import platform
from io import BytesIO
import requests

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Suppress fontTools verbose output
logging.getLogger('fontTools.subset').setLevel(logging.WARNING)


# ============================================================================
# SHARED UTILITIES
# ============================================================================

def sanitize_text(text):
    """Sanitize text by removing problematic Unicode characters"""
    if not text:
        return ""
    
    replacements = {
        '\u2013': '-', '\u2014': '--', '\u2018': "'", '\u2019': "'",
        '\u201c': '"', '\u201d': '"', '\u2022': '*', '\u2026': '...',
        '\u00a0': ' ', 'ṣ': 's', 'Ṣ': 'S', 'ṭ': 't', 'Ṭ': 'T',
        'ḍ': 'd', 'Ḍ': 'D', 'ṅ': 'n', 'Ṅ': 'N', 'ṃ': 'm', 'Ṃ': 'M',
        'ẹ': 'e', 'Ẹ': 'E', 'ọ': 'o', 'Ọ': 'O',
    }
    
    for old, new in replacements.items():
        text = text.replace(old, new)
    
    return text


def setup_pdf_font(pdf):
    """
    Cross-platform Unicode font setup using Google Noto Sans.
    Downloads missing .ttf files automatically and registers all variants.
    Returns (font_name, uses_unicode)
    """
    try:
        font_dir = os.path.join(os.path.dirname(__file__), "fonts")
    except NameError:
        # In some hosted environments, __file__ may not exist
        font_dir = os.path.join(os.getcwd(), "fonts")

    os.makedirs(font_dir, exist_ok=True)

    base_url = "https://github.com/googlefonts/noto-fonts/raw/main/hinted/ttf/NotoSans/"
    font_files = {
        "":  "NotoSans-Regular.ttf",
        "B": "NotoSans-Bold.ttf",
        "I": "NotoSans-Italic.ttf",
        "BI":"NotoSans-BoldItalic.ttf",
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

        logger.info("NotoSans fonts loaded successfully.")
        return "NotoSans", True

    except Exception as e:
        logger.warning(f"Failed to load NotoSans fonts: {e}")
        return "Times", False

# ============================================================================
# PDF GENERATION
# ============================================================================

def process_markdown_line_pdf(pdf, line, font_name, base_size=11):
    """Process a line with markdown formatting and render it to PDF"""
    line = line.strip()
    if not line:
        pdf.ln(3)
        return
    
    if re.match(r'^\d+\.', line):
        pdf.ln(2)
    
    parts = re.split(r'(\*\*[^*]+\*\*)', line)
    
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            pdf.set_font(font_name, "B", base_size)
            pdf.write(6, part[2:-2])
            pdf.set_font(font_name, "", base_size)
        elif part:
            pdf.write(6, part)
    
    pdf.ln(6)


def create_pdf(data):
    """
    Generate PDF from lesson plan or assessment data
    
    Args:
        data (dict): Dictionary containing:
            - topic or topics: Topic(s) covered
            - grade: Grade level
            - subject: Subject name
            - content: Markdown content
            - timestamp: Generation timestamp
    
    Returns:
        bytes: PDF file as bytes
    """
    try:
        logger.info("Starting PDF generation...")
        
        pdf = FPDF()
        pdf.add_page()
        
        font_name, uses_unicode = setup_pdf_font(pdf)
        
        # Determine if this is a lesson plan or assessment
        is_assessment = 'topics' in data and isinstance(data.get('topics'), list)
        
        content = data['content']
        if not uses_unicode:
            content = sanitize_text(content)
        
        pdf.set_auto_page_break(auto=True, margin=15)
        
        # Header
        pdf.set_font(font_name, "B", 18)
        title = "Assessment" if is_assessment else "Lesson Plan"
        pdf.cell(0, 12, title, ln=True, align="C")
        pdf.ln(5)
        
        # Information Box
        pdf.set_font(font_name, "B", 12)
        info_title = "Assessment Information" if is_assessment else "Lesson Information"
        pdf.cell(0, 8, info_title, ln=True)
        
        pdf.set_font(font_name, "", 11)
        pdf.cell(0, 6, f"Subject: {data['subject']}", ln=True)
        pdf.cell(0, 6, f"Grade: {data['grade']}", ln=True)
        
        if is_assessment:
            topics_str = ', '.join(data['topics']) if isinstance(data['topics'], list) else data['topics']
            pdf.cell(0, 6, f"Topics: {topics_str}", ln=True)
        else:
            topic = data['topic'] if not uses_unicode else data['topic']
            if not uses_unicode:
                topic = sanitize_text(topic)
            pdf.cell(0, 6, f"Topic: {topic}", ln=True)
        
        pdf.cell(0, 6, f"Generated: {data['timestamp'].strftime('%B %d, %Y at %I:%M %p')}", ln=True)
        
        pdf.ln(8)
        pdf.set_draw_color(200, 200, 200)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(8)
        
        # Process content
        lines = content.split('\n')
        
        for line in lines:
            line = line.strip()
            
            if not line:
                pdf.ln(3)
                continue
            
            # Handle headers (##)
            if line.startswith('##'):
                pdf.ln(4)
                pdf.set_font(font_name, "B", 14)
                header_text = line.replace('##', '').strip()
                pdf.cell(0, 8, header_text, ln=True)
                pdf.set_font(font_name, "", 11)
                pdf.ln(2)
                continue
            
            # Handle subheaders (#)
            if line.startswith('#') and not line.startswith('##'):
                pdf.ln(3)
                pdf.set_font(font_name, "B", 12)
                header_text = line.replace('#', '').strip()
                pdf.cell(0, 7, header_text, ln=True)
                pdf.set_font(font_name, "", 11)
                pdf.ln(1)
                continue
            
            # Handle bullet points
            if line.startswith('- ') or line.startswith('* '):
                pdf.set_x(15)
                line = '• ' + line[2:]
            
            process_markdown_line_pdf(pdf, line, font_name)
        
        # Footer
        pdf.ln(10)
        pdf.set_font(font_name, "I", 8)
        pdf.set_text_color(128, 128, 128)
        pdf.cell(0, 10, "Powered by TeachPal AI - Supporting Nigerian Teachers", ln=True, align="C")
        
        logger.info("PDF generation successful")
        
        pdf_output = pdf.output()
        pdf_bytes = bytes(pdf_output) if isinstance(pdf_output, bytearray) else pdf_output
        
        return pdf_bytes
        
    except Exception as e:
        logger.error(f"Error generating PDF: {str(e)}", exc_info=True)
        raise Exception(f"PDF Generation Error: {str(e)}")


# ============================================================================
# WORD GENERATION
# ============================================================================

def process_markdown_to_word(paragraph, text):
    """Process markdown text and add formatted runs to a Word paragraph"""
    parts = re.split(r'(\*\*[^*]+\*\*)', text)
    
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        elif part:
            paragraph.add_run(part)


def create_word(data):
    """
    Generate Word document from lesson plan or assessment data
    
    Args:
        data (dict): Dictionary containing:
            - topic or topics: Topic(s) covered
            - grade: Grade level
            - subject: Subject name
            - content: Markdown content
            - timestamp: Generation timestamp
    
    Returns:
        bytes: Word document as bytes
    """
    try:
        logger.info("Starting Word document generation...")
        
        doc = Document()
        
        # Set default font
        style = doc.styles['Normal']
        font = style.font
        font.name = 'Calibri'
        font.size = Pt(11)
        
        # Determine if this is a lesson plan or assessment
        is_assessment = 'topics' in data and isinstance(data.get('topics'), list)
        
        # Title
        title_text = "Assessment" if is_assessment else "Lesson Plan"
        title = doc.add_heading(title_text, level=0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        doc.add_paragraph()
        
        # Information Section
        info_title = "Assessment Information" if is_assessment else "Lesson Information"
        info_heading = doc.add_heading(info_title, level=2)
        
        # Add details
        info_para = doc.add_paragraph()
        info_para.add_run(f"Subject: ").bold = True
        info_para.add_run(f"{data['subject']}\n")
        
        info_para.add_run(f"Grade: ").bold = True
        info_para.add_run(f"{data['grade']}\n")
        
        if is_assessment:
            info_para.add_run(f"Topics: ").bold = True
            topics_str = ', '.join(data['topics']) if isinstance(data['topics'], list) else data['topics']
            info_para.add_run(f"{topics_str}\n")
        else:
            info_para.add_run(f"Topic: ").bold = True
            info_para.add_run(f"{data['topic']}\n")
        
        info_para.add_run(f"Generated: ").bold = True
        info_para.add_run(f"{data['timestamp'].strftime('%B %d, %Y at %I:%M %p')}")
        
        # Add separator
        doc.add_paragraph('_' * 80)
        
        # Process content
        content = data['content']
        lines = content.split('\n')
        
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            
            if not line:
                i += 1
                continue
            
            # Handle headers (##)
            if line.startswith('##'):
                header_text = line.replace('##', '').strip()
                heading = doc.add_heading(header_text, level=1)
                heading.runs[0].font.size = Pt(14)
                i += 1
                continue
            
            # Handle subheaders (#)
            if line.startswith('#') and not line.startswith('##'):
                header_text = line.replace('#', '').strip()
                heading = doc.add_heading(header_text, level=2)
                heading.runs[0].font.size = Pt(12)
                i += 1
                continue
            
            # Handle bullet points
            if line.startswith('- ') or line.startswith('* '):
                bullet_text = line[2:].strip()
                para = doc.add_paragraph(style='List Bullet')
                process_markdown_to_word(para, bullet_text)
                i += 1
                continue
            
            # Handle numbered lists
            if re.match(r'^\d+\.', line):
                match = re.match(r'^(\d+)\.\s*(.+)', line)
                if match:
                    number, text = match.groups()
                    para = doc.add_paragraph()
                    num_run = para.add_run(f"{number}. ")
                    num_run.bold = True
                    process_markdown_to_word(para, text)
                    i += 1
                    continue
            
            # Handle multiple choice options (A, B, C, D)
            if re.match(r'^[A-D][\.\)]\s+', line):
                match = re.match(r'^([A-D][\.\)])\s+(.+)', line)
                if match:
                    option_letter, option_text = match.groups()
                    para = doc.add_paragraph()
                    para.paragraph_format.left_indent = Inches(0.5)
                    opt_run = para.add_run(f"{option_letter} ")
                    opt_run.bold = True
                    process_markdown_to_word(para, option_text)
                    i += 1
                    continue
            
            # Regular paragraph
            para = doc.add_paragraph()
            process_markdown_to_word(para, line)
            
            i += 1
        
        # Add footer
        doc.add_paragraph()
        footer = doc.add_paragraph()
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer_run = footer.add_run("Powered by TeachPal AI - Supporting Nigerian Teachers")
        footer_run.font.size = Pt(9)
        footer_run.font.color.rgb = RGBColor(128, 128, 128)
        footer_run.italic = True
        
        logger.info("Word document generation successful")
        
        # Save to bytes
        doc_bytes = BytesIO()
        doc.save(doc_bytes)
        doc_bytes.seek(0)
        
        return doc_bytes.getvalue()
        
    except Exception as e:
        logger.error(f"Error generating Word document: {str(e)}", exc_info=True)
        raise Exception(f"Word Document Generation Error: {str(e)}")