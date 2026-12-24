"""Makes data/handbook.pdf: a short, fictional employee handbook to test the app with."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.pdfgen import canvas

PAGES = [
    ("Northstar Robotics Employee Handbook", [
        "Welcome to Northstar Robotics. This handbook explains how we work, what you can expect from us, "
        "and what we expect from you. Northstar Robotics is a fictional company, and this handbook is a sample "
        "document made for a tutorial.",
        "If something in this handbook is unclear, ask your manager or write to the People team at people@northstar.example. "
        "We update the handbook every January. This is the 2027 edition.",
        "Our working hours are flexible. Core hours are 10:00 to 15:00 on weekdays, when everyone should be reachable for meetings. "
        "Outside core hours, you choose when you work, as long as your team knows how to reach you.",
    ]),
    ("Time off", [
        "Every full-time employee gets 25 days of paid vacation per calendar year, plus public holidays. "
        "Part-time employees get vacation in proportion to their hours.",
        "Please request vacation in the HR portal at least two weeks before it starts. For one or two days, one week of notice is enough.",
        "You can carry over up to 5 unused vacation days into the next year. Carried-over days must be used by March 31, "
        "or they are lost.",
        "Sick leave is separate from vacation. Tell your manager on the first day you are sick. "
        "If you are sick for more than 3 days in a row, please send a doctor's note to the People team.",
        "New parents get 16 weeks of fully paid parental leave, which can be taken any time in the first year after the birth or adoption.",
    ]),
    ("Remote work", [
        "Most roles at Northstar Robotics can be done remotely. You can work from home as many days as you like, "
        "unless your role needs you in the lab.",
        "You may also work from another country for up to 4 weeks per year. Ask your manager and the People team "
        "at least one month before you travel, because of tax and insurance rules.",
        "Every new employee gets a one-time home office budget of 500 euros, for a desk, a chair, or a monitor. "
        "Keep the receipts and claim the money as an expense.",
        "When you work remotely, use the company VPN for all work, and never work on confidential projects in public places like cafes or trains.",
    ]),
    ("Expenses and travel", [
        "Submit expense claims in the finance app within 30 days of spending the money. Claims older than 90 days are not paid.",
        "Every claim needs a photo of the receipt. For amounts over 100 euros, your manager must approve the claim first.",
        "For work trips, book economy class for flights under 6 hours. For longer flights, you may book premium economy.",
        "The daily meal allowance on work trips is 45 euros within Europe and 60 euros outside Europe. "
        "Alcohol is never paid by the company.",
        "Hotels should cost no more than 150 euros per night, or 220 euros per night in very expensive cities such as London, Zurich or New York.",
    ]),
    ("Equipment and security", [
        "You get a laptop on your first day. Laptops are replaced every 3 years, or sooner if they break.",
        "Your password must be at least 14 characters long, and you must turn on two-factor sign-in for every company account.",
        "If your laptop or phone is lost or stolen, report it to security@northstar.example within one hour, "
        "so the IT team can lock it remotely.",
        "Never install software from unknown sources on a work laptop. If you need a new tool, ask the IT team in the help desk channel.",
        "Visitors to the lab must sign in at reception and wear a visitor badge at all times.",
    ]),
    ("Learning and growth", [
        "Every employee has a learning budget of 1,000 euros per year, for courses, books, or conferences.",
        "You can also use up to 5 working days per year for learning, such as attending a conference or a training course.",
        "Performance reviews happen twice a year, in June and December. Your manager will ask you to write a short self-review first.",
        "Salary reviews happen once a year, in January, based on the December review.",
    ]),
]

def main(path="data/handbook.pdf"):
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(path, pagesize=A4, title="Northstar Robotics Employee Handbook (sample)")
    story = []
    for i, (heading, paras) in enumerate(PAGES):
        story.append(Paragraph(heading, styles["Title"] if i == 0 else styles["Heading1"]))
        story.append(Spacer(1, 12))
        for p in paras:
            story.append(Paragraph(p, styles["BodyText"]))
            story.append(Spacer(1, 8))
        if i < len(PAGES) - 1:
            story.append(PageBreak())
    doc.build(story)
    print("Wrote", path)

def no_text_pdf(path="data/no_text.pdf"):
    """A PDF with a picture-like box and no text, like a scanned page. Used to test errors."""
    c = canvas.Canvas(path, pagesize=A4)
    c.setFillGray(0.85)
    c.rect(72, 300, 450, 400, fill=1)
    c.save()
    print("Wrote", path)


if __name__ == "__main__":
    main()
    no_text_pdf()
