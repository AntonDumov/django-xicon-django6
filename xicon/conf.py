# django-xicon
# xicon/conf.py


from collections.abc import Iterable

from appconf import AppConf
from django.conf import settings

__all__: list[str] = ["settings"]


class DjangoXIconAppConf(AppConf):
    """Django X Icon settings."""

    FAVICONS: Iterable[dict[str, str]] = getattr(settings, "XICON_FAVICONS", [])
    APPLE_TOUCH_ICONS: Iterable[dict[str, str]] = getattr(
        settings, "XICON_APPLE_TOUCH_ICONS", []
    )
    APPLE_TOUCH_ICON_MASK_ICON_SRC: str = getattr(
        settings, "XICON_APPLE_TOUCH_ICON_MASK_ICON_SRC", ""
    )
    APPLE_TOUCH_ICON_MASK_ICON_COLOR: str = getattr(
        settings, "XICON_APPLE_TOUCH_ICON_MASK_ICON_COLOR", ""
    )
    APPLE_MOBILE_WEB_APP_STATUS_BAR_STYLE_COLOR: str = getattr(
        settings, "XICON_APPLE_MOBILE_WEB_APP_STATUS_BAR_STYLE_COLOR", ""
    )
    APPLE_MOBILE_WEB_APP_TITLE: str = getattr(
        settings, "XICON_APPLE_MOBILE_WEB_APP_TITLE", ""
    )
    ANDROID_CHROME_THEME_COLOR: str = getattr(
        settings, "XICON_ANDROID_CHROME_THEME_COLOR", ""
    )
    ANDROID_CHROME_ICONS: Iterable[dict[str, str]] = getattr(
        settings, "XICON_ANDROID_CHROME_ICONS", []
    )
    ANDROID_CHROME_NAME: str = getattr(settings, "XICON_ANDROID_CHROME_NAME", "")
    ANDROID_CHROME_SHORT_NAME: str = getattr(
        settings, "XICON_ANDROID_CHROME_SHORT_NAME", ""
    )
    ANDROID_CHROME_BACKGROUND_COLOR: str = getattr(
        settings, "XICON_ANDROID_CHROME_BACKGROUND_COLOR", ""
    )
    ANDROID_CHROME_DISPLAY: str = getattr(settings, "XICON_ANDROID_CHROME_DISPLAY", "")
    ANDROID_CHROME_ORIENTATION: str = getattr(
        settings, "XICON_ANDROID_CHROME_ORIENTATION", ""
    )
    MSAPPLICATION_NAME: str = getattr(settings, "XICON_MSAPPLICATION_NAME", "")
    MSAPPLICATION_TILE_COLOR: str = getattr(
        settings, "XICON_MSAPPLICATION_TILE_COLOR", ""
    )
    MSAPPLICATION_TILES: Iterable[dict[str, str]] = getattr(
        settings, "XICON_MSAPPLICATION_TILES", []
    )

    class Meta:
        """Config settings."""

        prefix: str = "xicon"
