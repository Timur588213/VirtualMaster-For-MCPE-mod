# VirtualMaster Link — Android companion

Prototype version: 0.1.0

## What this prototype does

- Checks whether Virtual Master is installed.
- Opens Virtual Master using its Android launcher activity after the user taps the button.
- Shows instructions for switching back to Minecraft.

Verified package ID: com.clone.android.dual.space (Google Play listing).

## Limitations

- It does not start Virtual Master automatically when Minecraft launches.
- A Minecraft Bedrock behavior pack cannot call Android intents or launch other Android apps.
- Android restricts background activity launches. This app uses a visible button and does not bypass those restrictions.
- Virtual Master's store listing says apps inside its virtual system can continue running in the background. Whether the VM stays alive on a particular phone also depends on Android battery and memory management.
- No public Virtual Master control API has been established. This app does not control the VM internals or read private VM data.

## Build

Open the android-companion folder in Android Studio and let Gradle sync. Build the app debug APK from the Build menu.

Requirements: Android Studio, Android SDK 35, JDK 17.
