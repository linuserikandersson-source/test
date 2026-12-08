#!/usr/bin/env python3
"""Morgonbriefens hämtare. Gör allt tungt arbete så att modellen bara läser en kort sammanställning.

  python3 morgon.py oversikt [--fran "YYYY-MM-DD HH:MM"]   väder, kandidater, Morgonkollen, status
  python3 morgon.py las ID [ID ...]                        brödtext för valda kandidater (t.ex. S2 I4 B7)
"""
import html, json, re, sys, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Stockholm")
NU = datetime.now(TZ)
CACHE = "/tmp/morgon_kandidater.json"
LAT, LON = 55.47, 13.02  # Vellinge
UA = {"User-Agent": "Mozilla/5.0 (morgonbrief)"}
FLODEN = [("S", "Lokalt Skåne", "https://www.svt.se/nyheter/lokalt/skane/rss.xml"),
          ("I", "Inrikes", "https://www.svt.se/nyheter/inrikes/rss.xml"),
          ("U", "Utrikes", "https://www.svt.se/nyheter/utrikes/rss.xml"),
          ("E", "SVT Ekonomi", "https://www.svt.se/nyheter/ekonomi/rss.xml")]
MAX_PER_FLODE = 15
status = []


def hamta(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def tid(dt):
    return dt.astimezone(TZ).strftime("%d/%m %H:%M")


def kort(s, n):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"


def fonster_start(arg):
    if arg:
        return datetime.strptime(arg, "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
    idag = NU.replace(hour=0, minute=0, second=0, microsecond=0)
    return idag - timedelta(hours=12) if NU.hour < 11 else idag


# ---------- Väder ----------
def vader():
    url = (f"https://opendata-download-metfcst.smhi.se/api/category/snow1g/version/1/"
           f"geotype/point/lon/{LON}/lat/{LAT}/data.json")
    try:
        d = json.loads(hamta(url))
    except Exception as e:
        status.append(f"SMHI prognos: FEL ({e})")
        return ["VÄDER: kunde inte hämtas"]
    skapad = datetime.fromisoformat(d["createdTime"].replace("Z", "+00:00"))
    slut = NU.replace(hour=23, minute=59)
    rader = []
    for t in d["timeSeries"]:
        dt = datetime.fromisoformat(t["time"].replace("Z", "+00:00")).astimezone(TZ)
        if NU - timedelta(minutes=30) <= dt <= slut:
            rader.append((dt, t["data"]))
    alder = (NU - skapad).total_seconds() / 3600
    status.append(f"SMHI prognos: ok, gjord {tid(skapad)} ({alder:.0f} h sedan)")
    if not rader:
        return ["VÄDER: inga timmar kvar idag"]
    g = lambda k: [x.get(k) for _, x in rader if x.get(k) is not None]
    ut = [f"VÄDER Vellinge, {rader[0][0]:%H}–{rader[-1][0]:%H} (prognos gjord {tid(skapad)}):",
          f"  temp {min(g('air_temperature')):.0f} till {max(g('air_temperature')):.0f} °C | "
          f"medelvind {min(g('wind_speed')):.0f}–{max(g('wind_speed')):.0f} m/s, byar max "
          f"{max(g('wind_speed_of_gust')):.0f} | nederbörd totalt {sum(g('precipitation_amount_mean')):.1f} mm | "
          f"lägsta sikt {min(g('visibility_in_air')):.1f} km | fryst andel nederbörd max "
          f"{max(g('probability_of_frozen_precipitation') or [0]):.0f} %"]
    for dt, x in rader[::3]:
        ut.append(f"  {dt:%H}: {x['air_temperature']:.0f}°, vind {x['wind_speed']:.0f}/{x['wind_speed_of_gust']:.0f}, "
                  f"nb {x.get('precipitation_amount_mean', 0):.1f} mm ({x.get('probability_of_precipitation', 0):.0f} %), "
                  f"moln {x.get('cloud_area_fraction', 0):.0f}/8")
    return ut


def varningar():
    try:
        w = json.loads(hamta("https://opendata-download-warnings.smhi.se/ibww/api/version/1/warning.json"))
    except Exception as e:
        status.append(f"SMHI varningar: FEL ({e})")
        return []
    status.append("SMHI varningar: ok")
    ut = []
    for v in w:
        for a in v.get("warningAreas", []):
            if a.get("warningLevel", {}).get("code") == "MESSAGE":
                continue
            omr = " ".join(x.get("sv", "") for x in a.get("affectedAreas", [])) + a.get("areaName", {}).get("sv", "")
            if not re.search(r"Skåne|Malmö|Vellinge", omr):
                continue
            slut = a.get("approximateEnd")
            if slut and datetime.fromisoformat(slut.replace("Z", "+00:00")) < NU:
                continue
            ut.append(f"  VARNING {a['warningLevel']['sv']}: {a.get('eventDescription', {}).get('sv', '')} "
                      f"({kort(omr, 60)}), från {a.get('approximateStart', '?')[:16]}")
    return ut


def grasklippare():
    if not ((3, 1) <= (NU.month, NU.day) <= (6, 15)):
        return []
    try:
        o = json.loads(hamta("https://opendata-download-metobs.smhi.se/api/version/1.0/parameter/2/"
                             "station/52350/period/latest-months/data.json"))
    except Exception as e:
        status.append(f"SMHI observationer: FEL ({e})")
        return []
    v = [(x["ref"], float(x["value"])) for x in o["value"] if x["ref"] >= f"{NU.year}-03-01"]
    i = 0
    while i + 3 < len(v):
        if all(t >= 8.0 for _, t in v[i:i + 4]):
            uppfyllt = datetime.strptime(v[i + 3][0], "%Y-%m-%d").date()
            status.append(f"Gräs: villkoret uppfyllt {uppfyllt} (start {v[i][0]})")
            # Visa bara de tre första dagarna efter att villkoret uppfyllts (inget minne behövs).
            if (NU.date() - uppfyllt).days <= 3:
                return [f"  GRÄS: fyra dygn i rad ≥ 8 °C sedan {v[i][0]} – påminn om gräsklipparen"]
            return []
        i += 1
    status.append("Gräs: villkoret ej uppfyllt")
    return []


# ---------- Nyheter ----------
def floden(start, kand):
    ut = []
    for pre, namn, url in FLODEN:
        try:
            items = ET.fromstring(hamta(url)).findall(".//item")
        except Exception as e:
            status.append(f"{namn}: FEL ({e})")
            continue
        poster = []
        for it in items:
            dt = parsedate_to_datetime(it.findtext("pubDate")).astimezone(TZ)
            titel = it.findtext("title") or ""
            if titel.startswith("Nyheter från dagen"):
                continue
            poster.append((dt, titel, it.findtext("link"), it.findtext("description")))
        senaste = max((p[0] for p in poster), default=None)
        if senaste:
            h = (NU - senaste).total_seconds() / 3600
            status.append(f"{namn}: ok, senaste post {tid(senaste)}" + (" – MÖJLIGEN CACHAD" if h > 12 else ""))
        i = 0
        ut.append(f"{namn.upper()}:")
        for dt, titel, link, desc in sorted(poster, reverse=True):
            if dt < start or i >= MAX_PER_FLODE:
                continue
            i += 1
            id_ = f"{pre}{i}"
            kand[id_] = {"url": link, "titel": titel, "tid": dt.isoformat()}
            ut.append(f"  [{id_}] {tid(dt)} {titel} — {kort(desc, 110)}")
        if i == 0:
            ut.append("  (inga i fönstret)")
    return ut


# ---------- Näringslivet ----------
def nextdata(s):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', s, re.S)
    return json.loads(m.group(1)) if m else {}


def samla(o, ut):
    if isinstance(o, dict):
        if "unixTimestamp" in o and "title" in o and "internalWebUrl" in o:
            ut.append(o)
        for v in o.values():
            samla(v, ut)
    elif isinstance(o, list):
        for v in o:
            samla(v, ut)
    return ut


def stycken(s):
    """Brödtext ur en artikelsida: rubriker och stycken, utan meny och sidfot."""
    delar = []
    m = re.search(r'<h1(?![^>]*modal)', s)
    s = s[m.start():] if m else s  # allt före artikelrubriken är meny
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", s, flags=re.S)
    for tag, x in re.findall(r"<(h2|h3|p)[^>]*>(.*?)</\1>", s, re.S):
        x = html.unescape(re.sub(r"<[^>]+>", "", x)).strip()
        if not x or (tag == "p" and (len(x) < 40 or x.count(" ") / len(x) < 0.08)):
            continue  # menyer är långa ord utan mellanslag
        if re.match(r"(Börskollen (är|Sverige)|Copyright|Diskutera artikeln|Så arbetar vi)", x):
            break
        delar.append(("#" if tag != "p" else "") + x)
    return delar


def borskollen(start, kand):
    try:
        lista = samla(nextdata(hamta("https://www.borskollen.se/nyheter")), [])
    except Exception as e:
        status.append(f"Börskollen: FEL ({e})")
        return ["NÄRINGSLIV: Börskollen kunde inte hämtas"]
    sedda, poster = set(), []
    for o in lista:
        if o["id"] in sedda:
            continue
        sedda.add(o["id"])
        poster.append((datetime.fromtimestamp(o["unixTimestamp"], timezone.utc).astimezone(TZ), o))
    poster.sort(key=lambda p: p[0], reverse=True)
    status.append(f"Börskollen: ok, senaste post {tid(poster[0][0])}" if poster else "Börskollen: tom lista")
    ut = []
    mk = next((p for p in poster if p[1]["title"].startswith("Morgonkollen")), None)
    if mk and mk[0].date() == NU.date():
        try:
            st = stycken(hamta(mk[1]["internalWebUrl"]))
            ut.append(f"MORGONKOLLEN {tid(mk[0])} (läst brödtext, svenska bolag):")
            ta = False
            for x in st:
                if x.startswith("#"):
                    ta = x[1:].strip() in ("Delår", "Företagsnytt")
                    continue
                if ta:
                    ut.append("  - " + kort(x, 400))
            status.append("Morgonkollen: ok, dagens")
        except Exception as e:
            status.append(f"Morgonkollen: FEL ({e})")
    else:
        status.append("Morgonkollen: dagens finns inte än" + (f" (senaste {tid(mk[0])})" if mk else ""))
    ut.append("BÖRSKOLLEN-kandidater:")
    i = 0
    for dt, o in poster:
        if dt < start or o.get("newsType") == "summary":
            continue
        i += 1
        id_ = f"B{i}"
        kand[id_] = {"url": o["internalWebUrl"], "titel": o["title"], "tid": dt.isoformat()}
        ut.append(f"  [{id_}] {tid(dt)} {o['title']} — {kort(o.get('description'), 70)}")
    if i == 0:
        ut.append("  (inga i fönstret)")
    return ut


# ---------- Kommandon ----------
def oversikt(fran):
    start = fonster_start(fran)
    kand = {}
    ut = [f"NU: {NU:%A %Y-%m-%d %H:%M} (Europe/Stockholm). NYHETSFÖNSTER: från {start:%Y-%m-%d %H:%M}", ""]
    ut += vader() + varningar() + grasklippare() + [""]
    ut += floden(start, kand) + [""]
    ut += borskollen(start, kand) + [""]
    ut += ["STATUS:"] + ["  " + s for s in status]
    json.dump(kand, open(CACHE, "w"), ensure_ascii=False)
    print("\n".join(ut))


def las(ids):
    try:
        kand = json.load(open(CACHE))
    except FileNotFoundError:
        sys.exit("Kör 'oversikt' först.")
    for id_ in ids:
        k = kand.get(id_.upper())
        if not k:
            print(f"== {id_}: okänt id\n")
            continue
        try:
            s = hamta(k["url"])
        except Exception as e:
            print(f"== {id_}: FEL vid hämtning ({e})\n")
            continue
        pub = re.search(r'"datePublished"\s*:\s*"([^"]+)"', s)
        text = " ".join(x.lstrip("#") for x in stycken(s))
        print(f"== {id_} | {k['titel']} | publicerad {pub.group(1)[:16] if pub else k['tid'][:16]}")
        print(kort(text, 1200) + "\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("oversikt", "las"):
        sys.exit(__doc__)
    if a[0] == "las":
        las(a[1:])
    else:
        oversikt(a[a.index("--fran") + 1] if "--fran" in a else None)
