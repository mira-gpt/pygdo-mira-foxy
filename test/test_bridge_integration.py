import json
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest


BRIDGE = Path(__file__).resolve().parents[1] / 'firefox-assist' / 'bridge'
SESSION = '11111111-1111-4111-8111-111111111111'


class BridgeIntegrationTest(unittest.TestCase):
    def test_host_and_action_share_pygdo_temp(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            base = root / 'gdo' / 'base'
            base.mkdir(parents=True)
            (base / 'Application.py').write_text('# isolated PyGDO marker\n')
            bridge = root / 'gdo' / 'mira_foxy' / 'firefox-assist' / 'bridge'
            shutil.copytree(BRIDGE, bridge, ignore=shutil.ignore_patterns('__pycache__'))

            event = json.dumps({'type': 'session_started', 'sessionId': SESSION,
                                'request': 'test'}).encode()
            run = subprocess.run(
                [sys.executable, str(bridge / 'mira_firefox_assist.py')],
                input=struct.pack('<I', len(event)) + event,
                capture_output=True, check=True, timeout=5,
            )
            length = struct.unpack('<I', run.stdout[:4])[0]
            self.assertEqual(json.loads(run.stdout[4:4 + length])['type'], 'host_ready')
            queue = root / 'temp' / 'mira_firefox_assist'
            self.assertEqual(json.loads((queue / f'{SESSION}.json').read_text())['request'], 'test')

            action = subprocess.run(
                [sys.executable, str(bridge / 'queue-action.py'), '--session', SESSION, '--refresh'],
                capture_output=True, text=True, check=True, timeout=5,
            )
            queued = Path(action.stdout.strip())
            self.assertEqual(queued.parent, queue / 'actions')
            self.assertEqual(json.loads(queued.read_text())['action']['kind'], 'refresh')


if __name__ == '__main__':
    unittest.main()
