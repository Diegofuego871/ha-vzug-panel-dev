"""
Kennungen der Live-Aktivitäten auf iPhones, wie `mobile_app` sie ablegt. Nur lesen, nie ändern.

Wischt jemand die Live-Aktivität weg, löscht Home Assistant 2026.12 still die Kennung und meldet kein Ereignis; die nächste Aktualisierung
startet sie neu. Diese Ablage ist die einzige Spur davon. Sie ist intern und kann sich ändern: dann entfällt nur die Erkennung.
Nur in ha-vzug-panel-dev (Entscheid des Nutzers 2026-12-29): der Marketplace hat diesen Zugriff beanstandet, ins offizielle Repository darf er nie. Er entfällt,
sobald Home Assistant das Ereignis selbst sendet (home-assistant/core#183255).
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant, callback
from homeassistant.util import slugify


@callback
def live_tokens(hass: HomeAssistant, tag: str) -> dict[str, float] | None:
    """Dienst jedes Telefons mit einer Live-Aktivität dieser Kennung → wann sie abläuft. Webhook und Token verlassen diese Funktion nicht. None: nicht lesbar."""
    found: dict[str, float] = {}
    try:
        stored = hass.data.get("mobile_app")["live_activity_tokens"]
        for entry in hass.config_entries.async_entries("mobile_app"):
            if token := stored.get(entry.data.get("webhook_id"), {}).get(tag):
                found[f"notify.{slugify(f'mobile_app_{entry.data['device_name']}')}"] = float(token["expires_at"])
    except (AttributeError, KeyError, TypeError, ValueError):
        return None
    return found
