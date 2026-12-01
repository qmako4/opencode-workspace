# Private Reel Studio
Phone-friendly video upload inbox for an OpenCode Codespace. No AI key is required to upload. All footage, job metadata, and exports stay in ignored `projects/reel-edit/jobs/`. Do not make this repository path public or force-add it to Git.

From the workspace root:
```sh
bash reel-portal/start.sh
python3 reel-portal/server.py --password
```
Set forwarded port 8787 to **Private** in the Codespaces Ports panel and open its HTTPS URL on your phone using the same GitHub account. Enter the generated studio password (stored only in your home directory). Upload raw footage and optional reference clips. Keep the tab open until the uploads complete.

Use **Stage in OpenCode** to queue an edit prompt without starting inference (requires a compatible OpenCode v2 service and its local API). In the OpenCode app, resume the newly created Reel session, explicitly choose your free model or Smart agent and approve any paid calls. If the API is unavailable, use **Copy edit prompt** and paste it into the cloud OpenCode app. The prompt includes the path to the uploaded files, the reel skill, Gemini analysis, Whisper transcription, Remotion/FFmpeg editing and export location. The portal does not itself install or run these AI tools. Check their availability and Gemini quota in your OpenCode session; do not authorize paid models or Gemini media transfer without consent.

The job card shows files written into its output folder: final.mp4, timeline.fcpxml, editable-project.zip, notes.txt. Review and download them from the portal. Codespace sleep suspends the portal; reopen the Codespace and start it again. Video files persist until the Codespace is deleted. Download finished assets before deletion. Keep enough disk space for rendering, and never make the port public.

## Optional automated reference analysis
Run `bash reel-portal/prepare-analysis.sh` once in the Codespace. Set a Codespaces secret named `GEMINI_API_KEY` and a `REEL_GEMINI_MODEL` secret with the exact accessible video-capable Gemini model ID, then restart the Codespace/portal. The portal offers **Analyze with Gemini** for completed uploads. It requires explicit approval because transmitting media to Google may incur API charges depending on your Google project's billing. Do not approve if you only want free use and cannot verify your free tier. It uploads each clip to Gemini, waits for processing, saves timestamped notes, attempts to delete the temporary Google Files API copy, and transcribes raw speech locally with Whisper. It never falls back to another model or sends a paid request without the user's approval. The edit prompt reuses this analysis when complete. First local transcription may download the Whisper model. If quota is exhausted the worker stops and preserves completed analysis, allowing a later retry. Reference-only copyright assets must not be included in the output. 
