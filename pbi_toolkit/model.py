"""Semantic Model Builder."""

import json
from typing import List, Dict, Any, Optional


class Table:
    """Represents a table in a semantic model."""

    def __init__(
        self,
        name: str,
        source_type: str = "sql",
        connection: Optional[str] = None
    ):
        self.name = name
        self.source_type = source_type
        self.connection = connection
        self.columns: List[Dict[str, str]] = []

    def add_column(self, name: str, data_type: str) -> None:
        """Add a column to the table."""
        self.columns.append({"name": name, "dataType": data_type})

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "name": self.name,
            "sourceType": self.source_type,
            "columns": self.columns,
        }


class Measure:
    """Represents a DAX measure."""

    def __init__(
        self,
        name: str,
        expression: str,
        display_folder: str = None
    ):
        self.name = name
        self.expression = expression
        self.display_folder = display_folder

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "expression": self.expression,
            "displayFolder": self.display_folder,
        }


class SemanticModel:
    """Represents a Power BI Semantic Model."""

    def __init__(self, name: str, description: str = ""):
        self.name = name
        self.description = description
        self.tables: List[Table] = []
        self.measures: List[Measure] = []
        self.relationships: List[Dict[str, str]] = []

    def add_table(
        self,
        name: str,
        source_type: str = "sql",
        connection: Optional[str] = None
    ) -> Table:
        """Add a table to the model."""
        table = Table(name, source_type, connection)
        self.tables.append(table)
        return table

    def add_measure(self, name: str, expression: str) -> Measure:
        """Add a measure to the model."""
        measure = Measure(name, expression)
        self.measures.append(measure)
        return measure

    def add_relationship(
        self,
        from_table: str,
        to_table: str,
        key: str
    ) -> None:
        """Add a relationship between tables."""
        self.relationships.append({
            "fromTable": from_table,
            "toTable": to_table,
            "key": key,
        })

    def to_json(self) -> str:
        """Export model as JSON."""
        model_dict = {
            "name": self.name,
            "description": self.description,
            "tables": [table.to_dict() for table in self.tables],
            "measures": [measure.to_dict() for measure in self.measures],
            "relationships": self.relationships,
        }
        return json.dumps(model_dict, indent=2)

    def export(self, filepath: str) -> None:
        """Export model to file."""
        with open(filepath, 'w') as f:
            f.write(self.to_json())
