from typing import Callable, Any, List

class FilterException(Exception):
    pass

class BaseFilter:
    def __init__(self, rule: Callable[[Any], bool]):
        self.rule = rule

    def apply(self, data: Any) -> bool:
        try:
            return self.rule(data)
        except Exception as e:
            raise FilterException(f"Filter rule raised exception: {e}")

class FilterChain:
    def __init__(self, filters: List[BaseFilter]):
        self.filters = filters

    def filter(self, data: Any) -> bool:
        for f in self.filters:
            try:
                if not f.apply(data):
                    return False
            except FilterException as e:
                # Correctly propagate exceptions instead of failing silently now
                raise
        return True
