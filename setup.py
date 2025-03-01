from setuptools import setup, find_packages

setup(
	name='stream-sifter',
	version='0.1.0',
	description='Efficient rule-based filtering for streaming data sources.',
	author='Your Name',
	packages=find_packages(),
	install_requires=[],
	python_requires='>=3.8',
	include_package_data=True,
	classifiers=[
		'Programming Language :: Python :: 3',
		'Operating System :: OS Independent',
	],
)