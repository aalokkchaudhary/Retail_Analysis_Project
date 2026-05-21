import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import logging
from typing import Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (16, 12)


class DashboardCreator:
    """Create visualizations and dashboards from retail analysis."""
    
    def __init__(self, analyzer):
        """Initialize with RetailAnalyzer instance."""
        self.analyzer = analyzer
        self.df = analyzer.df
        logger.info("Dashboard creator initialized")
    
    def create_top_products_chart(self, ax, n: int = 10) -> None:
        """Create bar chart for top products."""
        top_products = self.analyzer.get_top_products(n)
        
        colors = sns.color_palette("viridis", len(top_products))
        bars = ax.barh(top_products['ItemPurchased'], top_products['Total_Revenue'], color=colors)
        
        ax.set_xlabel('Total Revenue ($)', fontsize=11, fontweight='bold')
        ax.set_ylabel('Product', fontsize=11, fontweight='bold')
        ax.set_title(f'Top {n} Products by Revenue', fontsize=13, fontweight='bold', pad=10)
        
        # Add value labels
        for i, (bar, val) in enumerate(zip(bars, top_products['Total_Revenue'])):
            ax.text(val, bar.get_y() + bar.get_height()/2, f' ${val:,.0f}', 
                   va='center', fontsize=9)
    
    def create_seasonal_revenue_chart(self, ax) -> None:
        """Create line chart for seasonal revenue trends."""
        seasonal_summary = self.df.groupby('Season')['Amount'].sum().sort_values(ascending=False)
        
        seasons_order = ['Spring', 'Summer', 'Autumn', 'Winter']
        seasonal_summary = self.df.groupby('Season')['Amount'].sum().reindex(seasons_order)
        
        colors = sns.color_palette("husl", len(seasonal_summary))
        ax.bar(seasonal_summary.index, seasonal_summary.values, color=colors, alpha=0.7, edgecolor='black', linewidth=1.5)
        
        ax.set_ylabel('Total Revenue ($)', fontsize=11, fontweight='bold')
        ax.set_xlabel('Season', fontsize=11, fontweight='bold')
        ax.set_title('Revenue by Season', fontsize=13, fontweight='bold', pad=10)
        
        # Add value labels
        for i, v in enumerate(seasonal_summary.values):
            ax.text(i, v + 500, f'${v:,.0f}', ha='center', fontweight='bold', fontsize=10)
    
    def create_category_performance_chart(self, ax) -> None:
        """Create pie chart for category distribution."""
        category_sales = self.df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
        
        colors = sns.color_palette("Set2", len(category_sales))
        wedges, texts, autotexts = ax.pie(category_sales.values, labels=category_sales.index, autopct='%1.1f%%',
                                            colors=colors, startangle=90, textprops={'fontsize': 10})
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title('Sales Distribution by Category', fontsize=13, fontweight='bold', pad=10)
    
    def create_customer_gender_chart(self, ax) -> None:
        """Create comparison chart for customer gender metrics."""
        gender_data = self.df.groupby('Gender').agg({
            'Amount': 'mean',
            'ItemRating': 'mean'
        }).round(2)
        
        x = range(len(gender_data))
        width = 0.35
        
        bars1 = ax.bar([i - width/2 for i in x], gender_data['Amount'], width, 
                       label='Avg Spending ($)', color='#FF6B6B', alpha=0.8)
        ax2 = ax.twinx()
        bars2 = ax2.bar([i + width/2 for i in x], gender_data['ItemRating'], width,
                        label='Avg Rating', color='#4ECDC4', alpha=0.8)
        
        ax.set_xlabel('Gender', fontsize=11, fontweight='bold')
        ax.set_ylabel('Avg Spending ($)', fontsize=11, fontweight='bold', color='#FF6B6B')
        ax2.set_ylabel('Avg Rating', fontsize=11, fontweight='bold', color='#4ECDC4')
        ax.set_xticks(x)
        ax.set_xticklabels(gender_data.index)
        ax.set_title('Customer Metrics by Gender', fontsize=13, fontweight='bold', pad=10)
        
        ax.legend(loc='upper left', fontsize=9)
        ax2.legend(loc='upper right', fontsize=9)
    
    def create_discount_impact_chart(self, ax) -> None:
        """Create scatter plot showing discount vs rating impact."""
        # Create discount bins
        discount_bins = pd.cut(self.df['DiscountApplied(%)'], bins=5)
        discount_impact = self.df.groupby(discount_bins).agg({
            'Amount': 'mean',
            'ItemRating': 'mean',
            'CustomerID': 'count'
        }).reset_index()
        
        discount_impact.columns = ['Discount_Range', 'Avg_Amount', 'Avg_Rating', 'Count']
        discount_impact['Discount_Range'] = discount_impact['Discount_Range'].astype(str)
        
        scatter = ax.scatter(range(len(discount_impact)), discount_impact['Avg_Amount'], 
                            s=discount_impact['Count']*2, alpha=0.6, c=discount_impact['Avg_Rating'],
                            cmap='RdYlGn', edgecolors='black', linewidth=1.5)
        
        ax.set_xlabel('Discount Range', fontsize=11, fontweight='bold')
        ax.set_ylabel('Average Amount ($)', fontsize=11, fontweight='bold')
        ax.set_xticks(range(len(discount_impact)))
        ax.set_xticklabels([f"{i+1}" for i in range(len(discount_impact))], fontsize=9)
        ax.set_title('Discount Impact on Sales & Ratings', fontsize=13, fontweight='bold', pad=10)
        
        cbar = plt.colorbar(scatter, ax=ax)
        cbar.set_label('Avg Rating', fontsize=10, fontweight='bold')
    
    def create_age_spending_chart(self, ax) -> None:
        """Create heatmap for age groups vs categories."""
        age_bins = pd.cut(self.df['Age'], bins=[0, 30, 40, 50, 60, 100],
                          labels=['18-30', '31-40', '41-50', '51-60', '60+'])
        
        heatmap_data = pd.crosstab(age_bins, self.df['Category'], values=self.df['Amount'], aggfunc='mean')
        
        sns.heatmap(heatmap_data, annot=True, fmt='.0f', cmap='YlOrRd', ax=ax, 
                   cbar_kws={'label': 'Avg Amount ($)'}, linewidths=0.5)
        
        ax.set_xlabel('Category', fontsize=11, fontweight='bold')
        ax.set_ylabel('Age Group', fontsize=11, fontweight='bold')
        ax.set_title('Average Spending by Age Group & Category', fontsize=13, fontweight='bold', pad=10)
    
    def create_full_dashboard(self, output_path: str = 'output/dashboard.png') -> None:
        """Create comprehensive dashboard with all visualizations."""
        logger.info("Creating full dashboard...")
        
        fig = plt.figure(figsize=(18, 14))
        fig.suptitle('Retail Sales Analysis Dashboard', fontsize=18, fontweight='bold', y=0.98)
        
        # Create subplots
        gs = fig.add_gridspec(3, 3, hspace=0.35, wspace=0.3)
        
        ax1 = fig.add_subplot(gs[0, :2])  # Top products (2 cols)
        ax2 = fig.add_subplot(gs[0, 2])   # Seasonal (1 col)
        ax3 = fig.add_subplot(gs[1, 0])   # Category pie
        ax4 = fig.add_subplot(gs[1, 1])   # Gender metrics
        ax5 = fig.add_subplot(gs[1, 2])   # Discount impact
        ax6 = fig.add_subplot(gs[2, :])   # Age spending heatmap
        
        # Create visualizations
        self.create_top_products_chart(ax1, n=8)
        self.create_seasonal_revenue_chart(ax2)
        self.create_category_performance_chart(ax3)
        self.create_customer_gender_chart(ax4)
        self.create_discount_impact_chart(ax5)
        self.create_age_spending_chart(ax6)
        
        # Add performance metrics as text
        metrics = self.analyzer.get_performance_metrics()
        metrics_text = f"""
Key Performance Metrics:
• Total Revenue: ${metrics['total_revenue']:,.0f}
• Total Transactions: {metrics['total_transactions']:,}
• Unique Customers: {metrics['total_customers']:,}
• Avg Transaction: ${metrics['avg_transaction_value']:.2f}
• Avg Rating: {metrics['avg_customer_rating']:.2f}/5.0
• Repeat Customers: {metrics['repeat_customer_percentage']:.1f}%
        """
        
        fig.text(0.02, 0.02, metrics_text, fontsize=9, family='monospace',
                bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.3))
        
        logger.info(f"Saving dashboard to {output_path}")
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        logger.info("Dashboard saved successfully")
    
    def create_product_detail_charts(self, output_path: str = 'output/products_detail.png') -> None:
        """Create detailed product analysis charts."""
        logger.info("Creating product detail charts...")
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 10))
        fig.suptitle('Product Analysis Details', fontsize=16, fontweight='bold')
        
        # Top products by quantity
        top_qty = self.df['ItemPurchased'].value_counts().head(10)
        axes[0, 0].barh(top_qty.index, top_qty.values, color=sns.color_palette("Blues_r", 10))
        axes[0, 0].set_xlabel('Quantity Sold', fontweight='bold')
        axes[0, 0].set_title('Top 10 Products by Quantity', fontweight='bold')
        
        # Product ratings
        product_ratings = self.df.groupby('ItemPurchased')['ItemRating'].mean().sort_values(ascending=False).head(10)
        axes[0, 1].barh(product_ratings.index, product_ratings.values, color=sns.color_palette("Greens_r", 10))
        axes[0, 1].set_xlabel('Average Rating', fontweight='bold')
        axes[0, 1].set_title('Top 10 Products by Rating', fontweight='bold')
        
        # Category item count
        category_items = self.df.groupby('Category')['ItemPurchased'].nunique().sort_values(ascending=False)
        axes[1, 0].bar(category_items.index, category_items.values, color=sns.color_palette("Set2", len(category_items)))
        axes[1, 0].set_ylabel('Number of Products', fontweight='bold')
        axes[1, 0].set_title('Product Variety by Category', fontweight='bold')
        axes[1, 0].tick_params(axis='x', rotation=45)
        
        # Price distribution
        axes[1, 1].hist(self.df['Amount'], bins=50, color='#FF6B6B', alpha=0.7, edgecolor='black')
        axes[1, 1].axvline(self.df['Amount'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: ${self.df["Amount"].mean():.2f}')
        axes[1, 1].axvline(self.df['Amount'].median(), color='green', linestyle='--', linewidth=2, label=f'Median: ${self.df["Amount"].median():.2f}')
        axes[1, 1].set_xlabel('Price ($)', fontweight='bold')
        axes[1, 1].set_ylabel('Frequency', fontweight='bold')
        axes[1, 1].set_title('Price Distribution', fontweight='bold')
        axes[1, 1].legend()
        
        plt.tight_layout()
        logger.info(f"Saving product detail charts to {output_path}")
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        logger.info("Product detail charts saved")
    
    def create_all_visualizations(self, output_dir: str = 'output') -> None:
        """Create all visualizations and save."""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        logger.info("Creating all visualizations...")
        self.create_full_dashboard(f'{output_dir}/dashboard.png')
        self.create_product_detail_charts(f'{output_dir}/products_detail.png')
        logger.info("All visualizations created successfully")
