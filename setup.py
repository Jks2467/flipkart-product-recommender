from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="flipkart_product_recommender",
    version="0.1.0",
    author='jksharma2467@gmail.com',
    packages=find_packages(),
    install_requires=requirements
)