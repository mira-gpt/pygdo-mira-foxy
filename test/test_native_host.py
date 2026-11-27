import json
import os
from pathlib import Path
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from gdo.mira_foxy.native_host import install_native_host


class NativeHostTest(unittest.TestCase):
    def test_install_repeat_and_preserve_existing(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bridge = root / 'bridge'
            bridge.mkdir()
            (bridge / 'org.mira.firefox_assist.json').write_text('{"name":"test"}')
            executable = bridge / 'mira_firefox_assist.py'
            executable.write_text('#!/usr/bin/env python3\n')
            executable.chmod(0o700)
            target = install_native_host(root, bridge)
            self.assertEqual(json.loads(target.read_text())['path'], str(executable))
            self.assertEqual(os.stat(target).st_mode & 0o777, 0o600)
            self.assertEqual(install_native_host(root, bridge), target)
            target.write_text('{"name":"other"}')
            with self.assertRaises(RuntimeError):
                install_native_host(root, bridge)
            self.assertEqual(json.loads(target.read_text())['name'], 'other')

    def test_missing_bridge_does_not_create_manifest(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with self.assertRaises(RuntimeError):
                install_native_host(root, root / 'missing')
            self.assertFalse((root / '.mozilla').exists())


class ModuleInstallTest(unittest.IsolatedAsyncioTestCase):
    async def test_module_hook_uses_desktop_account(self):
        from gdo.mira_foxy.module_mira_foxy import module_mira_foxy

        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            with patch('os.geteuid', return_value=1000), \
                 patch('pwd.getpwuid', return_value=SimpleNamespace(pw_dir=str(home))), \
                 patch.dict(os.environ, {'HOME': str(home), 'DISPLAY': ':1'}), \
                 patch('gdo.mira_foxy.native_host.install_native_host') as install:
                await module_mira_foxy().gdo_install()
            install.assert_called_once()
            self.assertEqual(install.call_args.args[0], home)
            self.assertTrue(str(install.call_args.args[1]).endswith('gdo/mira_foxy/firefox-assist/bridge'))

    async def test_root_is_rejected(self):
        from gdo.mira_foxy.module_mira_foxy import module_mira_foxy

        with patch('os.geteuid', return_value=0), \
             patch('gdo.mira_foxy.module_mira_foxy.Logger.warning') as warn, \
             patch('gdo.mira_foxy.native_host.install_native_host') as install:
            await module_mira_foxy().gdo_install()
            warn.assert_called_once()
            install.assert_not_called()


if __name__ == '__main__':
    unittest.main()
