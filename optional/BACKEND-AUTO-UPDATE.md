# Optional: update the Google back end from GitHub too (not tested yet)

The app screens update by themselves when you change `app/Index.html`. The Google Apps Script back end (Code.gs, Desks.gs and the other .gs files) is separate.

**Normal way (works today, 2 minutes):** paste the changed .gs file into the Apps Script project, then
Deploy > Manage deployments > pencil icon > Version: **New version** > Deploy. The web app address stays the same, so phones keep working.

**Later, if you want it fully automatic:** keep the .gs files in a **private** repo folder called `backend/` and use `deploy-backend.yml` here. It needs three GitHub secrets that only you can add (Settings > Secrets and variables > Actions):
- `CLASP_CREDENTIALS` – the contents of the file `~/.clasprc.json` created by `clasp login` on your computer
- `SCRIPT_ID` – Apps Script > Project settings > Script ID
- `DEPLOYMENT_ID` – Deploy > Manage deployments > the deployment ID

Do not paste these into any chat. Type them only into the GitHub secrets page. Ask Claude to help you set this up once the app is running, so it can be tested with you.
