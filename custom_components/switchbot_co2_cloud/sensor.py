from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.const import CONCENTRATION_PARTS_PER_MILLION, PERCENTAGE, UnitOfTemperature
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN

SENSOR_TYPES = {
    "temperature": ("Temperatura", UnitOfTemperature.CELSIUS, SensorDeviceClass.TEMPERATURE),
    "humidity": ("Humedad", PERCENTAGE, SensorDeviceClass.HUMIDITY),
    "CO2": ("CO2", CONCENTRATION_PARTS_PER_MILLION, SensorDeviceClass.CO2),
    "battery": ("Batería", PERCENTAGE, SensorDeviceClass.BATTERY),
}

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    entities = []

    for device_id, device_data in coordinator.data.items():
        status = device_data["status"]
        for key in SENSOR_TYPES:
            if key in status:
                entities.append(SwitchBotSensor(coordinator, device_id, key))

    async_add_entities(entities)

class SwitchBotSensor(CoordinatorEntity, SensorEntity):
    def __init__(self, coordinator, device_id, sensor_key):
        super().__init__(coordinator)
        self.device_id = device_id
        self.sensor_key = sensor_key
        
        dev_name = coordinator.data[device_id]["info"].get("deviceName", device_id)
        label, unit, device_class = SENSOR_TYPES[sensor_key]
        
        self._attr_name = f"{dev_name} {label}"
        self._attr_unique_id = f"{device_id}_{sensor_key}"
        self._attr_native_unit_of_measurement = unit
        self._attr_device_class = device_class
        self._attr_state_class = SensorStateClass.MEASUREMENT

    @property
    def native_value(self):
        return self.coordinator.data[self.device_id]["status"].get(self.sensor_key)