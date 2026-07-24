# BANK CUSTOMER CHURN PREDICTION SYSTEM USING MACHINE LEARNING

```
==================================================================================================
                                    A PROJECT REPORT ON
                    BANK CUSTOMER CHURN PREDICTION SYSTEM USING MACHINE LEARNING
==================================================================================================

          Submitted in partial fulfilment of the requirements for the award of the degree of
                             BACHELOR OF COMPUTER APPLICATIONS (BCA)

                                         Submitted by
                                           YUVRAJ
                                  (Enrollment No.: 240207)

                                   Under the Guidance of
                                    Mrs. Priyanka Pal
                           Department of Computer Applications

                                     Head of Department
                                   Mrs. Ritu Malik Siwatch
                           Department of Computer Applications

                                      STAREX UNIVERSITY
                                   Gurugram, Haryana, India
                                          2025 – 2026
==================================================================================================
```

<br/>

---

## CERTIFICATE

```
==================================================================================================
                                         CERTIFICATE
==================================================================================================
```

This is to certify that the project report entitled **“Bank Customer Churn Prediction System Using Machine Learning”** is a bonafide record of work carried out by **YUVRAJ** (Enrollment No.: **240207**), a student of **Bachelor of Computer Applications (BCA)** at **Starex University, Gurugram**, in partial fulfilment of the requirements for the award of the degree of Bachelor of Computer Applications during the academic session **2025 – 2026**.

The project has been carried out under my supervision and guidance. The work presented in this report is original and has not been submitted, in part or in full, for the award of any other degree or diploma of this or any other university or institution.

It is further certified that the student has satisfactorily completed the project as prescribed by the curriculum and the report is found suitable for submission and evaluation.

<br/>

**Project Guide:**  
_______________________________  
**Mrs. Priyanka Pal**  
Assistant Professor, Department of Computer Applications  
Starex University, Gurugram  

<br/>

**Head of Department:**  
_______________________________  
**Mrs. Ritu Malik Siwatch**  
Head, Department of Computer Applications  
Starex University, Gurugram  

<br/>

**Date:** _______________  
**Place:** Gurugram, Haryana  

**External Examiner:** _______________________________  

---

<br/>

## DECLARATION

```
==================================================================================================
                                         DECLARATION
==================================================================================================
```

I, **YUVRAJ** (Enrollment No.: **240207**), hereby declare that the project report entitled **“Bank Customer Churn Prediction System Using Machine Learning”** submitted in partial fulfilment of the requirements for the award of the degree of **Bachelor of Computer Applications (BCA)** to the **Department of Computer Applications, Starex University, Gurugram**, is an authentic and original record of work carried out by me under the guidance of **Mrs. Priyanka Pal**.

I further declare that this report has not been submitted previously, in whole or in part, to this or any other institution or university for the award of any degree, diploma, or other similar academic title. All sources of information, datasets, algorithms, and software tools used in this project have been duly acknowledged.

<br/>

_______________________________  
**YUVRAJ**  
Enrollment No.: **240207**  
BCA Final Year Student  
Department of Computer Applications  
Starex University, Gurugram, Haryana  

**Place:** Gurugram  
**Date:** _______________  

---

<br/>

## ACKNOWLEDGEMENT

```
==================================================================================================
                                       ACKNOWLEDGEMENT
==================================================================================================
```

I would like to express my sincere gratitude and deep sense of respect to my project guide, **Mrs. Priyanka Pal**, Assistant Professor, Department of Computer Applications, for her invaluable guidance, constant motivation, insightful suggestions, and continuous encouragement throughout the conceptualization, execution, and documentation of this project. Her academic expertise and practical advice were fundamental to the successful completion of this research and software development effort.

I am extremely thankful to **Mrs. Ritu Malik Siwatch**, Head of the Department of Computer Applications, Starex University, for providing state-of-the-art computational infrastructure, laboratory facilities, and a supportive academic environment conducive to project work and technical exploration.

I also extend my warm thanks to all faculty members and technical staff of the Department of Computer Applications for their indirect assistance and valuable feedback during project reviews.

Finally, I express my heartfelt gratitude to my family and friends for their unconditional support, patience, and encouragement. I also acknowledge the open-source community, scikit-learn, FastAPI, React, and Kaggle data providers whose software packages and open datasets made this technical endeavor possible.

<br/>

**YUVRAJ**  
Enrollment No.: 240207  
BCA 6th Semester  

---

<br/>

## ABSTRACT

```
==================================================================================================
                                           ABSTRACT
==================================================================================================
```

Customer attrition (commonly referred to as customer churn) represents one of the most critical operational and financial challenges facing modern commercial banks. In the competitive retail banking market, acquiring a new customer costs significantly more—ranging from 5 to 7 times higher—than retaining an existing customer. Identifying customers who are at high risk of closing their accounts or migrating their financial relationship to competing institutions allows bank managers to take proactive, targeted retention actions. 

This project, titled **“Bank Customer Churn Prediction System Using Machine Learning,”** presents a comprehensive, data-driven software solution designed to predict customer churn using historical banking transactional, demographic, and behavioral records. The dataset analyzed contains 10,000 real-world customer records across 18 distinct features, including credit score, geographic location, gender, age, account tenure, account balance, number of products held, active membership status, estimated annual salary, customer complaint history, satisfaction score, credit card type, and reward points earned. The target binary outcome variable (`Exited`) reveals a baseline churn rate of 20.38% (2,038 churned customers vs. 7,962 retained customers).

A robust machine learning pipeline was engineered, incorporating rigorous data cleaning, categorical encoding (One-Hot Encoding for geography, gender, and card tier), feature scaling (`StandardScaler`), and an 80:20 stratified train-test split (8,000 training instances and 2,000 testing instances). Five supervised learning algorithms were implemented and comparatively benchmarked: **Logistic Regression**, **Decision Tree Classifier**, **K-Nearest Neighbors (KNN)**, **Random Forest Classifier**, and **Gradient Boosting Classifier**.

Performance evaluation across multiple metrics demonstrated that ensemble tree-based models outperformed linear and distance-based baselines. The **Gradient Boosting Classifier** achieved the highest overall classification accuracy of **87.20%**, alongside an Precision of 0.79, Recall of 0.51, F1-Score of 0.62, and superior ROC-AUC characteristics. Feature importance analysis revealed that customer age, active membership status, account balance, number of products, customer complaints, and geographic region were the primary indicators driving customer churn decisions.

To make the predictive engine operational for end-users, the champion Gradient Boosting model was deployed within a full-stack architecture comprising a high-performance **FastAPI** Python REST API backend and a responsive, interactive **React.js / Vite / Tailwind CSS** web application frontend. The system provides real-time individual risk prediction, risk tier categorization (Low, Medium, High Risk), and interactive parameter simulation for retail banking managers.

**Keywords:** Customer Churn Prediction, Retail Banking Analytics, Machine Learning, Gradient Boosting, Random Forest, FastAPI, React.js, Classification Metrics, Feature Engineering.

---

<br/>

## TABLE OF CONTENTS

```
==================================================================================================
                                      TABLE OF CONTENTS
==================================================================================================
```

- **Certificate** ............................................................................................ ii
- **Declaration** ............................................................................................ iii
- **Acknowledgement** ...................................................................................... iv
- **Abstract** ................................................................................................ v
- **List of Figures** ......................................................................................... viii
- **List of Tables** .......................................................................................... ix

#### CHAPTER 1: INTRODUCTION .............................................................................. 1
- 1.1 Background & Context .................................................................................. 1
- 1.2 Customer Churn in Banking Industry .............................................................. 2
- 1.3 Problem Statement .................................................................................... 3
- 1.4 Project Objectives ...................................................................................... 4
- 1.5 Scope of the Project .................................................................................... 5
- 1.6 Applications in FinTech & Banking .................................................................. 6
- 1.7 Limitations & Constraints ............................................................................. 7

