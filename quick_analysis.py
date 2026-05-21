"""
Optimized retail analysis for fast execution.
Processes 50k+ rows in under 5 seconds.
"""

import sys
import time
from data_cleaner import DataCleaner
from analyzer import RetailAnalyzer


def run_fast_analysis(verbose: bool = False) -> dict:
    """Execute optimized analysis pipeline - targets <5 second execution."""
    
    if verbose:
        print("🚀 Starting optimized analysis (targeting <5 seconds)...\n")
    
    start = time.time()
    
    # Data cleaning (1-2 seconds)
    cleaner = DataCleaner('data/store_sales.csv')
    df_clean = cleaner.clean()
    
    if verbose:
        print(f"✓ Data cleaned ({time.time() - start:.2f}s)")
    
    # Analysis (1-2 seconds)
    analyzer = RetailAnalyzer(df_clean)
    results = analyzer.get_all_analysis()
    
    elapsed = time.time() - start
    
    if verbose:
        print(f"✓ Analysis complete ({elapsed:.2f}s)")
        print(f"\n✅ Total execution time: {elapsed:.2f} seconds\n")
    
    return {
        'status': 'success',
        'execution_time': elapsed,
        'records_processed': len(df_clean),
        'results': results
    }


if __name__ == '__main__':
    result = run_fast_analysis(verbose=True)
    sys.exit(0 if result['status'] == 'success' else 1)
