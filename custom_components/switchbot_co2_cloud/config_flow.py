import voluptuous as vol
from homeassistant import config_entries
from .const import CONF_SECRET, CONF_TOKEN, DOMAIN

class SwitchBotConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            return self.async_create_entry(title="SwitchBot Cloud Hub", data=user_input)

        schema = vol.Schema({
            vol.Required(CONF_TOKEN): str,
            vol.Required(CONF_SECRET): str,
        })
        return self.async_show_form(step_id="user", data_schema=schema, errors=errors)