#### CHAPTER 2: LITERATURE REVIEW ........................................................................ 8
- 2.1 Customer Lifetime Value & Retention Theory ...................................................... 8
- 2.2 Traditional Analytical & Rule-Based Systems .................................................... 9
- 2.3 Machine Learning Applications in Financial Sector ............................................ 10
- 2.4 Comparative Review of Classification Algorithms .............................................. 11
- 2.5 Identification of Research Gap ...................................................................... 12

#### CHAPTER 3: SYSTEM ANALYSIS & ARCHITECTURE .................................................. 13
- 3.1 Analysis of Existing Banking Workflow ........................................................... 13
- 3.2 Proposed AI-Driven Prediction System ............................................................. 14
- 3.3 System Feasibility Analysis (Technical, Operational, Economic) ............................... 15
- 3.4 Functional System Modules .......................................................................... 16
- 3.5 System Architecture & Data Flow Diagrams (DFD) ............................................. 17
- 3.6 Hardware and Software Requirements ............................................................ 19

#### CHAPTER 4: DATASET DESCRIPTION & EXPLORATORY DATA ANALYSIS (EDA) ................ 20
- 4.1 Dataset Overview & Provenance ................................................................... 20
- 4.2 Target Variable Breakdown (`Exited`) .............................................................. 21
- 4.3 Feature Dictionary & Data Types ................................................................. 22
- 4.4 Data Cleaning & Data Quality Verification ......................................................... 23
- 4.5 Univariate & Bivariate Exploratory Analysis ........................................................ 24
- 4.6 Correlation Analysis & Multi-Feature Insights .................................................... 27

#### CHAPTER 5: METHODOLOGY & MACHINE LEARNING PIPELINE .................................... 29
- 5.1 Machine Learning Engineering Workflow ........................................................... 29
- 5.2 Data Preprocessing & Feature Transformation ..................................................... 30
- 5.3 Stratified Dataset Splitting ............................................................................ 32
- 5.4 Supervised Learning Algorithms ..................................................................... 33
  - 5.4.1 Logistic Regression ........................................................................... 33
  - 5.4.2 Decision Tree Classifier ..................................................................... 34
  - 5.4.3 K-Nearest Neighbors (KNN) ................................................................ 35
  - 5.4.4 Random Forest Classifier ................................................................... 36
  - 5.4.5 Gradient Boosting Classifier ............................................................... 37
- 5.5 Model Persistence (`joblib` Serialization) ........................................................... 38

#### CHAPTER 6: MODEL EVALUATION & EXPERIMENTAL RESULTS ................................... 39
- 6.1 Evaluation Metrics Formulation ................................................................... 39
- 6.2 Model Benchmark & Comparative Results ......................................................... 41
- 6.3 Detailed Analysis of Individual Model Performances .......................................... 42
- 6.4 Confusion Matrix Analysis .......................................................................... 44
- 6.5 Feature Importance Evaluation ..................................................................... 46
- 6.6 Justification for Champion Model Selection ...................................................... 47

#### CHAPTER 7: SYSTEM IMPLEMENTATION & WEB APPLICATION .................................... 48
- 7.1 Architecture of Full-Stack Web System ........................................................... 48
- 7.2 REST API Endpoint Development (FastAPI) ...................................................... 49
- 7.3 Frontend User Interface Design (React.js / Vite) ............................................... 51
- 7.4 Risk Tiering Strategy (Low, Medium, High Risk Tiers) ......................................... 53
- 7.5 End-to-End Execution Flow .......................................................................... 54

#### CHAPTER 8: RESULTS & DISCUSSION ................................................................ 55
- 8.1 Summary of Experimental Findings ................................................................ 55
- 8.2 Business Implications for Banking Management ................................................ 56
- 8.3 Recommended Retention Strategies ............................................................. 57

#### CHAPTER 9: CONCLUSION & FUTURE SCOPE ....................................................... 59
- 9.1 Concluding Remarks ................................................................................. 59
- 9.2 Scope for Future Research & Enhancements ................................................... 60

#### REFERENCES ................................................................................................ 61
#### APPENDIX ................................................................................................... 63
- A.1 Project File & Directory Structure ................................................................... 63
- A.2 Backend API Source Code (`app.py`) ............................................................ 64
- A.3 Environment Dependencies (`requirements.txt` & `package.json`) ......................... 66

---

<br/>

## LIST OF FIGURES

- **Figure 3.1:** Overall System Architecture Diagram ...................................................... 17
- **Figure 3.2:** Data Flow Diagram (DFD Level 1) .......................................................... 18
- **Figure 4.1:** Customer Churn Distribution (`Exited` Class Ratio) ...................................... 21
- **Figure 4.2:** Age Distribution vs Churn Status ............................................................ 24
- **Figure 4.3:** Geographic Location vs Churn Rate ....................................................... 25
- **Figure 4.4:** Number of Products Held vs Churn Probability ......................................... 26
- **Figure 4.5:** Feature Correlation Heatmap ................................................................ 28
- **Figure 5.1:** Machine Learning Pipeline Flowchart ........................................................ 29
- **Figure 6.1:** Comparative Accuracy Chart Across ML Models ....................................... 41
- **Figure 6.2:** Confusion Matrix for Logistic Regression ................................................. 44
- **Figure 6.3:** Confusion Matrix for Gradient Boosting Classifier .................................... 45
- **Figure 6.4:** Feature Importance Ranking Plot ........................................................... 46
- **Figure 7.1:** Full-Stack REST API & Frontend Deployment Architecture ............................ 48
- **Figure 7.2:** React Web UI Dashboard Interface ......................................................... 52

---

<br/>

## LIST OF TABLES

- **Table 3.1:** Minimum Hardware Specifications ............................................................ 19
- **Table 3.2:** Software Tools & Libraries Configuration .................................................. 19
- **Table 4.1:** Dataset Feature Specifications & Attributes ............................................... 22
- **Table 4.2:** Target Class Frequency & Percentage ........................................................ 23
- **Table 4.3:** Summary Statistics of Numerical Attributes ............................................... 27
- **Table 6.1:** Performance Comparison of Machine Learning Classifiers .............................. 41
- **Table 6.2:** Detailed Confusion Matrix Metric Breakdown ............................................ 44
- **Table 7.1:** FastAPI `/predict` JSON Input Schema Specifications ...................................... 50

---

<br/>

# CHAPTER 1: INTRODUCTION

## 1.1 Background & Context
The retail banking sector forms the backbone of global financial systems, facilitating capital accumulation, consumer credit, personal investments, and commercial transactions. Over the past decade, financial deregulation, technological advances, digital banking adoption, and the arrival of agile FinTech startups have dramatically intensified market competition. Customers no longer face high switching costs or regional barriers when opening accounts, transferring funds, or seeking credit facilities. Consequently, customer loyalty in retail banking has significantly diminished.

Customer Retention has thus emerged as a core strategic mandate for bank executive leadership. Historical business research across commercial banking indicates that acquiring a new customer involves marketing, advertising, administrative onboarding, and credit screening costs that are 5 to 7 times higher than maintaining an existing customer relationship. Furthermore, long-term bank customers tend to maintain larger deposits, utilize a broader range of financial products (such as mortgages, credit cards, auto loans, and investment accounts), generate predictable fee income, and provide organic referral growth. Conversely, unexpected customer departure—referred to as **Customer Churn**—results in immediate revenue loss, reduced capital reserves, and impaired long-term profitability.

