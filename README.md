# DAB - DLT - E2E Demo

- Remember to install databricks-cli and configure your default workspace.

- Authenticate to your Databricks workspace, if you have not done so already:
  
```
databricks auth login --profile DEFAULT
```
- Switch to the Python Venv (if its not activated automatically)

```
source .venv/bin/activate

```

- Run the initialize.py, if you have not done so already

```
   python src/cbsh/initialize.py
```

- To deploy a development copy of this project, type:

```
$ databricks bundle deploy --target dev
```

- Similarly, to deploy a production copy, type:

```
$ databricks bundle deploy --target prod
```

- To run the onboarding job

```
databricks bundle run onboard_consumer -t dev
```
- To run a gold pipeline

```
databricks bundle run pipeline_agg_by_consumer -t dev
```

- To run Unit Tests

```
pytest . -v
```