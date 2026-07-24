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

# Define NumberedCanvas for Page X of Y footers and clean headers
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
            # Suppress headers/footers on title page
            return
        
        self.saveState()
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#4a5568"))

        # Running Header
        self.drawString(54, 11 * inch - 36, "AI Insurance Claim Fraud Detection System Using Machine Learning")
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


def create_pdf():
    pdf_path = r"c:\Users\yuvra\OneDrive\Work Space\Bank_Customer_Churn_AI_Project\AI_INSURANCE_CLAIM_FRAUD_DETECTION_PROJECT_REPORT.pdf"
    charts_dir = r"c:\Users\yuvra\OneDrive\Work Space\Bank_Customer_Churn_AI_Project\report_charts"

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom Color Palette
    primary = colors.HexColor("#1e3d59")
    secondary = colors.HexColor("#17b978")
    accent = colors.HexColor("#ff6e40")
    dark_text = colors.HexColor("#2d3748")
    bg_light = colors.HexColor("#f8fafc")

    # Custom Typography Styles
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
    story.append(Spacer(1, 20))
    story.append(Paragraph("A PROJECT REPORT ON", ParagraphStyle('ReportOn', fontName='Helvetica-Bold', fontSize=14, alignment=1, textColor=colors.HexColor("#4a5568"))))
    story.append(Spacer(1, 15))
    story.append(Paragraph("AI INSURANCE CLAIM FRAUD DETECTION SYSTEM USING MACHINE LEARNING", title_style))
    story.append(HRFlowable(width="80%", thickness=2, color=primary, spaceAfter=20))
    story.append(Paragraph("Submitted in partial fulfilment of the requirements for the award of the degree of", subtitle_style))
    story.append(Paragraph("<b>BACHELOR OF COMPUTER APPLICATIONS (BCA)</b>", ParagraphStyle('Degree', fontName='Helvetica-Bold', fontSize=14, alignment=1, textColor=primary, spaceAfter=30)))
    
    # Author Table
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
    story.append(Spacer(1, 40))
    story.append(Paragraph("<b>DEPARTMENT OF COMPUTER APPLICATIONS</b><br/>STAREX UNIVERSITY, GURUGRAM, HARYANA<br/>ACADEMIC SESSION: 2025 – 2026", ParagraphStyle('Session', fontName='Helvetica-Bold', fontSize=11, alignment=1, textColor=primary)))
    story.append(PageBreak())

    # ==========================================
    # 2. CERTIFICATE
    # ==========================================
    story.append(Paragraph("CERTIFICATE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=15))
    story.append(Paragraph(
        "This is to certify that the project report entitled <b>“AI Insurance Claim Fraud Detection System Using Machine Learning”</b> is a bonafide record of work carried out by <b>YUVRAJ</b> (Enrollment No.: <b>240207</b>), a student of Bachelor of Computer Applications (BCA), in partial fulfilment of the requirements for the award of the degree of Bachelor of Computer Applications from <b>Starex University, Gurugram</b>, during the academic session 2025 – 2026.", body_style))
    story.append(Paragraph(
        "The project has been carried out under my supervision and guidance. The work presented in this report is original and has not been submitted, in part or in full, for the award of any other degree or diploma of this or any other university.", body_style))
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
        "I, <b>YUVRAJ</b> (Enrollment No.: <b>240207</b>), hereby declare that the project report entitled <b>“AI Insurance Claim Fraud Detection System Using Machine Learning”</b> submitted in partial fulfilment of the requirements for the award of the degree of Bachelor of Computer Applications (BCA) is an original work carried out by me under the guidance of <b>Mrs. Priyanka Pal</b>.", body_style))
    story.append(Paragraph(
        "I further declare that this report has not been submitted previously, in whole or in part, to this or any other institution or university for the award of any degree, diploma, or other similar title. All sources of information used in this report have been duly acknowledged.", body_style))
    story.append(Spacer(1, 50))
    story.append(Paragraph("_______________________________<br/><b>YUVRAJ</b><br/>Enrollment No.: 240207<br/>BCA Final Year Student<br/>Starex University, Gurugram", body_style))
    story.append(PageBreak())

    # ==========================================
    # 4. ACKNOWLEDGEMENT
    # ==========================================
    story.append(Paragraph("ACKNOWLEDGEMENT", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=15))
    story.append(Paragraph(
        "I would like to express my sincere gratitude to my project guide, <b>Mrs. Priyanka Pal</b>, for her invaluable guidance, continuous encouragement, and constructive feedback throughout the course of this project. Her expertise and insights were instrumental in shaping the direction and quality of this work.", body_style))
    story.append(Paragraph(
        "I am also thankful to <b>Mrs. Ritu Malik Siwatch</b>, Head of the Department of Computer Applications, and all faculty members for providing the necessary resources, technical guidance, and a conducive academic environment for the successful completion of this project.", body_style))
    story.append(Paragraph(
        "I extend my heartfelt thanks to my family and friends for their constant support and motivation. Finally, I acknowledge the open-source community and the authors of the datasets, libraries, and tools that made this project possible.", body_style))
    story.append(Spacer(1, 40))
    story.append(Paragraph("<b>YUVRAJ</b><br/>Enrollment No.: 240207", body_style))
    story.append(PageBreak())

    # ==========================================
    # 5. ABSTRACT
    # ==========================================
    story.append(Paragraph("ABSTRACT", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=15))
    story.append(Paragraph(
        "Insurance fraud is a significant financial burden on the insurance industry, resulting in substantial monetary losses and increased premium costs for genuine policyholders every year. Traditional fraud detection methods, which rely on manual investigation and rule-based checks, are time-consuming, expensive, and often ineffective against increasingly sophisticated fraudulent claims. This project presents a data-driven solution to automatically identify potentially fraudulent insurance claims using historical claim records.", body_style))
    story.append(Paragraph(
        "The project uses a real-world insurance claim dataset containing 15,420 records and 33 attributes, including customer demographics, vehicle details, policy information, and accident-related data. The target variable, Fraud Reported, indicates whether a claim is genuine or fraudulent. The dataset was found to be highly imbalanced, with fraudulent claims comprising only 5.99% of total records (923 fraud cases vs 14,497 genuine cases), posing a significant challenge for model development.", body_style))
    story.append(Paragraph(
        "A structured machine learning pipeline was implemented, encompassing data cleaning, encoding of categorical variables using binary, ordinal, and one-hot encoding techniques, feature scaling, and an 80:20 stratified train-test split. Three supervised classification algorithms — Logistic Regression, Random Forest, and XGBoost — were trained and evaluated using accuracy, precision, recall, F1-score, and ROC-AUC metrics. Although Random Forest achieved the highest overall accuracy of 93.87%, it failed to identify most fraudulent claims, achieving a recall of only 3.78%. After a comparative analysis, XGBoost was selected as the final model due to its superior balance between fraud detection capability and overall classification performance, achieving an F1-score of 0.2848 and a ROC-AUC of 0.8392.", body_style))
    story.append(Paragraph(
        "The final trained model was integrated into an interactive web application built using Streamlit, allowing users to input claim details and receive real-time fraud risk predictions. This project demonstrates the practical application of machine learning in automating and improving the efficiency of insurance fraud detection, providing a scalable foundation for real-world deployment.", body_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>Keywords:</b> Insurance Fraud Detection, Machine Learning, Logistic Regression, Random Forest, XGBoost, Streamlit, Classification, Python.", ParagraphStyle('KW', parent=body_style, fontName='Helvetica-Bold')))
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
        ["   1.1 Background", "1"],
        ["   1.2 Insurance Claim Fraud", "2"],
        ["   1.3 Problem Statement", "3"],
        ["   1.4 Objectives", "3"],
        ["   1.5 Scope", "4"],
        ["   1.6 Applications", "4"],
        ["   1.7 Limitations", "4"],
        ["Chapter 2: Literature Review", "5"],
        ["   2.1 Insurance Fraud", "5"],
        ["   2.2 Existing Fraud Detection Methods", "6"],
        ["   2.3 Machine Learning in Fraud Detection", "6"],
        ["   2.4 Research Gap", "7"],
        ["Chapter 3: System Analysis", "8"],
        ["   3.1 Existing System", "8"],
        ["   3.2 Proposed System", "9"],
        ["   3.3 Advantages", "9"],
        ["   3.4 Modules", "10"],
        ["   3.5 Hardware Requirements", "11"],
        ["   3.6 Software Requirements", "11"],
        ["Chapter 4: Dataset Description", "12"],
        ["Chapter 5: Methodology", "16"],
        ["Chapter 6: Model Evaluation", "21"],
        ["Chapter 7: Streamlit Application", "25"],
        ["Chapter 8: Results and Discussion", "28"],
        ["Chapter 9: Conclusion and Future Scope", "31"],
        ["References", "33"],
        ["Appendix", "34"]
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
    
    story.append(Paragraph("1.1 Background", h2_style))
    story.append(Paragraph("The insurance industry plays a vital role in protecting individuals and businesses against financial loss arising from unforeseen events such as accidents, theft, and natural disasters. In return for periodic premium payments, insurance companies compensate policyholders for valid claims. However, this system is vulnerable to exploitation through fraudulent claims, where individuals intentionally submit false, exaggerated, or staged claims to receive unwarranted financial benefits.", body_style))
    story.append(Paragraph("With the growing volume of insurance claims processed every year, manual verification of each claim has become increasingly impractical. Insurance companies require intelligent, automated systems capable of analyzing large volumes of claim data and flagging suspicious claims for further investigation. Machine learning, with its ability to learn patterns from historical data, offers a powerful and scalable solution to this problem.", body_style))

    story.append(Paragraph("1.2 Insurance Claim Fraud", h2_style))
    story.append(Paragraph("Insurance claim fraud refers to any deliberate act of deception carried out to obtain an undeserved payout from an insurance policy. It may involve staged accidents, inflated repair costs, false injury claims, or misrepresentation of facts related to a claim. Fraud can be committed by policyholders, third parties, or even, in some cases, insurance company employees.", body_style))
    story.append(Paragraph("Fraudulent claims lead to significant financial losses for insurance companies, which are ultimately passed on to genuine customers in the form of higher premiums. Detecting such fraud accurately and early is therefore critical not only for the financial health of insurance companies but also for maintaining fairness within the insurance ecosystem.", body_style))

    story.append(Paragraph("1.3 Problem Statement", h2_style))
    story.append(Paragraph("Insurance companies receive a large number of claims on a regular basis, and manually verifying every claim for authenticity is time-consuming, resource-intensive, and prone to human error. Traditional rule-based fraud detection systems are often rigid and fail to adapt to new and evolving fraud patterns. There is a need for an intelligent system that can automatically analyze historical claim data, learn the underlying patterns associated with fraudulent behavior, and predict the likelihood of fraud for new claims with reasonable accuracy.", body_style))
    story.append(Paragraph("This project addresses this problem by developing a machine learning-based system that classifies insurance claims as either genuine or fraudulent, based on customer, vehicle, policy, and accident-related attributes.", body_style))

    story.append(Paragraph("1.4 Objectives", h2_style))
    story.append(Paragraph("• To study and understand the structure and characteristics of insurance claim data.", bullet_style))
    story.append(Paragraph("• To perform exploratory data analysis (EDA) to identify patterns and relationships relevant to fraud detection.", bullet_style))
    story.append(Paragraph("• To preprocess the dataset by handling categorical variables, encoding, and feature scaling.", bullet_style))
    story.append(Paragraph("• To build and train multiple machine learning classification models, namely Logistic Regression, Random Forest, and XGBoost.", bullet_style))
    story.append(Paragraph("• To evaluate and compare the performance of these models using standard classification metrics.", bullet_style))
    story.append(Paragraph("• To select the most suitable model for fraud detection based on a balanced evaluation of performance metrics.", bullet_style))
    story.append(Paragraph("• To deploy the selected model through an interactive Streamlit web application for real-time fraud prediction.", bullet_style))

    story.append(Paragraph("1.5 Scope", h2_style))
    story.append(Paragraph("The scope of this project is limited to the detection of fraudulent automobile insurance claims using a structured, historical dataset. The system focuses on binary classification — determining whether a claim is fraudulent or genuine — based on the available features in the dataset. The project covers the complete machine learning lifecycle, from data preprocessing to model deployment through a web-based interface.", body_style))

    story.append(Paragraph("1.6 Applications", h2_style))
    story.append(Paragraph("• Automated screening of insurance claims to prioritize investigation of high-risk cases.", bullet_style))
    story.append(Paragraph("• Reduction of manual workload for insurance claim investigators.", bullet_style))
    story.append(Paragraph("• Early detection of suspicious claims, minimizing financial losses for insurance companies.", bullet_style))
    story.append(Paragraph("• Support for decision-making in claim settlement processes.", bullet_style))

    story.append(Paragraph("1.7 Limitations", h2_style))
    story.append(Paragraph("• The dataset used is historical and may not reflect the most recent fraud patterns.", bullet_style))
    story.append(Paragraph("• The dataset is highly imbalanced, with fraudulent claims representing only 5.99% of total records.", bullet_style))
    story.append(Paragraph("• Model predictions are probabilistic and should be used to assist, not replace, human judgment.", bullet_style))
    story.append(PageBreak())

    # ==========================================
    # CHAPTER 2: LITERATURE REVIEW
    # ==========================================
    story.append(Paragraph("CHAPTER 2: LITERATURE REVIEW", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("2.1 Insurance Fraud", h2_style))
    story.append(Paragraph("Insurance fraud has been extensively studied in academic and industry research due to its substantial economic impact. Studies indicate that fraudulent claims account for a significant percentage of total claims paid annually across various insurance sectors, including automobile, health, and property insurance. Fraud can broadly be categorized into hard fraud, which involves deliberately staged or fabricated incidents, and soft fraud, which involves the exaggeration of otherwise legitimate claims.", body_style))
    
    story.append(Paragraph("2.2 Existing Fraud Detection Methods", h2_style))
    story.append(Paragraph("Historically, insurance fraud detection has relied on manual investigation by claims adjusters, supported by rule-based expert systems. These systems flag claims based on predefined conditions, such as unusually high claim amounts, frequent claims from the same policyholder, or inconsistencies in reported information. While rule-based systems are simple to implement and interpret, they are limited by their inability to adapt to new fraud patterns and their tendency to generate a high number of false positives or false negatives.", body_style))

    story.append(Paragraph("2.3 Machine Learning in Fraud Detection", h2_style))
    story.append(Paragraph("With the growth of data availability and computational power, machine learning has emerged as a preferred approach for fraud detection across multiple industries. Supervised learning algorithms such as Logistic Regression, Decision Trees, Random Forest, Support Vector Machines, and Gradient Boosting methods have been widely applied to classify transactions or claims as fraudulent or genuine.", body_style))

    story.append(Paragraph("2.4 Research Gap", h2_style))
    story.append(Paragraph("While significant research exists on the application of machine learning to fraud detection, many studies emphasize overall accuracy as the primary evaluation metric. This approach can be misleading in highly imbalanced datasets, such as insurance fraud data, where a model can achieve high accuracy simply by predicting the majority class for nearly all instances while failing to detect actual fraud cases. This project addresses this gap by adopting a multi-metric evaluation approach.", body_style))
    story.append(PageBreak())

    # ==========================================
    # CHAPTER 3: SYSTEM ANALYSIS
    # ==========================================
    story.append(Paragraph("CHAPTER 3: SYSTEM ANALYSIS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("3.1 Existing System", h2_style))
    story.append(Paragraph("In most traditional insurance environments, claim verification is performed manually by claims adjusters who review documentation, accident reports, and policyholder history to assess legitimacy.", body_style))

    story.append(Paragraph("3.2 Proposed System", h2_style))
    story.append(Paragraph("The proposed system introduces a machine learning-based fraud detection pipeline that automatically analyzes historical insurance claim data to learn patterns associated with fraudulent behavior. The system preprocesses raw claim data, trains multiple classification models, evaluates their performance, and deploys the best-performing model through an interactive web interface built using Streamlit.", body_style))

    story.append(Paragraph("3.5 Hardware Requirements", h2_style))
    hw_data = [
        ["Component", "Minimum Requirement"],
        ["Processor", "Intel Core i3 (or equivalent) and above"],
        ["RAM", "4 GB (8 GB recommended)"],
        ["Hard Disk", "500 MB free space"],
        ["Display", "Standard monitor with 1366 x 768 resolution or higher"]
    ]
    t_hw = Table(hw_data, colWidths=[200, 280])
    t_hw.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light])
    ]))
    story.append(t_hw)
    story.append(Spacer(1, 10))

    story.append(Paragraph("3.6 Software Requirements", h2_style))
    sw_data = [
        ["Component", "Specification"],
        ["Operating System", "Windows 10 / 11, Linux, or macOS"],
        ["Programming Language", "Python 3.x"],
        ["Development Environment", "Visual Studio Code"],
        ["Frontend Framework", "Streamlit"],
        ["Machine Learning Libraries", "scikit-learn, XGBoost"]
    ]
    t_sw = Table(sw_data, colWidths=[200, 280])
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
    story.append(Paragraph("CHAPTER 4: DATASET DESCRIPTION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("4.1 Dataset Overview", h2_style))
    story.append(Paragraph("The dataset contains 15,420 historical automobile insurance claim records with 33 columns (32 features and 1 target variable). After One-Hot Encoding nominal attributes, the feature matrix consists of 91 columns.", body_style))

    story.append(Paragraph("4.9 Class Distribution", h2_style))
    dist_data = [
        ["Class Label", "Outcome Category", "Number of Records", "Percentage (%)"],
        ["0", "Genuine Claim", "14,497", "94.01%"],
        ["1", "Fraudulent Claim", "923", "5.99%"],
        ["Total", "All Claim Records", "15,420", "100.00%"]
    ]
    t_dist = Table(dist_data, colWidths=[90, 150, 120, 120])
    t_dist.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-2), [colors.white, bg_light]),
        ('FONTNAME', (0,-1), (-1,-1), 'Helvetica-Bold')
    ]))
    story.append(t_dist)
    story.append(Spacer(1, 15))

    # Embed Chart 1 & 2
    img1_path = os.path.join(charts_dir, "class_distribution.png")
    if os.path.exists(img1_path):
        story.append(Image(img1_path, width=6.5*inch, height=2.7*inch))
        story.append(Paragraph("<b>Figure 4.1:</b> Target Class Imbalance Breakdown (Pie Chart & Bar Chart)", caption_style))

    img2_path = os.path.join(charts_dir, "age_distribution.png")
    if os.path.exists(img2_path):
        story.append(Image(img2_path, width=6.2*inch, height=3.0*inch))
        story.append(Paragraph("<b>Figure 4.2:</b> Policyholder Age Density Distribution by Fraud Outcome", caption_style))

    img3_path = os.path.join(charts_dir, "fault_vs_fraud.png")
    if os.path.exists(img3_path):
        story.append(Image(img3_path, width=5.5*inch, height=3.0*inch))
        story.append(Paragraph("<b>Figure 4.3:</b> Fraud Distribution vs Fault Determination", caption_style))

    story.append(PageBreak())

    # ==========================================
    # CHAPTER 5: METHODOLOGY
    # ==========================================
    story.append(Paragraph("CHAPTER 5: METHODOLOGY", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("5.1 Data Pipeline Engineering", h2_style))
    story.append(Paragraph("The methodology follows a systematic data processing lifecycle including data loading, cleaning, encoding, scaling, train-test splitting, model training, and performance evaluation.", body_style))

    story.append(Paragraph("5.4 Encoding & Preprocessing Techniques", h2_style))
    story.append(Paragraph("• <b>Binary Encoding:</b> Applied to 2-category attributes (AccidentArea, Sex, Fault, PoliceReportFiled, WitnessPresent, AgentType).", bullet_style))
    story.append(Paragraph("• <b>Ordinal Encoding:</b> Preserved natural ordering for features like VehiclePrice, AgeOfVehicle, AgeOfPolicyHolder, and PastNumberOfClaims.", bullet_style))
    story.append(Paragraph("• <b>One-Hot Encoding:</b> Expanded nominal features (Make, Month, DayOfWeek, PolicyType, BasePolicy) resulting in 91 input columns.", bullet_style))

    story.append(Paragraph("5.6 Stratified Train-Test Split", h2_style))
    story.append(Paragraph("The dataset was split using an 80:20 ratio with stratified sampling, yielding 12,336 records for training and 3,084 records for held-out evaluation.", body_style))
    story.append(PageBreak())

    # ==========================================
    # CHAPTER 6: MODEL EVALUATION
    # ==========================================
    story.append(Paragraph("CHAPTER 6: MODEL EVALUATION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("6.2 Model Performance Comparison", h2_style))

    eval_data = [
        ["Model Name", "Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"],
        ["Logistic Regression", "64.33%", "0.1313", "0.8811", "0.2286", "0.7982"],
        ["Random Forest", "93.87%", "0.3889", "0.0378", "0.0690", "0.8386"],
        ["XGBoost (Final Model)", "84.70%", "0.1979", "0.5081", "0.2848", "0.8392"]
    ]
    t_eval = Table(eval_data, colWidths=[150, 65, 65, 65, 65, 65])
    t_eval.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light]),
        ('FONTNAME', (0,3), (-1,3), 'Helvetica-Bold')
    ]))
    story.append(t_eval)
    story.append(Spacer(1, 15))

    img4_path = os.path.join(charts_dir, "confusion_matrices_comparison.png")
    if os.path.exists(img4_path):
        story.append(Image(img4_path, width=6.5*inch, height=2.5*inch))
        story.append(Paragraph("<b>Figure 6.1:</b> Confusion Matrices Comparison across Models", caption_style))

    img5_path = os.path.join(charts_dir, "model_comparison_bar.png")
    if os.path.exists(img5_path):
        story.append(Image(img5_path, width=6.2*inch, height=3.0*inch))
        story.append(Paragraph("<b>Figure 6.2:</b> Comparative Metrics Benchmarking Chart (%)", caption_style))

    img6_path = os.path.join(charts_dir, "roc_curves.png")
    if os.path.exists(img6_path):
        story.append(Image(img6_path, width=5.5*inch, height=3.8*inch))
        story.append(Paragraph("<b>Figure 6.3:</b> Receiver Operating Characteristic (ROC) Curves Comparison", caption_style))

    img7_path = os.path.join(charts_dir, "feature_importance_xgb.png")
    if os.path.exists(img7_path):
        story.append(Image(img7_path, width=6.0*inch, height=3.5*inch))
        story.append(Paragraph("<b>Figure 6.4:</b> Top 15 Feature Importances - XGBoost Model", caption_style))

    story.append(PageBreak())

    # ==========================================
    # CHAPTER 7: STREAMLIT APPLICATION
    # ==========================================
    story.append(Paragraph("CHAPTER 7: STREAMLIT APPLICATION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("7.1 Application Overview & User Workflow", h2_style))
    story.append(Paragraph("To make the fraud prediction model operational, an interactive Streamlit web app was built. The portal deserializes the saved XGBoost model (`insurance_fraud_xgboost_model.pkl`) and column mapping (`feature_columns.pkl`) to render real-time fraud risk scores upon user input.", body_style))

    img8_path = os.path.join(charts_dir, "streamlit_ui_mockup.png")
    if os.path.exists(img8_path):
        story.append(Image(img8_path, width=6.5*inch, height=3.8*inch))
        story.append(Paragraph("<b>Figure 7.1:</b> Interactive Streamlit Web Portal Interface & Dashboard Layout", caption_style))

    story.append(PageBreak())

    # ==========================================
    # CHAPTER 8 & 9: RESULTS, DISCUSSION & CONCLUSION
    # ==========================================
    story.append(Paragraph("CHAPTER 8: RESULTS AND DISCUSSION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("The experimental results demonstrate that relying solely on accuracy in imbalanced datasets leads to flawed model selection. Random Forest achieved 93.87% accuracy but detected only 7 out of 185 fraud cases (3.78% recall). XGBoost provided the optimal balance with an F1-score of 0.2848 and ROC-AUC of 0.8392, correctly identifying 94 fraud cases with manageable false positives.", body_style))

    story.append(Paragraph("CHAPTER 9: CONCLUSION AND FUTURE SCOPE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("<b>9.1 Conclusion:</b> This project successfully developed an end-to-end Machine Learning pipeline for automobile insurance claim fraud detection. Through empirical comparison, XGBoost proved to be the most viable algorithm, offering actionable risk predictions deployed via Streamlit.", body_style))
    story.append(Paragraph("<b>9.2 Future Scope:</b> Hyperparameter grid optimization, SMOTE resampling, computer vision analysis on claim photos, and SHAP explainability integration.", body_style))

    story.append(Spacer(1, 15))
    story.append(Paragraph("REFERENCES", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    ref_list = [
        "Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. KDD '16, 785–794.",
        "Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5–32.",
        "Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. JMLR, 12, 2825–2830.",
        "Streamlit Inc. (2024). Streamlit framework documentation. https://docs.streamlit.io"
    ]
    for ref in ref_list:
        story.append(Paragraph(f"• {ref}", bullet_style))

    story.append(PageBreak())

    # ==========================================
    # APPENDIX
    # ==========================================
    story.append(Paragraph("APPENDIX", h1_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceAfter=12))
    story.append(Paragraph("<b>A.1 Folder Structure:</b>", h2_style))
    story.append(Paragraph("<font face='Courier'>insurance-fraud-detection/<br/>├── data/fraud_oracle.csv<br/>├── notebooks/Insurance_Fraud_Detection.ipynb<br/>├── models/insurance_fraud_xgboost_model.pkl<br/>├── app/streamlit_app.py<br/>└── requirements.txt</font>", body_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    print("PDF project report successfully created at:", pdf_path)

if __name__ == "__main__":
    create_pdf()
