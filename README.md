# stream-sifter

Stream Sifter is a lightweight Python library for efficient, customizable filtering of live data streams. It enables users to process and filter incoming data in real-time using pluggable, rule-based filters.

## Installation

To install the required dependencies:

```
pip install -r requirements.txt
```

Or, if using Poetry, run:

```
poetry install
```

## Usage Example

Here's a basic usage example:

```python
from stream_sifter import StreamSifter, FilterRule

def is_even(data):
	return isinstance(data, int) and data % 2 == 0

sifter = StreamSifter(rules=[FilterRule("even", is_even)])

stream = [1, 2, 3, 4, 5, 8, 11, 12]
filtered = sifter.process_stream(stream)
print(filtered)
# Output: [2, 4, 8, 12]
```

### Pluggable Filters

You can create custom filter modules and plug them into StreamSifter with minimal code. See the `stream_sifter/filters/` directory for examples.

## Contributing

Pull requests are welcome!
