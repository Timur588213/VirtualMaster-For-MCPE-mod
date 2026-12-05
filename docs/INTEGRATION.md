# Integration requirements

## What must be verified first

We need the exact Virtual Master app identity and a documented integration route.

- Android package/application ID (not the display name).
- Whether Virtual Master provides an SDK, intent/deep link, content provider, local socket, or another documented interface.
- Which information it permits a companion app to read.
- Whether its virtual Android environment can communicate with apps running outside that environment.

Do not guess the package ID or invent an API. A visible app name is not enough to identify an Android package.

## Android app detection

Android 11 and newer restrict which installed packages an app can discover. Once the real package ID is confirmed, the companion can declare that specific package in its manifest's `<queries>` section and check it with PackageManager. Do not request broad installed-app visibility.

A successful package check proves only that the app is installed. It does **not** prove that the companion can inspect or control its virtual environment.

## Minecraft connection limitation

A Bedrock behavior pack runs inside Minecraft's scripting environment. It cannot automatically inspect Android's installed apps or access another app's private data. A separate Android companion and a supported communication mechanism are required.

The connection design must be selected only after verifying what Minecraft version and APIs are available on the target device. Do not assume that a server-only networking API is available to a normal MCPE client add-on.

## First prototype milestone

1. Confirm the Minecraft version and Virtual Master package ID.
2. Find an official Virtual Master integration mechanism, if one exists.
3. Build a companion that performs an installation check and displays connection status.
4. Add a minimal, user-approved status exchange.
5. Connect Minecraft only through a supported bridge.

## Non-goals

- No root requirement.
- No bypassing Android sandboxing or app security.
- No reading Virtual Master's private files or memory.
- No claiming live synchronization until it is implemented and tested.
