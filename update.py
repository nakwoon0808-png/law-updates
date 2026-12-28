"""관심 법령의 공포일과 시행일을 확인해 바뀐 것만 docs/laws.json에 쌓는다.
AI, 데이터베이스, API 키를 쓰지 않는다. 표준 라이브러리만 사용한다.
자료: github.com/legalize-kr/legalize-kr (국가법령정보센터 OpenAPI를 옮긴 비공식 공개 저장소)
"""
import datetime, json, pathlib, re, sys, urllib.parse, urllib.request

LAWS = ['변호사법', '민사소송법', '형사소송법', '공소청법', '민사집행법', '민사조정법', '민법', '상법',
        '가사소송법', '주택임대차보호법', '금융소비자보호에관한법률', '자본시장과금융투자업에관한법률',
        '저작권법', '대중문화예술산업발전법', '소송촉진등에관한특례법']
BASE = 'https://raw.githubusercontent.com/legalize-kr/legalize-kr/main/kr/'
OUT = pathlib.Path(__file__).parent / 'docs' / 'laws.json'


def fetch(name):
    with urllib.request.urlopen(BASE + urllib.parse.quote(f'{name}/법률.md'), timeout=30) as r:
        head = r.read(4000).decode('utf-8', 'ignore').split('---')[1]
    get = lambda k: re.search(rf"(?m)^{k}: *['\"]?([^'\"\n]+)", head).group(1).strip()
    d = {'title': get('제목'), 'no': get('공포번호').lstrip('0'), 'promulgated': get('공포일자'), 'effective': get('시행일자')}
    datetime.date.fromisoformat(d['promulgated']); datetime.date.fromisoformat(d['effective'])
    return d


def main():
    old = json.loads(OUT.read_text('utf-8')) if OUT.exists() else {'laws': {}, 'changes': []}
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()
    laws, changes, failed = dict(old['laws']), list(old['changes']), []
    for name in LAWS:
        try:
            new = fetch(name)
        except Exception as e:  # 한 법령이 실패해도 나머지는 갱신하고, 화면에 실패를 표시한다
            print(f'{name}: {e}', file=sys.stderr)
            failed.append(name)
            continue
        if name in laws and (new['no'], new['effective']) != (laws[name]['no'], laws[name]['effective']):
            changes.insert(0, {'law': name, 'found': today, **new})
        laws[name] = new
    if len(failed) == len(LAWS):
        sys.exit('모든 법령을 읽지 못해 이전 자료를 그대로 둡니다.')
    OUT.write_text(json.dumps({'checked': today, 'failed': failed, 'laws': laws, 'changes': changes[:200]}, ensure_ascii=False, indent=1), 'utf-8')
    print(f'{today}: {len(laws)}개 확인, 누적 변경 {len(changes)}건, 실패 {len(failed)}건')


if __name__ == '__main__':
    main()
