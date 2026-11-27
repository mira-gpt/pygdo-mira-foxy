from gdo.base.GDO_Module import GDO_Module
from gdo.core.GDT_String import GDT_String
import os
import pwd
from pathlib import Path


class module_mira_foxy(GDO_Module):
    async def gdo_install(self):
        from gdo.mira_foxy.native_host import install_native_host

        if os.geteuid() == 0:
            raise RuntimeError('Install mira_foxy as the Firefox desktop user, not root')
        account = pwd.getpwuid(os.geteuid())
        home = Path(account.pw_dir)
        if not os.environ.get('DISPLAY') and not os.environ.get('WAYLAND_DISPLAY'):
            raise RuntimeError('Install mira_foxy in the Firefox desktop user session')
        if Path(os.path.expanduser('~')).resolve() != home.resolve():
            raise RuntimeError('HOME does not match the installing user; native host not installed')
        install_native_host(home, Path(self.file_path('firefox-assist/bridge')))

    def gdo_module_config(self):
        return [GDT_String('extension_url').maxlen(1024)]
