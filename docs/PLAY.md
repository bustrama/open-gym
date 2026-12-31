# The Google Play build

A second Android build of the same app, for the fork's own Google Play page. The sideloaded APK
(`android-apk.yml`, [MOBILE.md](MOBILE.md)) is not changed by any of this.

| | Sideloaded APK | Google Play |
|---|---|---|
| Package name | `ch.duartesantos.opengym` | `com.bustrama.opengym` |
| Target Android | 35 | 36, which Play asks of new apps |
| Oldest Android | 6 (23) | 7 (24), for Play's automatic protection |
| Updates | from Settings, off GitHub releases | from Play only; no row in Settings, no permission to install |
| Exact alarms | granted at install | allowed by hand: phone settings → Alarms & reminders |
| Signed with | the fork's key | Google's key; the fork's key only proves who uploads |

The two are separate apps on a phone, each with its own data. To move: connect the new one to the
same server, or export a backup in the old one and import it in the new one.

## Build

Actions → **Google Play bundle** → Run workflow, then download the `.aab` from the run's page and
upload it in Play Console. By hand:

```sh
cd frontend && VITE_PLAY_STORE=1 npm run build:mobile
cd android && ./gradlew bundleRelease -PplayStore   # → app/build/outputs/bundle/release/app-release.aab, unsigned
```

Both switches go together: `VITE_PLAY_STORE` takes the updater out of Settings, `-PplayStore` sets
the package name, the target and the manifest (`android/app/src/play/AndroidManifest.xml`).

The privacy policy that Play links to is [PRIVACY.md](PRIVACY.md).
