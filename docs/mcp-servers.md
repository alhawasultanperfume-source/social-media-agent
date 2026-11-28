# MCP servers for reel reach and follows

`.mcp.json` in the project root sets up the servers below for Claude Code.
Claude Code asks you to approve them the first time you open the project.
Run `/mcp` inside Claude Code to see which are connected.

No keys are stored in `.mcp.json`. Servers that need a key read it from an
environment variable on your computer, so set those before starting Claude
Code (see [Setting keys](#setting-keys)). A server without its key still
starts; only the tools that need the key fail.

## The servers

| Server | What it is for | Cost | What you set up |
|---|---|---|---|
| `meta` | Your Instagram and Facebook insights: reach, views, skip rate, saves, follows per reel | Free (Meta's official API) | `META_ACCESS_TOKEN` |
| `video-analyzer` | Transcript, key frames and on-screen text of any reel, yours or a competitor's | Free, runs locally | Install `yt-dlp` |
| `commentkeyword` | "Comment GUIDE to get…" automations: sends a DM to everyone who comments a keyword | Free plan: 300 DMs a month, 3 keywords | Sign in once |
| `prepublish` | Scores a script's hook, structure and pacing before you record | Free, no account | Nothing |
| `bangermap` | Finds YouTube videos and Shorts that beat their channel's normal views (outliers) in your niche | Free, about 1,100 channel scans a day | `YOUTUBE_API_KEY` |
| `youtube` | Your own YouTube channel: analytics, impressions and click-through rate, comments, uploads | Free | Install `uv`, sign in once |
| `clipwise` | Viral TikTok videos by keyword and country | Free plan: 200 tokens a month | `CLIPWISE_API_KEY` |
| `transcriptfetch` | Transcripts of Instagram, TikTok and YouTube links | 50 free credits a month | `TRANSCRIPTFETCH_API_KEY` |
| `openshorts` | Cuts long videos into 9:16 reels with captions and face tracking | Free when you run it yourself | Docker and a free Gemini key |
| `playwright` | Lets Claude drive a browser | Free | Nothing |

### meta

1. Your Instagram account must be a Business or Creator account linked to a
   Facebook Page (you can switch for free in the Instagram app's settings).
2. In the [Graph API Explorer](https://developers.facebook.com/tools/explorer),
   generate a token with `instagram_basic`, `instagram_manage_insights` and
   `pages_read_engagement`.
3. Short-lived tokens expire within hours. Exchange it for a long-lived one
   (about 60 days); the
   [server's README](https://github.com/oliverames/meta-mcp-server#configuration)
   shows the request.
4. Set it as `META_ACCESS_TOKEN`.

### video-analyzer

Needs Node.js 22.12 or newer and `yt-dlp` (`pip install yt-dlp`) to read
Instagram, TikTok and YouTube links. Instagram usually also needs your browser's
cookies: set `YTDLP_COOKIES_FROM_BROWSER=chrome` (or `firefox`, `safari`).

### commentkeyword

1. Create a free account at [commentkeyword.com](https://commentkeyword.com)
   and connect your Instagram professional account there.
2. In Claude Code, run `/mcp`, pick `commentkeyword` and sign in. No token is
   needed.

Each keyword is a public promise ("comment GUIDE"), so make sure the DM
delivers what the reel says it will.

### bangermap

Get a free YouTube Data API key: in the
[Google Cloud console](https://console.cloud.google.com/apis/library/youtube.googleapis.com),
enable "YouTube Data API v3", then create an API key under Credentials. No
billing details are needed. Set it as `YOUTUBE_API_KEY`.

### youtube

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Run `uvx --from youtube-kit@0.8.0 ytk auth guide` and follow it. The first
   time takes about 5 minutes: a one-time Google Cloud setup, then a Google
   sign-in (`ytk auth login`).

### clipwise and transcriptfetch

Create free accounts at [tryclipwise.com](https://tryclipwise.com) and
[transcriptfetch.com](https://transcriptfetch.com), create an API key in each
dashboard, and set `CLIPWISE_API_KEY` and `TRANSCRIPTFETCH_API_KEY`. Both
plans have small monthly limits, so use them for research, not bulk jobs.

### openshorts

This one runs on your computer in Docker, and `.mcp.json` connects to it at
`http://localhost:8000/mcp`. Until it is running, `/mcp` shows it as failed;
that is expected.

```bash
git clone https://github.com/mutonby/openshorts.git
cd openshorts
docker compose up --build -d
```

Then open http://localhost:5175, go to Settings and add a free
[Gemini key](https://aistudio.google.com/app/apikey). That is all clipping
needs. ElevenLabs (voiceover), fal.ai (AI actors, paid per use) and
Upload-Post (direct posting) are optional.

## Setting keys

Claude Code reads the keys from the environment it starts in.

macOS and Linux: add lines like these to `~/.zshrc` or `~/.bashrc`, then open
a new terminal:

```bash
export META_ACCESS_TOKEN="..."
export YOUTUBE_API_KEY="..."
export CLIPWISE_API_KEY="..."
export TRANSCRIPTFETCH_API_KEY="..."
```

Windows (PowerShell), then open a new terminal:

```powershell
setx META_ACCESS_TOKEN "..."
setx YOUTUBE_API_KEY "..."
```

Never put keys in `.mcp.json` or commit them.

## Cloud sessions

In a Claude Code cloud session, the environment's network rules decide which
sites these servers can reach. Facebook, Instagram, YouTube, TikTok and the
hosted servers (`commentkeyword`, `prepublish`) are blocked by default, and
`openshorts` only exists on your own computer. Use these servers in Claude Code
on your computer, or allow the needed sites in the cloud environment's
network settings.

## A weekly routine that uses them

1. **Find what earns follows.** Ask Claude to pull the last 30 days of reels
   from `meta` and rank them by follows and saves per 1,000 views, not by
   views.
2. **Study what works in your niche.** Use `bangermap` (YouTube Shorts) and
   `clipwise` (TikTok) to find outliers, then `video-analyzer` or
   `transcriptfetch` to break down their first three seconds.
3. **Check hooks before filming.** Run each script through `prepublish`.
4. **Cut and caption.** Turn long recordings into reels with `openshorts`.
5. **Convert viewers.** End reels with a "comment KEYWORD" call to action and
   set it up in `commentkeyword`, so commenters get the promised DM.
