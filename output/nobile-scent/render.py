import subprocess, sys

W = "/tmp/claude-0/s/247324973387/scratchpad/work"
OUT = "/home/user/social-media-agent/output/nobile-scent"
VO_DELAY = 0.5

def dur(p):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())

# caption segments: (start, end, text) relative to VO start
CLIPS = {
    1: dict(name="01-niche-shelves", grade="normal", caps=[
        (0.0, 1.9, "Welcome to Nobile Scent"),
        (2.0, 5.1, "Al Khobar's home of\\Ntrue niche perfumery"),
        (5.2, 8.4, "Shelf after shelf of\\Nrare fragrances"),
    ]),
    2: dict(name="02-store-walkthrough", grade="normal", caps=[
        (0.0, 2.6, "Step inside Nobile Scent\\Nin Khobar"),
        (2.7, 6.7, "where the world's finest niche houses\\Ncome together under one roof"),
        (6.9, 9.1, "Come find your\\Nsignature scent"),
    ]),
    3: dict(name="03-so-many-brands", grade="normal", caps=[
        (0.0, 2.05, "So many great brands."),
        (2.1, 4.45, "One unforgettable place."),
    ]),
    4: dict(name="04-xerjoff-and-more", grade="normal", caps=[
        (0.0, 2.6, "From the jewel-like\\Nbottles of Xerjoff"),
        (2.6, 5.4, "to Francesca Bianchi\\Nand Parfum Prissana"),
        (5.5, 9.2, "Nobile Scent brings you brands\\Nyou won't find just anywhere"),
        (9.4, 11.0, "Come try them in person"),
    ]),
    5: dict(name="05-hidden-gems", grade="dark", square=True, caps=[
        (0.0, 2.7, "Hidden gems like\\NStrangers Parfumerie"),
        (2.7, 5.45, "are waiting for you at\\NNobile Scent, Khobar"),
        (5.6, 8.4, "A must-visit for\\Nevery perfume lover"),
    ]),
}

def ts(t):
    t = max(t, 0)
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def make_ass(path, caps, total):
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Brand,Caladea,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,14,0,1,0,4,8,40,40,170,1
Style: Tag,Inter Medium,40,&H0090D4F0,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,8,0,1,0,3,8,40,40,285,1
Style: Cap,Inter SemiBold,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,3,2,2,70,70,470,1
Style: End,Caladea,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,1,0,0,100,100,4,0,1,0,4,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    band = "Dialogue: 0,{a},{b},Tag,,0,0,0,,{{\\an7\\pos(0,0)\\bord0\\shad0\\1c&H000000&\\1a&H{al}&\\blur60\\p1}}m 0 {y0} l 1080 {y0} l 1080 {y1} l 0 {y1}{{\\p0}}"
    ev.append(band.format(a=ts(0), b=ts(total), al="70", y0=-80, y1=400))
    ev.append(band.format(a=ts(0), b=ts(total), al="88", y0=1150, y1=1560))
    ev.append(f"Dialogue: 0,{ts(0.2)},{ts(total)},Brand,,0,0,0,,{{\\fad(600,0)}}NOBILE SCENT")
    ev.append(f"Dialogue: 0,{ts(0.6)},{ts(total)},Tag,,0,0,0,,{{\\fad(600,0)}}NICHE PERFUMERY  ·  AL KHOBAR")
    for s, e, txt in caps:
        ev.append(f"Dialogue: 1,{ts(s + VO_DELAY)},{ts(e + VO_DELAY)},Cap,,0,0,0,,{{\\fad(150,150)}}{txt}")
    ev.append(f"Dialogue: 2,{ts(total - 1.6)},{ts(total)},End,,0,0,0,,{{\\fad(400,0)\\pos(540,1260)}}Visit us in Al Khobar")
    with open(path, "w") as f:
        f.write(head + "\n".join(ev) + "\n")

def render(i):
    c = CLIPS[i]
    src = f"{W}/in{i}.mp4"
    vdur = dur(src)
    vo = f"{W}/vo{i}.mp3"
    vodur = dur(vo)
    total = max(vdur, VO_DELAY + vodur + 1.0)
    factor = total / vdur
    total = vdur * factor
    ass = f"{W}/cap{i}.ass"
    make_ass(ass, c["caps"], total)

    stab = f"vidstabtransform=input={W}/t{i}.trf:smoothing=30:optzoom=1:interpol=bicubic"
    if c["grade"] == "dark":
        grade = ("hqdn3d=4:3:6:4,eq=brightness=0.05:contrast=1.12:gamma=1.45:saturation=1.12,"
                 "colorbalance=rm=0.04:gm=0.01:bm=-0.04:rh=0.03:bh=-0.02")
    else:
        grade = ("hqdn3d=2:1.5:4:3,eq=contrast=1.07:gamma=1.03:saturation=1.18,"
                 "colorbalance=rm=0.03:bm=-0.03:rh=0.02:bh=-0.02")
    sharpen = "unsharp=5:5:0.6:5:5:0.0"
    timing = f"setpts={factor:.5f}*PTS,fps=30"
    fade = f"fade=t=in:st=0:d=0.4,fade=t=out:st={total - 0.6:.3f}:d=0.6"
    subs = f"subtitles={ass}:fontsdir=/usr/share/fonts/truetype"

    if c.get("square"):
        vf = (f"[0:v]{stab},{timing},{grade},split[a][b];"
              f"[a]scale=1920:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.12[bg];"
              f"[b]scale=1080:1080,{sharpen}[fg];"
              f"[bg][fg]overlay=0:(H-h)/2-40,vignette=PI/5,{subs},{fade},format=yuv420p[v]")
    else:
        vf = (f"[0:v]{stab},{timing},{grade},scale=1080:1920:flags=lanczos,{sharpen},"
              f"vignette=PI/5,{subs},{fade},format=yuv420p[v]")

    atempo = ""  # original ambience just gets stretched by padding; keep it at natural speed
    af = (f"[0:a]highpass=f=120,lowpass=f=9000,volume=0.10,apad,atrim=0:{total:.3f}[amb];"
          f"[1:a]highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,"
          f"adelay={int(VO_DELAY*1000)}|{int(VO_DELAY*1000)},apad,atrim=0:{total:.3f}[vo];"
          f"[amb][vo]amix=inputs=2:duration=first:normalize=0,"
          f"loudnorm=I=-14:TP=-1.5:LRA=9,afade=t=in:st=0:d=0.3,"
          f"afade=t=out:st={total - 0.7:.3f}:d=0.7,aresample=48000[a]")

    out = f"{OUT}/{c['name']}.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", src, "-i", vo,
           "-filter_complex", vf + ";" + af, "-map", "[v]", "-map", "[a]",
           "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
           "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(f"{out}: {total:.2f}s (slow factor {factor:.2f})")

if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    for a in sys.argv[1:] or CLIPS:
        render(int(a))
