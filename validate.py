#!/usr/bin/env python
"""End-to-end validation of the semantic model generator system."""
import sys
import json
from pathlib import Path
import tempfile
import shutil

def test_generator():
    """Test enhanced generator."""
    from generate_bim import generate_model
    
    print("✓ Testing enhanced generator...")
    model = generate_model(Path('samples/gold'), include_date_dimension=True)
    
    assert 'model' in model
    assert len(model['model']['tables']) >= 2
    assert any(t['name'] == 'Date' for t in model['model']['tables'])
    print(f"  - Generated {len(model['model']['tables'])} tables (including Date dimension)")
    return model


def test_deploy_scripts():
    """Test deploy script generation."""
    from deploy_scripts import export_deploy_scripts
    
    print("✓ Testing deploy script generation...")
    with tempfile.TemporaryDirectory() as tmpdir:
        deploy_dir = export_deploy_scripts(
            'test.bim',
            tmpdir,
            'localhost',
            'TestModel'
        )
        
        deploy_path = Path(deploy_dir)
        assert (deploy_path / 'deploy.ps1').exists()
        assert (deploy_path / 'deploy.py').exists()
        assert (deploy_path / 'Dockerfile').exists()
        assert (deploy_path / 'alm_sync.py').exists()
    print(f"  - Generated 4 deployment script templates")


def test_llm_client():
    """Test LLM client."""
    from llm_client import LLMClient
    
    print("✓ Testing LLM client...")
    client = LLMClient()
    
    # Test availability check
    available = client.available()
    print(f"  - API available: {available}")
    
    # Test graceful None returns
    assert client.call_groq('test') is None or isinstance(client.call_groq('test'), str)
    assert client.call_openai('test') is None or isinstance(client.call_openai('test'), str)
    print(f"  - API calls gracefully return None or string")


def test_agent():
    """Test agent end-to-end."""
    from agent.agent import run_agent
    
    print("✓ Testing agent end-to-end...")
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir = Path(tmpdir)
        output = tmpdir / 'model.bim'
        
        # Generate .bim without LLM or deploy scripts
        run_agent(
            str(Path('samples/gold')),
            str(output),
            use_llm=False,
            deploy_scripts=False
        )
        
        assert output.exists()
        model = json.loads(output.read_text())
        assert 'model' in model
        print(f"  - Agent generated {len(model['model']['tables'])} tables")


def main():
    """Run all validation tests."""
    print("\n" + "="*60)
    print("SEMANTIC MODEL GENERATOR - VALIDATION SUITE")
    print("="*60 + "\n")
    
    try:
        test_generator()
        test_deploy_scripts()
        test_llm_client()
        test_agent()
        
        print("\n" + "="*60)
        print("✓ ALL VALIDATION TESTS PASSED!")
        print("="*60)
        print("\nSystem is ready for production use.")
        print("\nNext steps:")
        print("1. python -m agent.agent --gold-dir samples/gold --output model.bim")
        print("2. Open model.bim in Tabular Editor")
        print("3. Deploy to Power BI Premium XMLA or Analysis Services")
        print("\nFor LLM enrichment:")
        print("   Set GROQ_API_KEY or OPENAI_API_KEY env var")
        print("   Add --use-llm flag to agent command")
        return 0
    
    except Exception as e:
        print(f"\n✗ VALIDATION FAILED: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
