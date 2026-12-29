# 자료 사전

[처음으로](../README.md) · [의원별 목록](ACCESS.md) · [포함 발언](INCLUDED.md)

## 원문 연결

[회의 목록](../data/meetings.csv)에서 날짜와 회의명으로 회의번호를 찾는다. **대수 / 회의번호 / 발언 순번**을 한 발언의 식별자로 사용한다. 예를 들어 22/55017/252는 제22대 국회 55017번 회의의 252번 발언이다.

공개 포함 발언은 [전문 보기](INCLUDED.md)에서 바로 읽을 수 있다. 전체 회의 문답은 [원자료](https://github.com/kyusik-yang/kr-hearings-data/releases/tag/v10.3)에서 불러온다. 컴퓨터에 저장소를 내려받고 압축을 푼 뒤 최상위 폴더에서 다음 명령을 실행한다. Python 3.10 이상을 사용한다.

~~~sh
python3 src/read.py
python3 src/read.py --member 김도읍
~~~

다음은 55017번 회의에서 252번 발언의 앞뒤 세 턴을 읽는 예다. 첫 실행 시 해당 대수의 원자료 파일 하나를 내려받는다. 대수별 약 327~519 MB이며 이후 같은 파일을 재사용한다. 마지막 명령은 해당 회의 전체를 텍스트 파일로 저장한다.

~~~sh
python3 -m pip install pyarrow
python3 src/read.py --meeting 55017 --turn 252 --window 3 --download
python3 src/read.py --meeting 55017 --download > meeting_55017.txt
~~~

이미 원자료를 보유한 경우 --download 대신 --source 뒤에 파일이 있는 폴더를 지정한다. AI로 전체 회의를 검토하려면 생성한 텍스트 파일을 첨부한다. 발언 순번과 화자 표기는 원자료 기준이다.

## 자동 분류 자료

[자동 분류표](AUTO.md)의 source_key는 대수/회의번호/발언 순번, auto_label은 규칙이 부여한 잠정 범주다. 연구자가 판정한 발언의 m3_status와 구분한다.

## 열 이름

| 열 | 의미 |
|---|---|
| term, conf_num, turn_seq | 대수, 회의번호, 회의 내 발언 순번 |
| speech_date, meeting_date | 발언일과 회의일 |
| date, title, n_turns | 회의 목록의 회의일, 회의명, 전체 턴 수 |
| committee_raw, subcommittee, agenda_ordinal | 위원회, 소위원회, 안건 순서 |
| leg_name_hangul, naas_cd | 의원 이름과 식별코드. 코드는 문자열로 읽는다. |
| role | legislator는 의원 발언, chair는 회의 진행 역할 |
| party, ruling_status, party_uncertain | 발언 당시 정당, 여야 지위, 소속 불확실 표시. True이면 확인이 필요하다. |
| retrieval | 후보를 찾은 경로. 아래 표의 네 값 가운데 하나 |
| m3_status, text | 공개 포함 자료의 관련성 판정과 발언 본문 |
| all_turns, base | 의원별·대수별 전체 발언 수와 후보 발언 수 |

| 검색 경로 | 의원별 화면 | 의미 |
|---|---|---|
| core | 직 | 발언 자체에서 핵심어 사용 |
| context | 의 | 앞뒤 세 턴에서 의원 측이 핵심어 사용 |
| C020 | 답 | 앞뒤 세 턴에서 비의원 측만 핵심어 사용 |
| C023_only | 보 | ‘남북 간’ 보완 검색으로 추가 |

검색 경로는 위에서부터 처음 해당하는 한 가지로 기록한다. context는 검색 경로이며 관련성 판정의 ‘문맥’과 구분한다. 빈칸은 값이 없거나 확인하기 어려운 경우다. 의원 코드가 없는 후보 한 건은 대수별 색인에만 들어 있다.

검색 경로별 집계표에서 N은 의원 코드가 있는 후보 수, M은 후보가 있는 의원 수, hits는 해당 경로로 찾은 후보 수다. turn_share는 hits/N, member_share는 의원별 비율의 평균, gap_pp는 두 번째 값에서 첫 번째 값을 뺀 차이(%p)다.
