"""
Setup configuration for the Agentic AI Playbook package.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="agentic-ai-playbook",
    version="1.0.0",
    author="Agentic AI Playbook Contributors",
    author_email="your.email@example.com",
    description="A comprehensive collection of resources, design patterns, and implementations for building Agentic AI systems",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/agentic-ai-playbook",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/agentic-ai-playbook/issues",
        "Documentation": "https://github.com/yourusername/agentic-ai-playbook/docs",
        "Source Code": "https://github.com/yourusername/agentic-ai-playbook",
    },
    packages=find_packages(exclude=["tests*", "docs*"]),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "pytest-cov>=4.1.0",
            "black>=23.11.0",
            "flake8>=6.1.0",
            "mypy>=1.7.1",
            "pre-commit>=3.5.0",
        ],
        "docs": [
            "mkdocs>=1.5.3",
            "mkdocs-material>=9.4.8",
            "mkdocs-mermaid2-plugin>=1.1.1",
        ],
        "ui": [
            "streamlit>=1.28.0",
            "plotly>=5.17.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "agentic-ui=ui.app:main",
        ],
    },
    keywords=[
        "ai",
        "agents",
        "llm",
        "artificial-intelligence",
        "machine-learning",
        "orchestrator-workers",
        "prompt-chaining",
        "routing",
        "model-context-protocol",
        "anthropic",
        "openai",
    ],
    include_package_data=True,
    zip_safe=False,
)
