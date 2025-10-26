#!/usr/bin/env python3
"""
Setup script for lenses-mcp project.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="lenses-mcp",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Lenses.io MCP Server with AI Agents for Real-time Data Analysis",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/lenses-mcp",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Networking",
    ],
    python_requires=">=3.12",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
            "black>=23.0.0",
            "isort>=5.12.0",
            "flake8>=6.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "lenses-mcp=src.lenses_mcp.server:main",
            "fraud-detection=hackathon.run_fraud_detection:main",
        ],
    },
)
