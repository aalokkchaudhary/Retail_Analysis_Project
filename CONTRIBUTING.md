# Contributing Guidelines

Thank you for your interest in contributing to the Retail Analysis Project! This document provides guidelines for development and contributions.

## Getting Started

1. **Fork and Clone**
   ```bash
   git clone https://github.com/yourusername/Retail_Analysis_Project.git
   cd Retail_Analysis_Project
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Setup**
   ```bash
   python setup.py
   ```

## Development Workflow

### Code Style
- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Keep functions focused and single-purpose
- Add docstrings to all functions
- Keep lines under 100 characters

### Making Changes

1. **Create a Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Develop and Test**
   - Make incremental commits
   - Test your changes with both scripts
   - Verify output files are generated
   - Run analysis and review results

3. **Test Before Submitting**
   ```bash
   python main_analysis.py      # Full analysis
   python quick_analysis.py     # Quick test
   python setup.py              # Verify setup
   ```

4. **Commit and Push**
   ```bash
   git add .
   git commit -m "Description of changes"
   git push origin feature/your-feature-name
   ```

5. **Create Pull Request**
   - Describe what your changes do
   - Reference any related issues
   - Include before/after if applicable

## Areas for Contribution

### Data Analysis
- [ ] Add new analysis types (customer lifetime value, cohort analysis)
- [ ] Improve performance metrics calculations
- [ ] Add predictive models
- [ ] Implement data segmentation

### Visualizations
- [ ] Create interactive dashboards (Plotly, Dash)
- [ ] Add more chart types
- [ ] Create HTML report generation
- [ ] Implement animated visualizations

### Documentation
- [ ] Improve docstrings
- [ ] Add usage examples
- [ ] Create video tutorials
- [ ] Expand README

### Infrastructure
- [ ] Add unit tests
- [ ] Implement CI/CD pipeline
- [ ] Add logging configuration
- [ ] Create Docker setup

### Bug Fixes
- [ ] Report issues with detailed information
- [ ] Submit fixes with test cases
- [ ] Update documentation as needed

## Testing

### Manual Testing
```bash
# Test data cleaning
python -c "from data_cleaner import DataCleaner; c = DataCleaner('data/store_sales.csv'); df = c.clean(); print(f'Cleaned: {len(df)} rows')"

# Test analysis
python -c "from analyzer import RetailAnalyzer; from data_cleaner import DataCleaner; c = DataCleaner('data/store_sales.csv'); a = RetailAnalyzer(c.clean()); print(a.get_performance_metrics())"

# Full test
python main_analysis.py
```

## Code Review Checklist

Before submitting a PR, ensure:
- [ ] Code follows PEP 8 style
- [ ] Functions have docstrings
- [ ] Changes are tested locally
- [ ] No hardcoded file paths (use variables)
- [ ] Comments explain "why", not "what"
- [ ] Error handling is appropriate
- [ ] Performance is acceptable
- [ ] Documentation is updated

## Adding New Analysis

When adding a new analysis method:

1. **Add to RetailAnalyzer class**
   ```python
   def get_new_analysis(self) -> pd.DataFrame:
       """Description of what this does."""
       logger.info("Computing new analysis...")
       result = self.df.groupby(...).agg(...)
       self.analysis_results['new_analysis'] = result
       return result
   ```

2. **Call in get_all_analysis()**
   ```python
   def get_all_analysis(self) -> Dict:
       # ... existing code
       self.get_new_analysis()
       return self.analysis_results
   ```

3. **Add to visualization (if applicable)**
   - Create a chart method in DashboardCreator
   - Add to dashboard subplot grid

4. **Test thoroughly**
   - Verify output is correct
   - Check performance impact
   - Test with edge cases

## Adding New Visualizations

1. **Create chart method in DashboardCreator**
   ```python
   def create_new_chart(self, ax) -> None:
       """Create new visualization."""
       # Your plotting code
       ax.set_title('New Chart', fontsize=13, fontweight='bold')
   ```

2. **Add to appropriate dashboard method**
   - Add to full_dashboard for main dashboard
   - Or create separate method for specialized dashboard

3. **Include in create_all_visualizations()**

## Performance Guidelines

- Keep processing time under 5 seconds for full dataset
- Use vectorized Pandas operations (avoid loops)
- Cache expensive computations if used multiple times
- Profile code with large datasets

## Documentation Standards

### Docstring Format
```python
def function_name(param1: Type, param2: Type) -> ReturnType:
    """
    Brief description of what function does.
    
    Args:
        param1: Description of param1
        param2: Description of param2
    
    Returns:
        Description of return value
    """
```

### Comments
```python
# Only comment complex logic or non-obvious decisions
# Avoid comments that restate what code clearly does
result = data[data['amount'] > 1000]  # No comment needed
```

## Release Process

1. Bump version in appropriate files
2. Update CHANGELOG
3. Create git tag
4. Push to GitHub
5. Create GitHub release with notes

## Questions?

- Open an issue for questions
- Check existing issues for answers
- Review documentation
- Look at similar code in the repo

Thank you for contributing! 🎉
