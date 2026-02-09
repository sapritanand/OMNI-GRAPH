# Contributing to OmniGraph-RAG

Thank you for your interest in contributing to OmniGraph-RAG! This document provides guidelines and instructions for contributing.

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- A clear, descriptive title
- Steps to reproduce the issue
- Expected behavior
- Actual behavior
- Your environment (OS, Python version, etc.)
- Screenshots if applicable

### Suggesting Enhancements

Feature requests are welcome! Please create an issue with:
- A clear description of the feature
- Why this feature would be useful
- Example use cases
- Any implementation ideas you have

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/OmniGraph-RAG.git
   cd OmniGraph-RAG
   ```

2. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write clean, readable code
   - Follow the existing code style
   - Add comments where necessary
   - Update documentation if needed

4. **Test your changes**
   ```bash
   python test_setup.py
   ```

5. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: description of your changes"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Go to the original repository
   - Click "New Pull Request"
   - Select your branch
   - Fill in the PR template

## 💻 Development Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/OmniGraph-RAG.git
   cd OmniGraph-RAG
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your credentials
   ```

5. **Run tests**
   ```bash
   python test_setup.py
   ```

## 📝 Code Style Guidelines

### Python Code
- Follow PEP 8 style guide
- Use meaningful variable and function names
- Keep functions focused on a single task
- Add docstrings to all functions and classes
- Maximum line length: 100 characters

### Example:
```python
def extract_entities(text: str) -> dict:
    """
    Extract named entities from text using NLP.
    
    Args:
        text: Input text to analyze
        
    Returns:
        Dictionary containing extracted entities
    """
    # Implementation here
    pass
```

### Documentation
- Update README.md if adding new features
- Add inline comments for complex logic
- Include examples in docstrings
- Update CHANGELOG.md

## 🧪 Testing

### Running Tests
```bash
python test_setup.py
```

### Writing Tests
- Add tests for new features
- Ensure tests are isolated and repeatable
- Use descriptive test names

## 🌟 Areas for Contribution

Here are some areas where contributions would be especially valuable:

### Features
- [ ] Multi-document comparison
- [ ] Advanced graph visualization
- [ ] Export functionality (JSON, CSV)
- [ ] Batch processing for large datasets
- [ ] Custom entity type configuration
- [ ] Graph analytics and statistics
- [ ] Integration with other LLM providers
- [ ] Support for more document formats

### Improvements
- [ ] Performance optimization
- [ ] Better error handling
- [ ] UI/UX enhancements
- [ ] More comprehensive testing
- [ ] Documentation improvements
- [ ] Tutorial videos or notebooks

### Bug Fixes
- Check the [Issues](https://github.com/yourusername/OmniGraph-RAG/issues) page for known bugs

## 📋 Commit Message Guidelines

Use clear, descriptive commit messages:

- `Add: [feature]` - New feature
- `Fix: [issue]` - Bug fix
- `Update: [component]` - Updates to existing features
- `Refactor: [component]` - Code refactoring
- `Docs: [section]` - Documentation updates
- `Test: [component]` - Test additions or modifications

Examples:
```
Add: Graph visualization using PyVis
Fix: ChromaDB connection timeout issue
Update: Streamlit UI with better error messages
Docs: Add troubleshooting section to README
```

## 🔍 Code Review Process

1. All PRs require review before merging
2. Reviewers will check:
   - Code quality and style
   - Test coverage
   - Documentation updates
   - Breaking changes
3. Address review comments promptly
4. Once approved, PRs will be merged

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 💬 Questions?

If you have questions about contributing:
- Open an issue with the `question` label
- Check existing issues for similar questions
- Review the documentation

## 🙏 Thank You!

Your contributions make OmniGraph-RAG better for everyone. We appreciate your time and effort!

---

**Happy Contributing! 🚀**
