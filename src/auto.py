"""Look up provisional rule-based labels and optionally read the source turns."""
import argparse
import csv
import tempfile
from pathlib import Path
from urllib.request import urlretrieve

DATA = Path(__file__).resolve().parents[1] / "data"
BASE = "https://github.com/kyusik-yang/kr-hearings-data/releases/download/v10.3/"
p = argparse.ArgumentParser(description="규칙 기반 잠정 분류 조회")
p.add_argument("--label", choices=["포함", "문맥", "제외", "보류"], default="포함")
p.add_argument("--term", choices=["20", "21", "22"])
p.add_argument("--meeting")
p.add_argument("--member")
p.add_argument("--code")
p.add_argument("--text", action="store_true")
p.add_argument("--download", action="store_true")
p.add_argument("--source", type=Path, default=Path.home()/".cache"/"nkpd-data")
args = p.parse_args()
filters = {"term": args.term, "conf_num": args.meeting,
           "leg_name_hangul": args.member, "naas_cd": args.code}
if args.text and not any(filters.values()):
    p.error("원문 조회 범위를 대수, 회의, 이름 또는 코드로 지정하세요.")
with (DATA/"auto_labels.csv").open(encoding="utf-8-sig", newline="") as f:
    rows = [x for x in csv.DictReader(f) if x["auto_label"] == args.label
            and all(not v or x[k] == v for k, v in filters.items())]
if not rows:
    p.error("조건에 맞는 발언이 없습니다.")
for term in sorted({x["term"] for x in rows}):
    subset = [x for x in rows if x["term"] == term]
    texts = {}
    if args.text:
        try:
            import pyarrow.parquet as pq
        except ImportError:
            p.error("원문 조회에는 pyarrow가 필요합니다.")
        name = f"turns_t{term}_v10.3.parquet"
        path = args.source/name
        if not path.is_file():
            if not args.download:
                p.error(f"{name} 파일이 필요합니다. --source 폴더 또는 --download를 지정하세요.")
            args.source.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=args.source) as folder:
                temp = Path(folder)/name
                urlretrieve(BASE+name, temp)
                pq.ParquetFile(temp)
                temp.replace(path)
        wanted = {(int(x["conf_num"]), int(x["turn_seq"])) for x in subset}
        for b in pq.ParquetFile(path).iter_batches(columns=["conf_num","turn_seq","text"]):
            for i, key in enumerate(zip(b.column(0).to_pylist(), b.column(1).to_pylist())):
                if key in wanted:
                    texts[key] = b.column(2)[i].as_py()
        if wanted != texts.keys():
            p.error("원자료와 색인의 위치가 일치하지 않습니다. 10.3판을 확인하세요.")
    for x in subset:
        print(x["source_key"], x["leg_name_hangul"], x["speech_date"], "자동", args.label)
        if args.text:
            print(texts[int(x["conf_num"]), int(x["turn_seq"])] or "", end="\n\n")
