from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch, cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, HRFlowable, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import pdfplumber

COLLEGE_NAME = "Andhra Loyola Institute of Engineering and Technology"
COLLEGE_LOCATION = "Vijayawada, Andhra Pradesh"
ACCENT_COLOR = colors.HexColor('#4f46e5')
GOLD_COLOR = colors.HexColor('#d97706')
DARK_COLOR = colors.HexColor('#1e1b4b')
LIGHT_PURPLE = colors.HexColor('#ede9fe')


def generate_certificate(output_path, uid, candidate_name, course_name, org_name, institute_logo_path):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm
    )
    elements = []
    styles = getSampleStyleSheet()

    # ── College logo ──
    try:
        logo = Image(institute_logo_path, width=1.2 * inch, height=1.2 * inch)
        logo.hAlign = 'CENTER'
        elements.append(logo)
    except Exception:
        pass

    elements.append(Spacer(1, 10))

    # ── College Name ──
    college_style = ParagraphStyle(
        "CollegeStyle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=16,
        textColor=DARK_COLOR,
        spaceAfter=2,
        alignment=TA_CENTER,
    )
    elements.append(Paragraph(org_name, college_style))

    loc_style = ParagraphStyle(
        "LocStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=6,
        alignment=TA_CENTER,
    )
    elements.append(Paragraph(COLLEGE_LOCATION, loc_style))

    # ── Top border ──
    elements.append(HRFlowable(width="100%", thickness=3, color=ACCENT_COLOR, spaceAfter=10, spaceBefore=4))

    # ── "Certificate of Completion" ──
    cert_title_style = ParagraphStyle(
        "CertTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=28,
        textColor=ACCENT_COLOR,
        spaceAfter=4,
        alignment=TA_CENTER,
    )
    elements.append(Paragraph("Certificate of Completion", cert_title_style))

    sub_style = ParagraphStyle(
        "SubStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=11,
        textColor=colors.HexColor('#475569'),
        spaceAfter=16,
        alignment=TA_CENTER,
    )
    elements.append(Paragraph("This is to proudly certify that", sub_style))

    # ── Candidate Name box ──
    name_style = ParagraphStyle(
        "NameStyle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=26,
        textColor=DARK_COLOR,
        spaceAfter=4,
        alignment=TA_CENTER,
    )
    elements.append(Paragraph(candidate_name, name_style))

    uid_style = ParagraphStyle(
        "UIDStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=10,
        alignment=TA_CENTER,
    )
    elements.append(Paragraph(f"Student UID: <b>{uid}</b>", uid_style))
    elements.append(HRFlowable(width="60%", thickness=1, color=GOLD_COLOR, spaceAfter=10, spaceBefore=4))

    # ── Achievement text ──
    achieve_style = ParagraphStyle(
        "AchieveStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=12,
        textColor=colors.HexColor('#475569'),
        spaceAfter=6,
        alignment=TA_CENTER,
        leading=20,
    )
    elements.append(Paragraph("has successfully completed the course:", achieve_style))

    # ── Course Name ──
    course_style = ParagraphStyle(
        "CourseStyle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=18,
        textColor=ACCENT_COLOR,
        spaceAfter=20,
        alignment=TA_CENTER,
    )
    elements.append(Paragraph(course_name, course_style))

    elements.append(HRFlowable(width="100%", thickness=3, color=ACCENT_COLOR, spaceAfter=14, spaceBefore=4))

    # ── Footer info (blockchain verified badge) ──
    footer_style = ParagraphStyle(
        "FooterStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        textColor=colors.HexColor('#94a3b8'),
        spaceAfter=2,
        alignment=TA_CENTER,
    )
    elements.append(Paragraph(
        "⛓️  This certificate is digitally signed and verified on the Ethereum Blockchain.",
        footer_style
    ))
    elements.append(Paragraph(
        "It is tamper-proof and can be verified at any time using the Certificate Validation System.",
        footer_style
    ))

    doc.build(elements)
    print(f"Certificate generated: {output_path}")


def extract_certificate(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() or ""
        lines = [l.strip() for l in text.splitlines() if l.strip()]

        org_name = lines[0]
        candidate_name = lines[3]
        uid_line = lines[5] if len(lines) > 5 else ""
        uid = uid_line.replace("Student UID:", "").strip()
        course_name = lines[-1]

        return (uid, candidate_name, course_name, org_name)