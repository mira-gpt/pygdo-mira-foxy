#!/usr/bin/env bash
set -euo pipefail

module_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
if [[ ${EUID} -eq 0 ]]; then
    printf 'Run setup as the desktop Firefox user, not root.\n' >&2
    exit 1
fi
if [[ ! -f "$module_dir/firefox-assist/bridge/install-native-host.sh" ]]; then
    printf 'Initialize the bridge first: git submodule update --init --recursive\n' >&2
    exit 1
fi
target="$HOME/.mozilla/native-messaging-hosts/org.mira.firefox_assist.json"
if [[ -e "$target" || -L "$target" ]]; then
    printf 'Native host manifest already exists at %s; inspect it before replacing it.\n' "$target" >&2
    exit 1
fi
exec bash "$module_dir/firefox-assist/bridge/install-native-host.sh"
