# Databricks VS Code Project

Sample project structure for Databricks development in VS Code.

## Project Structure

```
databricks-vscode-project/
├── notebooks/          # Databricks notebooks
├── src/               # Python source code
├── tests/             # Unit tests
├── configs/           # Configuration files
├── databricks.yml     # Databricks asset bundle configuration
└── requirements.txt   # Python dependencies
```

## Getting Started

1. Configure your Databricks authentication (see DATABRICKS_SETUP_GUIDE.md)
2. Install dependencies: `pip install -r requirements.txt`
3. Install the Databricks extension in VS Code
4. Start developing!

## Development Workflow

1. Write code in `src/` directory
2. Create notebooks in `notebooks/` directory
3. Test locally with `pytest`
4. Sync to Databricks workspace using the VS Code extension or CLI
5. Run on Databricks clusters

## Syncing with Databricks

Use the Databricks CLI to sync your local files:

```bash
databricks workspace import-dir ./notebooks /Users/your-email@company.com/projects/my-project
```
