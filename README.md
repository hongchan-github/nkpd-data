# 국회의원들은 북한문제를 어떻게 정의하는가

홍영찬 · 제20~22대 국회 회의록을 활용한 의원별 발언 자료

**[포함 판정 발언 11건 전문 읽기](docs/INCLUDED.md)**　·　**[의원 이름으로 찾기](docs/ACCESS.md)**　·　**[전체 자료 ZIP 내려받기](https://github.com/hongchan-github/nkpd-data/archive/refs/heads/main.zip)**

## 자료 열람

| 찾으려는 자료 | 바로가기 |
|---|---|
| 포함 판정 발언 전문 | [화면에서 읽기](docs/INCLUDED.md) · [CSV](data/included.csv) · [JSON](data/included.json) |
| 의원별 발언 위치 | [이름순 목록](docs/ACCESS.md) · [김도읍 의원 자료](docs/members/LH97552Q.md) |
| 회의번호와 회의명 | [회의 목록 9,634건](data/meetings.csv) · [회의 문답 조회 방법](docs/DATA.md#원문-연결) |
| 후보 발언 색인 | [제20대](data/turns_20.csv) · [제21대](data/turns_21.csv) · [제22대](data/turns_22.csv) |
| 의원별 분석 | [의원별·대수별 집계표](data/member_term.csv) · [검색 경로별 비율](data/retrieval_check.csv) · [자료 사전](docs/DATA.md) |

공개한 포함 발언 11건은 연구자가 독립적 분석 대상으로 선정한 사례다. 후보 180,712건에는 아직 관련성을 판정하지 않은 발언도 있다. 후보 수로 의원의 대북정책 입장이나 관심도를 판단할 수 없다. 제22대는 2026년 8월 26일까지 수록하였다.

## AI로 읽기

웹에 접근할 수 있는 AI에 아래 주소와 요청을 함께 전달한다. 웹 접근이 제한된 경우 [JSON 파일](https://raw.githubusercontent.com/hongchan-github/nkpd-data/main/data/included.json)을 내려받아 첨부한다.

> https://raw.githubusercontent.com/hongchan-github/nkpd-data/main/data/included.json 에서 포함 판정된 발언을 모두 불러와. 의원 이름, 발언일, 대수/회의번호/발언 순번, 발언 전문을 원문 그대로 보여 줘. 자료에 없는 발언은 추정하지 마.

다른 회의의 전체 문답은 [원문 연결 안내](docs/DATA.md#원문-연결)를 따른다. 저장소에는 색인과 공개 포함 발언을 수록하였다.

## 출처와 이용 조건

홍영찬. 2026. 「국회의원들은 북한문제를 어떻게 정의하는가」 [의원별 발언 자료](https://github.com/hongchan-github/nkpd-data).

원자료는 Yang, Kyusik. 2026. [kr-hearings-data v10.3](https://github.com/kyusik-yang/kr-hearings-data/releases/tag/v10.3)이다. 원자료에서 회의와 발언을 선별하고 검색 경로 및 의원별 집계를 추가하였다. 포함 발언은 원자료의 text 열을 사용하였다. 문서와 데이터는 [CC BY 4.0](LICENSE-CC-BY-4.0), 코드는 [MIT](LICENSE)를 따른다. 재사용 시 원자료와 이 자료의 저자, 출처, 이용 조건 및 변경 여부를 표시한다.