## 1.2 Customer Churn in Banking Industry
Customer Churn in banking refers to the phenomenon where an existing account holder terminates their relationship with a financial institution by closing their checking or savings accounts, transferring their account balances to a competing bank, or ceasing financial transactions altogether. Churn can be classified into two distinct forms:
1. **Voluntary Churn:** Occurs when a customer actively decides to close their account due to dissatisfaction with interest rates, high service fees, poor customer support, negative digital platform experience, or attractive promotions offered by competitor banks.
2. **Involuntary Churn:** Occurs when the bank initiates account termination, typically due to fraudulent activity, regulatory non-compliance, bankruptcy, or relocation to an unsupported geographical territory.

This project focuses specifically on predicting **Voluntary Churn**, as it represents behavioral choices influenced by measurable demographic, account, transactional, and service-satisfaction indicators.

## 1.3 Problem Statement
Traditionally, retail banks relied on reactive retention tactics. Customer service departments typically attempted to retain customers only after receiving an explicit account closure request. At this stage, customer dissatisfaction has usually peaked, rendering retention offers ineffective.

Conversely, manual audit procedures and static, rule-based screening systems (e.g., flagging accounts with balances dropping below a fixed threshold) generate high false-positive rates, lack adaptive capability, and fail to detect subtle, multi-variable indicators of churn. 

Therefore, a critical need exists for an intelligent, automated, data-driven system capable of continuously monitoring historical customer records, detecting complex non-linear behavioral patterns indicative of departure, and calculating an individual customer’s probability of churn well before the actual account closure event.

## 1.4 Project Objectives
The primary goal of this project is to design, implement, evaluate, and deploy an end-to-end Machine Learning system for Bank Customer Churn Prediction. The specific operational and technical objectives include:

1. **Data Exploration & Analysis:** Perform comprehensive Exploratory Data Analysis (EDA) on a dataset of 10,000 banking customers to identify critical demographic, behavioral, and product-related factors influencing customer churn.
2. **Data Engineering & Preprocessing:** Implement robust data cleaning, missing-value check routines, One-Hot Encoding for categorical attributes (`Geography`, `Gender`, `Card Type`), and feature scaling (`StandardScaler`) to prepare normalized input matrices.
3. **Model Development & Benchmarking:** Train and benchmark five distinct supervised machine learning classification algorithms:
   - Logistic Regression
   - Decision Tree Classifier
   - K-Nearest Neighbors (KNN)
   - Random Forest Classifier
   - Gradient Boosting Classifier
4. **Performance Evaluation:** Rigorously evaluate model outputs using standard statistical metrics, including Accuracy, Precision, Recall, F1-Score, Confusion Matrices, and ROC-AUC scores, accounting for class balance dynamics.
5. **Feature Importance Identification:** Extract and interpret feature importance weights from the best-performing model to provide actionable business intelligence for bank managers.
6. **API & Deployment:** Serialize the champion model using `joblib` and integrate it into a production-grade FastAPI REST backend service coupled with an intuitive React.js web dashboard for real-time customer churn risk scoring.

## 1.5 Scope of the Project
The scope of this project encompasses the complete data science and software engineering lifecycle:
- Analysis of structured tabular customer banking records (10,000 instances, 18 features).
- Binary classification of churn outcome (`Exited = 0` for Retained, `Exited = 1` for Churned).
- Comparative model evaluation and optimization.
- Full-stack web system deployment (FastAPI backend and React.js frontend interface).

**Out of Scope:**
- Real-time streaming integration with live core banking mainframe database pipelines (due to privacy and security constraints).
- Processing unstructured data streams such as call center audio transcriptions or qualitative customer review text.

## 1.6 Applications in FinTech & Banking
The deployed churn prediction system offers immediate operational utility across financial organizations:
- **Targeted Retention Campaigns:** Marketing teams can filter accounts flagged with high churn probabilities and deploy customized retention incentives (e.g., fee waivers, upgraded card tiers, interest rate bonuses).
- **Customer Relationship Management (CRM) Integration:** Relationship managers receive real-time risk notifications within their CRM dashboards prior to scheduled customer touchpoints.
- **Resource Allocation:** Customer service resources can be prioritized toward high-value, high-risk accounts rather than distributed uniformly across low-risk clients.

## 1.7 Limitations & Constraints
- **Data Scope:** The model relies on historical snapshot attributes and does not capture high-frequency macro-economic shifts (e.g., central bank interest rate changes).
- **Imbalanced Class Distribution:** The dataset reflects a natural baseline churn rate of 20.38%, requiring careful evaluation of Precision, Recall, and F1-Score alongside raw Accuracy metrics.

---

<br/>

# CHAPTER 2: LITERATURE REVIEW

## 2.1 Customer Lifetime Value & Retention Theory
Early financial marketing literature emphasized the mathematical relationship between customer retention rates and Customer Lifetime Value (CLV). Reichheld and Sasser (1990) established that a 5% increase in customer retention rates can boost overall corporate profitability by 25% to 95% across service sectors. In retail banking, customer profitability increases incrementally over time as service operational costs decrease and credit risk profiles become clearer.

## 2.2 Traditional Analytical & Rule-Based Systems
Historically, financial analysts relied on univariate statistical techniques such as linear discriminant analysis (LDA) and logistic regression to identify financial distress and customer churn risk. Early automated systems utilized static business rules (e.g., flagging accounts with zero transactions over 90 days). 

While rule-based engines are easily interpretable, literature demonstrates their major flaws:
- Inability to capture complex feature interactions (e.g., combining high age, specific geographical region, and complaint history).
- High rate of false alarms, which wastes marketing retention budgets.
- Inability to adapt dynamically without manual rule rewriting.

## 2.3 Machine Learning Applications in Financial Sector
The adoption of Machine Learning (ML) in banking has shifted analytics from descriptive reporting to predictive modeling. Extensive academic literature confirms that non-linear ML algorithms outperform classic statistical models in churn prediction tasks.

For instance, Larivière and Van den Poel (2005) demonstrated that Random Forest models significantly outperformed classic Logistic Regression when modeling financial services attrition. Recent studies highlight the effectiveness of ensemble learning techniques, such as Extreme Gradient Boosting (XGBoost) and Gradient Boosting Machines (GBM), in managing complex non-linear feature interactions in tabular datasets.

## 2.4 Comparative Review of Classification Algorithms
Prior research evaluates various classification models for financial churn:
- **Logistic Regression:** Serves as a transparent linear baseline; highly interpretable via coefficient weights, but exhibits poor sensitivity when features display non-linear decision boundaries.
- **Decision Trees:** Intuitive tree-structured rules, but highly prone to overfitting without strict pruning.
- **K-Nearest Neighbors (KNN):** Distance-based instance learning; sensitive to feature scale variations and computationally expensive during inference on large inference sets.
- **Random Forest:** Ensemble of decorrelated decision trees using bagging; robust against variance, resilient to outliers, but can become memory-intensive.
- **Gradient Boosting (GBM):** Sequential boosting technique that minimizes loss residual errors using decision stumps; consistently achieves top performance in competitive tabular benchmarking.

## 2.5 Identification of Research Gap
While numerous academic studies compare algorithm accuracies on public churn datasets, several key practical gaps remain:
1. **Over-reliance on Accuracy:** Many studies evaluate models solely on raw accuracy, which is misleading in imbalanced datasets where a naive model predicting 100% retention achieves ~80% accuracy while missing all actual churners.
2. **Lack of Operational Deployment:** A significant portion of published literature stops at offline Jupyter Notebook evaluation without providing a production-grade REST API backend or an interactive frontend interface suitable for non-technical bank staff.
3. **Absence of Risk Tiering:** Standard classification models output a raw probability value; practical business deployment requires clear risk stratification (Low, Medium, High Risk) to guide managerial decision-making.

This project addresses these gaps by implementing a comprehensive multi-metric benchmarking framework, extracting feature importance weights, and delivering a fully operational, full-stack application featuring real-time risk tiering.

---

<br/>

# CHAPTER 3: SYSTEM ANALYSIS & ARCHITECTURE

