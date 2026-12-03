from setuptools import setup, find_packages

setup(name='stockmarket_scicomp2026',
      description='test module for the SciComp class',
      url='https://github.com/lisam10',
      author='Lisa Merlo',
      author_email='l.merlo10@campus.unimib.it',
      license='MIT',
      version='0.0.2',
      packages=find_packages(),
      install_requires=['argparse', 'numba'])