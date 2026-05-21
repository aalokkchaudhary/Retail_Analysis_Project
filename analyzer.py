import pandas as pd
import numpy as np
from typing import Dict, List
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class RetailAnalyzer:
    """Comprehensive retail data analysis class."""
    
    def __init__(self, df: pd.DataFrame):
        """Initialize analyzer with cleaned dataframe."""
        self.df = df
        self.analysis_results = {}
        logger.info(f"Analyzer initialized with {len(df)} records")
    
    def get_top_products(self, n: int = 10) -> pd.DataFrame:
        """Get top N products by revenue."""
        logger.info(f"Analyzing top {n} products by revenue...")
        
        top_products = self.df.groupby('ItemPurchased').agg({
            'Amount': ['sum', 'count', 'mean'],
            'ItemRating': 'mean'
        }).round(2)
        
        top_products.columns = ['Total_Revenue', 'Quantity_Sold', 'Avg_Price', 'Avg_Rating']
        top_products = top_products.sort_values('Total_Revenue', ascending=False).head(n)
        top_products = top_products.reset_index()
        
        self.analysis_results['top_products'] = top_products
        logger.info(f"Top {n} products identified")
        
        return top_products
    
    def get_seasonal_trends(self) -> pd.DataFrame:
        """Analyze seasonal trends by category."""
        logger.info("Analyzing seasonal trends...")
        
        seasonal = self.df.groupby(['Season', 'Category']).agg({
            'Amount': ['sum', 'count', 'mean'],
            'ItemRating': 'mean'
        }).round(2)
        
        seasonal.columns = ['Total_Sales', 'Transactions', 'Avg_Transaction', 'Avg_Rating']
        seasonal = seasonal.sort_values('Total_Sales', ascending=False).reset_index()
        
        self.analysis_results['seasonal_trends'] = seasonal
        logger.info("Seasonal trends analyzed")
        
        return seasonal
    
    def get_category_analysis(self) -> pd.DataFrame:
        """Analyze performance by product category."""
        logger.info("Analyzing product categories...")
        
        category = self.df.groupby('Category').agg({
            'Amount': ['sum', 'count', 'mean', 'min', 'max'],
            'ItemRating': 'mean'
        }).round(2)
        
        category.columns = ['Total_Revenue', 'Items_Sold', 'Avg_Price', 'Min_Price', 'Max_Price', 'Avg_Rating']
        category = category.sort_values('Total_Revenue', ascending=False).reset_index()
        
        self.analysis_results['category_analysis'] = category
        logger.info("Category analysis completed")
        
        return category
    
    def get_customer_analysis(self) -> pd.DataFrame:
        """Analyze customer demographics and behavior."""
        logger.info("Analyzing customer demographics...")
        
        customer = self.df.groupby('Gender').agg({
            'CustomerID': 'count',
            'Amount': ['sum', 'mean'],
            'ItemRating': 'mean',
            'DiscountApplied(%)': 'mean',
            'Age': 'mean'
        }).round(2)
        
        customer.columns = ['Total_Customers', 'Total_Spending', 'Avg_Spending', 'Avg_Rating', 'Avg_Discount', 'Avg_Age']
        customer = customer.reset_index()
        
        self.analysis_results['customer_analysis'] = customer
        logger.info("Customer analysis completed")
        
        return customer
    
    def get_age_group_analysis(self) -> pd.DataFrame:
        """Analyze customers by age groups."""
        logger.info("Analyzing age group trends...")
        
        self.df['Age_Group'] = pd.cut(self.df['Age'], 
                                       bins=[0, 30, 40, 50, 60, 100],
                                       labels=['18-30', '31-40', '41-50', '51-60', '60+'])
        
        age_group = self.df.groupby('Age_Group').agg({
            'CustomerID': 'count',
            'Amount': ['sum', 'mean'],
            'ItemRating': 'mean',
            'DiscountApplied(%)': 'mean'
        }).round(2)
        
        age_group.columns = ['Customer_Count', 'Total_Spending', 'Avg_Spending', 'Avg_Rating', 'Avg_Discount']
        age_group = age_group.reset_index()
        
        self.analysis_results['age_group_analysis'] = age_group
        logger.info("Age group analysis completed")
        
        return age_group
    
    def get_performance_metrics(self) -> Dict:
        """Calculate key performance metrics."""
        logger.info("Calculating performance metrics...")
        
        metrics = {
            'total_revenue': self.df['Amount'].sum(),
            'total_transactions': len(self.df),
            'avg_transaction_value': self.df['Amount'].mean(),
            'median_transaction_value': self.df['Amount'].median(),
            'total_customers': self.df['CustomerID'].nunique(),
            'avg_customer_rating': self.df['ItemRating'].mean(),
            'avg_discount_applied': self.df['DiscountApplied(%)'].mean(),
            'repeat_customer_percentage': (self.df['PreviousPurchases'] > 0).sum() / len(self.df) * 100,
            'most_popular_category': self.df['Category'].value_counts().index[0],
            'best_rated_product': self.df.groupby('ItemPurchased')['ItemRating'].mean().idxmax(),
        }
        
        for key, value in metrics.items():
            if isinstance(value, float):
                metrics[key] = round(value, 2)
            logger.info(f"{key}: {metrics[key]}")
        
        self.analysis_results['performance_metrics'] = metrics
        return metrics
    
    def get_payment_method_analysis(self) -> pd.DataFrame:
        """Analyze customer preferences by payment method."""
        logger.info("Analyzing payment methods...")
        
        payment = self.df.groupby('PaymentMethod').agg({
            'Amount': ['sum', 'count', 'mean'],
            'ItemRating': 'mean'
        }).round(2)
        
        payment.columns = ['Total_Value', 'Transactions', 'Avg_Transaction', 'Avg_Rating']
        payment = payment.sort_values('Total_Value', ascending=False).reset_index()
        
        self.analysis_results['payment_analysis'] = payment
        logger.info("Payment method analysis completed")
        
        return payment
    
    def get_all_analysis(self) -> Dict:
        """Run complete analysis suite."""
        logger.info("=" * 60)
        logger.info("Running complete retail analysis...")
        logger.info("=" * 60)
        
        self.get_top_products()
        self.get_seasonal_trends()
        self.get_category_analysis()
        self.get_customer_analysis()
        self.get_age_group_analysis()
        self.get_performance_metrics()
        self.get_payment_method_analysis()
        
        logger.info("=" * 60)
        logger.info("Analysis complete!")
        logger.info("=" * 60)
        
        return self.analysis_results
    
    def save_analysis_results(self, output_dir: str = 'output') -> None:
        """Save all analysis results to CSV files."""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        for name, result in self.analysis_results.items():
            if isinstance(result, pd.DataFrame):
                filepath = f"{output_dir}/{name}.csv"
                result.to_csv(filepath, index=False)
                logger.info(f"Saved {name} to {filepath}")