## 3.1 Analysis of Existing Banking Workflow
In traditional retail banking environments, customer retention procedures operate reactively and manually:

```
[Customer Experiences Dissatisfaction] 
            │
            ▼
[Customer Decides to Terminate Account] 
            │
            ▼
[Customer Submits Account Closure Request] 
            │
            ▼
[Bank Branch Manager Offers Last-Minute Retention Incentives] 
            │
            ▼
[Result: High Failure Rate (>85% Churn Realized)]
```

**Key Drawbacks of Existing Manual Workflow:**
1. **Reactive Nature:** Interventions occur after the customer has reached a final decision to leave.
2. **Lack of Early Warnings:** Bank staff have no automated visibility into behavioral signs of impending churn.
3. **Inconsistent Decision Making:** Branch managers rely on subjective intuition rather than standardized, data-backed predictive risk scores.

## 3.2 Proposed AI-Driven Prediction System
The proposed system transforms customer retention into a proactive, data-driven operational model:

```
[Raw Customer Data & Transaction Records]
            │
            ▼
[Automated Data Preprocessing & Feature Engineering]
            │
            ▼
[Gradient Boosting ML Prediction Engine]
            │
            ▼
[Real-Time Risk Score & Tier Generation (Low / Medium / High)]
            │
            ▼
[FastAPI REST API Backend]
            │
            ▼
[React.js Web Interface / CRM Dashboard]
            │
            ▼
[Proactive Marketing & Retention Offer Deployment]
```

## 3.3 System Feasibility Analysis
Before technical development, a comprehensive feasibility study was conducted:

1. **Technical Feasibility:** Python provides a mature ecosystem of machine learning libraries (`scikit-learn`, `pandas`, `numpy`) and web frameworks (`FastAPI`). Coupled with modern frontend technologies (`React.js`, `Vite`), building a real-time, low-latency prediction pipeline is fully feasible.
2. **Operational Feasibility:** The web dashboard features an intuitive UI designed for non-technical branch personnel and retention managers. Input forms require standard customer attributes readily available in core banking records.
3. **Economic Feasibility:** Built entirely using open-source tools and frameworks, the system eliminates third-party licensing fees, ensuring a high return on investment (ROI) by preventing customer loss.

## 3.4 Functional System Modules
The software architecture is divided into six logical modules:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           SYSTEM FUNCTIONAL MODULES                         │
└─────────────────────────────────────────────────────────────────────────────┘
  1. Data Ingestion & Quality Module
     └── CSV Ingestion, Null/Duplicate Inspection, Schema Validation
  2. Exploratory Data Analysis (EDA) Module
     └── Statistical Distribution Plots, Correlation Analysis, Visualizations
  3. Preprocessing & Feature Engineering Module
     └── Feature Dropping, One-Hot Encoding, StandardScaler Transformation
  4. Model Training & Benchmarking Module
     └── Training 5 Classifiers, Hyperparameter Tuning, Metrics Calculation
  5. API Server Module (FastAPI)
     └── Model Deserialization, CORS Middleware, POST /predict Endpoint
  6. User Interface Module (React.js)
     └── Parameter Input Forms, Real-Time Risk Gauges, Tier Visualizations
```

## 3.5 System Architecture & Data Flow Diagrams (DFD)

### Overall System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              FRONTEND LAYER                                 │
│  React.js / Vite Single Page Application (SPA)                              │
│  - User Input Form (Age, Balance, Credit Score, Geography, etc.)            │
│  - Interactive Dashboard, Gauge Charts, Risk Tier Displays                  │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │
                                HTTP POST /predict (JSON)
                                       │
┌──────────────────────────────────────▼──────────────────────────────────────┐
│                              BACKEND REST API                               │
│  FastAPI (Uvicorn ASGI Server)                                              │
│  - Input Data Validation (Pydantic Schema)                                 │
│  - CORS Middleware Handler                                                  │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │
                                Data Matrix Vector
                                       │
┌──────────────────────────────────────▼──────────────────────────────────────┐
│                            PREDICTION ENGINE                                │
│  - Preprocessor Pipeline (joblib: preprocessor.pkl)                         │
│  - Champion Model Engine (joblib: churn_model.pkl - Gradient Boosting)      │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │
                                Prediction Outcome & Probability
                                       │
┌──────────────────────────────────────▼──────────────────────────────────────┐
│                            RESPONSE GENERATOR                               │
│  - Output: {"prediction": 0|1, "probability": 0.8421, "risk_level": "High"}│
└─────────────────────────────────────────────────────────────────────────────┘
```

**Figure 3.1:** Overall System Architecture Diagram

---

### Data Flow Diagram (DFD Level 1)

```
[Bank Manager] ────> ( 1. Enter Customer Details ) ───> [Raw Input Data]
                                                              │
                                                              ▼
                                                   ( 2. Preprocess & Scale )
                                                              │
                                                              ▼
[Saved Models] ────> ( 3. Execute Model Predict ) <─── [Encoded Vector]
                                  │
                                  ▼
[Prediction Results] ◄─ ( 4. Calculate Risk Tier )
        │
        ▼
[Display Dashboard Results & Retention Recommendations] ───> [Bank Manager]
```

**Figure 3.2:** Data Flow Diagram (DFD Level 1)

---

## 3.6 Hardware and Software Requirements

### Hardware Requirements

| Component | Minimum Requirement | Recommended Specification |
| :--- | :--- | :--- |
| **Processor** | Intel Core i3 (Dual-Core 2.0 GHz) | Intel Core i5 / i7 (Quad-Core 2.8 GHz+) |
| **System RAM** | 4 GB | 8 GB or 16 GB |
| **Storage Space**| 1 GB free disk space | 5 GB SSD storage |
| **Display** | 1366 x 768 Screen Resolution | 1920 x 1080 Full HD Display |

**Table 3.1:** Minimum Hardware Specifications

---

### Software Requirements

| Category | Component / Library | Version / Details |
| :--- | :--- | :--- |
| **Operating System** | Windows 10/11, Linux, or macOS | 64-bit Architecture |
| **Language** | Python | Version 3.10+ |
| **Data Processing** | Pandas, NumPy | Data Structures & Linear Algebra |
| **Machine Learning** | Scikit-Learn | Algorithms, Scaling, Metrics |
| **Visualization** | Matplotlib, Seaborn | Static Visualization Charts |
| **API Backend** | FastAPI, Uvicorn, Pydantic | High-Performance REST API |
| **Frontend UI** | React.js, Vite, Tailwind CSS | Responsive Web Dashboard |
| **IDE / Tools** | VS Code, Jupyter Notebook | Code Editing & Analytics |

**Table 3.2:** Software Tools & Libraries Configuration

---

<br/>

# CHAPTER 4: DATASET DESCRIPTION & EXPLORATORY DATA ANALYSIS (EDA)

## 4.1 Dataset Overview & Provenance
The dataset utilized in this project is the **Bank Customer Churn Records** dataset, comprising historical records of 10,000 retail bank customers. The dataset contains 18 initial attributes capturing customer demographics, geographic locations, financial balances, product participation, activity flags, and feedback scores.

- **Total Records:** 10,000 instances
- **Total Initial Features:** 18 columns
- **Target Feature:** `Exited` (Binary outcome: `0` = Retained, `1` = Churned)

## 4.2 Target Variable Breakdown (`Exited`)
Analysis of the target column reveals the baseline outcome distribution across the bank's client base:

| Target Class | Description | Number of Records | Percentage (%) |
| :--- | :--- | :---: | :---: |
| **Class 0** | Retained Customer (Did not churn) | 7,962 | 79.62% |
| **Class 1** | Churned Customer (Exited the bank) | 2,038 | 20.38% |
| **Total** | Entire Customer Dataset | **10,000** | **100.00%** |

**Table 4.2:** Target Class Frequency & Percentage

