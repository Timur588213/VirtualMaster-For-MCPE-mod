# VirtualMaster Link for MCPE

An experimental Android companion project for using Virtual Master alongside Minecraft Bedrock.

## Current prototype: 0.1.0

The repository now includes an Android companion app in android-companion/.

The companion:
- Detects whether Virtual Master is installed using its verified package ID: com.clone.android.dual.space.
- Opens Virtual Master when the user taps the visible launch button.
- Provides simple instructions for returning to Minecraft.

## Important limitation

This is not automatic Minecraft-to-Android launching. Minecraft Bedrock behavior packs cannot launch Android applications or invoke Android intents. Android also restricts apps from opening other apps silently in the background. Therefore, the prototype requires the user to open the companion and tap Open Virtual Master.

Virtual Master's Google Play listing describes background operation for apps running inside its virtual system. This does not guarantee that Android will keep the VM alive under every memory or battery condition.

No public Virtual Master control API has been established. The companion does not control VM internals or access private VM data.

## Project components

- mcpe-addon/ — starter Bedrock behavior-pack manifest.
- android-companion/ — Android app that checks for and opens Virtual Master.
- docs/INTEGRATION.md — integration notes and limitations.

## Versions supplied for testing

- Minecraft Bedrock: 26.62
- Virtual Master: 3.2.91

## Build the companion

Open android-companion/ in Android Studio, sync Gradle, then build the app debug APK. Requirements: Android Studio, Android SDK 35, JDK 17.

This repository contains source code, not a prebuilt or tested APK. The app still needs to be built and tested on the target phone.

## Privacy and safety

No root access, hidden-app inspection, or bypass of Android isolation is used. The user explicitly starts Virtual Master. Any future integration must use a documented interface and explicit consent.
