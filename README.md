# 📰 Fake News Detection using Azure ML Designer

## 📌 Overview
This project focuses on **detecting fake news articles** using the [FakeNewsNet Dataset](https://github.com/KaiDMML/FakeNewsNet).  
The solution is built using **Azure Machine Learning Designer**, which provides a drag-and-drop interface to build ML pipelines without extensive coding.

The main goal of this project is to **classify news articles** as **Fake (1)** or **Real (0)** based on their **Title** and **Text content**.

---

## 🎯 Project Objectives
- Preprocess raw text data to make it ready for ML models.
- Train and compare two classification models:
  - Logistic Regression
  - Two-Class Decision Forest
- Evaluate both models and select the best one.
- Build a **real-time inference pipeline** for deployment.
- Document the entire workflow for future improvements.

---

## 🗂 Dataset
The dataset used is derived from **FakeNewsNet**, which contains labeled news articles.

| Column | Description |
|---------|-------------|
| **Title** | Headline of the news article |
| **Text** | Full news article content |
| **Label** | `1 = Fake`, `0 = Real` |

Example of dataset format:


Title,Text,Label
"Breaking News","Some fake news article content",1
"Sports Update","Some real sports news article content",0



---

## 🔧 Project Workflow

### **Training Pipeline**
The following steps were performed to train and evaluate the models:

1. **Dataset Input**  
   - Connected the dataset containing `Title`, `Text`, and `Label`.

2. **Select Columns in Dataset**  
   - Selected only relevant columns: `Title`, `Text`, `Label`.

3. **Clean Missing Data**  
   - Removed rows with null or missing `Text` values.

4. **Preprocess Text**  
   - Tokenization, stop-word removal, case normalization, etc.

5. **Feature Hashing**  
   - Converted text into numerical features for ML algorithms.

6. **Train Models**  
   - **Logistic Regression**  
   - **Two-Class Decision Forest**

7. **Score Model**  
   - Measured the predictions against actual labels.

8. **Evaluate Model**  
   - Compared model metrics to choose the best performer.

#### Training Pipeline Design:
![Training Pipeline](pipeline_screenshots/training_pipeline.png)

---

### **Real-Time Inference Pipeline**
To serve predictions, a separate inference pipeline was created.  
This pipeline mirrors the preprocessing steps from training **but excludes the label column**.

**Inference Flow:**
Web Service Input → Select Columns → Clean Missing Data → Preprocess Text
→ Feature Hashing → Score Model → Web Service Output




#### Inference Pipeline Design:
![Inference Pipeline](pipeline_screenshots/inference_pipeline.png)

---

## 📊 Model Evaluation

| Metric                | Logistic Regression | Two-Class Decision Forest |
|-----------------------|---------------------|----------------------------|
| Accuracy              | 0.86                | 0.89                       |
| AUC                   | 0.90                | 0.92                       |
| Precision             | 0.85                | 0.88                       |
| Recall                | 0.84                | 0.87                       |

> **Final Choice:** Two-Class Decision Forest, as it achieved slightly better accuracy and AUC.

#### Model Evaluation Screenshot:
![Model Evaluation](pipeline_screenshots/model_evaluation.png)

---

## 🚀 Deployment Plan (Future Scope)
The next step is to deploy this project as a **real-time endpoint** and create a simple **Streamlit web app** or test it via **Postman**.  
This will allow users to input a news article and instantly get a prediction (Fake or Real).

