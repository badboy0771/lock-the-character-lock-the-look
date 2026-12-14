import os

LINES = [
    "NIA(9): round face, copper bob+teal bow, freckles, amber eyes, mustard coat/red boots, 4-head body. Paste always.",
    "1 SHEET: front/side/back, 6 expressions, 4 poses, hands/props, plain bg; freeze front/3-4/full=REF, approve first.",
    "2 SHOT:[REF+identity][action/emotion][place/time][wide/med/close,lens,move][key light] flat2D. NEG:extra fingers, face/hair/outfit change, text, morph, blur.",
    "3 LOCK: fixed seed, char-ref/LoRA/adapter .7-.85, same wardrobe/props/bg per scene; img2vid 3-5s; cut on action, match eyeline, last frame=next first.",
    "4 VOICE:1 profile(age/pitch/accent/pace)+30s sample, same TTS/seed; dialogue 1st <=12 words/shot, mark pauses, lip-sync final audio, mouth shown; ambience -24dB, music -12dB under speech, SFX on hits.",
    "5 QC: REF-check face/hair/palette; deflicker/denoise, regen drift; upscale2x post-edit, 24->48fps smooth only; 1920x1080 H.264 CRF18 -14LUFS.",
    "FIX drift:ref+/motion-; swap:restate,redo still; lips:shorten/re-time; flicker:lock seed/bg; muddy:1 action/shot.",
]
TEXT = "\n".join(LINES)
assert 1 <= len(TEXT) <= 1000, len(TEXT)
def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
