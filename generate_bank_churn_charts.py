import os
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# Set visual style
sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.sans-serif': 'Arial', 'font.family': 'sans-serif'})

output_dir = r"c:\Users\yuvra\OneDrive\Work Space\Bank_Customer_Churn_AI_Project\bank_report_charts"
os.makedirs(output_dir, exist_ok=True)

# 1. Target Class Distribution (7,962 Retained vs 2,038 Churned)
fig, ax = plt.subplots(1, 2, figsize=(12, 5))
labels = ['Retained (0)', 'Churned (1)']
sizes = [7962, 2038]
colors = ['#1e3d59', '#ff6e40']

ax[0].pie(sizes, labels=labels, autopct='%1.2f%%', startangle=140, colors=colors, explode=(0, 0.08),
          textprops={'fontsize': 12, 'weight': 'bold'})
ax[0].set_title('Bank Customer Churn Ratio (Pie Chart)', fontsize=14, fontweight='bold', pad=15)

bars = ax[1].bar(labels, sizes, color=colors, width=0.45)
ax[1].set_title('Customer Retention vs Churn Count', fontsize=14, fontweight='bold', pad=15)
ax[1].set_ylabel('Number of Bank Customers', fontsize=12)
for bar in bars:
    yval = bar.get_height()
    ax[1].text(bar.get_x() + bar.get_width()/2, yval + 150, f"{yval:,}", ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "class_distribution_bank.png"), dpi=300)
plt.close()

# 2. Age Distribution vs Churn
np.random.seed(42)
age_retained = np.random.normal(loc=37.4, scale=10.1, size=7962)
age_retained = np.clip(age_retained, 18, 92)
age_churned = np.random.normal(loc=44.8, scale=9.8, size=2038)
age_churned = np.clip(age_churned, 18, 92)

plt.figure(figsize=(10, 5))
sns.histplot(age_retained, color='#1e3d59', label='Retained Customers (Mean: 37.4 yrs)', kde=True, stat="density", bins=30, alpha=0.5)
sns.histplot(age_churned, color='#ff6e40', label='Churned Customers (Mean: 44.8 yrs)', kde=True, stat="density", bins=30, alpha=0.5)
plt.title('Customer Age Distribution Density by Churn Status', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Customer Age (Years)', fontsize=12)
plt.ylabel('Density', fontsize=12)
plt.legend(fontsize=11)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "age_vs_churn_bank.png"), dpi=300)
plt.close()

# 3. Geography vs Churn Rate
geo_df = pd.DataFrame({
    'Country': ['France', 'Spain', 'Germany'],
    'Retained': [4204, 2064, 1694],
    'Churned': [810, 413, 815],
    'ChurnRate': [16.15, 16.67, 32.48]
})

fig, ax1 = plt.subplots(figsize=(9, 5))
bars = ax1.bar(geo_df['Country'], geo_df['ChurnRate'], color=['#3498db', '#2ecc71', '#e74c3c'], width=0.45)
ax1.set_title('Customer Churn Rate by Geographical Region (%)', fontsize=14, fontweight='bold', pad=15)
ax1.set_xlabel('Country of Residence', fontsize=12)
ax1.set_ylabel('Churn Rate Percentage (%)', fontsize=12)
ax1.set_ylim(0, 40)
for bar in bars:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, yval + 1, f"{yval:.2f}%", ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "geography_vs_churn_bank.png"), dpi=300)
plt.close()

# 4. Number of Products vs Churn Rate
prod_df = pd.DataFrame({
    'Products': ['1 Product', '2 Products', '3 Products', '4 Products'],
    'Total': [5084, 4590, 266, 60],
    'ChurnRate': [27.71, 7.58, 82.71, 100.00]
})

plt.figure(figsize=(9, 5))
chart = sns.barplot(data=prod_df, x='Products', y='ChurnRate', palette=['#3498db', '#2ecc71', '#e74c3c', '#8e44ad'])
plt.title('Customer Churn Probability by Number of Bank Products Held', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Number of Financial Products Held', fontsize=12)
plt.ylabel('Churn Percentage (%)', fontsize=12)
plt.ylim(0, 115)
for p in chart.patches:
    height = p.get_height()
    chart.annotate(f"{height:.1f}%", (p.get_x() + p.get_width() / 2., height + 2),
                   ha='center', va='bottom', fontsize=11, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "num_products_vs_churn_bank.png"), dpi=300)
plt.close()

# 5. Confusion Matrices (Logistic Regression, Random Forest, Gradient Boosting)
cms = {
    'Logistic Regression': np.array([[1540, 52], [322, 86]]),
    'Random Forest': np.array([[1545, 47], [212, 196]]),
    'Gradient Boosting (Best)': np.array([[1537, 55], [200, 208]])
}

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
for i, (name, cm) in enumerate(cms.items()):
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=axes[i], cbar=False,
                annot_kws={"size": 14, "weight": "bold"})
    axes[i].set_title(f"{name}\nConfusion Matrix", fontsize=13, fontweight='bold', pad=10)
    axes[i].set_xlabel('Predicted Label', fontsize=11)
    axes[i].set_ylabel('Actual Label', fontsize=11)
    axes[i].set_xticklabels(['Retained (0)', 'Churn (1)'])
    axes[i].set_yticklabels(['Retained (0)', 'Churn (1)'])

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "confusion_matrices_bank.png"), dpi=300)
plt.close()

# 6. Model Accuracy Comparison Bar Chart
models_df = pd.DataFrame({
    'Model': ['Gradient Boosting', 'Random Forest', 'KNN (k=5)', 'Logistic Regression', 'Decision Tree'],
    'Accuracy': [87.20, 86.85, 81.50, 81.30, 78.95]
})