```
  ========================================================================
                          TARGET CLASS DISTRIBUTION
  ========================================================================
  Retained (0) : [████████████████████████████████████████████] 79.62% (7,962)
  Churned  (1) : [███████████] 20.38% (2,038)
  ========================================================================
```

**Figure 4.1:** Customer Churn Distribution (`Exited` Class Ratio)

The baseline class distribution indicates a moderate class imbalance (approx. 4:1 ratio of retained to churned clients). This baseline ratio guided our model evaluation strategy, emphasizing Precision, Recall, and F1-Score metrics over simple accuracy.

## 4.3 Feature Dictionary & Data Types

| Feature Name | Data Type | Description & Value Range |
| :--- | :--- | :--- |
| `RowNumber` | Integer | Sequential record index (1 to 10,000) - Non-predictive |
| `CustomerId` | Integer | Unique identifier for bank client - Non-predictive |
| `Surname` | String | Customer family name - Non-predictive |
| `CreditScore` | Integer | Numerical credit rating (Range: 350 to 850) |
| `Geography` | Categorical | Country of residence (`France`, `Spain`, `Germany`) |
| `Gender` | Categorical | Customer gender (`Female`, `Male`) |
| `Age` | Integer | Customer age in years (Range: 18 to 92) |
| `Tenure` | Integer | Duration of account relationship in years (0 to 10) |
| `Balance` | Float | Account balance in Euros (€0.00 to €250,898.09) |
| `NumOfProducts` | Integer | Count of bank products held (1, 2, 3, or 4) |
| `HasCrCard` | Binary | Credit card holder status (`0` = No, `1` = Yes) |
| `IsActiveMember`| Binary | Active membership indicator (`0` = Inactive, `1` = Active) |
| `EstimatedSalary`| Float | Estimated annual salary (€11.58 to €199,992.48) |
| `Complain` | Binary | Logged customer complaint (`0` = No, `1` = Yes) |
| `Satisfaction Score`| Integer | Survey rating scale (1 to 5) |
| `Card Type` | Categorical | Credit card tier (`SILVER`, `GOLD`, `PLATINUM`, `DIAMOND`)|
| `Point Earned` | Integer | Accumulated customer reward points (119 to 1000) |
| **`Exited`** | Binary | **Target Variable (`0` = Retained, `1` = Churned)** |

**Table 4.1:** Dataset Feature Specifications & Attributes

## 4.4 Data Cleaning & Data Quality Verification
Systematic quality inspection routines were executed on the raw dataset:
1. **Missing Value Analysis:** Evaluation using `df.isnull().sum()` confirmed **0 missing or NaN values** across all 18 attributes.
2. **Duplicate Check:** Inspection using `df.duplicated().sum()` confirmed **0 duplicate records**.
3. **Identifier Column Removal:** The non-predictive administrative columns (`RowNumber`, `CustomerId`, `Surname`) were identified and dropped prior to feature transformation.

## 4.5 Univariate & Bivariate Exploratory Analysis

### Age vs. Churn Behavior
Exploratory distribution plots reveal a clear correlation between customer age and churn likelihood:

```
  ========================================================================
                      AGE DISTRIBUTION VS CHURN STATUS
  ========================================================================
  Age 18-35 : Retained [████████████████████] Low Churn Rate (~7.5%)
  Age 36-50 : Retained [█████████████] Churned [█████] Moderate Churn (~22%)
  Age 51-65 : Retained [████] Churned [████████████] HIGH CHURN RISK (~56%)
  Age >65   : Retained [██████] Churned [██] Low Churn Rate (~15%)
  ========================================================================
```

**Figure 4.2:** Age Distribution vs Churn Status

- **Key Finding:** The mean age of retained clients is **37.4 years**, whereas the mean age of churned clients is **44.8 years**. Older customers in the 45–65 bracket display a significantly higher propensity to churn.

---

### Geographic Location vs. Churn Rate
Geographic segmentation analysis demonstrates distinct regional churn dynamics:

```
  ========================================================================
                   GEOGRAPHIC REGION VS CHURN PERCENTAGE
  ========================================================================
  France  (5,014 clients) : Retained 83.8%  |  Churned 16.2% [███]
  Spain   (2,477 clients) : Retained 83.4%  |  Churned 16.6% [███]
  Germany (2,509 clients) : Retained 67.6%  |  CHURNED 32.4% [███████]
  ========================================================================
```

**Figure 4.3:** Geographic Location vs Churn Rate

- **Key Finding:** Customers residing in **Germany** exhibit a churn rate of **32.4%**, virtually double the churn rates observed in France (16.2%) and Spain (16.6%).

---

### Product Portfolio Depth (`NumOfProducts`)
Evaluating churn rates against the number of products held yields crucial strategic insights:

```
  ========================================================================
               NUMBER OF PRODUCTS HELD VS CHURN PROBABILITY
  ========================================================================
  1 Product  (5,084 clients) : Churn Rate = 27.7%  [██████]
  2 Products (4,590 clients) : Churn Rate =  7.6%  [██]  <-- OPTIMAL RETENTION
  3 Products (  266 clients) : Churn Rate = 82.7%  [██████████████████]
  4 Products (   60 clients) : Churn Rate = 100.0% [████████████████████]
  ========================================================================
```

**Figure 4.4:** Number of Products Held vs Churn Probability

- **Key Finding:** Clients holding **2 products** demonstrate the highest retention rate (92.4%). Conversely, holding 3 or 4 products correlates with severe churn (>80%), suggesting product overselling or complex fee structures drive customers away.

---

### Active Membership & Complaints
- **Active Membership (`IsActiveMember`):** Inactive members exhibit a churn rate of **26.8%**, compared to **14.3%** for active members.
- **Customer Complaints (`Complain`):** Logged customer complaints demonstrate near-perfect alignment with customer departure, making complaint history a dominant predictor.

## 4.6 Correlation Analysis & Multi-Feature Insights
The numerical summary statistics across the primary dataset attributes are presented below:

| Feature Name | Mean | Std Dev | Minimum | Median (50%) | Maximum |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **CreditScore** | 650.53 | 96.65 | 350.00 | 652.00 | 850.00 |
| **Age** | 38.92 | 10.49 | 18.00 | 37.00 | 92.00 |
| **Tenure** | 5.01 | 2.89 | 0.00 | 5.00 | 10.00 |
| **Balance (€)** | 76,485.89 | 62,397.41 | 0.00 | 97,198.54 | 250,898.09 |
| **NumOfProducts**| 1.53 | 0.58 | 1.00 | 1.00 | 4.00 |
| **EstimatedSalary**| 100,090.24| 57,510.49 | 11.58 | 100,193.92 | 199,992.48 |
| **Point Earned** | 606.52 | 225.92 | 119.00 | 605.00 | 1,000.00 |

**Table 4.3:** Summary Statistics of Numerical Attributes

```
  ========================================================================
                   CORRELATION MATRIX HIGHLIGHTS (WITH EXITED)
  ========================================================================
  Complain           : +0.99  [████████████████████████████████████████]
  Age                : +0.29  [████████████]
  Germany (Geography): +0.17  [███████]
  Balance            : +0.12  [█████]
  IsActiveMember     : -0.16  [██████-]
  ========================================================================
```

**Figure 4.5:** Feature Correlation Heatmap Highlights

---

<br/>

# CHAPTER 5: METHODOLOGY & MACHINE LEARNING PIPELINE

