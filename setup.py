from setuptools import setup, find_packages

setup(
    name="malaria-detection",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "tensorflow-cpu==2.20.0",
        "flask==2.3.3",
        "gunicorn==20.1.0",
        "numpy==1.24.3",
        "opencv-python-headless==4.8.1.78",
        "pillow==10.0.0",
        "scikit-learn==1.2.2",
        "matplotlib==3.7.1",
        "pandas==1.5.3",
        "werkzeug==2.3.7",
        "gdown==4.7.1",
        "requests==2.28.2",
    ],
    python_requires=">=3.8, <3.11",
)