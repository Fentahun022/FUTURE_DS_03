# Marketing Funnel & Conversion Performance Analysis

## 📌 Project Overview
This project analyzes a marketing funnel to understand user behavior from initial visit to final customer conversion. By identifying bottlenecks and analyzing channel performance, we provide data-driven recommendations to optimize marketing spend and improve ROI.

## 📁 Project Structure
- `funnel_analysis.ipynb`: Main analysis notebook with data cleaning, EDA, and visualizations.
- `executed_funnel_analysis.html`: Exported HTML report of the analysis.
- `marketing_data.csv`: Synthetic dataset representing 5,000 unique customer journeys.
- `generate_data.py`: Script used to generate the synthetic funnel data.

## 📊 Key Highlights
- **Funnel Stages**: Visitor → Lead → MQL → SQL → Customer.
- **Tools Used**: Python (Pandas, Plotly, Seaborn, Matplotlib).
- **Key Discovery**: Identified the SQL to Customer transition as the primary bottleneck, with a conversion rate of ~30%.

## 🛠️ Development Process
The project was developed following these steps:
1. **Data Simulation**: Developed `generate_data.py` to create a realistic marketing dataset with 5,000 users across 5 stages and 5 channels.
2. **Data Cleaning**: Handled the sequential nature of funnel stages using `Categorical` types in Pandas to ensure proper ordering (Visitor -> Customer).
3. **Metric Engineering**: 
   - Calculated **Step-to-Step Conversion Rate**: User count at Stage N / User count at Stage N-1.
   - Calculated **Overall Conversion Rate**: Total Customers / Total Visitors.
4. **Visualization**: 
   - Used **Plotly** for an interactive funnel chart.
   - Used **Seaborn** for segmenting performance by marketing channel.

## 🚀 How to Run

### Step 1: Environment Setup
Ensure you have Python installed, then install the required libraries:
```bash
pip install pandas plotly seaborn matplotlib notebook nbformat
```

### Step 2: Data Generation
Run the simulation script to create the `marketing_data.csv` file:
```bash
python3 generate_data.py
```

### Step 3: Interactive Analysis
To explore the analysis and interact with graphs:
1. Start Jupyter:
   ```bash
   jupyter notebook
   ```
2. Open `funnel_analysis.ipynb` and run all cells.

### Step 4: Quick Report Viewing
If you just want to see the results without running code, open the pre-rendered HTML file in any browser:
```bash
# On Linux/WSL
xdg-open executed_funnel_analysis.html
# On Mac
open executed_funnel_analysis.html
```

## 📬 Contact & Submission
- Created for: **Future Interns - Data Science Internship**
- Repository: `FUTURE_DS_03`
