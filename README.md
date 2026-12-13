# IT Strikers - Android app

The app is the same dashboard (`www/index.html`) wrapped as an Android app with Capacitor.

## Get the APK (no Android Studio needed)
1. Create a new GitHub repo (or use a separate branch) and upload everything in this folder, keeping the structure.
2. Open the **Actions** tab -> **Build Android APK** -> **Run workflow**. (It also runs on every push to main.)
3. When it finishes (about 5-8 minutes), open the run and download **IT-Strikers-apk** under *Artifacts*. Unzip it to get `app-debug.apk`.
4. Send the APK to your phone, tap it and allow "Install unknown apps" when asked.

## Build on your own computer instead
Needs Node 20 and Android Studio (JDK 17):
`npm install`, `npx cap add android`, `python tools/set_icons.py`, `npx cap sync android`, `npx cap open android`, then Build -> Build APK.

## Install without an APK (PWA)
Copy the files inside `www/` to the root of your GitHub Pages repo. Open the page in Chrome on Android -> menu -> **Install app**.

## Notes
- Matches are saved on the phone. To share the same matches between phones, set `FIREBASE_URL` near the top of the script in `www/index.html`.
- This is a debug APK for your team. A Play Store release needs a signed release build.
