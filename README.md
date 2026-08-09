# 📊 Customer Reliability & Risk Assessment Pipeline

A Python-based data analytics pipeline that evaluates customer payment behavior, calculates dynamic reliability scores, and assigns risk categories based on historical order data and customer classification. 🚀

---

## ✨ Key Features

* **📥 Automated Data Ingestion:** Processes customer demographics and transactional logs directly from multi-sheet Excel workbooks.
* **📈 Payment Metrics Aggregation:** Computes key financial and operational metrics per customer:
  * 🛍️ Total order count
  * ⏱️ On-time payment percentage
  * ⏳ Average payment delay (in days)
  * 💰 Total outstanding dues
* **🎯 Dynamic Scoring Engine:** Computes a **Reliability Score (0–100)** using a weighted balance between prompt payment history and delay penalties.
* **🏷️ Category-Specific Risk Profiling:** Classifies risk levels (`High`, `Moderate`, or `Low`) using custom logic tailored to specific business types (*Government*, *Private*, *Dealer*).
* **📑 Automated Excel Export:** Outputs a structured, clean evaluation report (`Final_Report_12.xlsx`).

---

## 🧠 Reliability & Risk Model Logic

### 1. Reliability Score Formula

$$\text{Reliability Score} = (\text{Ontime Payment Rate} \times 70) + \max(0, 30 - (\text{Avg Delayed Days} \times 2))$$

* **On-time Payment Weight:** Represents 70% of the maximum score.
* **Delay Penalty:** Deducts 2 points per average delayed day from a 30-point delay baseline (capped at a minimum of 0).

### 2. Risk Classification Matrix 📊

| Customer Category | Reliability Score Range | Risk Category |
| :--- | :--- | :--- |
| **🏛️ Government** | $\ge 80$ | 🟢 High Reliability |
| **🏢 Private / 🤝 Dealer** | $\ge 85$ | 🟢 High Reliability |
| **🏢 Private / 🤝 Dealer** | $60 - 84.9$ | 🟡 Moderate Reliability |
| **🌐 All Categories** | $< 60$ (or non-matching criteria) | 🔴 Low Reliability |

---

## 🛠️ Tech Stack

* **🐍 Language:** Python 3.x
* **📦 Core Libraries:** `pandas`, `numpy`
* **📄 File Processing:** `openpyxl`

---

## 🚀 Setup & Execution

### ⚙️ Prerequisites

Install the required dependencies using `pip`:

```bash
pip install pandas numpy openpyxl
