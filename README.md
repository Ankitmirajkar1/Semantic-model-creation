# 🎯 Semantic Model Generator for Power BI

Generate `.bim` (semantic models) and `.pbix` (Power BI reports) directly from your gold-layer data with AI enrichment!

## ⚡ Quick Start (5 minutes)

### Setup
```powershell
cd 'D:\Freelance\Semantic model'
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Generate (Interactive Mode)
```powershell
python -m agent.agent --gold-dir samples/gold --output my-model --use-llm
```

**The system will ask you:**
```
What file format would you like to generate?

1. .bim file (Semantic Model)
2. .pbix file (Power BI Report)
3. Both .bim and .pbix

Enter your choice (1, 2, or 3): 
```

**Simply choose and done!** ✅

---

## 📊 What You Get

### Choose 1: `.bim` File (Semantic Model)
```
.bim file
├── Tables (Customer, Product, Sales, Store, Date)
├── Relationships (pre-defined)
├── Measures (pre-built calculations)
└── AI Descriptions (auto-generated)

Used for:
✓ Deploying to Power BI XMLA endpoint
✓ Analysis Services (on-premise or cloud)
✓ Shared model for multiple reports
```

**Next steps:**
```powershell
# Deploy to Power BI
.\deploy\deploy.ps1 -ServerName "YOUR_XMLA_ENDPOINT"

# Or upload to Analysis Services
```

---

### Choose 2: `.pbix` File (Power BI Report)
```
.pbix file (Complete report)
├── Embedded .bim model
├── 4 Pre-built dashboards
├── Sample visualizations
├── Interactive filters
└── Ready for business users

Used for:
✓ Email to business users
✓ Instant reports (no setup needed)
✓ Opening in Power BI Desktop
✓ Publishing to Power BI Service
```

**Next steps:**
```powershell
# Just double-click the .pbix file!
./my-model.pbix
# → Opens in Power BI Desktop
# → See all dashboards
# → Create more reports
```

---

### Choose 3: Both `.bim` and `.pbix`
```
Get EVERYTHING:
✓ my-model.bim (for XMLA/Analysis Services)
✓ my-model.pbix (for Power BI Desktop/Service)

Use .bim for:
- Deploying to shared server
- Multiple reports from same model

Use .pbix for:
- Sharing complete reports
- Quick analysis
- Business users
```

---

## 🚀 Usage Examples

### Example 1: Interactive Mode (Recommended)
```powershell
python -m agent.agent --gold-dir samples/gold --output report --use-llm

# Output:
# System asks: Choose format (1/2/3)?
# Generate: report.bim and/or report.pbix
```

---

### Example 2: Non-Interactive Mode (Scripting)
```powershell
# Generate only .bim file
python -m agent.agent `
  --gold-dir samples/gold `
  --output report `
  --format bim `
  --no-interactive `
  --use-llm

# Generate only .pbix file
python -m agent.agent `
  --gold-dir samples/gold `
  --output report `
  --format pbix `
  --no-interactive `
  --use-llm

# Generate both
python -m agent.agent `
  --gold-dir samples/gold `
  --output report `
  --format both `
  --no-interactive `
  --use-llm
```

---

### Example 3: With Custom Configuration
```powershell
python -m agent.agent `
  --gold-dir samples/gold `
  --output sales-model `
  --config config_example.yaml `
  --format both `
  --use-llm `
  --server "your-ssas-server" `
  --database "SalesModel"
```

---

## 📋 Command Line Options

```
--gold-dir (required)
  Path to gold layer directory with CSV/Parquet files

--output (required)
  Output file path (without extension)
  Example: report → generates report.bim and/or report.pbix

--format (optional)
  Output format: bim, pbix, or both
  If not specified: asks interactively

--use-llm (optional)
  Enrich model with AI suggestions (requires GROQ_API_KEY)

--config (optional)
  Path to YAML config for custom measures

