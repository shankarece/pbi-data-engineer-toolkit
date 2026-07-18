# Power BI Data Engineer's Toolkit

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Power BI](https://img.shields.io/badge/Power%20BI-Automation-F2CC8F.svg)](https://powerbi.microsoft.com/)

Professional Python toolkit for automating Power BI operations: model building, DAX optimization, refresh scheduling, and deployment automation for modern data teams.

## ✨ Features

- **Semantic Model Builder**: Programmatically create and modify Power BI models
- **DAX Optimizer**: Analyze and optimize DAX queries for performance
- **Refresh Scheduler**: Automate refresh schedules and monitor refresh status
- **Report Deployment**: Automated report and dataset deployment to workspaces
- **Performance Analytics**: Monitor query performance and identify bottlenecks
- **Batch Operations**: Handle bulk model updates and deployments
- **Excel Integration**: Convert Excel data models to Power BI

## 🚀 Quick Start

### Installation

```bash
pip install pbi-data-engineer-toolkit
```

### 30-Second Example

```python
from pbi_toolkit import PowerBIClient, SemanticModel

# Connect to Power BI
client = PowerBIClient(
    workspace_id="your-workspace-id",
    service_principal_id="your-app-id",
    service_principal_secret="your-secret"
)

# Create a model
model = SemanticModel(name="Sales Analytics", description="Company-wide sales metrics")
model.add_table("Sales", source_type="sql", connection="your-database")
model.add_measure("Total Revenue", "SUM([Amount])")

# Deploy
client.deploy_model(model, workspace_id="your-workspace-id")
print("Model deployed successfully!")
```

## 📖 Usage Examples

### 1. Automated Model Deployment

```python
from pbi_toolkit import PowerBIClient, SemanticModel

client = PowerBIClient(credentials)

# Create model programmatically
model = SemanticModel(name="Production Analytics")
model.add_table("FactSales", source_type="sql")
model.add_table("DimCustomer", source_type="sql")
model.add_relationship("FactSales", "DimCustomer", "CustomerID")

# Add measures
model.add_measure("Revenue", "SUM([Amount])")
model.add_measure("Count", "COUNTA([OrderID])")

# Deploy to Power BI
client.deploy_model(model, workspace_id="prod-workspace")
print("✓ Model deployed to production")
```

### 2. DAX Query Optimization

```python
from pbi_toolkit import DAXOptimizer, DAXQuery

optimizer = DAXOptimizer()

# Analyze slow query
slow_query = """
EVALUATE
    SUMMARIZECOLUMNS(
        'Calendar'[Date],
        'Customer'[Name],
        "Revenue", SUM('Sales'[Amount])
    )
"""

suggestions = optimizer.analyze(slow_query)
for suggestion in suggestions:
    print(f"- {suggestion}")

# Get optimized version
optimized = optimizer.optimize(slow_query)
print(f"\nOptimized Query:\n{optimized}")
```

### 3. Refresh Schedule Management

```python
from pbi_toolkit import RefreshScheduler
from datetime import time

scheduler = RefreshScheduler(client)

# Create refresh schedule
schedule = {
    "dataset_id": "your-dataset-id",
    "frequency": "daily",
    "times": [time(2, 0), time(14, 0)],  # 2 AM and 2 PM
    "retry_count": 3,
}

scheduler.set_schedule(schedule)

# Monitor refresh status
status = scheduler.get_status("your-dataset-id")
print(f"Last refresh: {status['lastRefreshTime']}")
print(f"Next refresh: {status['nextRefreshTime']}")
```

### 4. Batch Model Updates

```python
from pbi_toolkit import ModelBatchUpdater

updater = ModelBatchUpdater(client)

updates = [
    {
        "model_id": "model-1",
        "tables": [
            {"name": "Sales", "new_source": "new_database.Sales"}
        ]
    },
    {
        "model_id": "model-2",
        "measures": [
            {"name": "YoY Growth", "expression": "new_dax_expression"}
        ]
    }
]

results = updater.apply_batch(updates)
for result in results:
    print(f"{result['model_name']}: {result['status']}")
```

### 5. Performance Monitoring Dashboard

```python
from pbi_toolkit import PerformanceAnalyzer
import pandas as pd

analyzer = PerformanceAnalyzer(client)

# Get performance metrics
metrics = analyzer.get_metrics(
    workspace_id="your-workspace",
    time_range="last_7_days"
)

# Export to DataFrame
df = pd.DataFrame(metrics)
print(df.groupby("report_name")["query_time_ms"].mean())

# Get slow queries
slow_queries = analyzer.get_slow_queries(threshold_ms=1000)
for query in slow_queries:
    print(f"- {query['report']}: {query['time_ms']}ms")
```

## 🛠️ Advanced Features

### Custom Data Source Configuration

```python
from pbi_toolkit import DataSourceConfig

config = DataSourceConfig(
    source_type="sql_server",
    server="your-server.database.windows.net",
    database="your_db",
    auth_method="service_principal"
)

model.add_table("Orders", source=config)
```

### Model Validation

```python
from pbi_toolkit import ModelValidator

validator = ModelValidator()
issues = validator.validate(model)

for issue in issues:
    print(f"[{issue['level']}] {issue['message']}")
    # Level: warning, error, info
```

### Export Models

```python
# Export as JSON
model.export("model_backup.json")

# Export as PBIX-compatible format
model.export("model_export.json", format="pbix")
```

## 📋 Requirements

- Python 3.9+
- Microsoft Power BI credentials
- Service Principal with appropriate permissions
- Database connection strings (for data sources)

## 🔧 Installation from Source

```bash
git clone https://github.com/shankarece/pbi-data-engineer-toolkit.git
cd pbi-data-engineer-toolkit
pip install -e ".[dev]"
```

## 🧪 Testing

```bash
pytest tests/ -v
pytest tests/ --cov=pbi_toolkit --cov-report=html
```

## 📚 Documentation

- [API Reference](docs/api.md)
- [Authentication Guide](docs/auth.md)
- [Best Practices](docs/best_practices.md)
- [Troubleshooting](docs/troubleshooting.md)

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a PR

## 📄 License

MIT License - see [LICENSE](LICENSE)

## 🔗 Related Projects

- [Power BI Documentation](https://learn.microsoft.com/power-bi/)
- [Power BI REST API](https://learn.microsoft.com/rest/api/power-bi/)
- [pbi-cli](https://github.com/MinaSaad1/pbi-cli)

## 💬 Support

- GitHub Issues: [Report a bug](https://github.com/shankarece/pbi-data-engineer-toolkit/issues)
- Email: shankarece@gmail.com

---

**⭐ If this project helped you, please star it on GitHub!**
