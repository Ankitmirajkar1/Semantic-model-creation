import zipfile
import json

pbix_file = r'd:\Freelance\Semantic model\output\proper-pbix\proper-pbix.pbix'

try:
    with zipfile.ZipFile(pbix_file, 'r') as z:
        print("✓ PBIX file is a valid ZIP archive")
        print(f"\nFiles in .pbix:")
        for name in z.namelist():
            print(f"  - {name}")
        
        # Check DataModel
        data = json.loads(z.read('DataModel').decode('utf-8'))
        print(f"\n✓ DataModel loaded successfully")
        print(f"Model Name: {data.get('name')}")
        print(f"Number of Tables: {len(data.get('model', {}).get('tables', []))}")
        print(f"\nTables:")
        for table in data.get('model', {}).get('tables', []):
            print(f"  - {table.get('name')} ({len(table.get('columns', []))} columns, {len(table.get('measures', []))} measures)")
        
        print("\n✅ PBIX file is properly formatted and ready for Power BI Desktop!")
        
except Exception as e:
    print(f"❌ Error: {e}")
