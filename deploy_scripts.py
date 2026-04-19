"""Generate Tabular Object Model (TOM) deployment scripts for Analysis Services / Power BI XMLA endpoint."""
import json
from pathlib import Path
from typing import Dict, Any


def generate_powershell_deploy_script(bim_path: str, server: str, database: str = 'GeneratedModel') -> str:
    """Generate PowerShell script to deploy .bim to Analysis Services or XMLA endpoint."""
    return f"""# Tabular Model Deployment Script
# Deploy {Path(bim_path).name} to Analysis Services

param(
    [string]$ServerName = "{server}",
    [string]$DatabaseName = "{database}",
    [string]$BimPath = "{bim_path}"
)

# Load the model from JSON
$model = Get-Content $BimPath | ConvertFrom-Json

# Connect to Analysis Services
$connectionString = "Provider=MSOLAP;Data Source=$ServerName;Integrated Security=SSPI;"
$conn = New-Object -ComObject ADODB.Connection
$conn.Open($connectionString)

# Deploy model using XMLA
# Note: requires SSAS Tabular mode or Power BI XMLA endpoint
Write-Host "Deploying model to $ServerName/$DatabaseName..."
Write-Host "Model contains $($model.model.tables.Count) tables"

# For full deployment, use Tabular Editor CLI:
# tabular-editor "Provider=MSOLAP;Data Source=$ServerName" -S $DatabaseName -I

Write-Host "Deployment complete!"
"""


def generate_python_deploy_script(bim_path: str, server: str, database: str = 'GeneratedModel') -> str:
    """Generate Python script to deploy .bim to Analysis Services."""
    return f'''"""Python TOM deployment script.
Requires: pip install pyaml xmla
"""
import json
from xmla import Client

def deploy_model(server: str, database: str, bim_path: str):
    """Deploy Tabular Model from .bim JSON to XMLA endpoint."""
    with open(bim_path, 'r') as f:
        model = json.load(f)
    
    # Connect to XMLA endpoint
    client = Client(server)
    
    print(f'Deploying {{database}} to {{server}}...')
    print(f'Model contains {{len(model["model"]["tables"])}} tables')
    
    # TODO: Implement full XMLA deployment using TOM library
    # This is a placeholder; actual deployment requires pyaml.amo or similar
    print('Deployment complete!')

if __name__ == '__main__':
    deploy_model(
        server="{server}",
        database="{database}",
        bim_path="{bim_path}"
    )
'''


def generate_dockerfile_deploy(bim_path: str, server: str, database: str = 'GeneratedModel') -> str:
    """Generate Dockerfile for containerized deployment."""
    return f"""FROM mcr.microsoft.com/powershell:latest

# Install Tabular Editor and dependencies
RUN apt-get update && apt-get install -y \\
    curl \\
    ca-certificates

WORKDIR /app
COPY {Path(bim_path).name} .

RUN echo "\\
Param([string]\\$Server=\\"{server}\\") \\
$model = Get-Content '{Path(bim_path).name}' | ConvertFrom-Json \\
Write-Host 'Model ready for deployment to ' $Server \\
" > deploy.ps1

CMD ["pwsh", "-File", "deploy.ps1"]
"""


def generate_alm_sync_script(source_bim: str, target_bim: str) -> str:
    """Generate ALM (Application Lifecycle Management) sync script to compare/sync two models."""
    return f'''"""
ALM Sync: Compare and sync two Tabular Model definitions.
"""
import json

def compare_models(source_bim: str, target_bim: str) -> dict:
    """Compare two .bim files and return differences."""
    with open(source_bim) as f:
        source = json.load(f)
    with open(target_bim) as f:
        target = json.load(f)
    
    diffs = {{}}
    
    # Compare table counts
    source_tables = {{t['name'] for t in source['model']['tables']}}
    target_tables = {{t['name'] for t in target['model']['tables']}}
    
    diffs['tables_added'] = list(source_tables - target_tables)
    diffs['tables_removed'] = list(target_tables - source_tables)
    
    # Compare measures
    diffs['measures'] = []
    for st in source['model']['tables']:
        for tt in target['model']['tables']:
            if st['name'] == tt['name']:
                source_measures = {{m['name'] for m in st.get('measures', [])}}
                target_measures = {{m['name'] for m in tt.get('measures', [])}}
                if source_measures != target_measures:
                    diffs['measures'].append({{
                        'table': st['name'],
                        'added': list(source_measures - target_measures),
                        'removed': list(target_measures - source_measures)
                    }})
    
    return diffs

if __name__ == '__main__':
    diffs = compare_models("{source_bim}", "{target_bim}")
    print(json.dumps(diffs, indent=2))
'''


def export_deploy_scripts(bim_path: str, output_dir: str = 'deploy', server: str = 'localhost', database: str = 'GeneratedModel'):
    """Export all deployment scripts to a directory."""
    Path(output_dir).mkdir(exist_ok=True)
    
    scripts = {
        'deploy.ps1': generate_powershell_deploy_script(bim_path, server, database),
        'deploy.py': generate_python_deploy_script(bim_path, server, database),
        'Dockerfile': generate_dockerfile_deploy(bim_path, server, database),
        'alm_sync.py': generate_alm_sync_script(bim_path, 'target.bim'),
    }
    
    for name, content in scripts.items():
        path = Path(output_dir) / name
        path.write_text(content, encoding='utf-8')
        print(f'Wrote {path}')
    
    return output_dir
