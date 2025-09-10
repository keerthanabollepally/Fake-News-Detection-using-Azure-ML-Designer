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
<img width="1634" height="748" alt="training_pipeline_logistic" src="https://github.com/user-attachments/assets/4816313f-47da-4666-8919-a66a0ff3574b" />
<img width="1634" height="748" alt="training_pipeline_logistic" src="https://github.com/user-attachments/assets/da2bb38c-c1e5-41d9-a8b9-3639942b11e0" />


### **Real-Time Inference Pipeline**
To serve predictions, a separate inference pipeline was created.  
This pipeline mirrors the preprocessing steps from training **but excludes the label column**.

**Inference Flow:**
Web Service Input → Select Columns → Clean Missing Data → Preprocess Text
→ Feature Hashing → Score Model → Web Service Output




#### Inference Pipeline Design:
<img width="1631" height="823" alt="real_time_inference_pipeline_dt" src="https://github.com/user-attachments/assets/5df3be35-069f-4be5-8e8a-c022272435c8" />
<img width="1643" height="807" alt="realtime_inference_pipeline_lr" src="https://github.com/user-attachments/assets/fd271048-6dea-4cea-8832-c1ab05957f90" />

---

## 📊 Model Evaluation

<img width="1571" height="760" alt="evaluation_results_dt (3)" src="https://github.com/user-attachments/assets/913fb1ce-281e-407f-a0e3-ad6129656bb0" />
<img width="1608" height="834" alt="evaluation_results_lr (2)" src="https://github.com/user-attachments/assets/43eec44c-65e1-4885-97fb-7366d6711125" />

> **Final Choice:** Two-Class Decision Forest, as it achieved slightly better accuracy and AUC.


## 🚀 Deployment Plan (Future Scope)
The next step is to deploy this project as a **real-time endpoint** and create a simple **Streamlit web app** or test it via **Postman**.  
This will allow users to input a news article and instantly get a prediction (Fake or Real).