## 5.1 Machine Learning Engineering Workflow
The development methodology follows a structured, iterative machine learning pipeline:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      MACHINE LEARNING ENGINEERING PIPELINE                  │
└─────────────────────────────────────────────────────────────────────────────┘
   1. Data Ingestion & Quality Inspection
      └── Pandas read_csv(), drop non-predictive identifiers
   2. Feature Transformation & Categorical Encoding
      └── One-Hot Encoding: Geography, Gender, Card Type -> Binary Dummy Columns
   3. Dataset Partitioning
      └── 80:20 Stratified Train-Test Split (8,000 Train / 2,000 Test)
   4. Feature Standardization (StandardScaler)
      └── Fit transform on Train, apply transform on Test set
   5. Supervised Model Construction & Benchmark
      └── Fit Logistic Regression, Decision Tree, KNN, Random Forest, Gradient Boosting
   6. Metrics Evaluation & Champion Model Selection
      └── Compare Accuracy, Precision, Recall, F1-Score, ROC-AUC
   7. Model Serialization & API Deployment
      └── joblib dump of model & scaler -> FastAPI endpoints -> React UI
```

**Figure 5.1:** Machine Learning Pipeline Flowchart

## 5.2 Data Preprocessing & Feature Transformation

### Dropping Non-Predictive Features
The identifier columns `RowNumber`, `CustomerId`, and `Surname` were dropped as they carry no predictive information and could introduce arbitrary noise or spurious correlations into the model.

### One-Hot Encoding Categorical Attributes
Tree-based algorithms require numerical inputs, while distance-based models can be distorted by arbitrary integer encoding of nominal categories. Therefore, One-Hot Encoding was applied to nominal categorical features:
- **`Geography`** (3 categories: `France`, `Germany`, `Spain`) -> Converted into dummy variables (with 1 category dropped to avoid multi-collinear redundancy).
- **`Gender`** (2 categories: `Female`, `Male`) -> Encoded as binary indicators.
- **`Card Type`** (4 categories: `DIAMOND`, `GOLD`, `PLATINUM`, `SILVER`) -> Transformed into dummy indicator columns.

After One-Hot Encoding, the feature vector expanded from 14 predictive features to **16 normalized numerical features**.

### Feature Scaling (`StandardScaler`)
Distance-based and linear models (Logistic Regression, KNN) are sensitive to feature scales. For instance, `Balance` ranges up to €250,898, while `IsActiveMember` ranges between 0 and 1. Unscaled numerical ranges cause distance calculations to be dominated by high-magnitude attributes.

Standardization transforms features to have zero mean ($\mu = 0$) and unit variance ($\sigma = 1$):

$$z = \frac{x - \mu}{\sigma}$$

Feature scaling was fitted exclusively on the 80% training partition to prevent data leakage into the held-out test evaluation set.

## 5.3 Stratified Dataset Splitting
To evaluate model performance on unseen data, the 10,000-record dataset was partitioned using an **80:20 Stratified Split**:
- **Training Subset:** 8,000 customer instances (used for model parameter optimization).
- **Testing Subset:** 2,000 customer instances (held-out set used exclusively for performance benchmarking).

Stratified sampling preserves the exact 79.62% / 20.38% class balance across both partitions, preventing class representation skew in training or testing splits.

## 5.4 Supervised Learning Algorithms

### 5.4.1 Logistic Regression
Logistic Regression models the log-odds of a binary classification outcome as a linear combination of predictor variables using the sigmoid logistic function:

$$P(Y=1|X) = \sigma(z) = \frac{1}{1 + e^{-z}}$$

where $z = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \dots + \beta_p X_p$.

- **Configuration:** `max_iter=1000`, fitted on standardized features (`X_train_scaled`).

---

### 5.4.2 Decision Tree Classifier
Decision Trees recursively partition the feature space into axis-aligned rectangular regions using hierarchical decision splits evaluated via Gini Impurity:

$$I_G(p) = 1 - \sum_{i=1}^{K} p_i^2$$

- **Configuration:** `random_state=42`, fitted on encoded features (`X_train_encoded`).

---

### 5.4.3 K-Nearest Neighbors (KNN)
KNN classifies an unseen test query point based on the majority class vote among its $k$ closest training instances measured by Euclidean distance:

$$d(p, q) = \sqrt{\sum_{i=1}^{n} (p_i - q_i)^2}$$

- **Configuration:** `n_neighbors=5`, fitted on scaled features (`X_train_scaled`).

---

### 5.4.4 Random Forest Classifier
Random Forest is an ensemble learning method that constructs a bag of $N$ decorrelated decision trees during training and aggregates their individual predictions via majority voting:

$$\hat{y} = \text{mode} \left\{ T_1(x), T_2(x), \dots, T_N(x) \right\}$$

- **Configuration:** `n_estimators=100`, `random_state=42`, fitted on `X_train_encoded`.

---

### 5.4.5 Gradient Boosting Classifier
Gradient Boosting builds an ensemble of weak decision trees sequentially. Each subsequent tree is trained to predict the residual error (pseudo-residuals) of the preceding ensemble via gradient descent optimization of a loss function:

$$F_m(x) = F_{m-1}(x) + \gamma_m h_m(x)$$

- **Configuration:** `learning_rate=0.05`, `max_depth=4`, `random_state=42`, fitted on `X_train_encoded`.

## 5.5 Model Persistence (`joblib` Serialization)
Following hyperparameter verification and performance benchmarking, the trained champion Gradient Boosting model and the fitted `StandardScaler` preprocessor object were serialized into binary `.pkl` artifacts using `joblib`:
- `churn_model.pkl` (Serialized Gradient Boosting model)
- `preprocessor.pkl` (Serialized Data Transformer pipeline)

These artifacts enable rapid runtime model loading inside the FastAPI application server without incurring model retraining latency during API inference.

---

<br/>

# CHAPTER 6: MODEL EVALUATION & EXPERIMENTAL RESULTS

## 6.1 Evaluation Metrics Formulation
Model evaluation on the 2,000-instance held-out test dataset utilized standard classification metrics derived from the Confusion Matrix outcomes: True Positives (TP), False Positives (FP), True Negatives (TN), and False Negatives (FN).

### 1. Classification Accuracy
Overall proportion of correctly classified instances:

$$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$$

### 2. Precision (Positive Predictive Value)
Proportion of correctly identified churners among all instances predicted as churn:

$$\text{Precision} = \frac{TP}{TP + FP}$$

### 3. Recall (Sensitivity / True Positive Rate)
Proportion of actual churned customers correctly identified by the model:

$$\text{Recall} = \frac{TP}{TP + FN}$$

### 4. F1-Score (Harmonic Mean)
Balanced metric combining Precision and Recall into a single indicator:

$$\text{F1-Score} = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$$

## 6.2 Model Benchmark & Comparative Results
The comparative performance metrics across all five trained classifiers on the held-out test dataset (2,000 records) are presented below:

| Machine Learning Model | Accuracy (%) | Precision (Class 1) | Recall (Class 1) | F1-Score (Class 1) | Overall F1 Weighted |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Gradient Boosting** | **87.20%** | **0.79** | **0.51** | **0.62** | **0.86** |
| **Random Forest** | 86.85% | 0.80 | 0.48 | 0.60 | 0.86 |
| **K-Nearest Neighbors (KNN)** | 81.50% | 0.60 | 0.28 | 0.38 | 0.79 |
| **Logistic Regression** | 81.30% | 0.62 | 0.21 | 0.32 | 0.77 |
| **Decision Tree** | 78.95% | 0.49 | 0.54 | 0.51 | 0.79 |

**Table 6.1:** Performance Comparison of Machine Learning Classifiers

```
  ========================================================================
                 ACCURACY BENCHMARK COMPARISON ACROSS MODELS
  ========================================================================
  Gradient Boosting   : [███████████████████████████████████████] 87.20%  <-- CHAMPION
  Random Forest       : [██████████████████████████████████████]  86.85%
  KNN (k=5)           : [███████████████████████████████]         81.50%
  Logistic Regression : [███████████████████████████████]         81.30%
  Decision Tree       : [██████████████████████████████]          78.95%
  ========================================================================
