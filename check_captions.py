"""Read the caption Instagram shows publicly and compare it with the one we wrote.
Usage: python3 check_captions.py captions.md 21=REELCODE 25=REELCODE ...   (needs www.instagram.com allowed)"""
import html, re, subprocess, sys

def words(s):
    return re.findall(r"\w+", html.unescape(re.sub(r"<[^>]+>", " ", s)).lower())

def verdict(page, want):
    if "EmbeddedMedia" not in page:
        return "REMOVED" if re.search(r"may be broken|EmbedBroken|removed", page) else "UNKNOWN"
    m = re.search(r'class="Caption"(.*?)(?:class="CaptionComments"|class="Footer"|</body>)', page, re.S)
    got = " ".join(words(m[1])) if m else ""
    return "OK" if " ".join(words(want)) in got else "CAPTION MISSING OR CUT"

if __name__ == "__main__":
    caps = {t[:2]: t.split("\n", 1)[1] for t in open(sys.argv[1]).read().split("\n## ")[1:]}
    bad = 0
    for arg in sys.argv[2:]:
        ep, code = arg.split("=")
        page = subprocess.run(["curl", "-sSL", "-m", "25", "-A", "Mozilla/5.0",
            f"https://www.instagram.com/reel/{code}/embed/captioned/"], capture_output=True, text=True).stdout
        v = verdict(page, caps[ep]); bad += v != "OK"
        print(ep, code, v)
    sys.exit(bool(bad))
