"""Validation tests to verify testing infrastructure setup."""
import pytest
from pathlib import Path


def test_project_structure():
    """Test that the basic project structure exists."""
    project_root = Path(__file__).parent.parent
    
    # Check for main directories
    assert (project_root / "custom_components").exists()
    assert (project_root / "custom_components" / "ha_tion_btle").exists()
    assert (project_root / "tests").exists()
    assert (project_root / "tests" / "unit").exists()
    assert (project_root / "tests" / "integration").exists()
    
    # Check for key files
    assert (project_root / "pyproject.toml").exists()
    assert (project_root / "tests" / "conftest.py").exists()
    

def test_imports_work():
    """Test that basic imports work correctly."""
    # Test basic Python import functionality
    # Note: Home Assistant dependencies not available in test environment
    import sys
    import pathlib
    
    # Verify we can at least see our package structure
    project_root = pathlib.Path(__file__).parent.parent
    custom_components_path = project_root / "custom_components" / "ha_tion_btle"
    
    assert custom_components_path.exists()
    assert (custom_components_path / "__init__.py").exists()
    assert (custom_components_path / "const.py").exists()


def test_pytest_configuration():
    """Test that pytest is configured correctly."""
    # This test itself validates that pytest is working
    assert True
    

@pytest.mark.unit
def test_unit_marker():
    """Test that unit marker works."""
    assert True


@pytest.mark.integration  
def test_integration_marker():
    """Test that integration marker works."""
    assert True


@pytest.mark.slow
def test_slow_marker():
    """Test that slow marker works."""
    assert True


def test_fixtures_available(temp_dir, mock_config_entry, mock_hass):
    """Test that shared fixtures from conftest.py are available."""
    # Test temp_dir fixture
    assert temp_dir.exists()
    assert temp_dir.is_dir()
    
    # Test mock_config_entry fixture
    assert mock_config_entry.unique_id == "test_mac_address"
    assert mock_config_entry.data["mac"] == "AA:BB:CC:DD:EE:FF"
    
    # Test mock_hass fixture
    assert hasattr(mock_hass, 'data')
    assert hasattr(mock_hass, 'config_entries')


def test_async_functionality():
    """Test that async test functionality works."""
    async def example_async_function():
        return "async_result"
    
    import asyncio
    result = asyncio.run(example_async_function())
    assert result == "async_result"


@pytest.mark.asyncio
async def test_asyncio_marker():
    """Test that asyncio marker works with async tests."""
    async def async_operation():
        return "success"
    
    result = await async_operation()
    assert result == "success"