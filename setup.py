from setuptools import find_packages, setup

setup(
    name="file-organizer",
    version="0.1.0",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "file-organizer=file_organizer.cli:main",
        ],
    },
    extras_require={"dev": ["pytest>=7.0"]},
    python_requires=">=3.8",
    author="Ziyi Yang",
    description="A clean Python CLI tool to organize files by extension or date",
    license="MIT",
)
