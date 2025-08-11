# Agentic AI Playbook

<div align="center">

![Agentic AI Playbook](assets/banner.svg)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Contributions Welcome](https://img.shields.io/badge/Contributions-Welcome-brightgreen.svg)](CONTRIBUTING.md)

*A comprehensive collection of resources, design patterns, and implementations for building Agentic AI systems*

[🚀 Quick Start](#quick-start) • [📖 Documentation](#documentation) • [🎯 Examples](#examples) • [🤝 Contributing](#contributing)

</div>

## ✨ What Makes This Special

This playbook is inspired by Anthropic's "Building Effective Agents" research and provides practical, production-ready implementations of agentic AI systems. Unlike theoretical guides, this repository focuses on **actionable patterns** and **real-world applications**.

### 🎯 Core Focus Areas

- **🏗️ Agent vs Workflow Architectures**: Learn when to use dynamic agents vs predefined workflows
- **🔧 Model Context Protocol (MCP)**: Seamless integration with tools, APIs, and external systems
- **🖥️ Agent-Computer Interface (ACI)**: Robust interfaces for tool and system integration
- **🧩 Composable Patterns**: Build scalable and maintainable workflows using modular design
- **📊 Data Engineering**: Real-time data pipelines optimized for agentic architectures

## 🎨 Design Patterns Covered

| Pattern | Use Case | Complexity | Status |
|---------|----------|------------|---------|
| 🔄 **Prompt Chaining** | Sequential task processing | ⭐ | ✅ Ready |
| 🎯 **Routing** | Dynamic task distribution | ⭐⭐ | ✅ Ready |
| 👥 **Orchestrator-Workers** | Complex task decomposition | ⭐⭐⭐ | ✅ Ready |
| 📊 **Evaluator-Optimizer** | Iterative improvement | ⭐⭐⭐ | 🚧 In Progress |
| ⚡ **Parallelization** | Concurrent processing | ⭐⭐ | 🚧 In Progress |

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- An OpenAI or Anthropic API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/agentic-ai-playbook.git
   cd agentic-ai-playbook
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

4. **Launch the interactive demo**
   ```bash
   streamlit run ui/app.py
   ```

5. **Open your browser** to `http://localhost:8501`

## 🎯 Examples

### 🛍️ Personalized Shopping Agent

Experience our flagship example - a sophisticated shopping assistant that demonstrates the orchestrator-workers pattern in action.

```python
from agent_examples.orchestrator_workers_shopping_agent import ShoppingAgentOrchestrator
from agent_examples.orchestrater_workers_prompts import ORCHESTRATOR_PROMPT, WORKER_PROMPT

# Initialize the agent
orchestrator = ShoppingAgentOrchestrator(
    orchestrator_prompt=ORCHESTRATOR_PROMPT,
    worker_prompt=WORKER_PROMPT,
)

# Process a shopping query
results = orchestrator.process(
    task="Find a business casual wardrobe under $500",
    context={
        "budget": 500,
        "style": "business casual",
        "user_preferences": {"colors": ["navy", "gray"], "fit": "slim"}
    }
)
```

**🎮 Try it live**: Launch the Streamlit app to interact with the shopping agent through a beautiful web interface!

### 🏗️ Architecture Patterns

| Component | Purpose | Example |
|-----------|---------|---------|
| **Orchestrator** | Task decomposition and coordination | Breaking down "find outfit" into product matching, price optimization, style recommendations |
| **Workers** | Specialized task execution | Product search worker, inventory checker, style advisor |
| **Tools** | External system integration | E-commerce APIs, inventory databases, user preference stores |

## 📁 Project Structure

```
agentic-ai-playbook/
├── 🎨 ui/                          # Interactive Streamlit UI
│   ├── app.py                      # Main application
│   ├── components/                 # UI components
│   └── pages/                      # Multi-page app structure
├── 🧠 agent_examples/              # Core agent implementations
│   ├── orchestrator_workers_*     # Orchestrator-Workers pattern
│   ├── personalized_shopping_*    # Shopping agent examples
│   └── utils/                      # Utility functions
├── 📚 docs/                        # Comprehensive documentation
│   ├── patterns/                   # Design pattern guides
│   ├── tutorials/                  # Step-by-step tutorials
│   └── api/                        # API documentation
├── 🎨 assets/                      # Images and diagrams
├── 🧪 tests/                       # Test suite
└── 📋 examples/                    # Usage examples
```

## 📖 Documentation

### 🎓 Learning Path

1. **[Introduction to Agentic AI](docs/introduction.md)** - Start here to understand core concepts
2. **[Design Patterns Deep Dive](docs/patterns/)** - Explore each pattern with examples
3. **[Building Your First Agent](docs/tutorials/first_agent.md)** - Hands-on tutorial
4. **[Advanced Architectures](docs/advanced/)** - Production-ready patterns

### 🛠️ Technical Guides

- **[Model Context Protocol Setup](docs/mcp_setup.md)**
- **[Agent-Computer Interface Design](docs/aci_design.md)**
- **[Data Engineering for Agents](docs/data_engineering.md)**
- **[Testing and Evaluation](docs/testing.md)**

## 🎪 Interactive Features

Our Streamlit UI provides:

- **🎮 Live Agent Playground**: Test different agents with real queries
- **🔍 Pattern Visualizer**: Interactive diagrams showing data flow
- **📊 Performance Metrics**: Real-time analysis of agent behavior
- **🎯 Custom Agent Builder**: Create your own agents using our patterns
- **📱 Mobile-Friendly**: Responsive design for all devices

## 🤝 Contributing

We welcome contributions! Whether you're:
- 🐛 Fixing bugs
- ✨ Adding new patterns
- 📚 Improving documentation
- 🎯 Sharing use cases

Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### 🚀 Quick Contribution Setup

```bash
# Fork the repo, then:
git clone https://github.com/yourusername/agentic-ai-playbook.git
cd agentic-ai-playbook
pip install -r requirements-dev.txt
pre-commit install
```

## 🌟 Why This Matters

Agentic AI systems represent a fundamental shift in how AI interacts with tools, external services, and dynamic environments. This playbook bridges the gap between research and practice, providing:

- **🎯 Proven Patterns**: Battle-tested in production environments
- **🔧 Ready-to-Use Code**: Copy, paste, and customize for your needs
- **📊 Performance Insights**: Learn what works and what doesn't
- **🌍 Community Knowledge**: Benefit from collective experience

## 📚 Further Reading

- [Anthropic's Building Effective Agents](https://docs.anthropic.com/en/docs/build-with-claude/develop-with-claude/agents)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [OpenAI Cookbook](https://cookbook.openai.com/)
- [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Inspired by Anthropic's groundbreaking research on AI agents
- Built with the amazing open-source AI community
- Special thanks to all contributors and early adopters

---

<div align="center">

**⭐ Star this repository if you find it helpful!**

[Report Bug](https://github.com/yourusername/agentic-ai-playbook/issues) • [Request Feature](https://github.com/yourusername/agentic-ai-playbook/issues) • [Join Discussion](https://github.com/yourusername/agentic-ai-playbook/discussions)

</div>


