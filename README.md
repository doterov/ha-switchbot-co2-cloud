# SwitchBot CO2 & Meter (Cloud Hub) para Home Assistant

Integración personalizada para **Home Assistant** (compatible con **HACS**) que conecta los sensores de temperatura, humedad y CO2 de SwitchBot (como el _Meter Pro CO2_, _Meter Plus_ o _Outdoor Meter_) a través de la **API Cloud v1.1** utilizando tu **SwitchBot Hub**.

_Custom integration for **Home Assistant** (**HACS** compatible) to connect SwitchBot temperature, humidity, and CO2 sensors via **Cloud API v1.1** through your **SwitchBot Hub**._

---

## Características / Features

- Lectura de **Temperatura (°C)**, **Humedad (%)**, **CO2 (ppm)** y **Batería (%)**.
- Configuración directa desde la interfaz de usuario (_Config Flow_), sin editar archivos YAML.
- Compatible con las estadísticas a largo plazo de Home Assistant (`SensorStateClass.MEASUREMENT`) para conservar todo el histórico en tu base de datos local.
- Sondeo optimizado cada 5 minutos para respetar el límite diario de 10.000 peticiones de la API de SwitchBot.

---

## Requisitos previos / Prerequisites

1. Tener tus sensores vinculados a un **SwitchBot Hub** (Hub Mini, Hub 2, etc.) con el servicio en la nube activado en los ajustes de cada sensor dentro de la app de SwitchBot.
2. Obtener tu **Token** y **Secret Key** desde la app móvil de SwitchBot:
   1. Abre la app de **SwitchBot** y ve a **Perfil** (_Profile_) > **Preferencias** (_Preferences_).
   2. Toca **10 veces seguidas** sobre el texto **Versión de la app** (_App Version_) hasta que aparezca la opción oculta **Opciones de desarrollador** (_Developer Options_).
   3. Entra en **Opciones de desarrollador** y copia tanto el **Token** como la **Clave secreta** (_Secret Key_).

---

## Instalación vía HACS / Installation via HACS

1. Abre **HACS** en tu instancia de Home Assistant.
2. Haz clic en el menú de tres puntos (arriba a la derecha) y selecciona **Repositorios personalizados** (_Custom repositories_).
3. Añade la URL de este repositorio:

   https://github.com/tu_usuario_github/ha-switchbot-co2-cloud

4. En la categoría selecciona **Integración** (_Integration_) y pulsa **Añadir** (_Add_).
5. Busca **SwitchBot CO2 & Meter (Cloud Hub)** en HACS y pulsa **Descargar** (_Download_).
6. **Reinicia Home Assistant**.

---

## Configuración / Configuration

1. En Home Assistant, ve a **Ajustes** > **Dispositivos y servicios**.
2. Pulsa **+ Añadir integración** (abajo a la derecha).
3. Busca **SwitchBot CO2 & Meter (Cloud Hub)**.
4. Introduce el **Token** y el **Secret** obtenidos en la app de SwitchBot y pulsa **Enviar**.
5. Los sensores vinculados a tu Hub aparecerán automáticamente como entidades.

---

### Último paso antes de subirlo a GitHub

Una vez subas todos los archivos (`hacs.json`, `README.md`, `.gitignore` y la carpeta `custom_components/`) a tu repositorio en GitHub:

1. Entra en la pestaña **Releases** (en la barra lateral derecha de tu repositorio en GitHub).
2. Pulsa **Create a new release**.
3. En **Choose a tag**, escribe `v1.0.0` y selecciona _Create new tag: v1.0.0 on publish_.
4. Ponle un título (por ejemplo, `v1.0.0 - Lanzamiento inicial`) y pulsa **Publish release**.

Sin esa _release_ publicada, HACS no te dejará descargar el repositorio cuando lo añadas como repositorio personalizado.
