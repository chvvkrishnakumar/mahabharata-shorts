# Mahabharata Shorts

Numbered chapters use Telugu narration and character voices with English captions. The Telugu edition starts at Chapter 1 on December 22, 2026 at 7 AM IST. The previous English cinematic uploads are preserved under `english_cinematic` in automation_state.json. Their visibility must be managed in YouTube Studio.

The release clock requests a check every 15 minutes. GitHub may run these checks late. Once the first release is within 24 hours the uploader prepares all five launch-day Shorts. After launch it checks the next 24 hours of YouTube releases. The Ubuntu job uploads videos privately with YouTube's publishAt setting. Shorts use 7 AM, 10 AM, 1 PM, 2:15 PM and 3:30 PM IST. Starting at Episode 7, automatic YouTube Shorts combine two consecutive chapters in one video, with one opening and a preview of the next chapter. A lone remaining chapter can publish on its own. Explicit episode selections still render a single chapter. A compilation can release at 4:45 PM IST after five distinct Shorts in the batch, including both chapters of each pair. The scheduler skips slots less than ten minutes away. It records the requested release time and YouTube confirmation in automation_state.json. If YouTube does not confirm a time, check the saved video ID in YouTube Studio before resuming. YouTube handles queued releases even if GitHub misses a check. GitHub still needs to run to prepare new videos. New manual runs publish publicly by default. Check dry_run for a preview.

[Browse the 175 episodes by story and compilation](EPISODES.md)

## Add an episode

Keep the English captions and shot cues in Mahabharata.txt. Add one Telugu line per cue in telugu.json. Each chapter's source field holds the SHA-256 of the trimmed English dialogue joined with line feeds and no final newline. Changing the source requires checking the translation and updating this field. Update spoken.txt, bhaagalu.txt, title_audio, topics.json and the shot directions for new chapters. Run `python -m unittest test_telugu` before pushing to main. Keep previously uploaded sections in place so the landscape renderer can reuse them. Use the existing episode as a guide for supported speakers and scenes.

```text
## **Episode 176: A Promise by the River**

Narrator | river | What could make a king break his promise?

Shantanu | shantanu+ganga | Tell me why.
```

Use a unique episode number, one spoken line per row and a blank line between rows. The workflow reads supplied stories. It does not write new episodes.

## Test a render

Open Actions → Daily Mahabharata → Run workflow on main. Check dry_run. Select compile_now to try a landscape compilation before five Shorts are available. Check the logs for the filenames and chapter times. A dry run skips YouTube and leaves the upload history unchanged.

## Connect a channel

1. Enable YouTube Data API v3 in Google Cloud. Configure Google Auth Platform and add the channel owner as a test user if the app is in testing.
2. Create a Desktop app OAuth client. Save the download privately as client_secret.json in this folder.
3. In a local Python virtual environment run the following commands and select the intended Google account and YouTube channel.

```sh
python -m pip install -r requirements-youtube.txt
python automate.py --auth-only
gh secret set YOUTUBE_TOKEN_JSON < token.json
```

Keep both JSON files out of Git. Setting the token enables scheduled uploads. Without it, scheduled runs skip rendering. The series uses the Hima Telugu ONNX model. On Python 3.14 install `python -m pip install -r .engine/requirements.txt imageio-ffmpeg` and run `python .engine/get_telugu.py`. The installer checks files against .engine/voice-files.json. The legacy English engine is used only for unnumbered standalone stories. The first ten chapters have hand-written Telugu adaptations. Later chapters use local IndicTrans2 translations with selected edits and may need additional review.

## Upload history

Only automation_state.json is committed by the workflow. This public history includes video IDs. Keep it intact to prevent duplicate uploads. Generated media stays on the temporary Ubuntu runner.

## Scheduled Instagram Reels

Only scheduled main runs with both INSTAGRAM_ACCESS_TOKEN and INSTAGRAM_USERNAME configured as repository secrets can post a public Reel. The token must be for Instagram Login with profile and content publishing permissions. Renew it before it expires. Manual runs and dry runs never post to Instagram.

The workflow checks the username and uses the next pending Instagram episode. If YouTube rendered the same portrait during the run, it reuses that file. Otherwise it renders a fresh portrait. Landscape compilations stay on YouTube. Instagram gets its own caption and hashtags.

The reels-transfer prerelease briefly hosts the public MP4 so Meta can fetch it. The workflow tries to delete that asset before publishing. Check for leftover assets if a job is interrupted. Check Instagram before clearing any uncertain pending_reel entry. Upload history in automation_state.json is public. Never commit access tokens.

## Cinematic renderer

The scheduled Shorts, individual chapters, Reels and landscape compilations share the same renderer. Run a local preview with the installed voice archive and renderer dependencies.

```sh
python daily.py --episode 31 --pair
python daily.py --episode 25 --landscape
python -m unittest test_cinema test_publish_schedule
```

The optional `--classic` flag selects the original visual treatment for a local comparison. It keeps the same narration and music. No upload is performed by daily.py.

All 175 chapters have line-by-line staging. The six original directed sequences live in `.engine/staging.py`. The other chapters use cue sheets in `.engine/direction/`. Each numbered row maps consecutive spoken lines to a location, cast, action and optional mood. For example, `R:ganga+shantanu:warn` stages Ganga warning Shantanu at the river. Shared blocking lives in motion.py and each arc has its own Python module for chapter-specific actions. A cue count mismatch stops the render. Review the cue order when editing dialogue. Generic staging remains available for standalone stories.

Run `python -m unittest test_motion` to render three small foreground samples of every shot in both formats in memory. This catches identical sampled sequences and frozen subjects without relying on text or scenery. It cannot measure perceived similarity or certify every video frame.

The original YouTube ledger lives under `original` and stays separate from new uploads and compilation batches. Instagram progress stays independent.

The renderer composites hand-coded animated figures, props and effects over original AI-generated background paintings. The two scenery sheets contain four settings each, with a separate underwater painting. The title illustrations for Chapters 25, 31 and 39 are more detailed than the moving stage figures. The production engine uses the same 24 fps timing, portrait and landscape dimensions and voice files in both modes.
