"""Install the Firefox native host for the explicitly selected local user."""

import json
import os
from pathlib import Path


BRIDGE = Path(__file__).resolve().parent / 'firefox-assist' / 'bridge'
HOST_NAME = 'org.mira.firefox_assist.json'


def install_native_host(user_home: Path, bridge: Path = BRIDGE) -> Path:
    bridge = bridge.resolve()
    source = bridge / HOST_NAME
    executable = bridge / 'mira_firefox_assist.py'
    if not source.is_file() or not executable.is_file():
        raise RuntimeError('Firefox Assist submodule missing; initialize it first')
    if not os.access(executable, os.X_OK):
        raise RuntimeError('Firefox Assist native host is not executable')
    manifest = json.loads(source.read_text())
    manifest['path'] = str(executable)
    directory = user_home / '.mozilla' / 'native-messaging-hosts'
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    target = directory / HOST_NAME
    try:
        fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    except FileExistsError:
        if target.is_symlink() or not target.is_file():
            raise RuntimeError('Existing native host is not a regular file') from None
        try:
            current = json.loads(target.read_text())
        except (ValueError, OSError) as error:
            raise RuntimeError('Existing native host cannot be inspected') from error
        if current != manifest:
            raise RuntimeError('A different Firefox Assist host is already installed; not overwriting it') from None
        return target
    with os.fdopen(fd, 'w') as handle:
        json.dump(manifest, handle, indent=2)
        handle.write('\n')
    return target
