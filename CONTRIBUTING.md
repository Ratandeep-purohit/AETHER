# Contributing to BURNOUT-X

First off, thank you for considering contributing to BURNOUT-X! It's people like you that make BURNOUT-X such a great tool for preventing burnout.

## Code of Conduct

This project and everyone participating in it is governed by our commitment to creating a welcoming and inclusive environment. By participating, you are expected to uphold this standard.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the behavior
- **Expected behavior**
- **Actual behavior**
- **Screenshots** if applicable
- **Environment details** (OS, Python version, Node version)

**Bug Report Template:**

```markdown
**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
 - OS: [e.g. Windows 10, macOS 13]
 - Python Version: [e.g. 3.10.5]
 - Node Version: [e.g. 18.16.0]
```

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title and description**
- **Use case** - why is this enhancement useful?
- **Proposed solution** - how would you implement it?
- **Alternatives considered**

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** following our coding standards
3. **Test your changes** thoroughly
4. **Update documentation** if needed
5. **Submit a pull request**

**Pull Request Template:**

```markdown
**Description**
Brief description of what this PR does.

**Related Issue**
Fixes #(issue number)

**Type of Change**
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

**Testing**
- [ ] Backend tests pass
- [ ] Frontend builds successfully
- [ ] Manual testing completed

**Checklist**
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
```

## Development Setup

### Prerequisites

- Python 3.10+
- Node.js 18+
- Git

### Setup Steps

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/burnout-x.git
cd burnout-x

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python train_model.py

# Frontend setup
cd ../frontend
npm install

# Run both
# Terminal 1:
cd backend && uvicorn app.main:app --reload

# Terminal 2:
cd frontend && npm run dev
```

## Coding Standards

### Python (Backend)

**Style Guide:** PEP 8

```python
# Good
def calculate_risk_score(features: Dict[str, float]) -> float:
    """
    Calculate burnout risk score from features.
    
    Args:
        features: Dictionary of feature names to values
    
    Returns:
        Risk score between 0 and 100
    """
    # Implementation
    pass

# Bad
def calc(f):
    # No docstring, unclear naming
    pass
```

**Key Principles:**
- Use type hints
- Write docstrings for all functions/classes
- Keep functions small and focused
- Use meaningful variable names
- Follow DRY (Don't Repeat Yourself)

**Formatting:**
```bash
# Format with black
black app/

# Lint with flake8
flake8 app/
```

### JavaScript/React (Frontend)

**Style Guide:** Airbnb JavaScript Style Guide

```jsx
// Good
export default function RiskGauge({ prediction }) {
  const { risk_score, risk_level } = prediction
  
  return (
    <div className="risk-gauge">
      <h2>Risk Score: {risk_score}</h2>
    </div>
  )
}

// Bad
function riskGauge(props) {
  return <div>{props.prediction.risk_score}</div>
}
```

**Key Principles:**
- Use functional components with hooks
- Destructure props
- Use meaningful component names (PascalCase)
- Keep components focused (single responsibility)
- Use Tailwind utility classes

**Formatting:**
```bash
# Lint with ESLint
npm run lint
```

## Testing

### Backend Tests

```bash
cd backend
pytest tests/ -v
```

**Writing Tests:**

```python
# tests/test_predictor.py
import pytest
from app.ml.predictor import BurnoutPredictor

def test_prediction_returns_valid_score():
    predictor = BurnoutPredictor(model_path, scaler_path)
    assessment = create_test_assessment()
    
    prediction = predictor.predict(assessment)
    
    assert 0 <= prediction.risk_score <= 100
    assert prediction.risk_level in ['Low', 'Medium', 'High', 'Critical']
```

### Frontend Tests

```bash
cd frontend
npm test
```

## Git Workflow

### Branch Naming

- `feature/add-time-series-forecast`
- `bugfix/fix-shap-visualization`
- `docs/update-api-documentation`
- `refactor/improve-feature-engineering`

### Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add time-series forecasting endpoint
fix: resolve SHAP visualization rendering issue
docs: update API documentation with new endpoints
refactor: improve feature engineering performance
test: add unit tests for predictor module
```

**Format:**
```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation only
- `style`: Code style (formatting, no logic change)
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Maintenance tasks

### Example Workflow

```bash
# Create feature branch
git checkout -b feature/add-team-analytics

# Make changes
# ... code ...

# Stage and commit
git add .
git commit -m "feat: add team-level analytics dashboard"

# Push to your fork
git push origin feature/add-team-analytics

# Create pull request on GitHub
```

## Documentation

### Code Documentation

**Python:**
```python
def calculate_strain_index(
    work_hours: float,
    intensity: float,
    sleep_hours: float
) -> float:
    """
    Calculate strain index metric for burnout prediction.
    
    The strain index represents cognitive load relative to recovery capacity.
    Higher values indicate greater burnout risk.
    
    Args:
        work_hours: Daily work hours (0-24)
        intensity: Work intensity score (0-10)
        sleep_hours: Daily sleep hours (0-24)
    
    Returns:
        Strain index value (typically 0-10, can exceed)
    
    Example:
        >>> calculate_strain_index(10, 8, 6)
        15.0
    """
    return (work_hours * (1 + intensity / 10)) / max(sleep_hours, 4)
```

**React:**
```jsx
/**
 * RiskGauge Component
 * 
 * Displays burnout risk score as an animated circular gauge.
 * 
 * @param {Object} prediction - Prediction object from API
 * @param {number} prediction.risk_score - Risk score (0-100)
 * @param {string} prediction.risk_level - Risk category
 * @param {number} prediction.confidence - Model confidence (0-1)
 * 
 * @example
 * <RiskGauge prediction={{ risk_score: 78, risk_level: 'High', confidence: 0.89 }} />
 */
export default function RiskGauge({ prediction }) {
  // Implementation
}
```

### README Updates

When adding features, update:
- Main README.md
- API documentation (docs/api_design.md)
- Architecture docs (docs/architecture.md)

## Review Process

### What We Look For

1. **Code Quality**
   - Follows style guidelines
   - Well-documented
   - No unnecessary complexity

2. **Testing**
   - Adequate test coverage
   - Tests pass
   - Edge cases considered

3. **Documentation**
   - Clear commit messages
   - Updated README/docs
   - Code comments where needed

4. **Functionality**
   - Solves the stated problem
   - No breaking changes (or clearly documented)
   - Performance considerations

### Review Timeline

- Initial review: Within 2-3 days
- Follow-up: Within 1-2 days
- Merge: After approval from 1+ maintainers

## Community

### Getting Help

- **GitHub Issues**: For bugs and feature requests
- **Discussions**: For questions and ideas
- **Email**: contact@burnout-x.ai

### Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Credited in documentation

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

## Quick Reference

**Setup:**
```bash
git clone https://github.com/YOUR_USERNAME/burnout-x.git
cd burnout-x
# Follow setup in README.md
```

**Create Branch:**
```bash
git checkout -b feature/your-feature-name
```

**Commit:**
```bash
git add .
git commit -m "feat: your feature description"
```

**Push:**
```bash
git push origin feature/your-feature-name
```

**Pull Request:**
- Go to GitHub
- Click "New Pull Request"
- Fill in template
- Submit

---

Thank you for contributing to BURNOUT-X! 🚀
