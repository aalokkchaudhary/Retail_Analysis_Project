# Quick Reference Guide

## 🚀 Getting Started (5 minutes)

### Installation
```bash
cd d:\Retail_Analysis_Project
python setup.py
```

### Run Analysis
```bash
# Full analysis with detailed output
python main_analysis.py

# Fast analysis (under 5 seconds)
python quick_analysis.py

# Interactive notebook
jupyter notebook analysis.ipynb
```

---

## 📊 Key Outputs

### CSV Files (in `output/` folder)
| File | Content |
|------|---------|
| top_products.csv | Top 10 products by revenue |
| seasonal_trends.csv | Sales by season & category |
| category_analysis.csv | Category performance |
| customer_analysis.csv | Gender demographics |
| age_group_analysis.csv | Age-based analysis |
| payment_analysis.csv | Payment method stats |

### Visualizations (PNG, 300 DPI)
- `dashboard.png` - Comprehensive 6-panel dashboard
- `products_detail.png` - Detailed 4-panel product analysis

---

## 🔧 Import & Use in Your Code

```python
# Data cleaning
from data_cleaner import DataCleaner
cleaner = DataCleaner('data/store_sales.csv')
df_clean = cleaner.clean()

# Analysis
from analyzer import RetailAnalyzer
analyzer = RetailAnalyzer(df_clean)
top_products = analyzer.get_top_products(10)
metrics = analyzer.get_performance_metrics()

# Visualizations
from visualizer import DashboardCreator
visualizer = DashboardCreator(analyzer)
visualizer.create_all_visualizations('output')
```

---

## 📈 Available Analysis Methods

```python
analyzer.get_top_products(n=10)          # Top N products
analyzer.get_seasonal_trends()           # Season analysis
analyzer.get_category_analysis()         # Category performance
analyzer.get_customer_analysis()         # Gender demographics
analyzer.get_age_group_analysis()        # Age groups
analyzer.get_payment_method_analysis()   # Payment methods
analyzer.get_performance_metrics()       # KPIs
analyzer.get_all_analysis()             # Run all
```

---

## 💾 Save Results

```python
# Save analysis results to CSV
analyzer.save_analysis_results('output')

# Save cleaned data
cleaner.save_cleaned_data('output/cleaned_data.csv')

# Get cleaning report
report = cleaner.get_cleaning_report()
```

---

## 📚 Documentation Map

| Document | Purpose |
|----------|---------|
| README.md | Quick start & overview |
| PROJECT_STRUCTURE.md | Architecture & design |
| CONTRIBUTING.md | Development guidelines |
| GITHUB_DEPLOYMENT.md | Deployment instructions |
| PROJECT_COMPLETION_SUMMARY.md | Project overview |
| CHANGELOG.md | Version history |
| LICENSE | MIT license |

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError"
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "Data file not found"
```bash
# Make sure you're in the project directory
cd d:\Retail_Analysis_Project
# Check data file exists
ls data/store_sales.csv
```

### Issue: Import errors in Jupyter
```bash
# Restart Jupyter kernel (Kernel → Restart)
# Or run from correct directory
```

### Issue: Matplotlib not showing plots
```python
# Add this at start of notebook
%matplotlib inline
```

---

## 🎯 Common Tasks

### Get top 5 products
```python
top5 = analyzer.get_top_products(5)
print(top5[['ItemPurchased', 'Total_Revenue']])
```

### Filter by category
```python
electronics = df_clean[df_clean['Category'] == 'Electronics']
print(f"Electronics revenue: ${electronics['Amount'].sum():,.2f}")
```

### Filter by season
```python
summer = df_clean[df_clean['Season'] == 'Summer']
print(f"Summer transactions: {len(summer)}")
```

### Group by gender
```python
by_gender = df_clean.groupby('Gender')['Amount'].agg(['sum', 'mean', 'count'])
print(by_gender)
```

### Get rating stats
```python
avg_rating = df_clean['ItemRating'].mean()
print(f"Average rating: {avg_rating:.2f}/5.0")
```

---

## 🔍 Data Overview

| Field | Type | Range | Example |
|-------|------|-------|---------|
| CustomerID | Integer | 1-50000 | 42 |
| Age | Integer | 18-68 | 35 |
| Gender | Category | Male/Female | Female |
| Category | Category | 10 types | Electronics |
| ItemPurchased | String | Product names | Laptop |
| Amount | Float | $10-$2500 | $349.99 |
| Season | Category | Spring/Summer/Autumn/Winter | Summer |
| PaymentMethod | Category | Card/Cash/COD/Wallet | Card |
| ItemRating | Float | 1.0-5.0 | 4.2 |
| DiscountApplied(%) | Float | 0-30 | 15 |
| PreviousPurchases | Integer | 0-20 | 8 |

---

## 📊 Key Metrics Explained

**Total Revenue**: Sum of all transaction amounts
**Avg Transaction Value**: Mean spending per transaction
**Repeat Customer %**: % of customers with previous purchases
**Avg Rating**: Mean of all product ratings
**Most Popular Category**: Category with highest sales volume
**Best Rated Product**: Product with highest average rating

---

## 🚀 Performance Tips

For faster execution:
```bash
# Run quick analysis instead
python quick_analysis.py

# Use faster data types
df['category'] = df['category'].astype('category')

# Filter early
df_filtered = df[df['Amount'] > 1000]

# Avoid loops - use apply/vectorize
```

---

## 📱 Jupyter Notebook Tips

- `Shift + Enter` to run cell
- `Tab` for autocomplete
- `?function` to view docstring
- `%%time` to measure execution
- `%matplotlib inline` for plots
- `Ctrl + /` to comment code

---

## 🔐 Security Notes

- No API keys or secrets in code
- Safe to commit to GitHub
- No database connections hardcoded
- File paths are relative
- Suitable for production use

---

## 📞 Get Help

1. **Read Documentation**: Check README and guides
2. **Review Code Comments**: Look at docstrings
3. **Explore Notebook**: Interactive examples in analysis.ipynb
4. **Check Examples**: See usage in main_analysis.py
5. **Review Tests**: test_project.py shows expected behavior

---

## ✨ Tips for Success

1. **Start Simple**: Run main_analysis.py first
2. **Explore Data**: Use Jupyter for interactive exploration
3. **Check Output**: Review generated CSV files and images
4. **Read Docstrings**: Understand what each function does
5. **Modify Gradually**: Change one thing at a time
6. **Test Changes**: Run quick_analysis.py after changes
7. **Keep Data**: backup store_sales.csv before modifications

---

## 🎓 Learning Path

1. **Beginners**: Run scripts, explore output
2. **Intermediate**: Modify analysis in analyzer.py
3. **Advanced**: Add new analysis types or visualizations
4. **Expert**: Implement predictive models or API

---

## 📋 Checklist for New Users

- [ ] Cloned/downloaded project
- [ ] Ran setup.py successfully
- [ ] Data file is present
- [ ] Ran main_analysis.py
- [ ] Generated output files exist
- [ ] Viewed output/dashboard.png
- [ ] Explored analysis.ipynb
- [ ] Read PROJECT_STRUCTURE.md
- [ ] Understood file organization
- [ ] Ready for custom analysis!

---

**Last Updated**: 2024-05-21
**Version**: 1.0.0
**Status**: ✅ Production Ready