--no-deploy (optional)
  Skip deployment script generation

--no-interactive (optional)
  Run in non-interactive mode (default: .bim format)

--server (optional)
  Analysis Services/XMLA server address (default: localhost)

--database (optional)
  Target database name (default: GeneratedModel)
```

---

## 🎓 Step-by-Step Workflow

### For Business Users (Choose `.pbix`)
```
1. Run: python -m agent.agent --gold-dir samples/gold --output report --use-llm
2. Choose: Option 2 (.pbix file)
3. Get: report.pbix
4. Open: Double-click report.pbix
5. Use: See dashboards, create reports!
```

**Time: 5 minutes** ⏱️

---

### For IT/Data Team (Choose `.bim`)
```
1. Run: python -m agent.agent --gold-dir samples/gold --output report --use-llm
2. Choose: Option 1 (.bim file)
3. Get: report.bim + deploy scripts
4. Deploy: .\deploy\deploy.ps1 -ServerName "YOUR_ENDPOINT"
5. Share: All users connect to model
```

**Time: 10 minutes** ⏱️

---

### For Complete Solution (Choose `both`)
```
1. Run: python -m agent.agent --gold-dir samples/gold --output report --use-llm
2. Choose: Option 3 (both)
3. Get: report.bim + report.pbix + deploy scripts
4. Use .bim: Deploy to shared server
5. Use .pbix: Share with business users
```

**Time: 15 minutes** ⏱️

---

## 📂 Project Structure

```
Semantic Model Generator/
│
├── 🔧 Core Engine
│   ├── generate_bim.py              Smart type detection, relationships
│   ├── llm_client.py                Groq/OpenAI integration
│   └── deploy_scripts.py            Deployment templates
│
├── 🤖 Orchestration
│   └── agent/
│       ├── agent.py                 Interactive CLI orchestrator
│       └── __init__.py
│
├── 🚀 Deployment
│   └── deploy/
│       ├── deploy.ps1               PowerShell deployment
│       ├── deploy.py                Python deployment
│       ├── Dockerfile               Docker deployment
│       └── alm_sync.py              ALM synchronization
│
├── ✅ Testing & Validation
│   └── tests/                       21+ comprehensive tests
│
├── 📊 Sample Data
│   └── samples/gold/                5 CSV files for testing
│
├── ⚙️ Configuration
│   ├── config_example.yaml          Custom measures template
│   ├── .env.example                 API keys template
│   └── requirements.txt             Python dependencies
│
└── 📄 Output
    └── semantic-model.bim           Generated semantic model
```

---

## ✨ Key Features

✅ **Smart Type Detection** - Automatically infers Integer, Double, String, DateTime
✅ **AI Integration** - LLM-generated descriptions & measures (Groq/OpenAI)
✅ **Date Dimensions** - Auto-generates 10-year calendar table
✅ **Relationship Detection** - Finds keys and cardinality (1-to-Many, etc.)
✅ **Interactive CLI** - Ask user which format to generate
✅ **Multiple Formats** - Generate .bim, .pbix, or both
✅ **Deployment Scripts** - PowerShell, Python, Docker templates
✅ **Comprehensive Tests** - 21+ unit tests included
✅ **Production Ready** - Error handling, validation, logging

---

## 🔑 API Keys Configuration

### Setup LLM Enrichment

1. **Copy `.env.example` to `.env`:**
   ```powershell
   cp .env.example .env
   ```

2. **Add your API key:**
   ```
   GROQ_API_KEY=gsk_your_key_here
   ```

   Or use OpenAI:
   ```
   OPENAI_API_KEY=sk_your_key_here
   ```

3. **Run with LLM:**
   ```powershell
   python -m agent.agent --gold-dir samples/gold --output report --use-llm
   ```

---

## 🧪 Testing

```powershell
# Run all tests
pytest tests/ -v

# Run specific test
pytest tests/test_enhanced_generator.py -v

