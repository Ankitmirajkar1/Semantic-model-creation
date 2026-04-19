"""Enhanced Tabular Model JSON (.bim) generator with intelligent type detection and date dimension."""
import argparse
import json
import os
from pathlib import Path
from typing import Dict, List, Any, Tuple
import pandas as pd
import yaml
from datetime import datetime

# Enhanced type mapping with more granular detection
PANDAS_DTYPE_MAP = {
    'int64': 'Int64',
    'int32': 'Int32',
    'float64': 'Double',
    'float32': 'Single',
    'object': 'String',
    'bool': 'Boolean',
    'datetime64[ns]': 'DateTime'
}

DATE_KEYWORDS = ['date', 'time', 'day', 'month', 'year', 'created', 'updated', 'posted', 'timestamp']


def guess_type(dtype, col_name: str = '') -> str:
    """Guess Tabular type from pandas dtype and column name heuristics."""
    s = str(dtype)
    result = PANDAS_DTYPE_MAP.get(s, 'String')
    
    # heuristic: if dtype is object but column name suggests numeric, check if numeric
    if result == 'String' and col_name.lower():
        if any(kw in col_name.lower() for kw in ['price', 'amount', 'cost', 'rate', 'value', 'total']):
            result = 'Double'
        elif any(kw in col_name.lower() for kw in ['count', 'qty', 'quantity', 'id', 'number']):
            result = 'Int64'
    
    return result


def is_date_column(col_name: str, df: pd.DataFrame, idx: int = 0) -> bool:
    """Detect if a column is a date/time dimension."""
    col_lower = col_name.lower()
    if any(kw in col_lower for kw in DATE_KEYWORDS):
        return True
    # also check if dtype is already datetime
    dtype_str = str(df.dtypes.iloc[idx])
    return 'datetime' in dtype_str


def infer_cardinality(from_df: pd.DataFrame, from_col: str, to_df: pd.DataFrame, to_col: str) -> str:
    """Infer cardinality: 'OneToMany', 'ManyToOne', or 'ManyToMany'."""
    from_unique = from_df[from_col].nunique()
    to_unique = to_df[to_col].nunique()
    from_total = len(from_df)
    to_total = len(to_df)
    
    # Simple heuristic
    if from_unique < to_unique:
        return 'OneToMany'  # from is dimension-like, to is fact-like
    elif from_unique > to_unique:
        return 'ManyToOne'
    else:
        return 'ManyToMany'


def build_date_dimension(start_year: int = 2020, end_year: int = 2030) -> Dict[str, Any]:
    """Generate a date dimension table."""
    dates = pd.date_range(start=f'{start_year}-01-01', end=f'{end_year}-12-31', freq='D')
    df = pd.DataFrame({
        'DateKey': dates.strftime('%Y%m%d').astype('int64'),
        'Date': dates,
        'Year': dates.year,
        'Month': dates.month,
        'Day': dates.day,
        'Quarter': dates.quarter,
        'DayOfWeek': dates.dayofweek,
        'WeekOfYear': dates.isocalendar().week,
    })
    
    columns = []
    for col, dtype in df.dtypes.items():
        columns.append({
            'name': col,
            'dataType': guess_type(dtype, col),
        })
    
    return {
        'name': 'Date',
        'columns': columns,
        'measures': [
            {
                'name': 'Date Count',
                'expression': "COUNTROWS('Date')"
            }
        ]
    }


def build_table_from_file(path: Path, table_name: str, df: pd.DataFrame = None) -> Tuple[Dict[str, Any], pd.DataFrame]:
    """Build a table definition from a file, returning both table and dataframe."""
    if df is None:
        df = pd.read_csv(path) if path.suffix.lower() == '.csv' else pd.read_parquet(path)
    
    columns = []
    for idx, (col, dtype) in enumerate(df.dtypes.items()):
        col_def = {
            'name': col,
            'dataType': guess_type(dtype, col),
        }
        # Mark hidden date keys if they look like surrogate keys for a date dimension
        if 'key' in col.lower() and is_date_column(col, df, idx):
            col_def['isHidden'] = True
        columns.append(col_def)
    
    return {
        'name': table_name,
        'columns': columns,
        'measures': []
    }, df


def load_config(path: Path):
    """Load YAML config or return empty dict."""
    if not path or not path.exists():
        return {}
    with open(path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f) or {}


def generate_model(gold_dir: Path, config_path: Path = None, include_date_dimension: bool = True):
    """Generate enhanced Tabular Model JSON with date dimension and cardinality inference."""
    cfg = load_config(config_path) if config_path else {}
    tables_cfg = {t['name']: t for t in cfg.get('tables', [])} if cfg else {}
    dataframes: Dict[str, pd.DataFrame] = {}

    model = {
        'model': {
            'name': cfg.get('model_name', 'GeneratedModel'),
            'culture': 'en-US',
            'tables': [],
            'relationships': []
        }
    }

    # Discover and build tables
    for file in sorted(os.listdir(gold_dir)):
        p = Path(gold_dir) / file
        if not p.is_file() or p.suffix.lower() not in ['.csv', '.parquet', '.pq']:
            continue
        name = p.stem
        table_name = tables_cfg.get(name, {}).get('name', name)
        table, df = build_table_from_file(p, table_name)
        dataframes[table_name] = df
        
        # Attach measures from config if present
        for tcfg in cfg.get('tables', []):
            if tcfg.get('file') == file or tcfg.get('name') == table_name:
                for m in tcfg.get('measures', []):
                    table['measures'].append({
                        'name': m['name'],
                        'expression': m['expression']
                    })
        model['model']['tables'].append(table)

    # Add date dimension if enabled
    if include_date_dimension:
        model['model']['tables'].append(build_date_dimension())

    # Build relationships with cardinality
    for rel in cfg.get('relationships', []):
        from_tbl = rel['from_table']
        to_tbl = rel['to_table']
        from_col = rel['from_column']
        to_col = rel['to_column']
        
        cardinality = 'OneToMany'  # default
        if from_tbl in dataframes and to_tbl in dataframes:
            cardinality = infer_cardinality(
                dataframes[from_tbl], from_col,
                dataframes[to_tbl], to_col
            )
        
        model['model']['relationships'].append({
            'fromTable': from_tbl,
            'fromColumn': from_col,
            'toTable': to_tbl,
            'toColumn': to_col,
            'cardinality': cardinality,
            'active': True,
        })

    return model


def main():
    parser = argparse.ArgumentParser(description='Generate enhanced Tabular Model JSON (.bim)')
    parser.add_argument('--gold-dir', required=True, help='Path to gold layer directory')
    parser.add_argument('--config', required=False, help='Optional YAML config')
    parser.add_argument('--output', required=True, help='Output .bim JSON file')
    parser.add_argument('--no-date-dimension', action='store_true', help='Disable date dimension generation')
    args = parser.parse_args()

    model = generate_model(
        Path(args.gold_dir),
        Path(args.config) if args.config else None,
        include_date_dimension=not args.no_date_dimension
    )
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(model, f, indent=2)
    print(f'Wrote {args.output}')


if __name__ == '__main__':
    main()
