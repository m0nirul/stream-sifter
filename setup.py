from setuptools import setup, find_packages

setup(
    name='stream-sifter',
    version='0.1.0',
    description='A small library for efficient filtering of streaming data sources.',
    packages=find_packages(),
    install_requires=[],
    entry_points={
        'stream_sifter.filters': [
            # Filter modules can be registered here, eg:
            # 'example_filter = stream_sifter.filters.example:ExampleFilter',
        ],
    },
    python_requires='>=3.7',
    include_package_data=True,
)
