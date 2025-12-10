from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="itsLib",
    version="1.0.0",
    author="İntihal Tespit Sistemi",
    author_email="support@example.com",
    description="Python kütüphanesi - İntihal Tespit Sistemi API istemcisi",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourrepo/itsLib",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Text Processing :: Linguistic",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.28.0",
        "urllib3>=1.26.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "mypy>=0.990",
        ],
        "viz": [
            "matplotlib>=3.5.0",
            "numpy>=1.21.0",
        ],
        "all": [
            "matplotlib>=3.5.0",
            "numpy>=1.21.0",
        ],
    },
    keywords="plagiarism detection text similarity nlp api client",
    project_urls={
        "Bug Reports": "https://github.com/yourrepo/itsLib/issues",
        "Source": "https://github.com/yourrepo/itsLib",
        "Documentation": "https://github.com/yourrepo/itsLib#readme",
    },
)
