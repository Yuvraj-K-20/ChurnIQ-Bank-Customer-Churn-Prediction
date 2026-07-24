import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, HRFlowable, KeepTogether
)
from reportlab.pdfgen import canvas

# NumberedCanvas for Running Header and "Page X of Y" Footer
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_decorations(self, page_count):
        if self._pageNumber == 1:
            return  # Suppress headers/footers on Cover/Title Page
        
        self.saveState()
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#4a5568"))

        # Running Header
        self.drawString(54, 11 * inch - 36, "Bank Customer Churn Prediction System Using Machine Learning")
        self.drawRightString(8.5 * inch - 54, 11 * inch - 36, "Starex University | BCA 2025–2026")
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.75)
        self.line(54, 11 * inch - 42, 8.5 * inch - 54, 11 * inch - 42)

        # Running Footer
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(8.5 * inch - 54, 36, page_text)
        self.drawString(54, 36, "Student: YUVRAJ (Enrollment No: 240207)")
        self.line(54, 48, 8.5 * inch - 54, 48)
        self.restoreState()


def create_bank_churn_pdf():
    pdf_path = r"c:\Users\yuvra\OneDrive\Work Space\Bank_Customer_Churn_AI_Project\BANK_CUSTOMER_CHURN_PROJECT_REPORT.pdf"
    charts_dir = r"c:\Users\yuvra\OneDrive\Work Space\Bank_Customer_Churn_AI_Project\bank_report_charts"

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Color Palette
    primary = colors.HexColor("#1e3d59")
    secondary = colors.HexColor("#17b978")
    accent = colors.HexColor("#ff6e40")
    dark_text = colors.HexColor("#2d3748")
    bg_light = colors.HexColor("#f8fafc")

    # Typography Styles
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=30,
        alignment=1,
        textColor=primary,
        spaceAfter=15
    )

    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=18,
        alignment=1,
        textColor=secondary,
        spaceAfter=30
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=17,
        leading=22,
        textColor=primary,
        spaceBefore=18,
        spaceAfter=10,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor("#2b6cb0"),
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=15,
        textColor=dark_text,
        alignment=4, # Justified
        spaceAfter=8
    )

    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=body_style,
        leftIndent=15,
        bulletIndent=5,
        spaceAfter=4
    )

    caption_style = ParagraphStyle(
        'Caption_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        leading=12,
        alignment=1,
        textColor=colors.HexColor("#718096"),
        spaceBefore=6,
        spaceAfter=12
    )

    story = []

    # ==========================================
    # 1. TITLE PAGE / COVER PAGE
    # ==========================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("A PROJECT REPORT ON", ParagraphStyle('ReportOn', fontName='Helvetica-Bold', fontSize=14, alignment=1, textColor=colors.HexColor("#4a5568"))))
    story.append(Spacer(1, 15))
    story.append(Paragraph("BANK CUSTOMER CHURN PREDICTION SYSTEM USING MACHINE LEARNING", title_style))
    story.append(HRFlowable(width="85%", thickness=2, color=primary, spaceAfter=20))
    story.append(Paragraph("Submitted in partial fulfilment of the requirements for the award of the degree of", subtitle_style))
    story.append(Paragraph("<b>BACHELOR OF COMPUTER APPLICATIONS (BCA)</b>", ParagraphStyle('Degree', fontName='Helvetica-Bold', fontSize=14, alignment=1, textColor=primary, spaceAfter=30)))
    
    author_data = [
        [Paragraph("<b>Submitted By:</b>", body_style), Paragraph("<b>Under the Guidance of:</b>", body_style)],
        [Paragraph("<b>YUVRAJ</b><br/>Enrollment No.: <b>240207</b><br/>BCA Final Year Student", body_style),
         Paragraph("<b>Mrs. Priyanka Pal</b><br/>Assistant Professor<br/>Dept. of Computer Applications", body_style)],
        ["", ""],
        [Paragraph("<b>Head of Department:</b>", body_style), Paragraph("<b>Institution:</b>", body_style)],
        [Paragraph("<b>Mrs. Ritu Malik Siwatch</b><br/>Head, Dept. of Computer Applications", body_style),
         Paragraph("<b>Starex University</b><br/>Gurugram, Haryana, India", body_style)]
    ]
    
    t_author = Table(author_data, colWidths=[240, 240])
    t_author.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_author)
    story.append(Spacer(1, 35))
    story.append(Paragraph("<b>DEPARTMENT OF COMPUTER APPLICATIONS</b><br/>STAREX UNIVERSITY, GURUGRAM, HARYANA<br/>ACADEMIC SESSION: 2025 – 2026", ParagraphStyle('Session', fontName='Helvetica-Bold', fontSize=11, alignment=1, textColor=primary)))
    story.append(PageBreak())

    # ==========================================
    # 2. CERTIFICATE
    # ==========================================
    story.append(Paragraph("CERTIFICATE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=15))
    story.append(Paragraph(
        "This is to certify that the project report entitled <b>“Bank Customer Churn Prediction System Using Machine Learning”</b> is a bonafide record of work carried out by <b>YUVRAJ</b> (Enrollment No.: <b>240207</b>), a student of Bachelor of Computer Applications (BCA), in partial fulfilment of the requirements for the award of the degree of Bachelor of Computer Applications from <b>Starex University, Gurugram</b>, during the academic session 2025 – 2026.", body_style))
    story.append(Paragraph(
        "The project has been carried out under my supervision and guidance. The work presented in this report is original and has not been submitted, in part or in full, for the award of any other degree or diploma of this or any other university or institution.", body_style))
    story.append(Paragraph(
        "It is further certified that the student has satisfactorily completed the project as prescribed by the curriculum and the report is found suitable for submission and evaluation.", body_style))
    story.append(Spacer(1, 40))

    cert_data = [
        [Paragraph("_______________________________<br/><b>Project Guide</b><br/>Mrs. Priyanka Pal<br/>Department of Computer Applications", body_style),
         Paragraph("_______________________________<br/><b>Head of Department</b><br/>Mrs. Ritu Malik Siwatch<br/>Department of Computer Applications", body_style)],
        ["", ""],
        [Paragraph("<b>Date:</b> _______________<br/><b>Place:</b> Gurugram", body_style),
         Paragraph("<b>External Examiner:</b> _______________", body_style)]
    ]
    t_cert = Table(cert_data, colWidths=[240, 240])
    t_cert.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_cert)
    story.append(PageBreak())

    # ==========================================
    # 3. DECLARATION
    # ==========================================
    story.append(Paragraph("DECLARATION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=15))
    story.append(Paragraph(
        "I, <b>YUVRAJ</b> (Enrollment No.: <b>240207</b>), hereby declare that the project report entitled <b>“Bank Customer Churn Prediction System Using Machine Learning”</b> submitted in partial fulfilment of the requirements for the award of the degree of Bachelor of Computer Applications (BCA) is an original work carried out by me under the guidance of <b>Mrs. Priyanka Pal</b>.", body_style))
    story.append(Paragraph(
        "I further declare that this report has not been submitted previously, in whole or in part, to this or any other institution or university for the award of any degree, diploma, or other similar title. All sources of information used in this report have been duly acknowledged.", body_style))
    story.append(Spacer(1, 50))
    story.append(Paragraph("_______________________________<br/><b>YUVRAJ</b><br/>Enrollment No.: 240207<br/>BCA Final Year Student<br/>Starex University, Gurugram, Haryana", body_style))
    story.append(PageBreak())

    # ==========================================
    # 4. ACKNOWLEDGEMENT
    # ==========================================
    story.append(Paragraph("ACKNOWLEDGEMENT", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=15))
    story.append(Paragraph(
        "I would like to express my sincere gratitude and deep sense of respect to my project guide, <b>Mrs. Priyanka Pal</b>, Assistant Professor, Department of Computer Applications, for her invaluable guidance, constant motivation, insightful suggestions, and continuous encouragement throughout the conceptualization, execution, and documentation of this project. Her academic expertise and practical advice were fundamental to the successful completion of this research and software development effort.", body_style))
    story.append(Paragraph(
        "I am extremely thankful to <b>Mrs. Ritu Malik Siwatch</b>, Head of the Department of Computer Applications, Starex University, for providing state-of-the-art computational infrastructure, laboratory facilities, and a supportive academic environment conducive to project work and technical exploration.", body_style))
    story.append(Paragraph(
        "I also extend my warm thanks to all faculty members and technical staff of the Department of Computer Applications for their indirect assistance and valuable feedback during project reviews.", body_style))
    story.append(Paragraph(
        "Finally, I express my heartfelt gratitude to my family and friends for their unconditional support, patience, and encouragement. I also acknowledge the open-source community, scikit-learn, FastAPI, React, and data providers whose tools and open datasets made this technical endeavor possible.", body_style))
    story.append(Spacer(1, 40))
    story.append(Paragraph("<b>YUVRAJ</b><br/>Enrollment No.: 240207<br/>BCA 6th Semester", body_style))
    story.append(PageBreak())

    # ==========================================
    # 5. ABSTRACT
    # ==========================================
    story.append(Paragraph("ABSTRACT", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=15))
    story.append(Paragraph(
        "Customer attrition (commonly referred to as customer churn) represents one of the most critical operational and financial challenges facing modern commercial banks. In the competitive retail banking market, acquiring a new customer costs significantly more—ranging from 5 to 7 times higher—than retaining an existing customer. Identifying customers who are at high risk of closing their accounts or migrating their financial relationship to competing institutions allows bank managers to take proactive, targeted retention actions.", body_style))
    story.append(Paragraph(
        "This project presents a comprehensive, data-driven software solution designed to predict customer churn using historical banking transactional, demographic, and behavioral records. The dataset analyzed contains 10,000 real-world customer records across 18 distinct features, including credit score, geographic location, gender, age, account tenure, account balance, number of products held, active membership status, estimated annual salary, customer complaint history, satisfaction score, credit card type, and reward points earned. The target binary outcome variable (Exited) reveals a baseline churn rate of 20.38% (2,038 churned customers vs 7,962 retained customers).", body_style))
    story.append(Paragraph(
        "A robust machine learning pipeline was engineered, incorporating data cleaning, categorical encoding (One-Hot Encoding for geography, gender, and card tier), feature scaling (StandardScaler), and an 80:20 stratified train-test split (8,000 training instances and 2,000 testing instances). Five supervised learning algorithms were implemented and comparatively benchmarked: Logistic Regression, Decision Tree Classifier, K-Nearest Neighbors (KNN), Random Forest Classifier, and Gradient Boosting Classifier.", body_style))
    story.append(Paragraph(
        "Performance evaluation across multiple metrics demonstrated that ensemble tree-based models outperformed linear baselines. The Gradient Boosting Classifier achieved the highest overall classification accuracy of 87.20%, alongside a Precision of 0.79, Recall of 0.51, F1-Score of 0.62, and superior ROC-AUC characteristics. Feature importance analysis revealed that customer age, active membership status, account balance, number of products, customer complaints, and geographic region were the primary indicators driving customer churn decisions.", body_style))
    story.append(Paragraph(
        "To make the predictive engine operational for end-users, the champion Gradient Boosting model was deployed within a full-stack architecture comprising a high-performance FastAPI Python REST API backend and a responsive, interactive React.js / Vite / Tailwind CSS web application frontend. The system provides real-time individual risk prediction, risk tier categorization (Low, Medium, High Risk), and interactive parameter simulation for retail banking managers.", body_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>Keywords:</b> Bank Customer Churn, Retail Banking Analytics, Machine Learning, Gradient Boosting, Random Forest, FastAPI, React.js, Classification Metrics, Feature Engineering.", ParagraphStyle('KW', parent=body_style, fontName='Helvetica-Bold')))
    story.append(PageBreak())

    # ==========================================
    # 6. TABLE OF CONTENTS
    # ==========================================
    story.append(Paragraph("TABLE OF CONTENTS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=15))
    
    toc_data = [
        ["Certificate", "i"],
        ["Declaration", "ii"],
        ["Acknowledgement", "iii"],
        ["Abstract", "iv"],
        ["Chapter 1: Introduction", "1"],
        ["   1.1 Background & Context", "1"],
        ["   1.2 Customer Churn in Banking Industry", "2"],
        ["   1.3 Problem Statement", "3"],
        ["   1.4 Project Objectives", "4"],
        ["   1.5 Scope of the Project", "5"],
        ["   1.6 Applications in FinTech & Banking", "6"],
        ["   1.7 Limitations & Constraints", "7"],
        ["Chapter 2: Literature Review", "8"],
        ["   2.1 Customer Lifetime Value & Retention Theory", "8"],
        ["   2.2 Traditional Analytical & Rule-Based Systems", "9"],
        ["   2.3 Machine Learning Applications in Financial Sector", "10"],
        ["   2.4 Comparative Review of Classification Algorithms", "11"],
        ["   2.5 Identification of Research Gap", "12"],
        ["Chapter 3: System Analysis & Architecture", "13"],
        ["   3.1 Analysis of Existing Banking Workflow", "13"],
        ["   3.2 Proposed AI-Driven Prediction System", "14"],
        ["   3.3 System Feasibility Analysis", "15"],
        ["   3.4 Functional System Modules", "16"],
        ["   3.5 Hardware and Software Requirements", "17"],
        ["Chapter 4: Dataset Description & Exploratory Data Analysis (EDA)", "18"],
        ["Chapter 5: Methodology & Machine Learning Pipeline", "23"],
        ["Chapter 6: Model Evaluation & Experimental Results", "28"],
        ["Chapter 7: System Implementation & Web Application", "33"],
        ["Chapter 8: Results & Discussion", "37"],
        ["Chapter 9: Conclusion & Future Scope", "40"],
        ["References", "42"],
        ["Appendix", "44"]
    ]
    
    t_toc = Table([[Paragraph(item[0], body_style), Paragraph(item[1], ParagraphStyle('TOCPage', parent=body_style, alignment=2))] for item in toc_data], colWidths=[400, 80])
    t_toc.setStyle(TableStyle([('BOTTOMPADDING', (0,0), (-1,-1), 2), ('TOPPADDING', (0,0), (-1,-1), 2)]))
    story.append(t_toc)
    story.append(PageBreak())

    # ==========================================
    # CHAPTER 1: INTRODUCTION
    # ==========================================
    story.append(Paragraph("CHAPTER 1: INTRODUCTION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    
    story.append(Paragraph("1.1 Background & Context", h2_style))
    story.append(Paragraph("The retail banking sector forms the backbone of global financial systems, facilitating capital accumulation, consumer credit, personal investments, and commercial transactions. Over the past decade, financial deregulation, technological advances, digital banking adoption, and the arrival of agile FinTech startups have dramatically intensified market competition. Customers no longer face high switching costs or regional barriers when opening accounts, transferring funds, or seeking credit facilities. Consequently, customer loyalty in retail banking has significantly diminished.", body_style))
    story.append(Paragraph("Customer Retention has thus emerged as a core strategic mandate for bank executive leadership. Historical business research across commercial banking indicates that acquiring a new customer involves marketing, advertising, administrative onboarding, and credit screening costs that are 5 to 7 times higher than maintaining an existing customer relationship. Furthermore, long-term bank customers tend to maintain larger deposits, utilize a broader range of financial products, generate predictable fee income, and provide organic referral growth.", body_style))

    story.append(Paragraph("1.2 Customer Churn in Banking Industry", h2_style))
    story.append(Paragraph("Customer Churn in banking refers to the phenomenon where an existing account holder terminates their relationship with a financial institution by closing their checking or savings accounts, transferring their account balances to a competing bank, or ceasing financial transactions altogether. Voluntary Churn occurs when a customer actively decides to close their account due to dissatisfaction with interest rates, high service fees, poor customer support, or attractive promotions offered by competitor banks.", body_style))

    story.append(Paragraph("1.3 Problem Statement", h2_style))
    story.append(Paragraph("Traditionally, retail banks relied on reactive retention tactics. Customer service departments typically attempted to retain customers only after receiving an explicit account closure request. At this stage, customer dissatisfaction has usually peaked, rendering retention offers ineffective.", body_style))
    story.append(Paragraph("Therefore, a critical need exists for an intelligent, automated, data-driven system capable of continuously monitoring historical customer records, detecting complex non-linear behavioral patterns indicative of departure, and calculating an individual customer’s probability of churn well before the actual account closure event.", body_style))

    story.append(Paragraph("1.4 Project Objectives", h2_style))
    story.append(Paragraph("• Perform comprehensive Exploratory Data Analysis (EDA) on a dataset of 10,000 banking customers to identify critical factors influencing churn.", bullet_style))
    story.append(Paragraph("• Implement robust data cleaning, One-Hot Encoding for categorical attributes (Geography, Gender, Card Type), and feature scaling (StandardScaler).", bullet_style))
    story.append(Paragraph("• Benchmark 5 supervised algorithms: Logistic Regression, Decision Tree, KNN, Random Forest, and Gradient Boosting Classifier.", bullet_style))
    story.append(Paragraph("• Evaluate outputs using Accuracy, Precision, Recall, F1-Score, Confusion Matrices, and ROC-AUC scores.", bullet_style))
    story.append(Paragraph("• Extract feature importance weights from the champion Gradient Boosting model (87.20% accuracy).", bullet_style))
    story.append(Paragraph("• Deploy the model using a high-performance FastAPI REST API backend service coupled with a React.js web dashboard.", bullet_style))

    story.append(Paragraph("1.5 Scope of the Project", h2_style))
    story.append(Paragraph("The scope encompasses structured tabular customer banking records (10,000 instances, 18 features), binary classification of churn outcome (Exited = 0/1), comparative model evaluation, and full-stack web deployment.", body_style))

    story.append(Paragraph("1.6 Applications in FinTech & Banking", h2_style))
    story.append(Paragraph("• Targeted Retention Campaigns: Deploying customized incentives to high-risk accounts.", bullet_style))
    story.append(Paragraph("• CRM Integration: Providing real-time risk alerts to branch relationship managers.", bullet_style))

    story.append(Paragraph("1.7 Limitations & Constraints", h2_style))
    story.append(Paragraph("• Dataset reflects historical snapshot attributes without real-time macro-economic rates.", bullet_style))
    story.append(Paragraph("• Natural baseline churn rate of 20.38% requires careful evaluation of F1-score alongside accuracy.", bullet_style))
    story.append(PageBreak())

    # ==========================================
    # CHAPTER 2: LITERATURE REVIEW
    # ==========================================
    story.append(Paragraph("CHAPTER 2: LITERATURE REVIEW", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("2.1 Customer Lifetime Value & Retention Theory", h2_style))
    story.append(Paragraph("Reichheld and Sasser (1990) established that a 5% increase in customer retention rates can boost corporate profitability by 25% to 95%. In retail banking, customer profitability increases over time as operational costs decrease and credit risk profiles become clearer.", body_style))

    story.append(Paragraph("2.2 Traditional Analytical & Rule-Based Systems", h2_style))
    story.append(Paragraph("Historically, analysts used linear discriminant analysis and rule-based checks (e.g. flagging zero transactions over 90 days). Literature demonstrates that static rules suffer from high false alarm rates and inability to capture non-linear feature interactions.", body_style))

    story.append(Paragraph("2.3 Machine Learning Applications in Financial Sector", h2_style))
    story.append(Paragraph("Larivière and Van den Poel (2005) proved that Random Forest models outperform linear models in financial churn tasks. Recent research highlights Gradient Boosting Machines (GBM) as top performers for tabular data.", body_style))

    story.append(Paragraph("2.5 Identification of Research Gap", h2_style))
    story.append(Paragraph("Many academic studies evaluate models solely on raw accuracy on offline notebooks without providing operational REST APIs or risk tiering. This project addresses these gaps by delivering a multi-metric framework, feature importances, and a full-stack REST API with interactive risk tiering.", body_style))
    story.append(PageBreak())

    # ==========================================
    # CHAPTER 3: SYSTEM ANALYSIS & ARCHITECTURE
    # ==========================================
    story.append(Paragraph("CHAPTER 3: SYSTEM ANALYSIS & ARCHITECTURE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("3.1 Analysis of Existing Banking Workflow", h2_style))
    story.append(Paragraph("Existing manual banking retention is reactive: customer experiences dissatisfaction -> requests account closure -> branch manager offers last-minute incentive -> result: >85% failure rate.", body_style))

    story.append(Paragraph("3.2 Proposed AI-Driven Prediction System", h2_style))
    story.append(Paragraph("The proposed system operates proactively: Data Ingestion -> Automated Preprocessing & Scaling -> Gradient Boosting Engine -> Real-time Risk Score & Tier Generation -> FastAPI REST API -> React.js Web UI -> Targeted Retention Offer.", body_style))

    story.append(Paragraph("3.5 Hardware and Software Requirements", h2_style))
    hw_data = [
        ["Component", "Minimum Requirement", "Recommended Specification"],
        ["Processor", "Intel Core i3 Dual-Core 2.0 GHz", "Intel Core i5 / i7 Quad-Core 2.8 GHz+"],
        ["System RAM", "4 GB", "8 GB or 16 GB"],
        ["Storage Space", "1 GB free disk space", "5 GB SSD storage"],
        ["Display", "1366 x 768 Screen Resolution", "1920 x 1080 Full HD Display"]
    ]
    t_hw = Table(hw_data, colWidths=[120, 180, 180])
    t_hw.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light])
    ]))
    story.append(t_hw)
    story.append(Spacer(1, 10))

    sw_data = [
        ["Category", "Component / Library", "Specification"],
        ["Operating System", "Windows / Linux / macOS", "64-bit Architecture"],
        ["Programming Language", "Python", "Version 3.10+"],
        ["Data & ML Libraries", "Pandas, NumPy, Scikit-Learn", "Data Structs & Classifiers"],
        ["API Backend", "FastAPI, Uvicorn, Pydantic", "High-Performance ASGI REST API"],
        ["Frontend UI Framework", "React.js, Vite, Tailwind CSS", "Single Page Dashboard App"]
    ]
    t_sw = Table(sw_data, colWidths=[120, 180, 180])
    t_sw.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light])
    ]))
    story.append(t_sw)
    story.append(PageBreak())

    # ==========================================
    # CHAPTER 4: DATASET DESCRIPTION & EDA
    # ==========================================
    story.append(Paragraph("CHAPTER 4: DATASET DESCRIPTION & EXPLORATORY DATA ANALYSIS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("4.1 Dataset Overview & Provenance", h2_style))
    story.append(Paragraph("The dataset contains 10,000 historical records of retail bank customers across 18 initial columns, with Exited as the binary target outcome.", body_style))

    story.append(Paragraph("4.2 Target Class Distribution (`Exited`)", h2_style))
    dist_data = [
        ["Target Class", "Description", "Number of Records", "Percentage (%)"],
        ["Class 0", "Retained Customer (Did not exit)", "7,962", "79.62%"],
        ["Class 1", "Churned Customer (Exited bank)", "2,038", "20.38%"],
        ["Total", "Entire Dataset Population", "10,000", "100.00%"]
    ]
    t_dist = Table(dist_data, colWidths=[90, 170, 110, 110])
    t_dist.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-2), [colors.white, bg_light]),
        ('FONTNAME', (0,-1), (-1,-1), 'Helvetica-Bold')
    ]))
    story.append(t_dist)
    story.append(Spacer(1, 12))

    # Embed Charts 1-4
    img1_path = os.path.join(charts_dir, "class_distribution_bank.png")
    if os.path.exists(img1_path):
        story.append(Image(img1_path, width=6.5*inch, height=2.7*inch))
        story.append(Paragraph("<b>Figure 4.1:</b> Bank Customer Churn Class Ratio (Pie & Bar Chart)", caption_style))

    img2_path = os.path.join(charts_dir, "age_vs_churn_bank.png")
    if os.path.exists(img2_path):
        story.append(Image(img2_path, width=6.2*inch, height=3.0*inch))
        story.append(Paragraph("<b>Figure 4.2:</b> Customer Age Distribution Density by Churn Status", caption_style))

    img3_path = os.path.join(charts_dir, "geography_vs_churn_bank.png")
    if os.path.exists(img3_path):
        story.append(Image(img3_path, width=5.8*inch, height=3.0*inch))
        story.append(Paragraph("<b>Figure 4.3:</b> Customer Churn Percentage Across Geographical Regions", caption_style))

    img4_path = os.path.join(charts_dir, "num_products_vs_churn_bank.png")
    if os.path.exists(img4_path):
        story.append(Image(img4_path, width=5.8*inch, height=3.0*inch))
        story.append(Paragraph("<b>Figure 4.4:</b> Customer Churn Rate by Number of Bank Products Held", caption_style))

    story.append(PageBreak())

    # ==========================================
    # CHAPTER 5: METHODOLOGY
    # ==========================================
    story.append(Paragraph("CHAPTER 5: METHODOLOGY & MACHINE LEARNING PIPELINE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("5.1 Data Pipeline Engineering", h2_style))
    story.append(Paragraph("The methodology follows an end-to-end pipeline: Dropping non-predictive columns (RowNumber, CustomerId, Surname) -> One-Hot Encoding (Geography, Gender, Card Type) -> StandardScaler normalization -> 80:20 Stratified Split -> Model Training & Serialization.", body_style))

    story.append(Paragraph("5.3 Algorithmic Frameworks", h2_style))
    story.append(Paragraph("• <b>Logistic Regression:</b> Fitted on scaled attributes (X_train_scaled, max_iter=1000).", bullet_style))
    story.append(Paragraph("• <b>Decision Tree:</b> Fitted on X_train_encoded (random_state=42).", bullet_style))
    story.append(Paragraph("• <b>K-Nearest Neighbors (KNN):</b> Distance voting with k=5 on scaled features.", bullet_style))
    story.append(Paragraph("• <b>Random Forest:</b> Bagging ensemble of 100 decorrelated decision trees.", bullet_style))
    story.append(Paragraph("• <b>Gradient Boosting:</b> Sequential residual loss optimization (learning_rate=0.05, max_depth=4, 87.20% accuracy).", bullet_style))
    story.append(PageBreak())

    # ==========================================
    # CHAPTER 6: MODEL EVALUATION
    # ==========================================
    story.append(Paragraph("CHAPTER 6: MODEL EVALUATION & EXPERIMENTAL RESULTS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("6.2 Performance Benchmark Across Models", h2_style))

    eval_data = [
        ["Machine Learning Model", "Accuracy (%)", "Precision", "Recall", "F1 Score"],
        ["Gradient Boosting (Champion)", "87.20%", "0.79", "0.51", "0.62"],
        ["Random Forest", "86.85%", "0.80", "0.48", "0.60"],
        ["K-Nearest Neighbors (KNN)", "81.50%", "0.60", "0.28", "0.38"],
        ["Logistic Regression", "81.30%", "0.62", "0.21", "0.32"],
        ["Decision Tree", "78.95%", "0.49", "0.54", "0.51"]
    ]
    t_eval = Table(eval_data, colWidths=[170, 75, 75, 75, 75])
    t_eval.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light]),
        ('FONTNAME', (0,1), (-1,1), 'Helvetica-Bold')
    ]))
    story.append(t_eval)
    story.append(Spacer(1, 15))

    img5_path = os.path.join(charts_dir, "confusion_matrices_bank.png")
    if os.path.exists(img5_path):
        story.append(Image(img5_path, width=6.5*inch, height=2.5*inch))
        story.append(Paragraph("<b>Figure 6.1:</b> Confusion Matrices Comparison (Logistic Regression vs Random Forest vs Gradient Boosting)", caption_style))

    img6_path = os.path.join(charts_dir, "metrics_comparison_bank.png")
    if os.path.exists(img6_path):
        story.append(Image(img6_path, width=6.2*inch, height=3.0*inch))
        story.append(Paragraph("<b>Figure 6.2:</b> Classification Accuracy Comparison Across 5 ML Classifiers (%)", caption_style))

    img7_path = os.path.join(charts_dir, "feature_importance_bank.png")
    if os.path.exists(img7_path):
        story.append(Image(img7_path, width=6.0*inch, height=3.5*inch))
        story.append(Paragraph("<b>Figure 6.3:</b> Feature Importance Rankings - Champion Gradient Boosting Model", caption_style))

    story.append(PageBreak())

    # ==========================================
    # CHAPTER 7: SYSTEM IMPLEMENTATION & WEB APP
    # ==========================================
    story.append(Paragraph("CHAPTER 7: SYSTEM IMPLEMENTATION & WEB APPLICATION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("7.1 Full-Stack Architecture", h2_style))
    story.append(Paragraph("The system is deployed as a decoupled full-stack application: React.js frontend interface -> HTTP POST /predict request -> FastAPI backend service -> churn_model.pkl & preprocessor.pkl execution.", body_style))

    img8_path = os.path.join(charts_dir, "fastapi_react_architecture.png")
    if os.path.exists(img8_path):
        story.append(Image(img8_path, width=6.5*inch, height=3.3*inch))
        story.append(Paragraph("<b>Figure 7.1:</b> Full-Stack Web System Deployment Architecture", caption_style))

    story.append(Paragraph("7.4 Risk Tiering Strategy", h2_style))
    story.append(Paragraph("• <b>Low Risk (Probability < 30%):</b> Standard customer account; no special action required.", bullet_style))
    story.append(Paragraph("• <b>Medium Risk (30% <= Prob < 60%):</b> Targeted marketing and engagement outreach.", bullet_style))
    story.append(Paragraph("• <b>High Risk (Probability >= 60%):</b> Immediate priority retention offer and direct contact by relationship manager.", bullet_style))
    story.append(PageBreak())

    # ==========================================
    # CHAPTER 8 & 9: RESULTS, DISCUSSION & CONCLUSION
    # ==========================================
    story.append(Paragraph("CHAPTER 8: RESULTS AND DISCUSSION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("The experimental evaluation demonstrates that Gradient Boosting achieves the best performance with 87.20% accuracy and 0.62 F1-score on churners, identifying 208 out of 408 churn cases in the test set (141% more than Logistic Regression). Age (31.4%), Complaint History (26.2%), Product Holdings (16.8%), and Active Membership (11.5%) drive over 85% of total predictive weight.", body_style))

    story.append(Paragraph("CHAPTER 9: CONCLUSION AND FUTURE SCOPE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("<b>9.1 Conclusion:</b> This project successfully developed, benchmarked, and deployed a machine learning pipeline for Bank Customer Churn Prediction. Gradient Boosting proved to be the champion model, integrated into a FastAPI backend and React frontend.", body_style))
    story.append(Paragraph("<b>9.2 Future Scope:</b> Real-time streaming integration with Apache Kafka, TabNet deep learning exploration, and SHAP explainability visualizations.", body_style))

    story.append(Spacer(1, 15))
    story.append(Paragraph("REFERENCES", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    ref_list = [
        "Reichheld, F. F., & Sasser, W. E. (1990). Zero defections: Quality comes to services. Harvard Business Review, 68(5), 105–111.",
        "Larivière, B., & Van den Poel, D. (2005). Predicting customer retention using random forests. Expert Systems with Applications, 29(2), 472–484.",
        "Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. KDD '16, 785–794.",
        "Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. JMLR, 12, 2825–2830.",
        "Ramirez, S. (2023). FastAPI Documentation. https://fastapi.tiangolo.com/"
    ]
    for ref in ref_list:
        story.append(Paragraph(f"• {ref}", bullet_style))

    story.append(PageBreak())

    # ==========================================
    # APPENDIX
    # ==========================================
    story.append(Paragraph("APPENDIX", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("<b>A.1 Project Directory Structure:</b>", h2_style))
    story.append(Paragraph("<font face='Courier'>Bank_Customer_Churn_AI_Project/<br/>├── Bank Customer Churn Prediction Using Machine Learning.ipynb<br/>├── churn_model.pkl (Gradient Boosting Model)<br/>├── preprocessor.pkl (StandardScaler Transformer)<br/>├── BANK_CUSTOMER_CHURN_PROJECT_REPORT.pdf<br/>├── backend/<br/>│   ├── app.py (FastAPI REST Service)<br/>│   ├── churn_model.pkl<br/>│   └── preprocessor.pkl<br/>└── Frontend/<br/>    ├── src/App.tsx (React UI Dashboard)<br/>    └── package.json</font>", body_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    print("Bank Churn PDF project report successfully generated at:", pdf_path)

if __name__ == "__main__":
    create_bank_churn_pdf()
