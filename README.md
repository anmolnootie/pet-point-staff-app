# The Pet Point – Staff App (installable)

This is the app your staff install on their phones. It opens like a normal app with the Pet Point icon. No Google page is shown. The data stays in your Google Sheets; Google Apps Script only works quietly behind the app.

## Put it online (one time, about 10 minutes)
1. **Apps Script**: open the project > Deploy > New deployment > type *Web app* > Execute as **Me** > Who has access **Anyone** > Deploy. Copy the address that ends with `/exec`.
2. **GitHub**: create a new repository (for example `pet-point-staff-app`). It must be **public** for free hosting. It holds no passwords; staff data is protected by each person's login.
3. Put all the files of this folder in the repository (keep the folders, including the hidden `.github` folder).
4. Open `static/config.js` on GitHub, press the pencil, replace `PASTE-YOUR-APPS-SCRIPT-WEB-APP-URL-HERE` with the address from step 1, and commit.
5. Repository **Settings > Pages > Source: GitHub Actions**. Wait about a minute: the tab **Actions** shows a green tick, and Settings > Pages shows your app address (`https://YOURNAME.github.io/pet-point-staff-app/`).
6. In your Google Sheet menu **Staff App > 8. Set app address**, paste that address. The old Google link then forwards staff to the app.

## Staff install it
- **Android (Chrome)**: open the address > menu (three dots) > *Install app*.
- **iPhone (Safari)**: open the address > Share button > *Add to Home Screen*.
- **Computer (Chrome)**: open the address > the install icon at the right end of the address bar.

## Changing the app later (it updates by itself)
- **Screens and features in the app**: edit `app/Index.html` on GitHub (or upload the new file) and commit. In about a minute it is live. Staff see a bar "A new version of the app is ready – Update" next time they open it.
- **Back end (Code.gs, Desks.gs …)**: paste into Apps Script, then Deploy > Manage deployments > pencil > Version: New version > Deploy. The address does not change.
- A new feature usually needs both. Do the back end first, then the screens.

## What is in this folder
| Path | What it is |
|---|---|
| `app/Index.html` | All the app screens. The only file you edit to change the app. |
| `static/config.js` | The Apps Script address. |
| `static/` (rest) | Icons, install settings, offline helper. |
| `tools/build_pwa.py` | Turns `app/Index.html` into the installable app. GitHub runs it for you. |
| `.github/workflows/deploy-app.yml` | The robot that publishes the app on every change. |
| `optional/` | Automatic back-end updates (later, not tested yet). |
