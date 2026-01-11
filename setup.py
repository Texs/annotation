from setuptools import setup, find_packages

setup(
    name="satellite-image-annotation-optimizer",
    version="1.0.0",
    description="Performance optimization tools for satellite image annotation workflows",
    author="AI Assistant",
    author_email="assistant@example.com",
    url="https://github.com/satellite-image-deep-learning/annotation",
    packages=find_packages(),
    install_requires=[
        "numpy>=1.19.0",
        "opencv-python",
        "psutil",
        "rasterio; python_version>='3.7'",
    ],
    extras_require={
        "dev": [
            "pytest",
            "pytest-cov",
        ]
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Image Processing",
        "Topic :: Software Development :: Libraries :: Python Modules"
    ],
    python_requires=">=3.7",
    keywords="satellite imagery, annotation, performance, optimization, computer vision, deep learning",
)