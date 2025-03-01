from typing import List, Callable, Any

class FilterRule:
	"""Defines a custom rule for filtering stream data."""
	def __init__(self, name: str, func: Callable[[Any], bool]):
		self.name = name
		self.func = func

	def matches(self, item: Any) -> bool:
		return self.func(item)


class StreamSifter:
	"""Processes data streams with pluggable rule-based filters."""
	def __init__(self, rules: List[FilterRule] = None):
		self.rules = rules or []

	def add_rule(self, rule: FilterRule):
		self.rules.append(rule)

	def process_stream(self, stream: List[Any]) -> List[Any]:
		"""
		Returns stream items that match all filter rules.
		"""
		filtered = []
		for item in stream:
			if all(rule.matches(item) for rule in self.rules):
				filtered.append(item)
		return filtered

	def process_live(self, source):
		"""
		Generator: yields items from source as they pass all filters.
		Source must be an iterable or generator.
		"""
		for item in source:
			if all(rule.matches(item) for rule in self.rules):
				yield item
