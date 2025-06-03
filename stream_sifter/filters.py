class RuleBasedFilter:
    """
    Applies user-defined rules to streaming data.
    Rules are passed as callables that receive a data item and return True/False.
    """
    def __init__(self, rules=None):
        self.rules = rules or []

    def add_rule(self, rule):
        """Add a new rule to the filter."""
        self.rules.append(rule)

    def filter(self, data_stream):
        """
        Generator that yields items from data_stream passing all rules.
        """
        for item in data_stream:
            if all(rule(item) for rule in self.rules):
                yield item
