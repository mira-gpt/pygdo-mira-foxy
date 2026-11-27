from urllib.parse import urlsplit

from gdo.base.Method import Method
from gdo.ui.GDT_Link import GDT_Link
from gdo.mira_foxy.module_mira_foxy import module_mira_foxy


def valid_extension_url(url):
    try:
        parts = urlsplit(url)
        return parts.scheme == 'https' and bool(parts.hostname) and not parts.username and not parts.password
    except ValueError:
        return False


class install(Method):
    """Provide the configured Firefox extension installation link."""

    def gdo_execute(self):
        url = module_mira_foxy.instance().get_config_val('extension_url') or ''
        if not valid_extension_url(url):
            return self.err('err_mira_foxy_no_extension')
        return GDT_Link().href(url).text('mira_foxy_install_extension')
