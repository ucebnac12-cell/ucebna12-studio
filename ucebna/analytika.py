"""Analytika kanálu přes YouTube Data API v3 + YouTube Analytics API v2.

Jednorázové nastavení: docs/nastaveni_api.md (Google Cloud projekt, OAuth klient „Desktop“, soubor
client_secret.json do %USERPROFILE%\\.ucebna\\). Tokeny se ukládají tamtéž – NIKDY ne do Gitu.

  python -m ucebna.analytika snimek            # uloží data/analytika/<datum>.json (videa, zhlédnutí, retence, odběry)
  python -m ucebna.analytika video <videoId>   # detail jednoho videa po dnech (prvních 14 dní)

Pozor: míru prokliku (CTR) a zobrazení náhledu (impressions) API nedává – ty má jen YouTube Studio.
Honza je posílá screenshotem / exportem; analytik je dopíše do data/analytika/ctr.csv.
"""
import argparse, datetime, os, pathlib
from .config import ROOT, jsave

SCOPES = ['https://www.googleapis.com/auth/youtube.readonly', 'https://www.googleapis.com/auth/yt-analytics.readonly']
SECRET_DIR = pathlib.Path(os.path.expanduser('~')) / '.ucebna'
OUT = ROOT / 'data' / 'analytika'


def _creds():
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    tok = SECRET_DIR / 'token.json'
    c = Credentials.from_authorized_user_file(str(tok), SCOPES) if tok.exists() else None
    if not c or not c.valid:
        if c and c.expired and c.refresh_token:
            c.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(SECRET_DIR / 'client_secret.json'), SCOPES)
            c = flow.run_local_server(port=0)
        SECRET_DIR.mkdir(exist_ok=True); tok.write_text(c.to_json())
    return c


def _svc():
    from googleapiclient.discovery import build
    c = _creds()
    return build('youtube', 'v3', credentials=c), build('youtubeAnalytics', 'v2', credentials=c)


def snimek():
    yt, ya = _svc()
    ch = yt.channels().list(part='statistics,contentDetails,snippet', mine=True).execute()['items'][0]
    uploads = ch['contentDetails']['relatedPlaylists']['uploads']
    vids, tok = [], None
    while True:
        r = yt.playlistItems().list(part='contentDetails', playlistId=uploads, maxResults=50, pageToken=tok).execute()
        vids += [i['contentDetails']['videoId'] for i in r['items']]
        tok = r.get('nextPageToken')
        if not tok:
            break
    det = []
    for i in range(0, len(vids), 50):
        r = yt.videos().list(part='snippet,statistics,contentDetails', id=','.join(vids[i:i + 50])).execute()
        det += r['items']
    today = datetime.date.today().isoformat()
    rep = ya.reports().query(ids='channel==MINE', startDate='2020-01-01', endDate=today,
                             metrics='views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,likes,comments,shares',
                             dimensions='video', sort='-views', maxResults=200).execute()
    cols = [h['name'] for h in rep['columnHeaders']]
    an = {row[0]: dict(zip(cols, row)) for row in rep.get('rows', [])}
    data = {'datum': today, 'odberatele': int(ch['statistics'].get('subscriberCount', 0)),
            'videa': [{'id': v['id'], 'nazev': v['snippet']['title'], 'publikovano': v['snippet']['publishedAt'],
                       'delka': v['contentDetails']['duration'], 'zhlednuti': int(v['statistics'].get('viewCount', 0)),
                       **{k: an.get(v['id'], {}).get(k) for k in cols if k != 'video'}} for v in det]}
    jsave(data, OUT / f'{today}.json')
    print(f'→ {OUT / (today + ".json")}  ({len(det)} videí, {data["odberatele"]} odběratelů)')


def video(vid, dni=14):
    _, ya = _svc()
    today = datetime.date.today().isoformat()
    rep = ya.reports().query(ids='channel==MINE', startDate='2020-01-01', endDate=today, filters=f'video=={vid}',
                             metrics='views,averageViewPercentage,subscribersGained', dimensions='day', sort='day').execute()
    rows = rep.get('rows', [])[:dni]
    jsave({'video': vid, 'dny': rows}, OUT / f'video_{vid}.json')
    for r in rows:
        print(r)


def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd')
    sub.add_parser('snimek'); v = sub.add_parser('video'); v.add_argument('vid')
    a = ap.parse_args()
    snimek() if a.cmd == 'snimek' else video(a.vid)


if __name__ == '__main__':
    main()
