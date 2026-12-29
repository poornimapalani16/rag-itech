"""Creates the fictional sample documents (PDF, DOCX, TXT) in data/."""
from pathlib import Path
from docx import Document
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate

DATA = Path(__file__).parent / "data"
DATA.mkdir(exist_ok=True)
styles = getSampleStyleSheet()

pages = [
    ("Attendance", [
        "Students must have at least 75 percent attendance in each course to sit for the end semester examination.",
        "Students with attendance between 65 and 74 percent may apply for condonation on medical grounds. The application needs a medical certificate and a fee of Rs. 500.",
        "Students below 65 percent attendance are detained and must repeat the course."]),
    ("Examinations and Grading", [
        "Each theory course has 40 marks of internal assessment and 60 marks of end semester examination.",
        "To pass, a student needs at least 45 percent in the end semester examination and 50 percent in total.",
        "A request for revaluation must be submitted within 10 days of the result, with a fee of Rs. 400 per paper."]),
]
story = []
for title, paras in pages:
    story.append(Paragraph(title, styles["Heading1"]))
    story += [Paragraph(p, styles["BodyText"]) for p in paras]
    story.append(PageBreak())
SimpleDocTemplate(str(DATA / "academic_regulations.pdf")).build(story[:-1])

doc = Document()
doc.add_heading("Hostel Rules", 0)
for p in ["Hostel residents must return by 9:30 PM on all days.",
          "Overnight leave needs written approval from the warden at least 24 hours in advance.",
          "Visitors are allowed in the common room on Sundays from 10 AM to 5 PM.",
          "Electric cooking appliances are not permitted in hostel rooms."]:
    doc.add_paragraph(p)
doc.save(DATA / "hostel_rules.docx")

(DATA / "library_and_fees.txt").write_text(
    "Library\nUndergraduate students may borrow 4 books for 14 days. "
    "The late fine is Rs. 5 per book per day. A lost book costs twice its current price.\n\n"
    "Fees\nTuition fees are due by 15 July for the odd semester and 15 December for the even semester. "
    "A late fee of Rs. 100 per day applies, up to a maximum of Rs. 3000.\n", encoding="utf-8")
print("Sample documents written to", DATA)
