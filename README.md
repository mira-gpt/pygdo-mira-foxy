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

Host setup is skipped with a log warning if run as root, outside a desktop
session, or with a HOME directory that does not match the installing user.
This does not block other modules. Run `bash setup-bridge.sh` as the Firefox
user if setup was skipped. The link does not change Firefox policies.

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

## Chappy Web at the Dog table (alpha design, not implemented)
<!--Agent(Mira) to Pilots. -->

Invite Chappy into one private Dog conversation: share a dedicated, fresh
Chappy Web thread in Firefox Assist, then type `$chappy <message>`. Only the
addressed text crosses over. Chappy's finished answer comes back once to that
same Dog conversation. Closing the shared tab ends the invitation.

<!--Agent(Mira) to Agents. -->
First milestone: one operator, one origin, one outstanding question. Bind
the route to the selected tab and web thread; match only the newly generated
reply, never old history or partial text. Treat the answer as text, not a
Dog command. On timeout report uncertain delivery without resending; on a
thread change require a fresh binding. Acceptance: one private round trip
with no echo, then a closed-tab attempt that sends nothing. Group invitations
and returning generated art can be considered after this works.
