import base64
from datetime import timedelta
import hashlib
import hmac
import logging
import time
import uuid
import aiohttp

from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from .const import API_HOST, DEFAULT_SCAN_INTERVAL, DOMAIN

_LOGGER = logging.getLogger(__name__)

class SwitchBotCoordinator(DataUpdateCoordinator):
    def __init__(self, hass: HomeAssistant, token: str, secret: str) -> None:
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=DEFAULT_SCAN_INTERVAL),
        )
        self.token = token
        self.secret = secret
        self.devices = {}

    def _generate_headers(self) -> dict:
        nonce = str(uuid.uuid4())
        t = int(round(time.time() * 1000))
        string_to_sign = f"{self.token}{t}{nonce}".encode("utf-8")
        secret_bytes = self.secret.encode("utf-8")
        
        sign = base64.b64encode(
            hmac.new(secret_bytes, msg=string_to_sign, digestmod=hashlib.sha256).digest()
        ).decode("utf-8")

        return {
            "Authorization": self.token,
            "Content-Type": "application/json",
            "charset": "utf8",
            "t": str(t),
            "sign": sign,
            "nonce": nonce,
        }

    async def _async_update_data(self):
        async with aiohttp.ClientSession() as session:
            # 1. Obtener lista de dispositivos si aún no los tenemos
            if not self.devices:
                url = f"{API_HOST}/v1.1/devices"
                async with session.get(url, headers=self._generate_headers()) as resp:
                    if resp.status != 200:
                        raise UpdateFailed(f"Error API dispositivos: {resp.status}")
                    data = await resp.json()
                    for dev in data.get("body", {}).get("deviceList", []):
                        # Filtramos sensores de temperatura/humedad/CO2
                        if "Meter" in dev.get("deviceType", ""):
                            self.devices[dev["deviceId"]] = dev

            # 2. Consultar el estado de cada sensor
            results = {}
            for device_id, dev_info in self.devices.items():
                status_url = f"{API_HOST}/v1.1/devices/{device_id}/status"
                async with session.get(status_url, headers=self._generate_headers()) as resp:
                    if resp.status == 200:
                        status_data = await resp.json()
                        results[device_id] = {
                            "info": dev_info,
                            "status": status_data.get("body", {})
                        }
            return results