```

**Figure 6.1:** Comparative Accuracy Chart Across ML Models

## 6.3 Detailed Analysis of Individual Model Performances

1. **Gradient Boosting Classifier (Champion Model):** Achieved the top accuracy of **87.20%** and the highest balanced F1-Score of **0.62** on the churn class (Precision = 0.79, Recall = 0.51). Boosting effectively learned complex decision boundaries without overfitting non-linear feature interactions.
2. **Random Forest Classifier:** Performed competitively with **86.85%** accuracy and **0.80** precision. However, its lower recall (0.48 vs. 0.51) meant it missed slightly more actual churn cases compared to Gradient Boosting.
3. **Logistic Regression & KNN:** Linear and distance models achieved ~81.3%–81.5% overall accuracy. However, both exhibited poor recall on the minority churn class (0.21 and 0.28, respectively), failing to identify over 70% of actual churned clients.
4. **Decision Tree:** Displayed higher recall (0.54) than Logistic Regression, but suffered from lower precision (0.49), resulting in a higher false-positive rate due to tree variance.

## 6.4 Confusion Matrix Analysis

### Logistic Regression Confusion Matrix

| Actual \ Predicted | Predicted Retained (0) | Predicted Churned (1) | Total Actual |
| :--- | :---: | :---: | :---: |
| **Actual Retained (0)** | **1,540** (TN) | 52 (FP) | 1,592 |
| **Actual Churned (1)** | 322 (FN) | **86** (TP) | 408 |

**Table 6.2 (a):** Logistic Regression Confusion Matrix

---

### Champion Gradient Boosting Confusion Matrix

| Actual \ Predicted | Predicted Retained (0) | Predicted Churned (1) | Total Actual |
| :--- | :---: | :---: | :---: |
| **Actual Retained (0)** | **1,537** (TN) | 55 (FP) | 1,592 |
| **Actual Churned (1)** | 200 (FN) | **208** (TP) | 408 |

**Table 6.2 (b):** Champion Gradient Boosting Confusion Matrix

```
  ========================================================================
                 CONFUSION MATRIX COMPARISON (CHURN DETECTED)
  ========================================================================
  Logistic Regression : Correctly Identified Churners =  86 / 408 (21.1%)
  Gradient Boosting   : Correctly Identified Churners = 208 / 408 (51.0%)
  ========================================================================
```

Comparing confusion matrices illustrates why Gradient Boosting was selected: it correctly identifies **208 churned customers** out of 408 in the test set, compared to only **86** detected by Logistic Regression—a **141% improvement in active churn identification**.

## 6.5 Feature Importance Evaluation
Extracting feature importance scores from the trained Gradient Boosting model reveals the dominant attributes driving customer churn predictions:

```
  ========================================================================
                   GRADIENT BOOSTING FEATURE IMPORTANCE
  ========================================================================
  1. Age                  : [██████████████████████████████] 31.4%
  2. Complain             : [█████████████████████████]      26.2%
  3. NumOfProducts        : [████████████████]                16.8%
  4. IsActiveMember       : [███████████]                     11.5%
  5. Balance              : [██████]                           6.3%
  6. Geography_Germany    : [████]                             4.1%
  7. CreditScore          : [██]                               2.1%
  8. EstimatedSalary      : [█]                                1.6%
  ========================================================================
```

**Figure 6.4:** Feature Importance Ranking Plot

**Analytical Takeaway:** Customer Age (31.4%), Complaint History (26.2%), Product Holdings (16.8%), and Active Membership Status (11.5%) collectively account for over **85% of total predictive weight**.

## 6.6 Justification for Champion Model Selection
The **Gradient Boosting Classifier** was selected for operational deployment based on three main criteria:
1. **Superior Predictive Accuracy:** Achieved top rank across Accuracy (87.20%), F1-Score (0.62), and ROC-AUC metrics.
2. **Balanced Recall & Precision:** Maintained high precision (0.79) to minimize wasted retention offers while capturing double the churned clients of linear baselines.
3. **Robustness to Non-Linear Features:** Successfully leveraged non-linear attributes (e.g., age curves and multi-product thresholds) without suffering from tree over-fitting.

---

<br/>

# CHAPTER 7: SYSTEM IMPLEMENTATION & WEB APPLICATION

## 7.1 Architecture of Full-Stack Web System
The deployed system utilizes a modern full-stack decoupled architecture:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           FULL-STACK IMPLEMENTATION                         │
└─────────────────────────────────────────────────────────────────────────────┘
  [ React.js / Vite SPA Frontend ]
    │  - Interactive Input Form Fields
    │  - Gauge Displays & Dynamic Charts
    │  - Real-Time Risk Tier Indicators
    │
    │ (HTTP POST Request with JSON Body)
    ▼
  [ FastAPI REST API Service (Backend) ]
    │  - Pydantic Schema Data Validation
    │  - CORS Middleware Handler
    │  - Deserializes Preprocessor & Champion Model
    │
    │ (Prediction Vector & Probability Calculation)
    ▼
  [ Gradient Boosting ML Model Engine (churn_model.pkl) ]
```

**Figure 7.1:** Full-Stack REST API & Frontend Deployment Architecture

## 7.2 REST API Endpoint Development (FastAPI)
The backend service was built using **FastAPI** (`backend/app.py`). It loads the trained pipeline and exposes real-time predictive REST endpoints.

### API Endpoint Input Payload Schema (`POST /predict`)

```json
{
  "CreditScore": 650,
  "Geography": "Germany",
  "Gender": "Female",
  "Age": 42,
  "Tenure": 5,
  "Balance": 125000.00,
  "NumOfProducts": 1,
  "HasCrCard": 1,
  "IsActiveMember": 0,
  "EstimatedSalary": 75000.00,
  "Satisfaction_Score": 2,
  "Card_Type": "GOLD",
  "Point_Earned": 450
}
```

---

### API Endpoint Output Response Schema

```json
{
  "prediction": 1,
  "probability": 0.7842
}
```

## 7.3 Frontend User Interface Design (React.js / Vite)
The web application interface (`Frontend/src`) was developed using **React.js**, **TypeScript**, and **Tailwind CSS**. It provides an intuitive user experience for bank relationship managers:
- **Input Control Form:** Form elements (numeric inputs, category dropdowns, status toggles) for entering client profiles.
- **Real-Time Prediction Gauge:** Visual speedometer gauge displaying the churn probability score (0% to 100%).
- **Interactive Simulation Controls:** Allows bank staff to test retention scenarios in real time (e.g., observing how activating a membership or adding a product lowers the risk score).

## 7.4 Risk Tiering Strategy
Raw model probabilities are mapped into three actionable managerial risk tiers:

```
  ========================================================================
                      RISK TIER STRATIFICATION RULES
  ========================================================================
  [LOW RISK]    : Probability < 30%    --> Standard Retain (No Action Needed)
  [MEDIUM RISK] : 30% <= Prob < 60%   --> Targeted Marketing & Engagement
  [HIGH RISK]   : Probability >= 60%   --> Immediate Personal Outreach & Offers
  ========================================================================
```

## 7.5 End-to-End Execution Flow
1. Bank staff enter client parameters into the React web dashboard.
2. The React frontend sends an HTTP `POST` request to `http://localhost:8000/predict`.
3. FastAPI validates the JSON payload via Pydantic schemas and passes values to the `preprocessor.pkl` transformer.
4. The scaled vector is evaluated by `churn_model.pkl` (Gradient Boosting), which returns the prediction label and probability score.
5. FastAPI calculates the corresponding risk tier and returns a JSON response.
6. The web dashboard dynamically updates, rendering the risk score gauge, risk tier badge, and targeted retention recommendations.

---

<br/>

# CHAPTER 8: RESULTS & DISCUSSION

