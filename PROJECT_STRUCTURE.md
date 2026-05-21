# Project Structure

```
Retail_Analysis_Project/
├── data/
│   └── store_sales.csv           # Main dataset (50,000+ rows)
│
├── output/                       # Analysis results (generated)
│   ├── dashboard.png            # Main dashboard visualization
│   ├── products_detail.png       # Product analysis charts
│   ├── top_products.csv         # Top 10 products
│   ├── seasonal_trends.csv      # Seasonal patterns
│   ├── category_analysis.csv    # Category performance
│   ├── customer_analysis.csv    # Customer demographics
│   ├── age_group_analysis.csv   # Age-based trends
│   └── payment_analysis.csv     # Payment methods
│
├── src/ (or root level)
│   ├── data_cleaner.py          # DataCleaner class
│   ├── analyzer.py              # RetailAnalyzer class
│   └── visualizer.py            # DashboardCreator class
│
├── main_analysis.py             # Full analysis pipeline
├── quick_analysis.py            # Fast analysis (<5s)
├── analysis.ipynb               # Interactive Jupyter notebook
├── setup.py                     # Setup and dependency check
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
├── PROJECT_STRUCTURE.md         # This file
├── CONTRIBUTING.md              # Contributing guidelines
├── .gitignore                   # Git configuration
└── LICENSE                      # License file
```

## File Descriptions

### Core Analysis Scripts
- **data_cleaner.py**: Handles data loading, missing values, data type conversion, outlier detection
- **analyzer.py**: Performs all analysis: products, seasons, customers, metrics
- **visualizer.py**: Creates dashboards and charts using Seaborn/Matplotlib

### Main Entry Points
- **main_analysis.py**: Complete analysis with full logging and results
- **quick_analysis.py**: Optimized for speed (<5 seconds)
- **analysis.ipynb**: Interactive Jupyter notebook for exploration

### Configuration
- **requirements.txt**: All Python dependencies
- **setup.py**: Automated setup and verification

### Documentation
- **README.md**: Quick start and overview
- **PROJECT_STRUCTURE.md**: This file - detailed structure
- **CONTRIBUTING.md**: Development guidelines

## Data Flow

```
data/store_sales.csv
        ↓
    [DataCleaner]
        ↓
    df_clean (validated data)
        ↓
    [RetailAnalyzer]
        ↓
    ├─→ top_products.csv
    ├─→ seasonal_trends.csv
    ├─→ category_analysis.csv
    ├─→ customer_analysis.csv
    ├─→ age_group_analysis.csv
    └─→ payment_analysis.csv
        ↓
    [DashboardCreator]
        ↓
    ├─→ dashboard.png
    └─→ products_detail.png
```

## Key Classes

### DataCleaner
Handles all data preprocessing:
- Load CSV data
- Remove duplicates
- Handle missing values
- Fix data types
- Detect outliers
- Validate ranges

### RetailAnalyzer
Comprehensive analysis engine:
- Top products analysis
- Seasonal trend analysis
- Category performance analysis
- Customer demographic analysis
- Age group analysis
- Payment method analysis
- Performance metrics calculation

### DashboardCreator
Visualization generation:
- Top products bar chart
- Seasonal revenue chart
- Category pie chart
- Customer gender comparison
- Discount impact analysis
- Age group spending heatmap
- Full comprehensive dashboard
- Product detail charts

## Output Files

### CSV Reports
- **top_products.csv**: Product name, revenue, quantity, avg price, rating
- **seasonal_trends.csv**: Season, category, sales, transactions, ratings
- **category_analysis.csv**: Category, revenue, items sold, avg/min/max prices
- **customer_analysis.csv**: Gender, customer count, spending, rating, discount
- **age_group_analysis.csv**: Age group, customer count, spending, rating
- **payment_analysis.csv**: Payment method, value, transactions, avg transaction

### Visualizations (PNG)
- **dashboard.png**: 6-panel comprehensive dashboard (18x14")
- **products_detail.png**: 4-panel product analysis (16x10")

All visualizations are high-DPI (300 DPI) suitable for presentations and reports.

## Performance Characteristics

- **Data Loading**: 0.5-1 second
- **Data Cleaning**: 0.5-1 second
- **Analysis**: 1-2 seconds
- **Visualization**: 1-2 seconds
- **Total Execution**: 3-5 seconds for full pipeline

Optimized for processing 50k+ rows efficiently.

## Dependencies

- **pandas**: Data manipulation
- **numpy**: Numerical operations
- **seaborn**: Statistical visualization
- **matplotlib**: Core plotting
- **jupyter**: Interactive notebooks

All specified in requirements.txt
