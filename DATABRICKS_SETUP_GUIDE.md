# Databricks Setup Guide for VS Code

## Installation Complete ✓

You now have the Databricks CLI (version 0.18.0) installed!

## Next Steps: Configure Authentication

### Step 1: Get Your Databricks Workspace Information

You'll need:
- **Workspace URL**: Your Databricks workspace URL (e.g., `https://adb-123456789.10.azuredatabricks.net/`)
- **Access Token**: A personal access token from your Databricks workspace

### Step 2: Generate an Access Token

1. Log into your Databricks workspace in the browser
2. Click on your user profile (top right corner)
3. Go to **User Settings**
4. Select **Developer** tab
5. Click **Manage** next to Access tokens
6. Click **Generate new token**
7. Give it a name (e.g., "VS Code Development")
8. Set an expiration period or leave it blank for no expiration
9. Click **Generate**
10. **Copy the token immediately** (you won't see it again!)

### Step 3: Configure the CLI

Run this command to configure authentication:

```bash
databricks configure --token
```

You'll be prompted for:
- **Host**: Your workspace URL (e.g., `https://adb-123456789.10.azuredatabricks.net/`)
- **Token**: Paste your access token

Alternatively, you can set environment variables:
```bash
set DATABRICKS_HOST=https://your-workspace-url
set DATABRICKS_TOKEN=your-token-here
```

### Step 4: Test Your Configuration

Run this command to verify the connection:

```bash
databricks workspace ls /
```

If successful, you'll see a list of your workspace folders!

## VS Code Extension

### Install the Databricks Extension for VS Code

1. Open VS Code
2. Go to Extensions (Ctrl+Shift+X)
3. Search for "Databricks"
4. Install the **Databricks** extension by Databricks

### Features You'll Get:
- Notebook editing with syntax highlighting
- Direct sync with Databricks workspace
- Run cells and notebooks from VS Code
- Cluster management
- Integrated debugging

## Project Structure Recommendations

For local Databricks development, consider this structure:

```
your-project/
├── notebooks/          # Databricks notebooks (.py or .ipynb)
├── src/               # Python modules and packages
├── tests/             # Unit tests
├── configs/           # Configuration files
├── databricks.yml     # Databricks asset bundles config
└── requirements.txt   # Python dependencies
```

## Additional Tools (Optional)

### Databricks Connect
For running Databricks code locally:
```bash
pip install databricks-connect
```

### DBX (Databricks CLI Extra)
For advanced deployment workflows:
```bash
pip install dbx
```

## Useful CLI Commands

```bash
# List workspace files
databricks workspace ls /Users/your-email@company.com

# Export a notebook
databricks workspace export /path/to/notebook output.py

# Import a notebook
databricks workspace import output.py /path/to/notebook

# List clusters
databricks clusters list

# Create a cluster
databricks clusters create --json-file cluster-config.json

# Run a job
databricks jobs run-now --job-id YOUR_JOB_ID
```

## Documentation Resources

- [Databricks CLI Documentation](https://docs.databricks.com/dev-tools/cli/index.html)
- [VS Code Extension Guide](https://docs.databricks.com/dev-tools/vscode-ext.html)
- [Databricks Asset Bundles](https://docs.databricks.com/dev-tools/bundles/index.html)

---

**Setup completed on**: 2025-12-14
**Python version**: 3.14.1
**Databricks CLI version**: 0.18.0