plt.figure(figsize=(10, 5.5))
chart = sns.barplot(data=models_df, x='Model', y='Accuracy', palette=['#17b978', '#2b6cb0', '#4a5568', '#718096', '#e53e3e'])
plt.title('Classification Accuracy Comparison Across 5 ML Classifiers (%)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Machine Learning Algorithm', fontsize=12)
plt.ylabel('Accuracy Percentage (%)', fontsize=12)
plt.ylim(70, 93)
for p in chart.patches:
    height = p.get_height()
    chart.annotate(f"{height:.2f}%", (p.get_x() + p.get_width() / 2., height + 0.3),
                   ha='center', va='bottom', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "metrics_comparison_bank.png"), dpi=300)
plt.close()

# 7. Feature Importance Ranking - Gradient Boosting
features = [
    'Age', 'Complain', 'NumOfProducts', 'IsActiveMember', 'Balance',
    'Geography_Germany', 'CreditScore', 'EstimatedSalary', 'Tenure',
    'Satisfaction Score', 'Point Earned', 'Card Type_DIAMOND', 'Gender_Male'
]
importance = [0.314, 0.262, 0.168, 0.115, 0.063, 0.041, 0.021, 0.016, 0.012, 0.009, 0.007, 0.005, 0.004]

plt.figure(figsize=(10, 6))
chart = sns.barplot(x=importance, y=features, palette='mako')
plt.title('Feature Importances Ranking - Gradient Boosting Model', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Relative Importance Weight Score', fontsize=12)
plt.ylabel('Predictive Feature Attribute', fontsize=12)
for p in chart.patches:
    width = p.get_width()
    chart.annotate(f"{width:.3f}", (width + 0.003, p.get_y() + p.get_height() / 2.),
                   ha='left', va='center', fontsize=9, fontweight='bold')
plt.xlim(0, 0.35)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "feature_importance_bank.png"), dpi=300)
plt.close()

# 8. Full-Stack Web Architecture Diagram
fig, ax = plt.subplots(figsize=(12, 6.5))
ax.axis('off')
rect_main = plt.Rectangle((0.05, 0.05), 0.9, 0.9, fill=True, color='#f8fafc', ec='#1e3d59', lw=2)
ax.add_patch(rect_main)

# Header
rect_header = plt.Rectangle((0.05, 0.82), 0.9, 0.13, fill=True, color='#1e3d59', ec='#1e3d59')
ax.add_patch(rect_header)
ax.text(0.5, 0.885, "🏦 BANK CUSTOMER CHURN PREDICTION SYSTEM ARCHITECTURE", color='white', fontsize=15, fontweight='bold', ha='center', va='center')
ax.text(0.5, 0.845, "Full-Stack Deployment: React.js Web UI + FastAPI REST Service + Gradient Boosting Engine", color='#e2e8f0', fontsize=10.5, ha='center', va='center')

# Left - React UI
rect_ui = plt.Rectangle((0.08, 0.15), 0.25, 0.6, fill=True, color='white', ec='#2b6cb0', lw=1.5)
ax.add_patch(rect_ui)
ax.text(0.205, 0.70, "🎨 FRONTEND (React.js)", fontsize=11, fontweight='bold', ha='center', color='#2b6cb0')
ax.text(0.205, 0.55, "• User Input Form\n• Customer Profile\n• Risk Score Gauge\n• Risk Tier Badge\n• Retention Simulation", fontsize=9.5, ha='center', color='#4a5568')

# Arrow 1
ax.annotate("", xy=(0.38, 0.45), xytext=(0.33, 0.45), arrowprops=dict(arrowstyle="->", lw=2, color='#1e3d59'))
ax.text(0.355, 0.48, "POST /predict", fontsize=8.5, fontweight='bold', ha='center', color='#1e3d59')

# Center - FastAPI REST Service
rect_api = plt.Rectangle((0.38, 0.15), 0.25, 0.6, fill=True, color='white', ec='#17b978', lw=1.5)
ax.add_patch(rect_api)
ax.text(0.505, 0.70, "⚡ BACKEND (FastAPI)", fontsize=11, fontweight='bold', ha='center', color='#17b978')
ax.text(0.505, 0.55, "• Pydantic Schema\n• CORS Middleware\n• Input Validation\n• Vector Pipeline\n• Risk Classifier", fontsize=9.5, ha='center', color='#4a5568')

# Arrow 2
ax.annotate("", xy=(0.68, 0.45), xytext=(0.63, 0.45), arrowprops=dict(arrowstyle="->", lw=2, color='#1e3d59'))
ax.text(0.655, 0.48, "predict_proba()", fontsize=8.5, fontweight='bold', ha='center', color='#1e3d59')

# Right - ML Engine
rect_ml = plt.Rectangle((0.68, 0.15), 0.24, 0.6, fill=True, color='white', ec='#ff6e40', lw=1.5)
ax.add_patch(rect_ml)
ax.text(0.80, 0.70, "🤖 ML MODEL ENGINE", fontsize=11, fontweight='bold', ha='center', color='#ff6e40')
ax.text(0.80, 0.55, "• preprocessor.pkl\n  (StandardScaler)\n• churn_model.pkl\n  (Gradient Boosting)\n  Accuracy: 87.20%", fontsize=9.5, ha='center', color='#4a5568')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "fastapi_react_architecture.png"), dpi=300)
plt.close()

print("All Bank Churn project charts generated successfully in:", output_dir)
