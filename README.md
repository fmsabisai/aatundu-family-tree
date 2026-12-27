# Aatundu Family Tree

The Aatundu family tree and family network: the zebra family. Every relative is a zebra with their own stripes, in a herd that grows upward from the oldest known ancestor under a Namibian sunset. The app also has member profiles and skills, chat, events and volunteering. It runs on Firebase and installs on Android, iPhone, iPad and computers.

- **Open the app:** https://aatundu-family-tree.web.app
- **Guides & Android app (download page):** https://aatundu-family-tree.web.app/guide/
- GitHub Pages mirror: https://fmsabisai.github.io/aatundu-family-tree/

## Downloads

| What | File |
|---|---|
| 📱 **Android app (APK)** | [aatundu-family-tree.apk](https://fmsabisai.github.io/aatundu-family-tree/downloads/aatundu-family-tree.apk) |
| 🎬 **Video adverts for WhatsApp** (3 films) | [Watch and download](https://fmsabisai.github.io/aatundu-family-tree/guide/videos.html) |
| Quick start (PDF) | [01-Quick-Start.pdf](docs/guide/01-Quick-Start.pdf) |
| Complete user guide (PDF) | [02-Complete-User-Guide.pdf](docs/guide/02-Complete-User-Guide.pdf) |
| Sign in without Google (PDF) | [03-Sign-in-without-Google.pdf](docs/guide/03-Sign-in-without-Google.pdf) |
| Helping relatives (PDF) | [04-Helping-Relatives.pdf](docs/guide/04-Helping-Relatives.pdf) |
| Installing the app (PDF) | [05-Installing-the-App.pdf](docs/guide/05-Installing-the-App.pdf) |
| Admin and Onkungulu Yezimo (PDF) | [06-Admin-and-Onkungulu-Yezimo.pdf](docs/guide/06-Admin-and-Onkungulu-Yezimo.pdf) |
| WhatsApp messages | [whatsapp.html](https://aatundu-family-tree.web.app/guide/whatsapp.html) · [.md](docs/guide/WhatsApp-messages.md) · [.txt](docs/guide/WhatsApp-messages.txt) |
| Picture cards | [card 1](docs/guide/card-1-what-is-aatundu.png) · [card 2](docs/guide/card-2-family-helping-family.png) · [card 3](docs/guide/card-3-how-to-join.png) |
| QR codes | [QR card](docs/guide/aatundu-qr-card.png) · [app QR](docs/guide/aatundu-qr.png) · [Android QR](docs/guide/aatundu-android-qr.png) |

## Features

- **Family tree** drawn with D3: pan, pinch and zoom; tap a zebra to open that person and fold out their children; plus an Outline view.
- **Generations are not fixed.** The admin or an Onkungulu Yezimo can tap *Add an earlier generation* on the oldest person, and the new ancestor becomes the root. Every generation number below moves up by one.
- **Roles:**
  - The admin.
  - *Onkungulu Yezimo*, trusted family-knowledge keepers who may edit the whole tree. The admin can rename this role in **Admin → Settings**.
  - Helpers, who look after relatives without phones.
  - Verified members.
- **Sign-in:** with Google, or without Google ("device" sign-in that the admin approves).
- **Profiles:** skills, work and businesses, with People search and family statistics.
- **Community:** chat with online presence, family events with volunteer tasks and calendar invitations, family news to the admin, and an activity log.
- **Accessibility:** larger text, high contrast and reduced motion.

## Project layout

| Path | What |
|---|---|
| `docs/` | The web app (served by Firebase Hosting and GitHub Pages) |
| `docs/js/app.js` | The whole app |
| `docs/js/firebase-config.js` | Firebase web config and the photo gateway URL |
| `docs/css/app.css` | Zebra and sunset theme, and the splash animation |
| `docs/icons/` | Vector icons (`icon.svg`, `icon-maskable.svg`, `logo-mark.svg`) and PNG exports up to 2048 px |
| `firestore.rules` | Security rules |
| `apps-script/Code.gs` | Photo gateway (Google Apps Script to a private Drive folder) |
| `scripts/make_logo.py` | Draws the zebra logo and injects it into the splash |
| `scripts/render_icons.py` | Renders the PNG icons from the SVGs |
| `scripts/seed.js` | One-off import of `data.json` (not committed) |
| `guide/build.py` | Builds the PDFs, cards, QR codes, WhatsApp messages and the download page. Screenshots in `guide/img` use a made-up example family. |

## Deploying

```
firebase deploy --only hosting,firestore --project aatundu-family-tree
git push            # GitHub Pages serves /docs from main
```

The Android app is a Trusted Web Activity built with Bubblewrap; package `app.web.aatundu_family_tree.twa`. The signing key is kept outside this repository, and `docs/.well-known/assetlinks.json` holds its SHA-256 fingerprint. The APK is served from GitHub Pages, because Firebase Hosting on the free plan does not allow executables.

## Photos

Photos go through the Apps Script gateway into a private Google Drive folder. Until it is deployed and `PHOTO_API` is set in `docs/js/firebase-config.js`, the app shows "Photo storage is being connected by the admin".
