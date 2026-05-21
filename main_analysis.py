#!/usr/bin/env python3
"""
Retail Analysis - Main Analysis Script
Comprehensive data analysis and visualization for retail sales dataset.
"""

import time
import logging
import pandas as pd
from data_cleaner import DataCleaner
from analyzer import RetailAnalyzer
from visualizer import DashboardCreator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Execute complete retail analysis pipeline."""
    
    start_time = time.time()
    logger.info("=" * 70)
    logger.info("RETAIL SALES ANALYSIS - STARTING PIPELINE")
    logger.info("=" * 70)
    
    # Phase 1: Data Cleaning
    logger.info("\n[PHASE 1] Loading and cleaning data...")
    cleaner = DataCleaner('data/store_sales.csv')
    df_clean = cleaner.clean()
    
    cleaning_report = cleaner.get_cleaning_report()
    logger.info(f"Cleaning Report: {cleaning_report}")
    
    # Phase 2: Analysis
    logger.info("\n[PHASE 2] Running retail analysis...")
    analyzer = RetailAnalyzer(df_clean)
    analysis_results = analyzer.get_all_analysis()
    
    # Phase 3: Visualization
    logger.info("\n[PHASE 3] Creating visualizations and dashboards...")
    visualizer = DashboardCreator(analyzer)
    visualizer.create_all_visualizations('output')
    
    # Phase 4: Save Results
    logger.info("\n[PHASE 4] Saving analysis results...")
    analyzer.save_analysis_results('output')
    
    # Display Key Insights
    logger.info("\n" + "=" * 70)
    logger.info("KEY INSIGHTS & FINDINGS")
    logger.info("=" * 70)
    
    metrics = analyzer.get_performance_metrics()
    top_products = analyzer.get_top_products(5)
    seasonal = analyzer.get_seasonal_trends()
    categories = analyzer.get_category_analysis()
    
    logger.info("\n📊 PERFORMANCE METRICS:")
    logger.info(f"   Total Revenue: ${metrics['total_revenue']:,.2f}")
    logger.info(f"   Total Transactions: {metrics['total_transactions']:,}")
    logger.info(f"   Unique Customers: {metrics['total_customers']:,}")
    logger.info(f"   Average Transaction Value: ${metrics['avg_transaction_value']:.2f}")
    logger.info(f"   Customer Satisfaction (Avg Rating): {metrics['avg_customer_rating']:.2f}/5.0")
    logger.info(f"   Repeat Customer Rate: {metrics['repeat_customer_percentage']:.1f}%")
    
    logger.info("\n🏆 TOP 5 PRODUCTS BY REVENUE:")
    for idx, row in top_products.iterrows():
        logger.info(f"   {idx+1}. {row['ItemPurchased']}")
        logger.info(f"      Revenue: ${row['Total_Revenue']:,.2f} | Quantity: {int(row['Quantity_Sold'])} | Rating: {row['Avg_Rating']:.1f}⭐")
    
    logger.info("\n🌍 SEASONAL TRENDS (Top 5):")
    for idx, row in seasonal.head().iterrows():
        logger.info(f"   {row['Season']} - {row['Category']}")
        logger.info(f"      Sales: ${row['Total_Sales']:,.2f} | Transactions: {int(row['Transactions'])} | Avg Rating: {row['Avg_Rating']:.1f}⭐")
    
    logger.info("\n📦 CATEGORY PERFORMANCE:")
    for idx, row in categories.iterrows():
        logger.info(f"   {row['Category']}")
        logger.info(f"      Revenue: ${row['Total_Revenue']:,.2f} | Items: {int(row['Items_Sold'])} | Avg Price: ${row['Avg_Price']:.2f} | Rating: {row['Avg_Rating']:.1f}⭐")
    
    # Calculate execution time
    elapsed_time = time.time() - start_time
    
    logger.info("\n" + "=" * 70)
    logger.info("ANALYSIS COMPLETE ✅")
    logger.info("=" * 70)
    logger.info(f"Total Execution Time: {elapsed_time:.2f} seconds")
    logger.info("Output saved to: output/")
    logger.info("\nGenerated Files:")
    logger.info("  - output/dashboard.png (Main dashboard visualization)")
    logger.info("  - output/products_detail.png (Detailed product analysis)")
    logger.info("  - output/top_products.csv (Top 10 products)")
    logger.info("  - output/seasonal_trends.csv (Seasonal analysis)")
    logger.info("  - output/category_analysis.csv (Category performance)")
    logger.info("  - output/customer_analysis.csv (Customer demographics)")
    logger.info("  - output/age_group_analysis.csv (Age group trends)")
    logger.info("  - output/payment_analysis.csv (Payment method analysis)")
    logger.info("=" * 70)
    
    return 0


if __name__ == '__main__':
    exit(main())
