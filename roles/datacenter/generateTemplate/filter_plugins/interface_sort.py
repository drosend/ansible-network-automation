# This filter will sort interface in a natural order. This is useful when you have interface names like eth1, eth2, eth10, eth11, eth20, eth21, etc. If you use the default sort filter, it will sort the interfaces as eth1, eth10, eth11, eth2, eth20, eth21, etc. This filter will sort the interfaces as eth1, eth2, eth10, eth11, eth20, eth21, etc.

import re

def natural_sort_key(s):
    """Sort key for natural sorting."""
    return [int(text) if text.isdigit() else text.lower() for text in re.split('([0-9]+)', s)]

class FilterModule(object):
    """Custom Jinja2 filters."""

    def filters(self):
        return {
            'natural_sort': self.natural_sort,
        }

    def natural_sort(self, value, attribute=None):
        """Sort a list of dictionaries or strings in natural order."""
        if attribute:
            return sorted(value, key=lambda x: natural_sort_key(x[attribute]))
        return sorted(value, key=natural_sort_key)