from typing import Callable, Any, Dict

class StreamFilter:
    def __init__(self, rule: Callable[[Dict[str, Any]], bool]):
        self.rule = rule

    def apply(self, item: Dict[str, Any]) -> bool:
        try:
            return self.rule(item)
        except (KeyError, AttributeError, TypeError):
            # Return False if rule references missing attributes
            return False

class FilterModule:
    def __init__(self):
        self.filters = []
    
    def add_filter(self, filter_: StreamFilter):
        self.filters.append(filter_)
    
    def apply_filters(self, item: Dict[str, Any]) -> bool:
        for filter_ in self.filters:
            if not filter_.apply(item):
                return False
        return True