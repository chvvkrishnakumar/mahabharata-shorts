# Mahabharata Shorts

The Daily Mahabharata workflow starts Shorts at 7 AM, 10 AM, 1 PM, 2:15 PM and 3:30 PM India time. Each run selects the next pending episode in Mahabharata.txt. At 4:45 PM IST a separate run processes one batch of five uploaded Shorts. Incomplete batches stay queued. Rendering, runner delays and YouTube processing affect the actual public time. The scheduled compilation skips upload if rendering finishes at or after 6 PM IST. Scheduled Shorts and landscape compilations request public visibility. Manual runs default to a dry run and allow a visibility override. When five Shorts are ready, the runner renders their landscape versions and combines them with timestamps in the YouTube description.

[Browse the 175 episodes by story and compilation](EPISODES.md)

## Add an episode

Append a numbered section to Mahabharata.txt and push it to main. Keep previously uploaded sections in place so the landscape renderer can reuse them. Use the existing episode as a guide for supported speakers and scenes.

```text
## **Episode 176: A Promise by the River**

Narrator | river | What could make a king break his promise?

Shantanu | shantanu+ganga | Tell me why.
```

Use a unique episode number, one spoken line per row and a blank line between rows. The workflow reads supplied stories. It does not write new episodes.

## Test a render

Open Actions → Daily Mahabharata → Run workflow on main. Leave dry_run checked. Select compile_now to try a landscape compilation before five Shorts are available. Check the logs for the filenames and chapter times. A dry run skips YouTube and leaves the upload history unchanged.

## Connect a channel

1. Enable YouTube Data API v3 in Google Cloud. Configure Google Auth Platform and add the channel owner as a test user if the app is in testing.
2. Create a Desktop app OAuth client. Save the download privately as client_secret.json in this folder.
3. In a local Python virtual environment run the following commands and select the intended Google account and YouTube channel.

```sh
python -m pip install -r requirements-youtube.txt
python automate.py --auth-only
gh secret set YOUTUBE_TOKEN_JSON < token.json
```

Keep both JSON files out of Git. Setting the token enables scheduled uploads. Without it, scheduled runs skip rendering. VOICE_MODEL_URL points to the voice archive on the voice-v1 release. The workflow verifies its SHA-256 digest before extraction.

## Upload history

Only automation_state.json is committed by the workflow. This public history includes video IDs. Keep it intact to prevent duplicate uploads. Generated media stays on the temporary macOS runner.

## Scheduled Instagram Reels

Only scheduled main runs with both INSTAGRAM_ACCESS_TOKEN and INSTAGRAM_USERNAME configured as repository secrets can post a public Reel. The token must be for Instagram Login with profile and content publishing permissions. Renew it before it expires. Manual runs and dry runs never post to Instagram.

The workflow checks the username and uses the next pending Instagram episode. If YouTube rendered the same portrait during the run, it reuses that file. Otherwise it renders a fresh portrait. Landscape compilations stay on YouTube. Instagram gets its own caption and hashtags.

The reels-transfer prerelease briefly hosts the public MP4 so Meta can fetch it. The workflow tries to delete that asset before publishing. Check for leftover assets if a job is interrupted. Check Instagram before clearing any uncertain pending_reel entry. Upload history in automation_state.json is public. Never commit access tokens.
