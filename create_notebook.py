import nbformat as nbf

nb = nbf.v4.new_notebook()

# Markdown Cell: Introduction
text_intro = """# Marketing Funnel & Conversion Performance Analysis

## 🔍 Overview
In this analysis, we explore the marketing funnel of a hypothetical business to understand how effectively users are being converted from initial visitors to paying customers.

### Key Objectives:
1. **Analyze Funnel Stages**: Understand the drop-offs at each stage (Visitor -> Lead -> MQL -> SQL -> Customer).
2. **Channel Performance**: Identify which marketing channels bring in the highest quality leads.
3. **Actionable Recommendations**: Provide data-driven insights to improve conversion rates.
"""

# Code Cell: Setup
code_setup = """import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
df = pd.read_csv('marketing_data.csv')
df['timestamp'] = pd.to_datetime(df['timestamp'])

# Display first few rows
df.head()"""

# Markdown Cell: Data Inspection
text_eda = """## 🛠️ Data Inspection & Cleaning
We check for missing values and ensure the funnel ordering is correct."""

# Code Cell: EDA
code_eda = """# Check for missing values
print("Missing values:\\n", df.isnull().sum())

# Define funnel stage order
stage_order = ['Visitor', 'Lead', 'MQL', 'SQL', 'Customer']
df['stage'] = pd.Categorical(df['stage'], categories=stage_order, ordered=True)

# Count users at each stage
funnel_counts = df.groupby('stage', observed=True)['user_id'].nunique().reset_index()
funnel_counts.columns = ['stage', 'count']
funnel_counts"""

# Markdown Cell: Funnel Visualization
text_viz = """## 📊 Funnel Visualization
The funnel chart below shows the absolute number of users at each stage and the drop-off rate."""

# Code Cell: Funnel Viz
code_viz = """fig = px.funnel(funnel_counts, x='count', y='stage', title='Overall Marketing Funnel')
fig.show()"""

# Markdown Cell: Conversion Rates
text_conversion = """## 📈 Conversion Metrics
We calculate the conversion rate at each step to identify the "leakiest" parts of the funnel."""

# Code Cell: Conversion Rate Calculation
code_conversion = """# Calculate step-to-step conversion rates
funnel_counts['conversion_rate'] = funnel_counts['count'].pct_change().fillna(0) + 1
funnel_counts['conversion_rate'] = funnel_counts['conversion_rate'].apply(lambda x: x if x <= 1 else 1) # First step is 100%

# Overall conversion rate (Visitor to Customer)
total_visitors = funnel_counts.iloc[0]['count']
total_customers = funnel_counts.iloc[-1]['count']
overall_cr = (total_customers / total_visitors) * 100

print(f"Overall Conversion Rate: {overall_cr:.2f}%")
funnel_counts"""

# Markdown Cell: Channel Performance
text_channel = """## 🌐 Channel Performance Analysis
Which channels are most effective at driving high-quality leads that eventually convert to customers?"""

# Code Cell: Channel Analysis
code_channel = """# Pivot table for stages by channel
channel_funnel = df.groupby(['channel', 'stage'], observed=True)['user_id'].nunique().unstack().fillna(0)

# Calculate Lead-to-Customer conversion rate per channel
channel_funnel['Lead_to_Customer_CR'] = (channel_funnel['Customer'] / channel_funnel['Lead']) * 100
channel_funnel = channel_funnel.sort_values(by='Lead_to_Customer_CR', ascending=False)

# Visualize Channel Performance
plt.figure(figsize=(10, 6))
sns.barplot(x=channel_funnel.index, y=channel_funnel['Lead_to_Customer_CR'], palette='viridis')
plt.title('Lead-to-Customer Conversion Rate by Channel')
plt.ylabel('Conversion Rate (%)')
plt.xticks(rotation=45)
plt.show()

channel_funnel"""

# Markdown Cell: Insights & Recommendations
text_recommendations = """## 💡 Key Insights & Recommendations

### 📍 Insights
1. **Identify the Bottleneck**: Observe where the steepest drop-off occurs (e.g., MQL to SQL).
2. **Top Channels**: Identify which channel has the highest Lead-to-Customer conversion vs. which has the most volume.
3. **Lead Quality**: Check if "Organic Search" leads are of higher quality than "Paid Search" leads.

### 🚀 Recommendations
- **Optimize the SQL Stage**: If the SQL to Customer conversion is low, consider refining the sales pitch or following up faster.
- **Double Down on High-ROI Channels**: Reallocate budget towards channels with the highest Lead-to-Customer conversion rates.
- **Nurture MQLs**: If MQL to SQL is a bottleneck, implement better lead nurturing email sequences.
"""

nb.cells = [
    nbf.v4.new_markdown_cell(text_intro),
    nbf.v4.new_code_cell(code_setup),
    nbf.v4.new_markdown_cell(text_eda),
    nbf.v4.new_code_cell(code_eda),
    nbf.v4.new_markdown_cell(text_viz),
    nbf.v4.new_code_cell(code_viz),
    nbf.v4.new_markdown_cell(text_conversion),
    nbf.v4.new_code_cell(code_conversion),
    nbf.v4.new_markdown_cell(text_channel),
    nbf.v4.new_code_cell(code_channel),
    nbf.v4.new_markdown_cell(text_recommendations)
]

with open('funnel_analysis.ipynb', 'w') as f:
    nbf.write(nb, f)

print("Notebook 'funnel_analysis.ipynb' created successfully.")