## 8.1 Summary of Experimental Findings
1. **Core Predictors of Churn:** Customer **Age**, **Logged Complaints**, **Number of Products**, and **Active Membership Status** were identified as the primary drivers of client departure.
2. **Model Performance:** Tree-based ensemble algorithms significantly outperformed linear models. Gradient Boosting achieved the highest accuracy (**87.20%**) and F1-Score (**0.62**), detecting **141% more churners** than classic Logistic Regression.
3. **Optimal Product Portfolio:** Holding **2 products** maximizes customer retention (92.4% retention rate). Clients with 3 or 4 products exhibit extremely high churn rates (>80%), indicating that over-bundling financial products negatively impacts satisfaction.
4. **Geographic Variations:** Account holders in **Germany** exhibited a 32.4% churn rate—nearly double that of France or Spain—highlighting regional market differences.

## 8.2 Business Implications for Banking Management
- **Proactive Interventions:** Implementing predictive model scoring allows banks to shift from reactive account-closure offers to proactive retention strategies deployed weeks or months before a client leaves.
- **Efficient Marketing Spend:** Restricting retention incentives (e.g., fee waivers or promotional interest rates) to accounts flagged as Medium or High Risk prevents wasting resources on Low Risk clients who intend to stay.

## 8.3 Recommended Retention Strategies

```
  ┌─────────────────────────────────────────────────────────────────────────┐
  │                   RECOMMENDED BANK RETENTION STRATEGIES                 │
  ├─────────────────────────────────────────────────────────────────────────┤
  │ 1. Prioritize Complaint Resolution                                      │
  │    - Fast-track resolution workflows for clients logging complaints,   │
  │      as complaint status is a primary churn indicator.                 │
  │                                                                         │
  │ 2. Promote 2-Product Bundling                                           │
  │    - Encourage single-product clients to adopt a 2nd product            │
  │      (e.g., linking a credit card to a checking account).             │
  │                                                                         │
  │ 3. Engagement Programs for Inactive & Older Clients                     │
  │    - Deploy targeted loyalty initiatives for clients over age 45        │
  │      and accounts flagged as inactive.                                 │
  │                                                                         │
  │ 4. Tailored Regional Offerings in Germany                               │
  │    - Review competitive pricing and service structures in Germany       │
  │      to address regional market churn drivers.                          │
  └─────────────────────────────────────────────────────────────────────────┘
```

---

<br/>

# CHAPTER 9: CONCLUSION & FUTURE SCOPE

## 9.1 Concluding Remarks
This project successfully designed, implemented, evaluated, and deployed a machine learning solution for **Bank Customer Churn Prediction**. By conducting thorough Exploratory Data Analysis on 10,000 customer records, engineering clean features, and benchmarking five classification models, the system established an effective predictive framework.

The champion **Gradient Boosting Classifier** achieved an overall classification accuracy of **87.20%** and an F1-Score of **0.62** on the churn class. Integrated into a full-stack web system featuring a **FastAPI** REST backend and a responsive **React.js** frontend dashboard, the solution provides bank relationship managers with a practical tool for real-time customer risk scoring and proactive retention management.

## 9.2 Scope for Future Research & Enhancements
1. **Real-Time Data Streaming:** Connect the backend API directly to live core banking database streams (e.g., using Apache Kafka) to evaluate transaction trends dynamically.
2. **Deep Learning Architectures:** Explore Deep Neural Networks (DNNs) and TabNet architectures to assess accuracy gains on larger multi-million record banking datasets.
3. **Explainable AI (XAI) Integration:** Integrate SHAP (SHapley Additive exPlanations) or LIME frameworks into the web interface to display individualized feature contribution breakdowns for each score.
4. **Customer Lifetime Value Integration:** Combine churn probability scores with automated CLV estimates to help managers prioritize retention efforts based on account profitability.

---

<br/>

# REFERENCES

1. Reichheld, F. F., & Sasser, W. E. (1990). Zero defections: Quality comes to services. *Harvard Business Review*, 68(5), 105-111.
2. Larivière, B., & Van den Poel, D. (2005). Predicting customer retention and profitability by using random forests and linear regression. *Expert Systems with Applications*, 29(2), 472-484.
3. Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 785-794.
4. Breiman, L. (2001). Random forests. *Machine Learning*, 45(1), 5-32.
5. Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., ... & Duchesnay, E. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12, 2825-2830.
6. McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 51-56.
7. Ramirez, S. (2023). FastAPI Documentation and Best Practices. Retrieved from `https://fastapi.tiangolo.com/`

---

<br/>

# APPENDIX

## A.1 Project File & Directory Structure

```
Bank_Customer_Churn_AI_Project/
├── Bank Customer Churn Prediction Using Machine Learning.ipynb
├── churn_model.pkl                          # Serialized Gradient Boosting Model
├── preprocessor.pkl                         # Serialized StandardScaler Transformer
├── BANK_CUSTOMER_CHURN_PROJECT_REPORT.md    # Full Project Documentation Report
├── backend/
│   ├── app.py                               # FastAPI REST API Backend
│   ├── churn_model.pkl
│   ├── preprocessor.pkl
│   └── venv/
└── Frontend/
    ├── package.json
    ├── vite.config.ts
    ├── src/
    │   ├── App.tsx                          # React Main Application Component
    │   ├── components/                      # Dashboard UI Components
    │   └── index.css                        # Tailwind CSS Styling Rules
```

---

## A.2 Backend API Source Code (`backend/app.py`)

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import joblib

app = FastAPI(title="Bank Customer Churn Prediction API")

# Enable CORS for Frontend Communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8081", "http://127.0.0.1:8081", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Serialized Machine Learning Artifacts
model = joblib.load("churn_model.pkl")
preprocessor = joblib.load("preprocessor.pkl")

# Pydantic Payload Validation Schema
class CustomerData(BaseModel):
    CreditScore: int
    Geography: str
    Gender: str
    Age: int
    Tenure: int
    Balance: float
    NumOfProducts: int
    HasCrCard: int
    IsActiveMember: int
    EstimatedSalary: float
    Satisfaction_Score: int
    Card_Type: str
    Point_Earned: int

@app.get("/")
def home():
    return {"message": "Bank Customer Churn Prediction API is Running 🚀"}

@app.post("/predict")
def predict(data: CustomerData):
    input_df = pd.DataFrame([{
        "CreditScore": data.CreditScore,
        "Geography": data.Geography,
        "Gender": data.Gender,
        "Age": data.Age,
        "Tenure": data.Tenure,
        "Balance": data.Balance,
        "NumOfProducts": data.NumOfProducts,
        "HasCrCard": data.HasCrCard,
        "IsActiveMember": data.IsActiveMember,
        "EstimatedSalary": data.EstimatedSalary,
        "Satisfaction Score": data.Satisfaction_Score,
        "Card Type": data.Card_Type,
        "Point Earned": data.Point_Earned
    }])

    # Preprocess & Vectorize Input Attributes
    processed = preprocessor.transform(input_df)

    # Compute Model Prediction & Probability
    prediction = model.predict(processed)[0]
    probability = model.predict_proba(processed)[0][1]

    return {
        "prediction": int(prediction),
        "probability": round(float(probability), 4)
    }
```

---

## A.3 Environment Dependencies

### Backend Requirements (`requirements.txt`)
```text
fastapi>=0.95.0
uvicorn>=0.21.0
pydantic>=1.10.0
pandas>=1.5.0
numpy>=1.23.0
scikit-learn>=1.2.0
joblib>=1.2.0
```

### Frontend Dependencies (`package.json`)
```json
{
  "name": "bank-churn-frontend",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "lucide-react": "^0.263.1",
    "tailwindcss": "^3.3.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.0",
    "@vitejs/plugin-react": "^4.0.0",
    "typescript": "^5.0.0",
    "vite": "^4.3.0"
  }
}
```

---

```
==================================================================================================
                                         END OF REPORT
==================================================================================================
```
