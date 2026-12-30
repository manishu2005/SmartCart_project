# Smartcart Customer Segmentation

Smartcart Customer Segmentation is a Streamlit application that groups customers into four behavioral segments using K-Means clustering. It uses customer demographics, purchase behavior, campaign response, and spending history to show which segment a new customer belongs to.

The clustering pipeline and segment profiles are pre-trained and loaded by the app, so the application can provide predictions without retraining.

## Customer Segments

| Segment | Name | Typical profile |
|---|---|---|
| 0 | Budget PartnerShoppers | Lower income and spending; living with a partner |
| 1 | Premium PartnerShoppers | Higher income and spending; living with a partner |
| 2 | Premium SoloShoppers | Higher income and spending; living alone |
| 3 | Budget SoloShoppers | Lower income and spending; living alone |

Segment averages are based on the 2,240-customer dataset used during training.

## Features

- Interactive Streamlit customer profile form
- Four-segment K-Means prediction
- Segment name and profile summary
- Customer cluster visualizations
- Elbow method and silhouette analysis
- Saved preprocessing and clustering pipeline

## Screenshots

### Cluster Visualization

![Customer clusters](Images/customer_clusters.png)

### Customers per Cluster

![Cluster counts](Images/cluster_counts.png)

### Elbow Method

![Elbow method](Images/elbow_method.png)

### Silhouette Analysis

![Silhouette score](Images/silhouette_score.png)

## Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- scikit-learn
- Joblib
- Matplotlib
- Seaborn
- Jupyter Notebook

## Project Structure

```text
Smartard_clustering/
|-- app.py                         # Streamlit application
|-- requirement.txt                # Python dependencies
|-- Data/
|   `-- smartcart_customers.csv    # Customer dataset
|-- Images/
|   |-- cluster_counts.png
|   |-- customer_clusters.png
|   |-- elbow_method.png
|   `-- silhouette_score.png
|-- Models/
|   `-- smartcart_pipeline.pkl     # Saved clustering pipeline and profiles
`-- Notebook/
    `-- smartcart.ipynb            # Data preparation and clustering analysis
```

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Smartard_clustering
```

### 2. Create and activate a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirement.txt
```

## Running the App

From the project root, run:

```powershell
streamlit run app.py
```

Streamlit will open the app in your browser, typically at `http://localhost:8501`.

Enter the customer details and select **Find Segment** to receive a segment name and its average profile.

## Model Inputs

The application uses 18 model features:

- Income
- Age
- Recency
- Customer tenure
- Total spending
- Total children
- Number of deal purchases
- Number of web purchases
- Number of catalog purchases
- Number of store purchases
- Web visits per month
- Complaint history
- Campaign response
- Education category
- Living arrangement

The notebook contains the full data-cleaning, feature-engineering, scaling, clustering, and evaluation workflow.

## Dataset

The source dataset is stored at `Data/smartcart_customers.csv` and contains 2,240 customer records with 22 columns.
