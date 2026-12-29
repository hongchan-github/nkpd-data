"""Read the public selection or retrieve a meeting from kr-hearings-data v10.3."""
import argparse
import csv
import json
from pathlib import Path
from urllib.request import urlretrieve

DATA = Path(__file__).resolve().parents[1] / 'data'
BASE = 'https://github.com/kyusik-yang/kr-hearings-data/releases/download/v10.3/'
parser = argparse.ArgumentParser(description='국회 회의 발언 조회')
parser.add_argument('--meeting', type=int, help='회의번호. 생략하면 공개 포함 발언만 표시')
parser.add_argument('--turn', type=int, help='발언 순번')
parser.add_argument('--window', type=int, default=3, help='앞뒤 발언 수')
parser.add_argument('--member', help='의원 이름')
parser.add_argument('--source', type=Path, help='원자료 parquet 파일 폴더')
parser.add_argument('--download', action='store_true', help='해당 대수 원자료를 내려받아 저장')
args = parser.parse_args()
if args.window < 0:
    parser.error('앞뒤 발언 수는 0 이상이어야 합니다.')
if args.meeting is None:
    if args.turn is not None:
        parser.error('발언 순번과 회의번호를 함께 지정하세요.')
    records = json.loads((DATA/'included.json').read_text(encoding='utf-8'))
else:
    with (DATA/'meetings.csv').open(encoding='utf-8-sig') as f:
        meetings = [x for x in csv.DictReader(f) if int(x['conf_num']) == args.meeting]
    if len(meetings) != 1:
        parser.error('자료 범위의 회의번호를 확인하세요.')
    try:
        import pyarrow.parquet as pq
    except ImportError:
        parser.error('회의 전문 조회에는 pyarrow가 필요합니다.')
    term = int(meetings[0]['term'])
    filename = f'turns_t{term}_v10.3.parquet'
    path = (args.source or Path.home()/'.cache'/'nkpd-data')/filename
    if not path.exists():
        if not args.download:
            parser.error(f'{filename} 파일이 필요합니다. --source 폴더 또는 --download를 지정하세요.')
        path.parent.mkdir(parents=True, exist_ok=True)
        temp = path.with_suffix('.part')
        urlretrieve(BASE+filename, temp)
        pq.ParquetFile(temp)
        temp.replace(path)
    filters = [('conf_num','=',args.meeting)]
    if args.turn is not None:
        filters.extend([('turn_seq','>=',args.turn-args.window),('turn_seq','<=',args.turn+args.window)])
    records = pq.read_table(path, filters=filters, columns=['term','conf_num','turn_seq','leg_name_hangul','speaker_label_raw','text']).to_pylist()
    if args.turn is not None and not any(x['turn_seq']==args.turn for x in records):
        parser.error('해당 발언 순번이 없습니다.')
    records.sort(key=lambda x:x['turn_seq'])
if args.member:
    records = [x for x in records if x['leg_name_hangul']==args.member]
if not records:
    parser.error('조건에 맞는 발언이 없습니다.')
for x in records:
    speaker = x.get('speaker_label_raw') or x['leg_name_hangul'] or '화자 미상'
    print(f"{x['term']}/{x['conf_num']}/{x['turn_seq']}  {speaker}")
    print(x['text'] or '',end='\n\n')
