# Contributing to QUNITY-X

Thank you for your interest in contributing to QUNITY-X! This document provides guidelines for contributing to our adaptive quantum error correction framework.

## 🚀 Getting Started

1. **Fork the repository** and clone your fork
2. **Set up the development environment**:
   ```bash
   pip install -r requirements.txt
   pip install pytest pytest-asyncio
   ```
3. **Run the test suite** to ensure everything works:
   ```bash
   python final_production_readiness_test.py
   ```

## 🔬 Development Guidelines

### Code Standards
- Follow PEP 8 Python style guidelines
- Use type hints where appropriate
- Include comprehensive docstrings for all functions and classes
- Maintain Windows console compatibility (ASCII-only output)

### Testing Requirements
- Write tests for all new features
- Ensure existing tests pass
- Include both unit tests and integration tests
- Test with realistic quantum noise models

### Quantum Computing Best Practices
- Use Qiskit's modern API (avoid deprecated functions)
- Implement proper error handling for quantum circuits
- Consider qubit limitations and circuit depth
- Validate quantum state fidelity improvements

## 🧪 Testing

### Running Tests
```bash
# Full production readiness test
python final_production_readiness_test.py

# QEC workflow tests
python -m pytest tests/test_qec_workflow.py -v

# Integration tests
python end_to_end_integration_test.py
```

### Test Coverage Areas
- QEC code implementations (Shor, Steane, Surface)
- AI strategy selector accuracy
- Noise analysis and adaptation
- Quantum teleportation with QEC protection
- System integration and performance

## 📝 Submitting Changes

### Pull Request Process
1. Create a feature branch from `main`
2. Make your changes with clear, descriptive commits
3. Add or update tests as needed
4. Update documentation if applicable
5. Ensure all tests pass
6. Submit a pull request with a clear description

### Commit Message Format
```
type(scope): brief description

Detailed explanation of changes made and why.

- List specific changes
- Include test results if applicable
- Reference issues if relevant
```

## 🐛 Reporting Issues

### Bug Reports
- Use the issue template
- Include system information (OS, Python version, Qiskit version)
- Provide steps to reproduce
- Include error messages and logs
- Test with the latest version first

### Feature Requests
- Describe the quantum computing use case
- Explain the expected behavior
- Consider performance and scalability implications
- Discuss integration with existing QEC codes

## 🔧 Development Areas

### High Priority
- QEC code optimizations and new implementations
- AI strategy selector improvements
- Real quantum hardware integration
- Performance benchmarking and optimization

### Research Opportunities
- Novel quantum error correction codes
- Machine learning for noise prediction
- Quantum network protocols
- Fault-tolerant quantum computing applications

## 📚 Resources

- [Qiskit Documentation](https://qiskit.org/documentation/)
- [Quantum Error Correction Theory](https://arxiv.org/abs/quant-ph/0904.2557)
- [Surface Code Implementation](https://arxiv.org/abs/1208.0928)
- [QUNITY-X Architecture Guide](README.md)

## 📞 Contact

- **Issues**: Use GitHub Issues for bug reports and feature requests
- **Discussions**: Use GitHub Discussions for general questions
- **Security**: Email security@qunity-x.org for security-related issues

## 📄 License

By contributing to QUNITY-X, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for helping advance quantum error correction technology!** 🚀