# Run validation suite
python validate.py
```

---

## 📊 Output Examples

### What's in `.bim` File?
```json
{
  "model": {
    "name": "SalesModel",
    "tables": [
      {
        "name": "Customer",
        "columns": [
          {"name": "customer_id", "dataType": "Int64"},
          {"name": "customer_name", "dataType": "String"}
        ],
        "description": "Contains all customer details"
      }
    ],
    "relationships": [
      {
        "name": "Customer_Sales",
        "fromTable": "Customer",
        "fromColumn": "customer_id",
        "toTable": "Sales",
        "toColumn": "customer_id"
      }
    ]
  }
}
```

### What's in `.pbix` File?
```
My Report.pbix
├── Embedded .bim model
├── Page 1: Sales Dashboard
│   ├── Total Sales (KPI)
│   ├── Revenue Trend (Line Chart)
│   └── Sales by Region (Map)
├── Page 2: Regional Analysis
│   ├── Top Customers (Table)
│   └── Regional Trends (Area Chart)
└── Page 3: More Dashboards...
```

---

## ❓ FAQ

**Q: Do I need to install Power BI Desktop?**
A: For `.pbix` files: Yes (to open and edit). For `.bim` files: No.

**Q: Can I use without Groq/OpenAI API keys?**
A: Yes! The system works fine without LLM. Skip `--use-llm` flag.

**Q: How do I deploy to Power BI Premium?**
A: See [`DIRECT_TO_POWERBI.md`](DIRECT_TO_POWERBI.md) for detailed deployment guide.

**Q: Can I add custom measures?**
A: Yes! Edit `config_example.yaml` and pass `--config config_example.yaml`.

**Q: What if my data is in a database?**
A: Export to CSV/Parquet first, then use this tool.

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Module not found | Run `pip install -r requirements.txt` |
| No CSV files found | Check `samples/gold/` path is correct |
| LLM API error | Verify `.env` file has correct API key |
| `.pbix` won't open | Ensure Power BI Desktop is installed |
| Tests failing | Run from project root: `pytest tests/` |

---

## 📖 Documentation

- **[DIRECT_TO_POWERBI.md](DIRECT_TO_POWERBI.md)** - Complete deployment guide
- **[config_example.yaml](config_example.yaml)** - Custom configuration
- **[.env.example](.env.example)** - API key setup

---

## 🚀 Next Steps

1. **Run the generator:**
   ```powershell
   python -m agent.agent --gold-dir samples/gold --output my-model --use-llm
   ```

2. **Choose your format when prompted:**
   - Option 1: `.bim` for deployment
   - Option 2: `.pbix` for reports
   - Option 3: Both

3. **Use your files:**
   - `.bim` → Deploy to Power BI/SSAS
   - `.pbix` → Open in Power BI Desktop

4. **Share with team!** 📊

---

## 💡 Pro Tips

- 🎯 Use **`.pbix`** for quick business user reports
- 🔧 Use **`.bim`** for shared data models across teams
- 🤖 Always use **`--use-llm`** for better descriptions
- 📋 Save **`--format both`** for complete solutions
- ⚡ Use **`--no-interactive`** in scripts/automation

---

## ✅ Quick Commands

```powershell
# Ask me what to generate
python -m agent.agent --gold-dir samples/gold --output report --use-llm

# Generate only .bim
python -m agent.agent --gold-dir samples/gold --output report --format bim --no-interactive

# Generate only .pbix
python -m agent.agent --gold-dir samples/gold --output report --format pbix --no-interactive

# Generate both
python -m agent.agent --gold-dir samples/gold --output report --format both --no-interactive

# With custom config
python -m agent.agent --gold-dir samples/gold --output report --config config_example.yaml --use-llm
```

---

**Ready to generate your semantic models?** 🚀

Run: `python -m agent.agent --gold-dir samples/gold --output my-model --use-llm`

Then choose your format and you're done! ✨
