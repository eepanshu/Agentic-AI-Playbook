# 🚀 Quick Setup Guide

Welcome to the Agentic AI Playbook! This guide will get you up and running in just a few minutes.

## ⚡ One-Command Setup (Recommended)

If you have Python 3.8+ installed, run this single command:

```bash
git clone https://github.com/yourusername/agentic-ai-playbook.git && cd agentic-ai-playbook && pip install -r requirements.txt && cp .env.example .env && echo "✅ Setup complete! Edit .env with your API keys, then run: python demo.py"
```

## 📋 Step-by-Step Setup

### 1. Prerequisites Check
```bash
# Check Python version (needs 3.8+)
python --version

# Check pip
pip --version

# Check git
git --version
```

### 2. Clone & Navigate
```bash
git clone https://github.com/yourusername/agentic-ai-playbook.git
cd agentic-ai-playbook
```

### 3. Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure Environment
```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your favorite editor
notepad .env      # Windows
nano .env         # Linux/macOS
code .env         # VS Code
```

Add your API keys to `.env`:
```bash
OPENAI_API_KEY=sk-your-openai-key-here
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key-here
```

## 🎮 Test Your Setup

### Option 1: Quick Demo (No API keys needed)
```bash
python demo.py
```

### Option 2: Interactive UI (API keys required)
```bash
streamlit run ui/app.py
```

### Option 3: Run Tests
```bash
python -m pytest tests/ -v
```

## 🔧 Troubleshooting

### Common Issues

#### Python Version Issues
```bash
# If you have multiple Python versions
python3 --version
python3 -m pip install -r requirements.txt
```

#### Permission Issues (Windows)
```bash
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### SSL Certificate Issues
```bash
# For corporate networks
pip install -r requirements.txt --trusted-host pypi.org --trusted-host files.pythonhosted.org
```

#### Import Errors
```bash
# Ensure you're in the right directory
pwd  # Should show path ending in /agentic-ai-playbook

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## 🎯 What's Next?

1. **🎮 Try the Demo**: `python demo.py` - No API keys needed!
2. **🎨 Explore UI**: `streamlit run ui/app.py` - Interactive experience
3. **📚 Read Docs**: Check out `docs/introduction.md`
4. **🛍️ Try Examples**: Explore `agent-examples/`
5. **🏗️ Build Your Own**: Follow the tutorials in `docs/tutorials/`

## 🆘 Need Help?

- 📖 **Documentation**: Check the `docs/` folder
- 🐛 **Issues**: [Report bugs on GitHub](https://github.com/yourusername/agentic-ai-playbook/issues)
- 💬 **Discussions**: [Join our community](https://github.com/yourusername/agentic-ai-playbook/discussions)
- 📧 **Email**: [Contact maintainers](mailto:your.email@example.com)

## ⭐ Quick Links

- [🏠 Main README](README.md)
- [🎯 Introduction to Agentic AI](docs/introduction.md)
- [🤝 Contributing Guide](CONTRIBUTING.md)
- [📄 License](LICENSE)

---

**🎉 You're all set! Happy building with Agentic AI!** 🤖
