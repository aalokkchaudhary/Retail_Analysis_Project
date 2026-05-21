#!/usr/bin/env python3
"""
Quick validation test for Retail Analysis Project
Tests all components can be imported and basic functions work
"""

import sys
import os


def test_imports():
    """Test that all modules can be imported."""
    print("🔍 Testing imports...")
    try:
        from data_cleaner import DataCleaner
        from analyzer import RetailAnalyzer
        from visualizer import DashboardCreator
        print("  ✓ All custom modules imported successfully")
        return True
    except ImportError as e:
        print(f"  ✗ Import failed: {e}")
        return False


def test_data_loading():
    """Test that data can be loaded."""
    print("\n📁 Testing data loading...")
    try:
        import pandas as pd
        df = pd.read_csv('data/store_sales.csv')
        print(f"  ✓ Data loaded: {len(df)} rows, {len(df.columns)} columns")
        print(f"  ✓ Columns: {', '.join(df.columns.tolist()[:5])}...")
        return True
    except Exception as e:
        print(f"  ✗ Data loading failed: {e}")
        return False


def test_data_cleaning():
    """Test data cleaning pipeline."""
    print("\n🧹 Testing data cleaning...")
    try:
        from data_cleaner import DataCleaner
        cleaner = DataCleaner('data/store_sales.csv')
        df_clean = cleaner.clean()
        print(f"  ✓ Data cleaned: {len(df_clean)} rows")
        print(f"  ✓ Data types: {df_clean.dtypes.to_dict()}")
        return True
    except Exception as e:
        print(f"  ✗ Data cleaning failed: {e}")
        return False


def test_analysis():
    """Test analysis engine."""
    print("\n📊 Testing analysis engine...")
    try:
        from data_cleaner import DataCleaner
        from analyzer import RetailAnalyzer
        
        cleaner = DataCleaner('data/store_sales.csv')
        df_clean = cleaner.clean()
        analyzer = RetailAnalyzer(df_clean)
        
        # Test key methods
        metrics = analyzer.get_performance_metrics()
        print(f"  ✓ Performance metrics calculated")
        print(f"    - Total revenue: ${metrics['total_revenue']:,.2f}")
        print(f"    - Total transactions: {metrics['total_transactions']}")
        
        top_products = analyzer.get_top_products(5)
        print(f"  ✓ Top products analyzed: {len(top_products)} products")
        
        seasonal = analyzer.get_seasonal_trends()
        print(f"  ✓ Seasonal trends analyzed: {len(seasonal)} entries")
        
        return True
    except Exception as e:
        print(f"  ✗ Analysis failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_output_directory():
    """Test output directory exists."""
    print("\n📂 Testing output directory...")
    try:
        os.makedirs('output', exist_ok=True)
        print("  ✓ Output directory ready")
        return True
    except Exception as e:
        print(f"  ✗ Output directory failed: {e}")
        return False


def test_dependencies():
    """Test that all dependencies are available."""
    print("\n📦 Testing dependencies...")
    required = {
        'pandas': 'Data manipulation',
        'numpy': 'Numerical computing',
        'seaborn': 'Statistical visualization',
        'matplotlib': 'Plotting library',
        'jupyter': 'Interactive notebooks'
    }
    
    all_available = True
    for package, description in required.items():
        try:
            __import__(package)
            print(f"  ✓ {package:<15} - {description}")
        except ImportError:
            print(f"  ✗ {package:<15} - NOT INSTALLED")
            all_available = False
    
    return all_available


def main():
    """Run all tests."""
    print("=" * 60)
    print("RETAIL ANALYSIS PROJECT - VALIDATION TEST")
    print("=" * 60)
    
    tests = [
        ("Dependencies", test_dependencies),
        ("Imports", test_imports),
        ("Data Loading", test_data_loading),
        ("Data Cleaning", test_data_cleaning),
        ("Analysis Engine", test_analysis),
        ("Output Directory", test_output_directory),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ {name} test error: {e}")
            import traceback
            traceback.print_exc()
            results.append((name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✅ ALL TESTS PASSED - Ready for deployment!")
        return 0
    else:
        print(f"\n❌ {total - passed} test(s) failed - Fix issues before deployment")
        return 1


if __name__ == '__main__':
    sys.exit(main())
