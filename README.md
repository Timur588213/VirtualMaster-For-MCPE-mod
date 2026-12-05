# VirtualMaster Link for MCPE

An experimental companion project exploring a safe, user-approved connection between Minecraft Bedrock (MCPE) and Virtual Master on Android.

## Important status

**Prototype scaffold — not yet connected to Virtual Master.**

The Virtual Master Android package ID, supported integration/API, and any supported way to exchange data with its virtual Android environment have not yet been verified. This project does not claim that an MCPE add-on can inspect or control another Android app by itself.

## Planned components

- `mcpe-addon/` — a minimal Bedrock behavior-pack scaffold.
- `android-companion/` — planned Android companion app.
- `docs/INTEGRATION.md` — integration requirements and known limitations.

## Planned behavior

1. The companion app checks whether the required Virtual Master app is installed, after its exact Android package ID is verified.
2. The user explicitly opens Virtual Master and approves any supported connection.
3. The companion exposes only data that Virtual Master officially makes available.
4. Minecraft displays the received status through a supported, documented bridge.

## Requirements

- Minecraft Bedrock / MCPE with behavior-pack support.
- Virtual Master installed on the same Android phone.
- A compatible companion app (not implemented yet).

## Build status

| Component | Status |
| --- | --- |
| Repository scaffold | In progress |
| MCPE behavior pack | Starter manifest |
| Android companion | Planned |
| Virtual Master detection | Blocked until package ID is verified |
| Virtual environment data bridge | Blocked until a supported API is identified |

## Safety and privacy

No root access, hidden-app inspection, or bypass of Android isolation is intended. The companion must not read private data from Virtual Master. Any connection must use a documented interface and explicit user consent.

See [docs/INTEGRATION.md](docs/INTEGRATION.md) before attempting implementation.
