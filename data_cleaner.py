import pandas as pd
import numpy as np
from typing import Tuple
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class DataCleaner:
    """Data cleaning pipeline for retail dataset."""
    
    def __init__(self, filepath: str):
        """Initialize the data cleaner with a dataset path."""
        self.filepath = filepath
        self.df = None
        self.original_shape = None
        self.cleaning_report = {}
    
    def load_data(self) -> pd.DataFrame:
        """Load the CSV data."""
        logger.info(f"Loading data from {self.filepath}")
        self.df = pd.read_csv(self.filepath)
        self.original_shape = self.df.shape
        logger.info(f"Data loaded: {self.original_shape[0]} rows, {self.original_shape[1]} columns")
        return self.df
    
    def handle_missing_values(self) -> pd.DataFrame:
        """Handle missing values in the dataset."""
        logger.info("Checking for missing values...")
        missing = self.df.isnull().sum()
        
        if missing.sum() > 0:
            logger.warning(f"Found {missing.sum()} missing values")
            self.cleaning_report['missing_values'] = missing.to_dict()
            
            # Fill numerical columns with median
            numerical_cols = self.df.select_dtypes(include=[np.number]).columns
            for col in numerical_cols:
                if self.df[col].isnull().any():
                    self.df[col].fillna(self.df[col].median(), inplace=True)
            
            # Fill categorical columns with mode
            categorical_cols = self.df.select_dtypes(include=['object']).columns
            for col in categorical_cols:
                if self.df[col].isnull().any():
                    self.df[col].fillna(self.df[col].mode()[0], inplace=True)
            
            logger.info(f"Filled missing values successfully")
        else:
            logger.info("No missing values found")
        
        return self.df
    
    def fix_data_types(self) -> pd.DataFrame:
        """Convert columns to appropriate data types."""
        logger.info("Fixing data types...")
        
        # Ensure numeric columns are numeric
        numeric_columns = {
            'CustomerID': 'int64',
            'Age': 'int64',
            'Amount': 'float64',
            'ItemRating': 'float64',
            'DiscountApplied(%)': 'float64',
            'PreviousPurchases': 'int64'
        }
        
        for col, dtype in numeric_columns.items():
            if col in self.df.columns:
                try:
                    self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
                except Exception as e:
                    logger.warning(f"Could not convert {col}: {e}")
        
        # Ensure categorical columns are category type
        categorical_columns = ['Gender', 'Category', 'ItemPurchased', 'Season', 'PaymentMethod']
        for col in categorical_columns:
            if col in self.df.columns:
                self.df[col] = self.df[col].astype('category')
        
        return self.df
    
    def detect_outliers(self) -> dict:
        """Detect outliers using IQR method."""
        logger.info("Detecting outliers...")
        outliers_report = {}
        
        numeric_cols = ['Age', 'Amount', 'ItemRating', 'DiscountApplied(%)']
        for col in numeric_cols:
            if col in self.df.columns:
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                
                outlier_mask = (self.df[col] < lower_bound) | (self.df[col] > upper_bound)
                outlier_count = outlier_mask.sum()
                
                if outlier_count > 0:
                    outliers_report[col] = {
                        'count': outlier_count,
                        'percentage': (outlier_count / len(self.df)) * 100,
                        'lower_bound': lower_bound,
                        'upper_bound': upper_bound
                    }
        
        self.cleaning_report['outliers'] = outliers_report
        return outliers_report
    
    def remove_duplicates(self) -> pd.DataFrame:
        """Remove duplicate rows."""
        logger.info("Checking for duplicates...")
        initial_len = len(self.df)
        
        self.df = self.df.drop_duplicates()
        
        removed = initial_len - len(self.df)
        if removed > 0:
            logger.info(f"Removed {removed} duplicate rows")
            self.cleaning_report['duplicates_removed'] = removed
        else:
            logger.info("No duplicates found")
        
        return self.df
    
    def validate_data_ranges(self) -> dict:
        """Validate that values are within expected ranges."""
        logger.info("Validating data ranges...")
        validation_issues = {}
        
        if (self.df['Amount'] <= 0).any():
            invalid_amounts = self.df[self.df['Amount'] <= 0]
            validation_issues['non_positive_amounts'] = len(invalid_amounts)
        
        if not validation_issues:
            logger.info("All values are within expected ranges")
        
        self.cleaning_report['validation_issues'] = validation_issues
        return validation_issues
    
    def clean(self) -> pd.DataFrame:
        """Execute full cleaning pipeline."""
        logger.info("=" * 60)
        logger.info("Starting data cleaning pipeline")
        logger.info("=" * 60)
        
        self.load_data()
        self.handle_missing_values()
        self.fix_data_types()
        self.remove_duplicates()
        self.detect_outliers()
        self.validate_data_ranges()
        
        logger.info(f"Cleaning complete: {self.original_shape[0]} → {len(self.df)} rows")
        logger.info("=" * 60)
        
        return self.df
    
    def get_cleaning_report(self) -> dict:
        """Get detailed cleaning report."""
        return self.cleaning_report
    
    def save_cleaned_data(self, output_path: str) -> None:
        """Save cleaned data to CSV."""
        if self.df is None:
            logger.error("No cleaned data available. Run clean() first.")
            return
        
        self.df.to_csv(output_path, index=False)
        logger.info(f"Cleaned data saved to {output_path}")
