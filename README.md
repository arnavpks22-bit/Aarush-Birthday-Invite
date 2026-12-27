# Aarush's invitation — complete final project

One self-contained, GitHub-ready Streamlit project, including the supplied birthday
video, four latest photos, user-supplied superhero images, original temporary
birthday music, all page code, settings, and tests. No previous patch is required.

## The invitation

- 5th birthday celebration: 1st January 2027, 7 PM onwards, Casario Main Club.
- Kids with moms only. Dress code: red and black.
- Animated envelope (~0.85s), four photo transitions (1.5s each), then the supplied
  41.5-second landscape video, and automatic reveal of the invitation when the
  video ends. Background music pauses during the video and resumes afterwards.
- Guests can skip ahead or replay the opening. Returning visitors go straight to the card.
- Compact mobile-friendly superhero invitation with the first photo in a circular portrait.
- Anonymous, one-tap Yes/No RSVP. No names, contact details, decline reasons or Google
  Sheets/Supabase connection. A response from the same browser replaces its previous vote.

## Run on your computer

Extract this ZIP into a folder, then open that folder in VS Code. In its terminal:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

If Windows uses the Python launcher, substitute `py` for `python`. Streamlit opens
the local invitation. Use the normal page for invitations.

## Update your existing GitHub-connected VS Code project

The archive contains the complete project, not a patch. Copy the extracted files
into the folder that already contains your project's app.py and .git. Replace matching
source files and merge subfolders. Keep the existing .git folder, any private local
data, and secrets.toml (if you already have one). No external service secrets are
required. Old Google Sheets/Supabase scripts, if present in the previous repository,
are no longer used. You may leave them in place or remove obsolete scripts yourself.

From the VS Code terminal in that Git repository:

```powershell
git status
git add app.py rsvp_store.py export_rsvps.py requirements.txt README.md .gitignore .streamlit/config.toml .streamlit/secrets.example.toml invite tests
git commit -m "Complete Aarush birthday invitation"
git push
```

Your existing Streamlit deployment should rebuild automatically. For a brand-new
Streamlit deployment, select the repository, branch and app.py as the main file.

## View RSVP totals

Append `?results=1` to the normal invitation URL, in a separate tab:

```
https://your-invitation.streamlit.app/?results=1
```

The Streamlit results page displays Yes, No and Total responses, a refresh button,
and a CSV counts download. No spreadsheet or separate connection is needed.
The default page contains aggregate counts only; anyone knowing this results URL
can view the counts. To password-protect the page, optionally set the private
`RSVP_RESULTS_PASSWORD` secret. See the example secrets file. Never commit real secrets.

Counts are saved locally on the Streamlit server in `data/anonymous_rsvp.sqlite3`,
using just a hashed random browser ID and its current yes/no choice. This avoids
ordinary duplicate votes on the same browser; different devices or cleared browser
data can vote separately. Old named/Google Sheets records are not imported, and
a fresh project starts at zero.

**Important:** Streamlit Community Cloud does not guarantee persistence of local
files. A reboot/redeployment may reset the count; download the CSV regularly.
For guaranteed durable cloud storage, a remote data store would be required, which
this version intentionally does not use. Local copies of the database are excluded
from Git. The dashboard's CSV is a snapshot of totals, not a database backup.

## Edit the video, timings and event details

- `invite/assets/birthday-video.mp4` is your 41.5-second uploaded video, re-encoded
  at 720p with its original content/audio for quicker download (full duration retained).
  To change it later, replace the MP4 or edit `videoSrc` in `invite/media-config.js`.
  Playback duration is detected automatically.
- `photoHoldMs` in `invite/media-config.js` controls each photo's time.
- `EVENT` at the top of app.py controls party date, time, venue, guest and dress-code text.
- `invite/assets/birthday.mp3` is the original temporary music.

## Tests

```powershell
python -m unittest discover -s tests -v
```

The optional browser smoke test requires Playwright and Chromium and a **fresh,
local test server/database**, not the real deployed party site. It creates test votes.
With the local app running, set INVITE_URL to the local address (defaults to
http://127.0.0.1:8505) and run `python tests/browser_smoke.py`.
CHROMIUM_PATH may be configured if using a system Chromium executable.
The optional `python tests/media_smoke.py` checks the photo sequence and video end event
without casting a vote.

## Privacy and assets

The child's photos/video and user-supplied character images are web assets, readable
by visitors who can access your invitation. Obtain family permission before sharing
and use private/restricted sharing when possible. Keep your response data and real
secrets out of Git. The accompanying font license files cover the open-source typefaces.
