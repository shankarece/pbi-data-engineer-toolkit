"""DAX query optimization utilities."""

import re
from typing import List, Dict, Any


class DAXQuery:
    """Represents a DAX query."""

    def __init__(self, query: str):
        self.query = query

    def complexity_score(self) -> int:
        """Calculate query complexity."""
        score = 0
        score += len(re.findall(r'SUMX|MAXX|MINX|FILTER', self.query))
        score += len(re.findall(r'CALCULATE', self.query)) * 2
        score += len(re.findall(r'VAR', self.query))
        return score


class DAXOptimizer:
    """Analyzes and optimizes DAX queries."""

    def __init__(self):
        self.optimization_rules = self._load_rules()

    def _load_rules(self) -> List[Dict[str, Any]]:
        """Load optimization rules."""
        return [
            {
                "name": "nested_functions",
                "pattern": r"(SUMX|MAXX|MINX)\s*\(\s*FILTER",
                "suggestion": "Use CALCULATE with appropriate filters instead"
            },
            {
                "name": "unused_variables",
                "pattern": r"VAR\s+\w+\s*=.*?RETURN",
                "suggestion": "Remove unused variable declarations"
            },
            {
                "name": "filter_performance",
                "pattern": r"FILTER\s*\(\s*ALL",
                "suggestion": "Consider using REMOVEFILTERS instead"
            },
        ]

    def analyze(self, query: str) -> List[str]:
        """Analyze a DAX query for optimization opportunities."""
        suggestions = []

        dax_query = DAXQuery(query)
        complexity = dax_query.complexity_score()

        if complexity > 10:
            suggestions.append(
                f"High complexity score ({complexity}). Consider breaking into multiple measures."
            )

        for rule in self.optimization_rules:
            if re.search(rule["pattern"], query, re.IGNORECASE):
                suggestions.append(f"[{rule['name']}] {rule['suggestion']}")

        return suggestions

    def optimize(self, query: str) -> str:
        """Return optimized version of query."""
        optimized = query

        optimized = re.sub(
            r"FILTER\s*\(\s*ALL\s*\(",
            "REMOVEFILTERS(",
            optimized,
            flags=re.IGNORECASE
        )

        return optimized.strip()
