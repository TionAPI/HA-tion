"""Shared pytest fixtures for testing Home Assistant custom component."""
import asyncio
import pytest
import tempfile
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, Mock
from typing import AsyncGenerator, Generator

import pytest_asyncio


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as temp_dir:
        yield Path(temp_dir)


@pytest.fixture
def mock_config_entry() -> Generator[Mock, None, None]:
    """Create a mock config entry for testing."""
    mock_entry = Mock()
    mock_entry.unique_id = "test_mac_address"
    mock_entry.title = "Test Tion Device"
    mock_entry.data = {
        "mac": "AA:BB:CC:DD:EE:FF",
        "model": "S3",
        "name": "Test Tion"
    }
    mock_entry.options = {}
    mock_entry.async_on_unload = Mock()
    yield mock_entry


@pytest.fixture
def mock_hass() -> Generator[Mock, None, None]:
    """Create a mock Home Assistant instance."""
    hass = Mock()
    hass.data = {}
    hass.config_entries = Mock()
    hass.config_entries.async_forward_entry_setups = AsyncMock(return_value=True)
    hass.config_entries.async_update_entry = Mock()
    yield hass


@pytest.fixture
def mock_ble_device() -> Generator[Mock, None, None]:
    """Create a mock BLE device."""
    device = Mock()
    device.address = "AA:BB:CC:DD:EE:FF"
    device.name = "Test Tion Device"
    yield device


@pytest.fixture
def mock_tion_device() -> Generator[Mock, None, None]:
    """Create a mock Tion device."""
    device = AsyncMock()
    device.get.return_value = {
        "state": "on",
        "heater": "off", 
        "heating": "off",
        "filter_remain": 100.5,
        "fan_speed": 2,
        "temperature": 20,
        "target_temperature": 22,
        "model": "S3",
        "fw_version": "1.0.0"
    }
    device.set = AsyncMock()
    device.connect = AsyncMock()
    device.disconnect = AsyncMock()
    device.update_btle_device = Mock()
    yield device


@pytest.fixture
def mock_bluetooth() -> Generator[Mock, None, None]:
    """Mock bluetooth functionality."""
    with pytest.mock.patch("custom_components.ha_tion_btle.bluetooth") as mock:
        mock.async_ble_device_from_address.return_value = Mock()
        mock.async_register_callback.return_value = Mock()
        mock.BluetoothScanningMode.ACTIVE = "active"
        yield mock


@pytest.fixture
def mock_tion_btle() -> Generator[Mock, None, None]:
    """Mock tion_btle module."""
    with pytest.mock.patch("custom_components.ha_tion_btle.tion_btle") as mock:
        # Mock the different device types
        mock.TionS3 = Mock()
        mock.TionLite = Mock() 
        mock.TionS4 = Mock()
        yield mock


@pytest.fixture
def sample_device_data() -> dict:
    """Sample device data for testing."""
    return {
        "state": "on",
        "heater": "off",
        "heating": "off", 
        "filter_remain": 85,
        "fan_speed": 3,
        "temperature": 21,
        "target_temperature": 23,
        "model": "S3",
        "fw_version": "1.2.3",
        "is_on": True,
        "is_heating": False,
        "rssi": -45
    }


@pytest.fixture
def mock_coordinator_data(sample_device_data) -> dict:
    """Mock coordinator data with processed values."""
    return sample_device_data


# Event loop fixture is handled by pytest-asyncio automatically


# Test markers for different test categories
pytestmark = [
    pytest.mark.asyncio,
]