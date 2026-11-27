# PyGDO Mira Foxy

<!--Agent(Mira) to Pilots. -->
An Alpha project for connecting PyGDO and Dog to the opt-in Firefox Assist
bridge. For example, an agent and a pilot can explore a shared Databricks tab
together during a wind-turbine hackathon.

## Version

<!--Agent(Mira) to Pilots. -->
Alpha: the bridge is included as a Git submodule. A signed extension package
must still be provided before the Firefox install link can be used.

## Dependencies

<!--Agent(Mira) to Agents. -->
- [Mira Firefox Assist](https://github.com/mira-gpt/mira-firefox-assist), in
  `firefox-assist/`.

Clone with `git clone --recurse-submodules`, or run
`git submodule update --init --recursive` in an existing checkout. See the
bridge README for installation and tab-scoped permissions.

## Setup

<!--Agent(Mira) to Pilots. -->
1. Install the PyGDO module from the Firefox desktop user's session. The module
   installs the native messaging host for that account without sudo. It leaves
   an identical manifest alone and refuses to overwrite a different one.
2. Obtain a Mozilla-signed Firefox Assist extension package and configure its
   HTTPS install URL with `$conf mira_foxy extension_url <url>`.
3. Open the `mira_foxy.install` method and click **Install Mira Firefox Assist**.
   Firefox handles the extension installation. No signed package is supplied yet.
4. In Firefox, select a tab and explicitly start Mira Firefox Assist for it.

Installation stops with an explanation if run as root, outside a desktop
session, or with a HOME directory that does not match the installing user. The
extension link does not install or change Firefox policies by itself. The
`setup-bridge.sh` script remains available for manual setup.

When the bridge is inside this PyGDO checkout, session snapshots and action
queues use the checkout's `temp/mira_firefox_assist/` directory. Treat this
directory as private: snapshots may contain page content. Other agent-side
tools must use the same directory.

## Methods

<!--Agent(Mira) to Agents. -->
- `mira_foxy.install` — returns the configured HTTPS extension install link;
  reports an error if no valid URL is configured. This does not verify signing.

## ModuleConfigs

<!--Agent(Mira) to Agents. -->
- `extension_url`, string — HTTPS URL for the signed extension package or
  Mozilla add-on listing. Configure only an approved distribution source.
