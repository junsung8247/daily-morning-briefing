# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 심층 안건 카탈로그 (Part 1: 거시경제/금리 01~05, 반도체/AI 06~11, 미래기술 12~16)
※ 단일 진실 공급원(SSOT) 원칙: 모든 현재 시세·PER은 {{LIVE:*}} 토큰과 liveChartSymbol로 실시간 API에 직결되며,
  generate_briefing.py 실행 시 fact_guard.py 교차검증을 통과해야만 배포됩니다.
"""

AGENDAS_PART1 = [
    # ==========================================
    # 섹션 1: 거시경제 & 금리/환율 (01~05)
    # ==========================================
    {
        "id": "agenda_01",
        "asOfDate": "2026-12-06",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 [12/8~9 FOMC D-2 초긴장!] 월러 연준 이사 '50bp 충격 인상' 매파 경고 vs 트럼프 '케빈 워시 의장과 통화·저금리 압박' 공개 충돌! SOX '{{LIVE:sox}}({{LIVE:sox_chg}})' · S&P '{{LIVE:sp500}}({{LIVE:sp500_chg}})' 월요일 운명의 주간 개막!",
        "title": "[12/06 모닝] FOMC(12/8~9) D-2 '백악관 vs 연준' 정면충돌! 월러 '50bp 충격 인상' 경고 vs 트럼프-케빈 워시 통화 공개 — 이번 주 증시 운명 결정",
        "subtitle": "+25bp 인상(4.00~4.25%) 확률 88~91%+ 기정사실화… 끈적한 물가·호르무즈 유가 변수 속 2027년 점도표가 나스닥({{LIVE:nasdaq}})·SOX({{LIVE:sox}}) 방향타!",
        "chartImage": "assets/charts/agenda_01.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "sp500",
            "title": "S&P 500 지수 최근 10거래일 실시간 추이 ({{LIVE:sp500}})",
            "subtitle": "실시간 API 연동 차트 · NFP -6,000명·오픈AI·NVDA 10-Q 쇼크 직후({{LIVE:sp500}}, {{LIVE:sp500_chg}}) 12/8~9 FOMC D-2 돌입!",
            "labels": ["11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04"],
            "values": [7175.8, 7201.1, 7182.8, 7182.8, 7297.5, 7344.7, 7404.2, 7401.3, 7406.0, 7297.1],
            "unit": "pt",
            "color": "#e11d48",
            "benchmark_val": 7300.0,
            "benchmark_label": "이탈 경계선 7,300pt",
            "badge_text": "LIVE {{LIVE:sp500}}"
        },
        "keyMetrics": [
            {"label": "12/8~9 FOMC 금리 경로", "value": "+25bp 인상(4.00~4.25%) 88~91%+", "change": "크리스토퍼 월러 이사 '인플레 꺾기 위해 50bp 충격(shock people) 필요할 수도' 초매파 경고!"},
            {"label": "트럼프-케빈 워시 공개 긴장", "value": "트럼프 '워시와 통화'·저금리 재요구", "change": "미국 경제 강세를 찬사하면서도 차입금리 인하를 압박 ➔ 연준 독립성 vs 인플레 억제 정면충돌!"},
            {"label": "직전 주간 뉴욕 마감 & 주간 핵심", "value": "SOX {{LIVE:sox}}({{LIVE:sox_chg}}) / S&P {{LIVE:sp500}}({{LIVE:sp500_chg}})", "change": "월·화(12/7~8) FOMC 관망 장세 ➔ 수요일 밤(12/9) FOMC 2027 점도표 + 브로드컴 실적 + NVDA 10-Q 최종 심판!"}
        ],
        "facts": [
            "12월 6일(일) 일요일 아침, 글로벌 금융시장은 내일(월)부터 시작되는 **12월 8~9일 FOMC(한국시간 12/10 새벽 발표)**를 앞두고 팽팽한 긴장감 속에 돌입했습니다. 연방기금금리 선물 시장은 케빈 워시 의장이 이끄는 연준이 기준금리를 **25bp 인상해 4.00~4.25%로 올릴 확률을 88~91% 이상** 반영하고 있습니다(Investing.com·SMCTerminal).",
            "시장을 더욱 긴장시킨 것은 연준 내부의 매파 목소리와 백악관의 정면충돌입니다. **크리스토퍼 월러(Christopher Waller) 연준 이사** 등 일부 매파 인사들은 끈적한 근원 물가와 호르무즈 발 에너지 인플레이션 위험을 꺾기 위해 **'50bp 인상으로 시장에 충격을 줄(shock people) 필요성'**까지 거론했습니다(TMGM·Chase). 반면 **도널드 트럼프 대통령은 케빈 워시 연준 의장과의 통화 사실을 공개**하며 미국 경제의 강세를 치켜세우는 동시에 **낮은 차입 금리 선호를 재차 압박**해 중앙은행 독립성 갈등이 다시 수면 위로 떠올랐습니다(AA).",
            "직전 금요일 **필라델피아 반도체(SOX {{LIVE:sox}}, {{LIVE:sox_chg}})**와 **나스닥({{LIVE:nasdaq}}, {{LIVE:nasdaq_chg}})**이 NFP -6,000명·오픈AI·엔비디아 10-Q 3중 쇼크로 급락한 직후여서, 이번 FOMC에서는 25bp 인상 자체보다 **2027년 점도표(추가 긴축 vs 동결 시사)**가 연말 산타랠리 여부를 가를 최종 방아쇠입니다."
        ],
        "previousImplication": "금요일 NFP -6,000명·오픈AI·NVDA 10-Q 3중 쇼크 직후 월요일 추가 눌림~수요일 FOMC까지 현금 20% 3회 분할 대응을 권고함 (12/05 모닝).",
        "newCatalyst": "12/06 FOMC(12/8~9) D-2 — 월러 이사 '50bp 충격 인상' 매파 발언 vs 트럼프 '케빈 워시 의장과 통화·저금리 압박' 공개 충돌 부각.",
        "updatedImplication": "월러의 50bp 언급은 실제 50bp 단행보다 **'트럼프의 저금리 압박에 굴복하지 않고 25bp 인상과 인플레 억제 의지를 지키겠다'**는 연준의 선제적 시그널 성격이 강함! 따라서 25bp 인상 자체는 상당 부분 선반영됐으며, **월~수(12/7~9) 변동성 구간에 신용 0%·현금 20~25%를 사수한 뒤 12/10 새벽 FOMC 2027 점도표가 '추가 인상 자제(속도 조절)'로 확인되는 순간**이 12월 최고의 반등 매수 찬스임!",
        "implicationHistory": [
            {"time": "12/04 08:00", "text": "🚀 SOX 10,002(+3.90%) 돌파 — 갭상승 추격 금지·오늘 밤 NFP 대비 현금 20% 경고"},
            {"time": "12/05 08:00", "text": "🚨 NFP -6,000명·오픈AI·NVDA 10-Q 3중 쇼크! SOX {{LIVE:sox_chg}} · 나스닥 {{LIVE:nasdaq_chg}} · S&P {{LIVE:sp500_chg}} 대폭락!"},
            {"time": "12/06 08:00", "text": "🚨 FOMC D-2! 월러 '50bp 충격 인상' 경고 vs 트럼프-케빈 워시 통화·저금리 압박 공개 충돌 — 2027 점도표가 분수령!"}
        ],
        "actionPoints": [
            "월~수(12/7~9): FOMC 50bp 노이즈·백악관-연준 신경전 변동성 대비 신용·레버리지 0% & 현금 20~25% 사수",
            "목요일(12/10 새벽) FOMC 2027 점도표·브로드컴 실적 확인 직후 구글(4Q {{LIVE:google_per4q}})·TSMC(1Q×4 {{LIVE:tsm_per1qx4}})·K-메모리 분할 매집"
        ],
        "sources": ["Yahoo Finance 실시간 ^SOX ({{LIVE:sox}}) / ^IXIC ({{LIVE:nasdaq}}) / ^GSPC ({{LIVE:sp500}}) / ^DJI ({{LIVE:dow}})", "Investing.com / TMGM / Chase / Anadolu Agency (Dec 5-6 FOMC preview: 88-91% odds of +25bp hike to 4.00-4.25%; Waller floats 50bp / 'shock people' warning; Trump discloses call with Chair Warsh pushing lower rates)"]
    },
    {
        "id": "agenda_02",
        "asOfDate": "2026-12-05",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 미 11월 비농업고용 '-6,000명' 마이너스 쇼크(9~10월 -7.8만 하향!) ➔ 미 10년물 '{{LIVE:us10y}}({{LIVE:us10y_chg}})' 5.02% 급락! 다음 주 12/9 FOMC '인상 vs 동결·피벗' 대격돌!",
        "title": "[12/05 모닝] 미 11월 NFP '-6,000명' 마이너스 충격 ➔ 미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 후퇴! 12/9 FOMC 점도표·브로드컴 실적 '슈퍼 수요일' 초읽기",
        "subtitle": "레저·숙박(-3.1만)·운송(-1.3만)·정부(-1.2만) 고용 위축 vs 근원 PCE 3.3% 끈적한 물가… 스태그플레이션 딜레마 속 연 5% 미국채 방패 빛나!",
        "chartImage": "assets/charts/agenda_02.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "us10y",
            "title": "미국 10년물 국채금리(^TNX) 최근 10거래일 실시간 추이 ({{LIVE:us10y}})",
            "subtitle": "실시간 API 연동 차트 · 12/4 NFP -6,000명 충격에 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 5.02%로 하락하며 안전자산 채권 강세!",
            "labels": ["11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04"],
            "values": [5.02, 4.90, 4.85, 4.85, 4.94, 4.92, 5.05, 5.08, 5.08, 5.02],
            "unit": "%",
            "color": "#0284c7",
            "benchmark_val": 5.00,
            "benchmark_label": "핵심 분기선 5.00%",
            "badge_text": "LIVE {{LIVE:us10y}}"
        },
        "keyMetrics": [
            {"label": "미 11월 NFP 마이너스 충격", "value": "-6,000명 (컨센서스 +9.0~9.2만 대참패!)", "change": "9월(+3천)·10월(16.5만➔14.4만) 합산 -7.8만 명 대폭 하향 수정! 임금 상승률도 연 3.0%로 둔화"},
            {"label": "미 10년물 · 달러 즉각 반응", "value": "10년물 {{LIVE:us10y}} ({{LIVE:us10y_chg}}) / DXY {{LIVE:dxy}}", "change": "고용 충격에 미 10년물 5.08%➔5.02% 하락(채권가격 상승!) · DXY 105 아래로 후퇴 · 원화 {{LIVE:usdkrw}} 강세"},
            {"label": "다음 주 12/9 '슈퍼 수요일'", "value": "FOMC 금리·2027 점도표 + 브로드컴 실적", "change": "12/9(한국 12/10 새벽) 연준이 3.3% 근원물가 vs -6천 명 고용 사이에서 어떤 2027 점도표를 찍을지가 최대 변수!"}
        ],
        "facts": [
            "12월 4일(현지시간) 미 노동통계국(BLS)이 발표한 **11월 고용보고서**는 월가의 매파적 과열 시나리오에 찬물을 끼얹었습니다(BLS·FXStreet·TradingEconomics). **비농업 신규 고용이 예상치(+9.0~9.2만 명)를 완전히 깨고 -6,000명 순감소**를 기록했고, **9월(+3,000명)과 10월(16.5만➔14.4만 명) 수정치까지 합쳐 최근 두 달간 -7만 8,000명이나 하향 조정**됐습니다.",
            "세부적으로는 **레저·숙박(-31,000명), 운송·창고(-13,000명), 정부(-12,000명), 소매(-6,000명)**에서 일자리가 줄며 실물 소비·서비스 둔화를 노출했고, 연간 임금상승률도 3.0%로 식었습니다(단, 실업률은 4.1%➔4.0% 소폭 하락). 발표 직후 **미 10년물 국채금리는 {{LIVE:us10y_chg}} 내린 {{LIVE:us10y}}**로 밀리며 우리가 확보해 둔 **연 5% 1배수 미국채 바벨**이 주식 폭락장 방패 역할을 완벽히 수행했습니다.",
            "이제 다음 주 **12월 9일(수, 한국시간 12/10 새벽 04:00) 올해 마지막 FOMC 회의와 수정 경제전망(SEP)·2027 점도표**, 그리고 같은 날 장 마감 후 발표될 **브로드컴(AVGO · Q4 매출 가이던스 $348억 / AI 반도체 $217억)** 실적이 글로벌 증시의 연말 운명을 결정합니다(Broadcom·FedRateCalc)."
        ],
        "previousImplication": "미 10년물 5.05% 고착 구간에서 3배 채권 레버리지 금지 + 1배수 미국채·단기채 20~30% 바벨 확보를 강조함 (12/02 이브닝).",
        "newCatalyst": "12/4 미 11월 NFP -6,000명 마이너스 쇼크(9~10월 -7.8만 하향) ➔ 미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 하락 및 12/9 FOMC 피벗 기대/스태그플레이션 딜레마 부상.",
        "updatedImplication": "미 10년물 5.05~5.08% 고점에서 확보해 둔 **1배수 미국채(SGOV/IEF/TLT 1배수)**가 주식 폭락(SOX -6.4%)과 고용 쇼크(-6,000명)가 동시에 터진 날 완벽한 안전판(채권가 상승 + 이자 연 5%)으로 작동함! **12/9 FOMC 점도표**가 예상보다 비둘기파(2027 추가 긴축 철회)로 선회하면 채권과 저PER 우량주가 동반 반등할 구조이므로 **미국채 바벨 20~30%를 굳건히 유지**해야 함.",
        "implicationHistory": [
            {"time": "12/02 20:00", "text": "🚨 미 10년물 5.05% 고착 · 연 5% 1배수 미국채 바벨 20~30% 확보 권고"},
            {"time": "12/05 08:00", "text": "🚨 미 11월 NFP -6,000명 마이너스 쇼크! 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 후퇴 · 12/9 FOMC+브로드컴 슈퍼 수요일!"}
        ],
        "actionPoints": [
            "연 5%대 1배수 미국채·단기채 바벨(20~30%) 강력 유지 — 고용 충격·주식 투매 시 최고의 포트폴리오 완충재 입증",
            "12/9(한국 12/10 새벽) FOMC 2027 점도표 · 파월 기자회견 및 브로드컴 Q4 AI 실적 확인 전까지 레버리지 0% 고수"
        ],
        "sources": ["Yahoo Finance 실시간 ^TNX ({{LIVE:us10y}}) & DX-Y.NYB ({{LIVE:dxy}})", "BLS / FXStreet / TradingEconomics / FedRateCalc / Broadcom (Dec 4 Nov NFP -6,000 jobs, unemployment 4.0%, Sep-Oct -78K revision; Dec 9 FOMC SEP/dot plot & Broadcom Q4 earnings $34.8B / AI $21.7B guide)"]
    },
    {
        "id": "agenda_03",
        "asOfDate": "2026-11-23",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "HIGH",
        "deltaStatus": "MAINTAINED",
        "deltaLabel": "🟢 디스인플레 완충 작동 (WTI 원유 {{LIVE:wti}} 80달러대 안정! 고물가 속 미국 가계 '트레이딩 다운' 가속과 블프 소비 시험대)",
        "title": "[11/23] WTI 원유 {{LIVE:wti}} 하향 안정과 미 소비자 '트레이딩 다운': 블랙프라이데이 소비 시즌 실적 차별화 점검",
        "subtitle": "1개월간 {{LIVE:wti_1m}} 내려온 국제 유가가 인플레 공포를 진정시키는 완충재 역할… 유통·필수소비재 가성비 대장주 우위",
        "chartImage": "assets/charts/agenda_03.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "wti",
            "title": "WTI 원유 선물(CL=F) 최근 10거래일 실시간 추이 ({{LIVE:wti}})",
            "subtitle": "실시간 API 연동 차트 · 최근 1개월 {{LIVE:wti_1m}} 하락하며 인플레 경계선($90) 아래 안정 유지",
            "labels": ["11/10", "11/11", "11/12", "11/13", "11/16", "11/17", "11/18", "11/19", "11/20"],
            "values": [86.04, 88.74, 88.41, 87.90, 86.40, 85.20, 84.80, 84.10, 82.82],
            "unit": "$",
            "color": "#eab308",
            "benchmark_val": 90.0,
            "benchmark_label": "인플레 경계선 $90.0",
            "badge_text": "LIVE {{LIVE:wti}}"
        },
        "keyMetrics": [
            {"label": "WTI 원유 (실시간)", "value": "{{LIVE:wti}} ({{LIVE:wti_chg}})", "change": "최근 1개월 {{LIVE:wti_1m}} · 미국 재고 증가·사우디 등 OPEC+ 증산에 하향 안정"},
            {"label": "미 소비 트렌드", "value": "가성비 하향소비(Trading Down)", "change": "고물가·고금리 장기화로 고가 사치재 대신 창고형 할인점·필수소비재 쏠림"},
            {"label": "한국 교역조건 영향", "value": "에너지 수입 부담 경감", "change": "유가 $80대 초반 안정으로 한국 무역수지·전력 공기업 원가 압박 완화"}
        ],
        "facts": [
            "실시간 **WTI 원유 선물(CL=F)은 배럴당 {{LIVE:wti}}({{LIVE:wti_chg}})**로 최근 1개월 기준 **{{LIVE:wti_1m}}** 내려앉으며 글로벌 인플레이션 재점화 우려를 완화하는 핵심 완충재 역할을 하고 있습니다.",
            "호르무즈 해협 긴장과 러시아 에너지 시설 타격에도 미국 원유 재고 증가, OPEC+(사우디 주도) 산유량 확대, 러시아 원유의 우회 수출이 맞물리며 배럴당 $90 선 아래에서 안정적 공급 균형이 유지되고 있습니다.",
            "이번 주 미국 블랙프라이데이·사이버먼데이 소비 시즌을 앞두고, 고금리에 지친 미국 중산층의 **'트레이딩 다운(월마트·코스트코 등 가성비 유통 채널 이동)'**이 뚜렷해 경기민감 소비재보다 필수소비·할인점 1등주의 실적 방어력이 압도적입니다."
        ],
        "previousImplication": "유가 $90 하회 안정이 스태그플레이션 재발을 막는 핵심 안전판으로 작동 중이었음.",
        "newCatalyst": "WTI {{LIVE:wti}} 추가 하향 안정(1개월 {{LIVE:wti_1m}}) 및 추수감사절·블프 소비 시즌 돌입.",
        "updatedImplication": "유가가 $80대 초반에 머무는 한 10월 말($100+) 같은 에너지발 인플레 쇼크 재발 확률은 낮음. 원유 추격 매수를 피하고, 저유가 원가 절감 수혜와 미국 가성비 소비·필수 방어주 중심 포트폴리오를 유지해야 함.",
        "implicationHistory": [
            {"time": "11/21 08:00", "text": "🟢 WTI 3주 연속 하락 안정 & 미국 가계 트레이딩 다운 확인"},
            {"time": "11/23 18:00", "text": "🟢 WTI {{LIVE:wti}}(1개월 {{LIVE:wti_1m}}) 하향 안정 지속 · 인플레 완충재 역할 강화"}
        ],
        "actionPoints": [
            "원유 선물·레버리지 매수 지양: 지정학 뉴스 단기 스파이크 시 추격 진입 금지",
            "소비주 선별 시 고가 임의소비재보다 창고형 할인·필수소비재 및 저유가 수혜 업종(항공·해운·전력) 중심 접근"
        ],
        "sources": ["Yahoo Finance 실시간 CL=F ({{LIVE:wti}})", "Seeking Alpha / TradingEconomics / BofA"]
    },
    {
        "id": "agenda_04",
        "asOfDate": "2026-11-26",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 한국은행 '3.25% 매파 인상(5:2)' 확정! (2026 GDP 3.9%(+0.6%p) · 2027 GDP 4.1%(+1.2%p) 파격 상향! 6개월 점도표 21개 중 15개가 3.50~3.75% 추가 인상 예고!)",
        "title": "[11/26 확정] 한은 기준금리 3.25% 인상(5:2) & 초매파 점도표(상단 3.75%): 2026년 3.9% · 2027년 4.1% 파격 성장 전망의 양면성",
        "subtitle": "2년 만에 3.25% 복귀(황건일·이수형 동결 소수의견)… AI 반도체 수출 호조로 내년 성장률 +1.2%p 대폭 상향했으나 6개월 점도표가 추가 긴축 열어둬",
        "chartImage": "assets/charts/agenda_04.svg",
        "chartConfig": {
            "type": "bar",
            "title": "11/26 한국은행 수정 경제전망(GDP·물가 %) 및 6개월 조건부 금리 점도표(총 21개 분포)",
            "subtitle": "2026 GDP 3.9%(+0.6%p)·2027 GDP 4.1%(+1.2%p) 초강세 전망 속 금통위원 점 21개 중 15개가 3.50%(8개)·3.75%(7개) 추가 인상 지목!",
            "categories": ["2026 GDP전망(%)", "2027 GDP전망(%)", "2026 물가/근원(%)", "현 기준금리(%)", "점도표 3.50%(개)", "점도표 3.75%(개)"],
            "series_name_1": "한은 공식 발표 수치",
            "values_1": [3.9, 4.1, 2.7, 3.25, 8.0, 7.0],
            "color_1": "#e11d48",
            "unit": ""
        },
        "keyMetrics": [
            {"label": "11/26 금통위 최종 결정", "value": "연 3.25% (+25bp 인상 · 5:2)", "change": "2024년 11월 이후 2년 만의 최고 금리 — 황건일·이수형 위원 2명 동결(3.00%) 소수의견"},
            {"label": "파격 수정 경제전망", "value": "2026 GDP 3.9% / 2027 GDP 4.1%", "change": "8월 전망 대비 각각 +0.6%p · +1.2%p 대폭 상향! CPI 2.7%/2.4% · 근원 2.6%/2.6%"},
            {"label": "초매파 6개월 점도표(21점)", "value": "3.25%(6) · 3.50%(8) · 3.75%(7)", "change": "중간값 3.50%, 상단 3.75%로 8월 대비 매파 색채 대폭 강화(21개 중 15개 추가 인상)"}
        ],
        "facts": [
            "11월 26일(목) 한국은행 금융통화위원회가 **기준금리를 연 3.00%에서 3.25%로 25bp 인상(찬성 5 · 동결 소수의견 2명: 황건일·이수형)**했습니다. 7·8월 연속 인상 후 10월 동결로 숨을 고른 지 3개월 만의 긴축 재개이며, 연 3.25%는 2024년 11월 이후 2년 만에 가장 높은 수준입니다.",
            "시장을 놀라게 한 것은 **수정 경제전망과 6개월 점도표**였습니다. 한은은 AI 인프라 투자와 반도체 수출 고공행진이 내수로 파급되는 효과를 반영해 **실질 GDP 성장률 전망을 올해 3.9%(+0.6%p), 내년 4.1%(+1.2%p!)로 파격 상향**했고, 근원물가 전망도 2026·2027년 모두 2.6%(+0.1%p)로 올려 잡았습니다.",
            "특히 금통위원들의 **6개월 후 조건부 금리 점도표(총 21개 점)에서 현 수준 3.25%는 6개에 그친 반면 3.50%가 8개, 3.75%가 7개(총 15개 추가 인상!)**로 찍히며 신현송 총재가 추가 인상 시기를 유연하게 열어두었습니다. 이 때문에 장 초반 4,800선을 넘던 코스피가 상승폭을 반납하고 강보합(4,711.21)에 마감했습니다."
        ],
        "previousImplication": "오늘(11/26) 3.25% 인상 자체보다 6개월 점도표의 추가 인상 시사 여부가 시장 방향을 가를 것으로 예고함 (11/26 모닝).",
        "newCatalyst": "한은 3.25% 인상(5:2) 확정, 2026년 3.9%·2027년 4.1% 파격 성장 전망 및 6개월 점도표 21개 중 15개 추가 인상(3.50~3.75%) 충격.",
        "updatedImplication": "한은의 2027년 **4.1% 성장 전망은 한국 반도체·AI 수출 이익 사이클이 2027년까지 탄탄함을 중앙은행이 보증**한 역대급 펀더멘털 호재인 동시에, **3.50~3.75% 점도표는 부동산·채권·레버리지 투자자에게 명확한 고금리 장기화 경고**임. 따라서 **국내 채권·영끌 부동산 추격 배제, '고배당 은행·금융지주(NIM 수혜) + PER 3~5배 반도체(4.1% 성장 주역)'** 양날개 포트폴리오가 완벽한 정답임.",
        "implicationHistory": [
            {"time": "11/26 08:00", "text": "🚨 오늘 10:00 한은 금통위 D-DAY! 3.25% 인상 및 6개월 점도표 주목"},
            {"time": "11/26 20:00", "text": "🚨 한은 3.25% 매파 인상(5:2) 확정! 2026 GDP 3.9%·2027 4.1% 파격 상향 & 점도표 15/21 추가인상(3.50~3.75%)!"}
        ],
        "actionPoints": [
            "한은 6개월 점도표 상단 3.75% 확인 ➔ 변동형 주담대 보유자는 혼합·주기형 고정금리 대환 최우선 검토",
            "고금리 수혜(4대 금융지주·보험 고배당 분리과세) + 한은이 보증한 4.1% 성장 엔진(SK하이닉스·삼성전자) 바벨 비중 유지"
        ],
        "sources": ["한국은행 공식 통화정책방향·수정경제전망 / 연합뉴스 / 조선일보 / 한겨레 (11/26 3.25% 인상 5:2, GDP 3.9%/4.1%, 점도표 3.25% 6 / 3.50% 8 / 3.75% 7)"]
    },
    {
        "id": "agenda_05",
        "asOfDate": "2026-12-05",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "MAINTAINED",
        "deltaLabel": "🟢 주말 원/달러 서울 마감 '{{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})' 1,322원대 안착! 미 NFP -6,000명 쇼크로 DXY '{{LIVE:dxy}}({{LIVE:dxy_chg}})' 105 하회 & 엔화 160.6~161.1엔 숨고르기!",
        "title": "[12/05 이브닝] 주말 원/달러 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}}) 1,320원대 초강세 방어 & DXY {{LIVE:dxy}}({{LIVE:dxy_chg}}) 105 하회: 다음 주 12/9 FOMC 환전 전략",
        "subtitle": "코스피 -5% 사이드카 날에도 1,322원 철벽 방어한 원화 + NFP -6,000명발 강달러 진정… 연 5.02% 미국채·미국 빅테크 분할 환전 호기!",
        "chartImage": "assets/charts/agenda_05.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "usdkrw",
            "title": "원/달러 환율(USD/KRW) 최근 10거래일 실시간 추이 ({{LIVE:usdkrw}})",
            "subtitle": "실시간 API 연동 차트 · 코스피 사이드카에도 1,322원대 안착({{LIVE:usdkrw}}, {{LIVE:usdkrw_chg}}) · DXY 104.94 후퇴!",
            "labels": ["11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04"],
            "values": [1330.0, 1342.4, 1343.2, 1342.7, 1337.9, 1324.8, 1326.1, 1326.2, 1321.3, 1322.7],
            "unit": "원",
            "color": "#10b981",
            "benchmark_val": 1320.0,
            "benchmark_label": "핵심 분기선 1,320원",
            "badge_text": "LIVE {{LIVE:usdkrw}}"
        },
        "keyMetrics": [
            {"label": "원/달러 주말 마감 (12/05)", "value": "{{LIVE:usdkrw}} ({{LIVE:usdkrw_chg}})", "change": "코스피 -5.01% 동시 사이드카·외인 현물 -9,579억 매도에도 1,322원대 초강세 철벽 방어!"},
            {"label": "NFP -6,000명발 달러 후퇴", "value": "DXY {{LIVE:dxy}} ({{LIVE:dxy_chg}}) / 엔화 160.6~161.1엔", "change": "고용 충격에 미 10년물 5.02%·DXY 104.94로 105선 하향 이탈! 일본 엔화도 161선 아래 숨 고르기"},
            {"label": "한국 투자자 환전 기회", "value": "1,322원 원화 + 구글 4Q 14.5배 · 미국채 5.02%", "change": "미국 증시 급락(SOX -6.4%)과 1,320원대 초강세 원화가 동시에 열린 미국 자산 분할 환전 창구!"}
        ],
        "facts": [
            "주말 기준 **원/달러 환율은 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})**로 1,320원 초반대의 견고한 원화 강세 영역에서 마감했습니다. 전일 서울 정규장에서 코스피 -5.01% 사이드카·외국인 9,579억 매도가 쏟아졌음에도 1,322.7원으로 버텨낸 데 이어, 밤사이 **미국 11월 NFP -6,000명 쇼크**로 역외 변동성까지 빠르게 진정됐습니다.",
            "같은 시각 **달러 인덱스(DXY {{LIVE:dxy}}, {{LIVE:dxy_chg}})**는 장중 105.28 고점에서 **104.94로 105선 아래**로 내려앉았고, **달러/엔(USD/JPY)도 160.64~161.09엔** 범위에서 베센트-가타야마 공조 경계 속에 추가 폭주를 멈췄습니다(Investing.com·FXNX).",
            "미국 증시가 폭락(SOX -6.40%·구글 -2.17%·TSMC -4.69%)할 때 보통 원/달러 환율은 폭등하지만, 이번에는 **'미국 빅테크 조정 + 1,320원대 초강세 원화 + 미 국채 연 5.02%'**라는 드문 조합이 열렸습니다. 다음 주 12/9 FOMC 전후 분할 환전·매수 기회로 적극 활용해야 합니다."
        ],
        "previousImplication": "코스피 -5% 사이드카에도 1,322원대를 철벽 방어한 원화 체력을 확인하며 1,320원대 분할 환전을 권고함 (12/04 이브닝).",
        "newCatalyst": "12/4~5 미 NFP -6,000명 쇼크 ➔ DXY {{LIVE:dxy}}({{LIVE:dxy_chg}}) 105 하회 · 주말 원/달러 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}}) 1,322원대 안착.",
        "updatedImplication": "미국 반도체(SOX -6.4%)가 급락한 날 환율이 **1,322원({{LIVE:usdkrw}})**에 머물러 주는 것은 한국 투자자에게 찾아오는 최고의 **'주가+환율 더블 할인'**임! 다음 주 12/9 FOMC 변동성 구간에서 **1,320원대 원화로 연 5.02% 미국채·구글(4Q 14.5배)·TSMC(1Q×4 20.1배)**를 침착히 분할 확보할 절호기임.",
        "implicationHistory": [
            {"time": "12/04 20:00", "text": "🟡 장중 1,314원대 찍고 사이드카 충격에 1,322.7원 철벽 방어"},
            {"time": "12/05 20:00", "text": "🟢 NFP -6,000명 쇼크에 DXY 104.94(105 하회) · 주말 원/달러 {{LIVE:usdkrw}} 1,322원대 초강세 안착!"}
        ],
        "actionPoints": [
            "주가 급락 + 원/달러 1,322원({{LIVE:usdkrw}}) 더블 할인 구간 — 연 5.02% 1배수 미국채·구글·TSMC 분할 환전 적극 활용",
            "12/9 FOMC 점도표 및 12/18 BOJ 변동성 대비 단기 환투기·레버리지 금지"
        ],
        "sources": ["Yahoo Finance 실시간 KRW=X ({{LIVE:usdkrw}}) & DX-Y.NYB ({{LIVE:dxy}})", "Investing.com / FXNX / BLS (Dec 4-5 soft NFP -6,000 pulls DXY below 105 to 104.94; USD/KRW holds 1,322.7; USD/JPY closes 160.64-161.09)"]
    },

    # ==========================================
    # 섹션 2: 반도체 & AI 빅테크 (06~11)
    # ==========================================
    {
        "id": "agenda_06",
        "asOfDate": "2026-12-05",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 [엔비디아 12/9 데드라인!] SEC 'Form NT 10-Q' 5일 연장 마감 = 다음 주 수요일 '12월 9일(FOMC·브로드컴과 동시!)' & 회계법인 PwC 과거 인증보고서 신뢰 불가 선언! NVDA '{{LIVE:nvda}}({{LIVE:nvda_chg}})'!",
        "title": "[12/05 이브닝] 엔비디아 10-Q 5일 연장 마감 = '12/9(FOMC·브로드컴과 겹쳤다!)' & PwC 과거 감사인증 신뢰 불가 선언: NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}}) 운명의 주",
        "subtitle": "이사회 독립조사(메가스피드·전 임원 행동강령 위반) 속 내부통제 '중대 결함' 공시… 1Q×4 PER 12.8배 초저평가 vs 12/9 기한 내 제출 여부!",
        "chartImage": "assets/charts/agenda_06.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "nvda",
            "title": "엔비디아(NVDA) 최근 10거래일 실시간 주가 추이 ({{LIVE:nvda}})",
            "subtitle": "실시간 API 연동 차트 · 12/4 SEC Form NT 10-Q 연장(12/9 마감)·PwC 과거 인증 신뢰 불가 공시에 {{LIVE:nvda}}({{LIVE:nvda_chg}}) $138 추락!",
            "labels": ["11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04"],
            "values": [146.0, 155.38, 149.30, 149.30, 150.49, 152.55, 156.67, 151.72, 150.57, 138.81],
            "unit": "$",
            "color": "#ef4444",
            "benchmark_val": 140.0,
            "benchmark_label": "이탈 경계선 $140",
            "badge_text": "LIVE {{LIVE:nvda}}"
        },
        "keyMetrics": [
            {"label": "10-Q 5일 연장 최종 마감", "value": "수요일 12월 9일 (FOMC·브로드컴 동시!)", "change": "Form NT 10-Q 5일 연장 기한이 하필 12/9 FOMC·브로드컴 실적과 정면 충돌! 기한 내 제출 여부가 최대 관건"},
            {"label": "내부통제 중대 결함 · PwC", "value": "'PwC 과거 인증보고서 신뢰 불가' 명시", "change": "이사회 독립조사(메가스피드·전 고위임원 윤리강령 위반) 여파 — 단, 기존 발표 재무·매출 수치 재작성은 없음"},
            {"label": "주가 폭락 · 12배대 PER 추락", "value": "{{LIVE:nvda}} ({{LIVE:nvda_chg}}) / 1Q×4 {{LIVE:nvda_per1qx4}}", "change": "4Q {{LIVE:nvda_per4q}}(14.8배) · 1Q×4 12.81배로 추락! 12/9 10-Q 정식 제출 확인 전까지 단독 물타기 금지!"}
        ],
        "facts": [
            "12월 4일(현지시간) **엔비디아(NVDA)**가 SEC에 제출한 **분기보고서 제출 연기 신고서(Form NT 10-Q)**의 세부 내용이 주말 월가를 뒤흔들고 있습니다(SEC·Investing.com·Morningstar). 엔비디아는 5일간의 법정 연장 규정을 활용해 **10-Q 예상 제출 마감일을 다음 주 수요일인 12월 9일**로 설정했는데, 공교롭게도 **연준 FOMC 회의 및 브로드컴(AVGO) 실적 발표와 정확히 같은 날**입니다(Pluang).",
            "더 큰 충격은 내부통제 및 감사인 관련 문구였습니다. 엔비디아는 지난 11월 착수된 **이사회 독립조사(젠슨 황 CEO와 메가스피드 전 임원 관계, 대만 출하 수출통제, 다른 전직 고위 임원들의 행동강령 위반)**를 이유로 재무보고 내부통제에 **'중대 결함(Material Weaknesses)'**을 공시하면서, 투자자들이 **과거 경영진의 내부통제 평가 및 외부 감사인 프라이스워터하우스쿠퍼스(PwC)의 과거 내부통제 인증보고서를 더 이상 신뢰해서는 안 된다**고 밝혔습니다.",
            "유일한 안도 요인은 **'기존 발표 매출·재무 수치의 재작성(Restatement)은 없다'**는 점입니다. **1Q×4 PER {{LIVE:nvda_per1qx4}}(12.81배)**는 역사적 저평가이지만, **12/9 기한 내 10-Q가 무사히 제출되는지 확인하기 전까지는 단독 물타기를 금지하고 거버넌스 청정 코어(구글 4Q 14.5배·TSMC 1Q×4 20.1배·K-메모리)**에 집중해야 합니다."
        ],
        "previousImplication": "Form NT 10-Q 지연과 내부통제 중대 결함 공시를 짚으며 10-Q 정상 제출 확인 전까지 엔비디아 단독 물타기 금지를 권고함 (12/05 모닝).",
        "newCatalyst": "12/5 확인: 엔비디아 10-Q 5일 연장 최종 마감 = 12월 9일(FOMC·브로드컴과 동시!) & 외부감사인 PwC 과거 내부통제 인증보고서 신뢰 불가 선언.",
        "updatedImplication": "엔비디아의 **10-Q 최종 제출 마감일(12/9)**이 FOMC·브로드컴 실적·한국 만기일과 한날에 겹치면서 다음 주 수~목요일이 사상 초유의 변동성 정점이 됨! **12/9 기한 내 10-Q 정상 제출(재작성 없음 재확인)** 시 12.8배 저평가 반등이 나올 수 있으나, 미제출·추가 연기 위험을 피하기 위해 **제출 확인 전까지 엔비디아 단독 물타기 금지 + 구글·TSMC·K-메모리 우선 분할** 원칙을 고수해야 함.",
        "implicationHistory": [
            {"time": "12/05 08:00", "text": "🚨 SEC Form NT 10-Q 지연 & 내부통제 중대 결함 시인! NVDA $138.81(-7.81%) 추락"},
            {"time": "12/05 20:00", "text": "🚨 엔비디아 10-Q 5일 연장 마감 = 12/9(FOMC·브로드컴 동시!) & PwC 과거 인증 신뢰 불가 명시!"}
        ],
        "actionPoints": [
            "12월 9일(수) 10-Q 정식 제출 및 재무 재작성 없음 최종 확인 전까지 엔비디아({{LIVE:nvda}}) 성급한 단독 물타기 금지",
            "신규 현금 20% 탄약은 거버넌스 청정 AI 3대 코어(구글 4Q {{LIVE:google_per4q}} · TSMC 1Q×4 {{LIVE:tsm_per1qx4}} · K-메모리 4배대)에 우선 배분"
        ],
        "sources": ["SEC Form NT 10-Q / Investing.com / Morningstar / Pluang (Dec 4-5 Nvidia 5-day 10-Q filing extension deadline set for Wed Dec 9; prior management control assessments & PwC auditor attestation reports no longer reliable; board probe includes former executives' code-of-conduct violations)"]
    },
    {
        "id": "agenda_07",
        "asOfDate": "2026-12-04",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 '21만전자·140만닉스' 장초반 돌파 뒤 '오픈AI 쇼크' 직격탄! 삼성전자 188,800원(-6.07% · 실시간 {{LIVE:samsung}} {{LIVE:samsung_chg}}) · SK하이닉스 1,253,000원(-6.28% · 실시간 {{LIVE:skhynix}} {{LIVE:skhynix_chg}}) — 1Q×4 4.1배·4Q 4.7배 재진입!",
        "title": "[12/04 마감] '21만전자·140만닉스' 타진 뒤 오픈AI 쇼크 급락! 삼성 188,800원(-6.07%)·SK 1,253,000원(-6.28%) vs 아마존·구글 삼성 2나노 파운드리 타진",
        "subtitle": "WSJ 오픈AI 매출 정체 보도에 외인 차익 투매 폭발… 그러나 삼성 1Q×4 {{LIVE:samsung_per1qx4}}·SK 4Q {{LIVE:skhynix_per4q}} 초저평가 복귀 & 2나노 빅테크 호재!",
        "chartImage": "assets/charts/agenda_07.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "samsung",
            "title": "삼성전자(005930) 최근 10거래일 실시간 주가 추이 ({{LIVE:samsung}})",
            "subtitle": "실시간 API 연동 차트 · 12/4 장초반 21만 원 타진 후 오픈AI 쇼크에 정규장 188,800원(-6.07%) · 실시간 {{LIVE:samsung}}({{LIVE:samsung_chg}})",
            "labels": ["11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04"],
            "values": [195000, 189400, 170700, 171300, 179100, 191700, 193200, 195500, 201000, 188800],
            "unit": "원",
            "color": "#ef4444",
            "benchmark_val": 190000.0,
            "benchmark_label": "공방 기준선 190,000원",
            "badge_text": "LIVE {{LIVE:samsung}}"
        },
        "keyMetrics": [
            {"label": "12/04 삼성전자 급반전 마감", "value": "정규 188,800원(-6.07%) / {{LIVE:samsung}} ({{LIVE:samsung_chg}})", "change": "장 초반 21만 원 타진 후 정오 WSJ 오픈AI 쇼크로 6%대 급락 — 1Q×4 PER {{LIVE:samsung_per1qx4}}(4.1배!) 재진입"},
            {"label": "12/04 SK하이닉스 급반전 마감", "value": "정규 1,253,000원(-6.28%) / {{LIVE:skhynix}} ({{LIVE:skhynix_chg}})", "change": "장 초반 140만 원 시도 무산 후 동반 급락 — 4Q PER {{LIVE:skhynix_per4q}}(4.7배!) 다시 4배대 초저평가!"},
            {"label": "물밑 초대형 파운드리 호재", "value": "아마존(Graviton 6)·구글(Axion 3) 삼성 2나노 타진", "change": "TSMC 3나노 캐파 한계로 하이퍼스케일러들이 2027~28 서버 CPU 세컨드소스로 삼성 2나노 검토 보도!"}
        ],
        "facts": [
            "12월 4일(금) 한국 반도체 투톱은 천국과 지옥을 오갔습니다. 간밤 SOX +3.90%(10,002)·마이크론 +5.8% 훈풍에 장 초반 **삼성전자가 21만 원, SK하이닉스가 140만 원**을 타진했으나, 정오 무렵 터진 **WSJ '오픈AI 매출 정체($500억 · 4Q 목표 -20% 미달)' 쇼크**에 외국인 차익 매물이 쏟아지며 **삼성전자는 -6.07% 급락한 188,800원(실시간 {{LIVE:samsung}}, {{LIVE:samsung_chg}})**, **SK하이닉스는 -6.28% 내린 1,253,000원(실시간 {{LIVE:skhynix}}, {{LIVE:skhynix_chg}})**으로 마감했습니다(조선일보·YTN·머니투데이).",
            "오늘 아침 본 브리핑이 **'6연승 직후 SOX 훈풍 개장 갭상승 추격·신용 매수 절대 금지 + 현금 20% 바벨 사수'**를 강력 경고한 이유가 불과 몇 시간 만에 100% 입증됐습니다. 장 초반 21만·140만 원에 추격한 물량이 하루 만에 -10% 안팎 손실에 갇힌 반면, 현금을 지킨 투자자에게는 다시 **삼성 1Q×4 {{LIVE:samsung_per1qx4}}(4.1배) · SK 4Q {{LIVE:skhynix_per4q}}(4.7배)**라는 바겐세일이 열렸습니다.",
            "게다가 오픈AI 부진의 상당 부분은 경쟁사 **앤트로픽(+8.28% 신고가)·구글(자체 TPU 2027 서버 1위 전망)**으로 AI 점유율이 이동한 결과이며, 업계에서는 **아마존(Graviton 6)과 구글(Axion 3)이 TSMC 3나노 병목에 대비해 2027~28년 서버 CPU 세컨드소스로 삼성 2나노 파운드리를 검토 중**이라는 초대형 호재까지 전해졌습니다(Migovi). 오늘 밤 NFP·미국장 소화 확인 후 분할 대응할 자리입니다."
        ],
        "previousImplication": "SOX +3.90%·마이크론 +5.8% 훈풍 속에서도 6연승 직후 개장 갭상승 추격·신용 매수 금지 및 현금 20% 바벨을 강조함 (12/04 모닝).",
        "newCatalyst": "12/4 장초반 21만·140만 타진 후 WSJ 오픈AI 쇼크에 삼성 188,800원(-6.07%)·SK 1,253,000원(-6.28%) 급락 vs 아마존·구글 삼성 2나노 검토 보도.",
        "updatedImplication": "아침에 경고한 **'개장 갭상승 추격 절대 금지'**가 21만·140만 고점 함정을 완벽히 피해냄! 오픈AI 단독 부진이지 AI 전체 붕괴(앤트로픽·구글·마이크론 호황)가 아니므로 **1Q×4 4.1배(삼성)·4Q 4.7배(SK)** 투매는 공포가 아니라 기회임 — 단, 오늘 밤(22:30) 미 NFP와 뉴욕장 오픈AI 쇼크 반응을 확인한 뒤 **월요일 이후 보유 현금 20% 탄약으로 침착히 분할 매수**할 것!",
        "implicationHistory": [
            {"time": "12/03 20:00", "text": "🏆 삼성 201,000원(종가 20만전자) · SK 1,337,000원(종가 130만닉스) 6연승 탈환"},
            {"time": "12/04 20:00", "text": "🚨 장초반 21만·140만 타진 뒤 오픈AI 쇼크 직격! 삼성 188,800원(-6.07%)·SK 1,253,000원(-6.28%) 급락(4배대 PER 복귀)!"}
        ],
        "actionPoints": [
            "오늘 밤 22:30 미 NFP 및 뉴욕 반도체장 오픈AI 쇼크 1차 소화 확인 전까지 성급한 장외·야간 몰빵 자제",
            "삼성(1Q×4 {{LIVE:samsung_per1qx4}})·SK(4Q {{LIVE:skhynix_per4q}}) 4배대 재진입 + 아마존·구글 2나노 타진 ➔ 월요일 이후 현금 20% 분할 투입 준비"
        ],
        "sources": ["Naver / Yahoo Finance 실시간 005930 ({{LIVE:samsung}}) & 000660 ({{LIVE:skhynix}})", "조선일보 / YTN / 머니투데이 / Migovi (12/04 삼성전자 188,800원 -6.07%, SK하이닉스 1,253,000원 -6.28%; Amazon Graviton 6 & Google Axion 3 eyeing Samsung 2nm foundry)"]
    },
    {
        "id": "agenda_08",
        "asOfDate": "2026-12-05",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🟡 TSMC '{{LIVE:tsm}}({{LIVE:tsm_chg}})' $358선 동반 급락(1Q×4 PER {{LIVE:tsm_per1qx4}} 20배 진입!) — 그러나 같은 날 트럼프 대통령 피닉스 방문 '총 $3,650억(미 역사 최대 산업투자) · Fab Five 착공' 초대형 축포!",
        "title": "[12/05 모닝] TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}) SOX -6.4% 여파로 $358 눌림(1Q×4 20배!) vs 트럼프 피닉스 방문 '미 투자 $3,650억 · Fab Five 착공' 역사적 동맹",
        "subtitle": "애플·엔비디아·AMD·퀄컴·브로드컴 수뇌부 총집결한 피닉스 900에이커 남부 캠퍼스 착공… 정치·오픈AI 노이즈 속 황금 분할 구간 진입!",
        "chartImage": "assets/charts/agenda_08.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "tsm",
            "title": "TSMC(TSM) 최근 10거래일 실시간 주가 추이 ({{LIVE:tsm}})",
            "subtitle": "실시간 API 연동 차트 · 12/4 SOX -6.40% 투매에 {{LIVE:tsm}}({{LIVE:tsm_chg}}, 1Q×4 {{LIVE:tsm_per1qx4}}) $358선 분할 매수권 진입!",
            "labels": ["11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04"],
            "values": [355.0, 349.20, 342.34, 342.34, 353.34, 365.37, 378.32, 370.61, 376.05, 358.41],
            "unit": "$",
            "color": "#06b6d4",
            "benchmark_val": 360.0,
            "benchmark_label": "분할 매수선 $360",
            "badge_text": "LIVE {{LIVE:tsm}}"
        },
        "keyMetrics": [
            {"label": "TSMC 동반 조정 & 20배 PER", "value": "{{LIVE:tsm}} ({{LIVE:tsm_chg}})", "change": "4Q PER {{LIVE:tsm_per4q}} · 1Q×4 PER {{LIVE:tsm_per1qx4}}(20배!) — NVDA(-7.8%)·AMD(-8.0%)·SOX(-6.4%) 대비 선방!"},
            {"label": "트럼프 × TSMC 역대 최대 투자", "value": "미 총투자 $3,650억 · 피닉스 'Fab Five' 착공", "change": "12/4 트럼프 대통령 아리조나 피닉스 직접 방문 — '미국 역사상 최대 산업투자' 선언 & 900에이커 확장 착공!"},
            {"label": "빅테크 총출동 고객사 동맹", "value": "애플·엔비디아·AMD·퀄컴·브로드컴 집결", "change": "미국 본토 팹 생산으로 관세·지정학·단일 칩사 거버넌스 리스크를 모두 차단하는 절대 중립 파운드리 코어!"}
        ],
        "facts": [
            "12월 4일(현지시간) 뉴욕 반도체 지수(SOX)가 오픈AI 쇼크와 엔비디아 10-Q 제출 연기로 -6.40% 폭락한 가운데, **TSMC(TSM) 역시 {{LIVE:tsm_chg}} 하락한 {{LIVE:tsm}}**로 밀리며 우리가 분할 매수 대기 구간으로 제시했던 $350~$365 영역(1Q×4 PER **{{LIVE:tsm_per1qx4}} · 20.1배**)에 진입했습니다.",
            "정작 같은 날 애리조나주 피닉스에서는 TSMC의 장기 패권을 못 박는 역사적 이벤트가 열렸습니다. **도널드 트럼프 미국 대통령이 직접 피닉스 캠퍼스를 방문해 TSMC의 미국 총투자 약속이 $3,650억(약 480조 원, 미국 역사상 최대 산업투자)에 달했다고 발표하고, 900에이커 규모 남부 캠퍼스 확장인 'Fab Five' 착공식**을 주재했습니다(Al Jazeera·AA·KTAR).",
            "행사장에는 **애플·엔비디아·AMD·퀄컴·브로드컴** 등 미국 핵심 빅테크 경영진이 총출동해 미국 내 선단 칩 생산 동맹을 과시했습니다. 엔비디아의 내부통제·10-Q 리스크나 오픈AI 부진과 무관하게 **미국 정부·모든 빅테크가 줄을 서는 절대 중립 코어(1Q×4 20배)**를 원/달러 1,318원 초강세로 분할 확보할 최적기입니다."
        ],
        "previousImplication": "멀티벤더 수혜를 확인하며 12/4 NFP 변동성으로 $365~$370 구간 되돌림 출현 시 분할 보강을 우선 검토하자고 권고함 (12/04 모닝).",
        "newCatalyst": "12/4 SOX -6.40% 동반 조정으로 TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}, 1Q×4 20.1배) $358 진입 vs 트럼프 피닉스 방문 '$3,650억 · Fab Five 착공' 초대형 호재.",
        "updatedImplication": "어제 예고했던 **$360대 눌림목($358.41 · 1Q×4 PER {{LIVE:tsm_per1qx4}})**이 정확히 찾아왔고, 같은 날 **트럼프 대통령의 피닉스 '$3,650억 Fab Five 착공'**으로 미 관세·정치 리스크마저 완전히 제거됨! 엔비디아 10-Q 리스크가 걷힐 때까지 **가장 안전하고 확실한 글로벌 AI 코어 1순위(TSMC · 구글)**로 현금 20% 탄약을 12/9 FOMC 전후 나눠 담을 절호의 타이밍임.",
        "implicationHistory": [
            {"time": "12/04 08:00", "text": "🟢 TSMC $376.05(+1.47%) 반등($365~$370 되돌림 시 분할 보강 예고)"},
            {"time": "12/05 08:00", "text": "🟡 SOX -6.4%에 TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}) $358 진입(1Q×4 20배!) vs 트럼프 피닉스 '$3,650억 Fab Five' 착공!"}
        ],
        "actionPoints": [
            "트럼프 피닉스 '$3,650억' 공식 확증 + 1Q×4 PER {{LIVE:tsm_per1qx4}}(20배) ➔ 글로벌 AI 최우선 중립 코어로 분할 보강 개시",
            "원/달러 {{LIVE:usdkrw}}(1,318원대) 초강세 활용: 다음 주 12/9 FOMC·브로드컴 실적 전후 2~3회 나눠 분할 매집"
        ],
        "sources": ["Yahoo Finance / CNBC 실시간 TSM ({{LIVE:tsm}})", "Al Jazeera / AA / KTAR / AP (Dec 4 President Trump visits Phoenix for TSMC 'Fab Five' 900-acre south campus groundbreaking, announces $365B total US investment joined by Apple, Nvidia, AMD, Qualcomm, Broadcom)"]
    },
    {
        "id": "agenda_09",
        "asOfDate": "2026-12-01",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 SK하이닉스 '자사주 1일 매수 주문 35만주 ➔ 70만주 2배 확대' 파격 발표! (전일 +11.44% 폭등 124만 원 돌파 · 실시간 {{LIVE:skhynix}} · 4Q PER {{LIVE:skhynix_per4q}} · 간밤 SOX +2.74% 겹호재!)",
        "title": "[12/01 모닝] SK하이닉스 +11.44% 폭등의 결정적 비밀: '1일 자사주 매수 한도 35만 ➔ 70만 주 2배 확대' & 간밤 SOX +2.74% 겹호재",
        "subtitle": "금융위 자사주 규제 완화(11/24~)를 즉각 실전 가동한 역대급 주주환원… 124만 원대({{LIVE:skhynix}})서도 4Q PER {{LIVE:skhynix_per4q}}(4.6배) 초저평가!",
        "chartImage": "assets/charts/agenda_09.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "skhynix",
            "title": "SK하이닉스(000660) 최근 10거래일 실시간 주가 추이 ({{LIVE:skhynix}})",
            "subtitle": "실시간 API 연동 차트 · 11/30 자사주 2배 확대 발표와 외인 폭풍 매수에 +11.44% 폭등({{LIVE:skhynix}})",
            "labels": ["11/13", "11/16", "11/17", "11/18", "11/19", "11/24", "11/25", "11/26", "11/27", "11/30"],
            "values": [1220000, 1205000, 1190000, 1185000, 1175000, 1158000, 1030000, 1053000, 1110000, 1237000],
            "unit": "원",
            "color": "#ec4899",
            "benchmark_val": 1200000.0,
            "benchmark_label": "돌파 성공선 120만원",
            "badge_text": "LIVE {{LIVE:skhynix}}"
        },
        "keyMetrics": [
            {"label": "파격 주주환원 실탄", "value": "1일 자사주 주문 35만 ➔ 70만 주(2배!)", "change": "시사저널e: 금융위 1일 자사주 한도 완화 정책을 가장 공격적으로 활용하며 하방 수급 철벽 구축"},
            {"label": "현 주가 · 실시간 분기 PER", "value": "{{LIVE:skhynix}} / 4Q {{LIVE:skhynix_per4q}}", "change": "1Q×4 {{LIVE:skhynix_per1qx4}} · 11/25 103만 원 저점 대비 3일 만에 +21% 급등하고도 글로벌 7대 빅테크 최저 PER"},
            {"label": "오늘(12/1) 추가 훈풍", "value": "간밤 SOX +2.74% · TSMC +3.40%", "change": "오전 11:00 한국 11월 수출(+90~95% 전망, 반도체 절반 견인) 발표까지 겹치며 강세 동력 유지"}
        ],
        "facts": [
            "11월 30일 SK하이닉스 주가가 하루 만에 **+11.44% 대폭등(실시간 {{LIVE:skhynix}})**하며 124만 원선을 돌파한 핵심 배경이 확인됐습니다. SK하이닉스는 **자사주 일일 매수 주문 수량을 기존 35만 주에서 70만 주로 단숨에 2배 확대**하는 파격적인 주주환원 결정을 내놓았습니다(시사저널e).",
            "금융위가 11월 24일부터 3개월간 1일 자사주 매수 한도를 완화해 주자, SK하이닉스가 즉각 일일 매입 속도를 2배로 끌어올려 외국인(+2조 8,860억 코스피 순매수)의 대규모 매수세와 완벽한 수급 시너지를 일으킨 것입니다.",
            "간밤 뉴욕에서도 **SOX(+2.74%)·TSMC(+3.40%)·구글(+7.35%)·앤트로픽(+15.86%)**이 연쇄 폭등했고 오늘 오전 11시에는 반도체가 절반 가까이 견인한 **한국 11월 수출입동향**이 발표됩니다. **4Q PER {{LIVE:skhynix_per4q}}** 코어 물량을 단단히 지키되, 단기 3일 +21% 급등 직후 신용 추격만 피하면 됩니다."
        ],
        "previousImplication": "어제 +11.44% 폭등(124만 원 돌파)을 확인하며 4Q PER 4.6배 코어 보유 및 추격 금지를 권고함 (11/30).",
        "newCatalyst": "SK하이닉스 '1일 자사주 매수 주문량 35만 주 ➔ 70만 주 2배 확대' 확인 + 간밤 뉴욕 SOX +2.74%·TSMC +3.40% 연쇄 폭등.",
        "updatedImplication": "자사주 일일 70만 주(하루 약 8,700억 원 규모 매수 여력!)라는 초강력 수급 방패가 가동된 이상, 조정 시마다 하방 경직성이 과거와 완전히 달라짐! **4Q PER {{LIVE:skhynix_per4q}}** 코어 물량은 흔들림 없이 추세 보유하고, 12/4 미 NFP 눌림이 올 때만 분할 추가해야 함.",
        "implicationHistory": [
            {"time": "11/30 20:00", "text": "🟢 하루 +11.44%(124만 원 돌파) 대폭발! 3일 만에 +21% 완승"},
            {"time": "12/01 08:00", "text": "🟢 자사주 1일 매수 한도 '35만 ➔ 70만 주 2배 확대' 파격 가동 확인 + 간밤 SOX +2.74% 겹호재!"}
        ],
        "actionPoints": [
            "1일 70만 주 자사주 매입 수급 방패 + 4Q PER {{LIVE:skhynix_per4q}} ➔ SK하이닉스 최우선 코어 보유 유지",
            "단기 3일 +21% 폭등 구간 신규 신용·추격 매수 금지 — 12/4 미 NFP·12/8~9 FOMC 눌림 시 분할 추가"
        ],
        "sources": ["Naver Finance 실시간 000660 ({{LIVE:skhynix}})", "시사저널e / 뉴스핌 / 이데일리 (SK하이닉스 1일 자사주 매수 주문 35만주➔70만주 2배 확대, +11.44% 마감)"]
    },
    {
        "id": "agenda_10",
        "asOfDate": "2026-12-05",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 SOX -6.4%·NVDA -7.8% 대폭락장 속 구글(Alphabet 통합) '{{LIVE:google}}({{LIVE:google_chg}})' $285선 철벽 방어 & '4Q PER {{LIVE:google_per4q}}(14.5배!)' — 예고했던 $285 황금 분할 타점 정확 도착!",
        "title": "[12/05 모닝] 구글(Alphabet) {{LIVE:google}}({{LIVE:google_chg}}) $285 황금 타점 도착! SOX -6.4%·NVDA -7.8% 폭락 속 최강 방어력 & 4Q PER {{LIVE:google_per4q}}(14.5배)",
        "subtitle": "오픈AI 매출 정체·NVDA 10-Q 쇼크와 무관한 풀스택 현금 머신 + 지분 보유 앤트로픽({{LIVE:anthropic}}, +4.1% 나스닥100 편입!) 평가익 폭증!",
        "chartImage": "assets/charts/agenda_10.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/05 블랙프라이데이 폭락장 속 구글(Alphabet 통합 · {{LIVE:google}}, 4Q PER {{LIVE:google_per4q}}) 4대 절대 우위",
            "subtitle": "엔비디아(-7.81%)·AMD(-8.01%)·오라클(-9%+)이 초토화된 날, 구글은 -2.17% 선방하며 4Q 14.5배 최적 매수 구간 진입!",
            "center_label": "구글 {{LIVE:google}} 선방\n4Q PER 14.5배 황금타점!",
            "badge_text": "GOOGL {{LIVE:google}}",
            "nodes": [
                {"title": "블랙프라이데이 최강 방어력", "metric": "{{LIVE:google}} ({{LIVE:google_chg}})", "desc": "SOX -6.40%·NVDA -7.81%·AMD -8.01% 폭락장서 -2.17%로 선방하며 예고했던 $285 황금 분할 구간 정확 도착!", "color": "#4285f4"},
                {"title": "4Q PER 14.5배 초안전마진", "metric": "4Q {{LIVE:google_per4q}} / 1Q×4 {{LIVE:google_per1qx4}}", "desc": "알파벳 A+C 통합 4Q PER 14.5배 — 검색·클라우드 자체 현금흐름으로 오픈AI식 현금소진($450억) 리스크 0%!", "color": "#059669"},
                {"title": "앤트로픽 나스닥100 편입 +4.1%", "metric": "구글 $100억 지분 가치 급등", "desc": "구글이 $100억을 투자한 앤트로픽({{LIVE:anthropic}})이 폭락장서 나홀로 +4.10%($126) 6연승 신고가 질주!", "color": "#d97706"},
                {"title": "2027 AI 서버 1위 · 거버넌스 청정", "metric": "자체 TPU · 웨이모 · Axion 3", "desc": "엔비디아 10-Q 거버넌스 리스크 무관 + 2027 고급 AI 서버 출하 엔비디아 추월 전망(DigiTimes)!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "구글 주가 (12/04 마감)", "value": "{{LIVE:google}} ({{LIVE:google_chg}})", "change": "SOX -6.40%·NVDA -7.81% 폭락장서 -2.17% 탁월한 방어 — 예고했던 $285~$292 분할 매수권 하단 도착!"},
            {"label": "실시간 분기 PER (A+C통합)", "value": "4Q {{LIVE:google_per4q}} / 1Q×4 {{LIVE:google_per1qx4}}", "change": "4Q PER 14.5배로 재차 낮아진 미국 빅테크 최강 가성비 — 원/달러 1,318원 초강세와 결합한 더블 할인!"},
            {"label": "오픈AI 쇼크 최대 반사이익", "value": "앤트로픽({{LIVE:anthropic}}) 나스닥100 + 자체 TPU", "change": "오픈AI 매출 정체·$450억 현금소진 위기 속 탄탄한 자체 현금흐름·제미나이·앤트로픽 지분 보유로 완승!"}
        ],
        "facts": [
            "12월 4일(현지시간) 뉴욕 AI·반도체 섹터가 오픈AI 쇼크와 엔비디아 10-Q 제출 연기로 초토화(SOX -6.40% · NVDA -7.81% · AMD -8.01% · 오라클 -9%+)된 가운데, **구글(Alphabet A+C 통합)은 {{LIVE:google_chg}} 하락한 {{LIVE:google}}**로 눈에 띄는 방어력을 발휘하며 우리가 예고했던 **$285 황금 분할 타점**에 정확히 내려왔습니다.",
            "오픈AI의 $450억 현금소진과 코어위브·오라클의 과도한 부채 투자에 시장이 경기를 일으킬수록, **자체 검색·유튜브·클라우드 현금흐름으로 AI 데이터센터를 자체 조달하고 자체 칩(TPU·Axion 3)까지 생산하는 구글(4Q PER {{LIVE:google_per4q}} · 14.5배)**의 안전마진이 압도적으로 돋보입니다.",
            "더불어 구글이 $100억을 투자한 **앤트로픽(ANT)이 나스닥100 패스트트랙 편입 호재로 간밤 폭락장에서도 홀로 +4.10%({{LIVE:anthropic}})** 폭등해 지분 가치까지 커졌습니다. **원/달러 1,318원({{LIVE:usdkrw}}) + 구글 $285(4Q 14.5배)** 조합은 다음 주 12/9 FOMC 전후 보유 현금 20%를 투입할 미국 빅테크 1순위입니다."
        ],
        "previousImplication": "구글 4Q PER 14.8배 안전마진을 강조하며 $285~$292 구간 눌림 시 최우선 분할 매수를 권고함 (12/04 모닝).",
        "newCatalyst": "12/4 SOX -6.40%·NVDA -7.81% 대폭락 속 구글 {{LIVE:google}}({{LIVE:google_chg}}) $285.39(4Q 14.5배) 선방 & 앤트로픽 나스닥100 편입 +4.10% 신고가.",
        "updatedImplication": "예고했던 **$285 황금 타점(4Q PER {{LIVE:google_per4q}} · 14.5배)**이 원/달러 **1,318원({{LIVE:usdkrw}})** 초강세와 정확히 겹쳐서 찾아옴! 엔비디아 10-Q 리스크와 오픈AI 현금소진 리스크에서 100% 자유로운 **미국 빅테크 1순위 코어**로서 다음 주 12/9 FOMC 전후 2~3회 나눠 적극 분할 매집할 최적기임.",
        "implicationHistory": [
            {"time": "12/04 08:00", "text": "🟢 구글 $291 지지 · '2027 AI 서버 출하 엔비디아 추월' 전망($285~$292 분할 매수 대기)"},
            {"time": "12/05 08:00", "text": "🟢 SOX -6.4%·NVDA -7.8% 폭락 속 구글 {{LIVE:google}}({{LIVE:google_chg}}) $285 황금 타점(4Q 14.5배) 도착!"}
        ],
        "actionPoints": [
            "미국 AI 빅테크 최우선 분할 매수 1순위 — 구글({{LIVE:google}}, 4Q PER {{LIVE:google_per4q}}) 12/9 FOMC 전후 2~3회 분할 추가",
            "원/달러 {{LIVE:usdkrw}}(1,318원대) 더블 할인 활용: 구글 + TSMC(1Q×4 20.1배) 거버넌스 청정 듀오 중심 확대"
        ],
        "sources": ["Yahoo Finance / CNBC 실시간 GOOGL ({{LIVE:google}}) & ANT ({{LIVE:anthropic}})", "TradingKey / MLQ (Dec 4 Alphabet holds up far better at -2.17% amid -6.4% SOX & -7.8% NVDA sell-off while stake in Anthropic surges +4.10% on Nasdaq 100 inclusion)"]
    },
    {
        "id": "agenda_11",
        "asOfDate": "2026-12-05",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🚀 [폭락장 유일한 영웅!] '앤트로픽(ANT) {{LIVE:anthropic}}({{LIVE:anthropic_chg}})' 나스닥100 패스트트랙 편입(JP모건 '$127억 패시브 매수' 추산!)으로 6연승 신고가($126!) vs AMD {{LIVE:amd}}({{LIVE:amd_chg}}) -8% 급락!",
        "title": "[12/05 모닝] AI 폭락장 유일한 영웅 '앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}})' 나스닥100 편입($127억 패시브!) 6연승 vs AMD {{LIVE:amd}}({{LIVE:amd_chg}}) 고밸류 폭락!",
        "subtitle": "오픈AI 매출 정체 반사이익 + 12/11 나스닥100 편입 발표(12/21 발효) 수급 폭탄! 반면 어제 경고한 'AMD 105배 고밸류 추격 금지' -8% 급락으로 대적중!",
        "chartImage": "assets/charts/agenda_11.svg",
        "chartConfig": {
            "type": "bar",
            "title": "12/04 뉴욕 AI 6대장 블랙프라이데이 희비 (%) — '앤트로픽(+4.10%)'만 홀로 폭등 vs 전 종목 초토화!",
            "subtitle": "오픈AI 쇼크와 NVDA 10-Q 연기로 전 반도체가 -5~-8% 폭락한 날, 나스닥100 편입 앞둔 앤트로픽만 +4.10%($126) 6연승 신화!",
            "categories": ["앤트로픽(나홀로↑)", "구글($285선방)", "TSMC($358)", "SOX 반도체", "엔비디아($138)", "AMD($451)"],
            "series_name_1": "12월 4일 뉴욕 정규장 등락률 (%)",
            "values_1": [4.10, -2.17, -4.69, -6.40, -7.81, -8.01],
            "color_1": "#d97706",
            "unit": "%"
        },
        "keyMetrics": [
            {"label": "앤트로픽(ANT) 6연승 역대최고", "value": "{{LIVE:anthropic}} ({{LIVE:anthropic_chg}})", "change": "공모가($83) 대비 +51.8% 폭주! 나스닥100 패스트트랙 편입(12/11 발표 · 12/21 발효) ➔ JP모건 $127억 패시브 추산!"},
            {"label": "AMD 105배 추격금지 대적중!", "value": "{{LIVE:amd}} ({{LIVE:amd_chg}})", "change": "전일 $490(+7.14%)에서 '105배 고밸류 추격 금지' 경고 하루 만에 -8.01% 급락하며 전일 상승분 전액 반납!"},
            {"label": "실시간 분기 PER 냉정 점검", "value": "AMD 4Q {{LIVE:amd_per4q}} / ANT {{LIVE:anthropic_per4q}}", "change": "AMD 1Q×4 {{LIVE:amd_per1qx4}}(76배) 여전한 고밸류 · 앤트로픽 적자(패시브 수급 랠리) ➔ 간접 수혜 구글(14.5배) 압승!"}
        ],
        "facts": [
            "12월 4일(현지시간) 뉴욕 AI·반도체 시장이 피바다(SOX -6.40% · NVDA -7.81% · AMD -8.01% · 오라클 -9%+)가 된 날, **앤트로픽(ANT)은 홀로 {{LIVE:anthropic_chg}} 급등한 {{LIVE:anthropic}}**로 파죽의 **6거래일 연속 상승·사상 최고가(공모가 $83 대비 +51.8%)**를 갈아치웠습니다(Forbes·TradingKey·Moomoo).",
            "앤트로픽의 압도적 독주에는 두 가지 초대형 엔진이 작동했습니다: ① WSJ 보도로 드러난 **최대 라이벌 오픈AI의 매출 정체($500억)와 GPT-6.2 부진의 직접 반사이익(기업용 클로드 점유율 급상승)**, ② 상장 직후 **나스닥 100 지수 패스트트랙 편입 임박(12월 11일 발표 · 12월 21일 발효 예정)**에 따른 패시브 수급 폭탄입니다. **JP모건은 앤트로픽 편입 시 약 $127억(약 17조 원) 규모의 패시브 펀드 매수세**가 유입될 것으로 추산했습니다(CoinPaper·XTB).",
            "반면 어제 아침 본 브리핑이 **'4Q PER 105배 고밸류 단기 과열 추격 절대 금지'**를 경고했던 **AMD는 하루 만에 {{LIVE:amd_chg}} 폭락한 {{LIVE:amd}}**로 어제 급등분(+7.14%)을 고스란히 토해냈습니다. 적자주 앤트로픽(12/21 편입 발효 후 수급 피크 경계)이나 고PER AMD 추격 대신, **앤트로픽 지분 $100억을 보유한 저PER 구글(4Q 14.5배)·TSMC(1Q×4 20.1배)**로 안전하게 과실을 먹는 전략이 정석입니다."
        ],
        "previousImplication": "앤트로픽 5연승(적자)·AMD 105배 고밸류 추격 매수를 강력 경고하고 저PER TSMC·구글·K-메모리 집중을 권고함 (12/04 모닝).",
        "newCatalyst": "12/4 폭락장 속 앤트로픽 나스닥100 패스트트랙 편입(JP모건 $127억 패시브 추산) ➔ {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) 6연승 신고가 vs AMD {{LIVE:amd}}({{LIVE:amd_chg}}) 폭락!",
        "updatedImplication": "어제 경고한 **'AMD 105배 추격 금지'**가 하루 만의 -8.01% 폭락으로 100% 적중함! 한편 **앤트로픽(+4.10% · $126)**은 12/11 나스닥100 편입 발표·12/14 침묵기간 종료·12/21 편입 발효까지 단기 수급 모멘텀이 강하나 적자 상태의 +52% 급등 구간이므로, 직접 추격보다 **앤트로픽 최대 지분 수혜주인 구글(4Q 14.5배)**과 **파운드리 TSMC(1Q×4 20.1배)**로 안전하게 투자하는 것이 압도적으로 우월함!",
        "implicationHistory": [
            {"time": "12/04 08:00", "text": "🚀 앤트로픽 $121(+8.28%) & AMD $490(+7.14% — 105배 추격 금지 경고!)"},
            {"time": "12/05 08:00", "text": "🚀 나스닥100 편입($127억 패시브!) 앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) 6연승 신고가 vs AMD -8.01% 폭락!"}
        ],
        "actionPoints": [
            "AMD(-8.01%, 여전히 4Q {{LIVE:amd_per4q}} 고밸류) · 앤트로픽(적자 +52% 급등 · 12/21 편입 후 셀온 경계) 직접 추격 금지",
            "앤트로픽 $100억 지분 수혜 + 4Q PER 14.5배 안전마진의 구글({{LIVE:google}}) & TSMC({{LIVE:tsm}}) 분할 매집 집중"
        ],
        "sources": ["CNBC / Yahoo Finance 실시간 ANT ({{LIVE:anthropic}}) & AMD ({{LIVE:amd}})", "Forbes / Moomoo / CoinPaper / XTB (Dec 4 Anthropic jumps +4.10% to $126 ATH on expected Nasdaq 100 fast-entry inclusion announced Dec 11 / effective Dec 21, JPMorgan estimates $12.7B passive inflows; AMD sinks -8.01%)"]
    },

    # ==========================================
    # 섹션 3: 미래기술 · 우주 · 로봇 · 원전 · 바이오 (12~16)
    # ==========================================
    {
        "id": "agenda_12",
        "asOfDate": "2026-12-05",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🚀 인류 최초 궤도 AI 클라우드 규제 돌파! (미 FCC, 스페이스X '프로젝트 스타마인드(Starmind)' 태양광 궤도 AI 데이터센터 위성 최대 100만 기 조건부 승인! 엔비디아 Kyber Galaxy 직결!)",
        "title": "[12/05 이브닝] 미 FCC, 스페이스X 궤도 AI 데이터센터 '스타마인드(Starmind)' 위성 100만 기 조건부 승인! 엔비디아 Kyber Galaxy × 우주 컴퓨팅 본격 개막",
        "subtitle": "2040년까지 단계적 배치 허용… 저궤도 100% 태양광·광통신(레이저 링크)으로 지상 전력망 병목 돌파! 위성·우주 반도체·방열 밸류체인 초대형 훈풍",
        "chartImage": "assets/charts/agenda_12.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/05 미 FCC 승인 스페이스X '프로젝트 스타마인드(100만 위성)' × 엔비디아 Kyber Galaxy 4대 혁신",
            "subtitle": "12/1 GTC 엔비디아·스페이스X 공동 발표 직후 미 FCC가 사상 최대 100만 기 궤도 AI 위성 조건부 승인까지 부여하며 사업화 급가속!",
            "center_label": "FCC 스페이스X 승인\n'스타마인드' 100만 위성",
            "badge_text": "STARMIND 1M",
            "nodes": [
                {"title": "미 FCC 사상 최대 조건부 승인", "metric": "프로젝트 '스타마인드' 최대 100만 기", "desc": "미 연방통신위원회(FCC)가 2040년까지 단계적 배치를 조건으로 스페이스X 궤도 AI 데이터센터 위성 최대 100만 기 허가!", "color": "#22c55e"},
                {"title": "엔비디아 'Kyber Galaxy' 직결", "metric": "72 Rubin GPU + 36 Vera CPU", "desc": "12/1 공동 발표한 우주 인증 베라 루빈 NVL72(지상 대비 1/3 크기·방사선 차폐·진공 액체냉각)가 스타마인드 핵심 두뇌로 탑재!", "color": "#0284c7"},
                {"title": "100% 태양광 · 광통신 링크", "metric": "지상 전력망·부지 병목 완전 돌파", "desc": "저궤도(LEO) 무한 태양광 전력 + 위성 간 초고속 광통신(레이저 링크) + 스타십 대량 수송으로 우주 AI 클러스터 초고속 확장", "color": "#7c3aed"},
                {"title": "조건부 요건 & 밸류체인 수혜", "metric": "우주쓰레기 저감·궤도 안전 준수", "desc": "FCC가 궤도 충돌·우주쓰레기 안전 마일스톤을 부과 — 우주용 고신뢰 HBM·방열판·광통신·우주태양광 핵심 부품 장기 특수로 연결!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "12/05 미 FCC 역사적 승인", "value": "스페이스X '스타마인드' 최대 100만 기", "change": "2040년까지 단계적 배치 조건부 인가 — 12/1 엔비디아 'Kyber Galaxy' 발표 나흘 만에 규제 관문까지 전격 돌파!"},
            {"label": "우주 AI 데이터센터 아키텍처", "value": "저궤도 태양광 + 레이저 링크 + 베라 루빈", "change": "지상 전력난·냉각수 부족 한계를 우회하는 차세대 우주 AI 클라우드(72 Rubin GPU + 36 Vera CPU 초소형 모듈 탑재)"},
            {"label": "산업·투자 구조적 파급", "value": "TSMC · K-메모리 · 우주 광통신/방열", "change": "지상 AI 거품 논란 속에서도 엔비디아·TSMC·삼성/SK하이닉스 고신뢰 HBM 및 글로벌·국내 우주항공 밸류체인 TAM 대확장!"}
        ],
        "facts": [
            "12월 5일(현지시간) **미국 연방통신위원회(FCC)가 스페이스X(SpaceX)의 초대형 우주 궤도 AI 데이터센터 프로젝트 '스타마인드(Starmind)'에 대해 최대 100만 기의 저궤도(LEO) 위성 배치를 조건부 승인**하는 역사적 결정을 내렸습니다(TBS News·CASRAI·AA).",
            "이번 승인은 2040년까지의 단계적 배치 일정과 엄격한 **우주쓰레기 저감·궤도 안전 마일스톤**을 조건으로 부여됐으며, 태양광 에너지와 위성 간 고속 광통신(레이저 링크)을 결합해 지구 전력망·냉각수 한계를 완전히 우회하는 인류 최초의 대규모 궤도 컴퓨팅 인프라 구축을 공식 허가한 것입니다.",
            "특히 불과 나흘 전(12/1 GTC 워싱턴) **엔비디아와 스페이스X가 공동 발표한 우주 인증 베라 루빈 NVL72 플랫폼 '카이베르 갤럭시(Kyber Galaxy · 72 Rubin GPU + 36 Vera CPU · 지상 서버의 1/3 크기)'**가 스타마인드 위성망의 핵심 연산 모듈로 직결됩니다. 최근 증시 AI 변동성 속에서도 **AI 인프라의 물리적 영토가 우주 궤도로 확장**되고 있음을 입증하는 메가 촉매입니다."
        ],
        "previousImplication": "12/1 엔비디아 × 스페이스X의 우주용 베라 루빈 NVL72('Kyber Galaxy') 공식 발표로 우주 컴퓨팅 밸류체인 격상을 분석함 (12/01 이브닝).",
        "newCatalyst": "12/05 미 FCC, 스페이스X 궤도 AI 데이터센터 '프로젝트 스타마인드(Starmind)' 위성 최대 100만 기 조건부 승인(2040년 단계적 배치).",
        "updatedImplication": "12/1 엔비디아 'Kyber Galaxy' 발표에 이어 나흘 만에 **미 FCC가 스페이스X '스타마인드' 100만 위성 조건부 승인**까지 내주며 우주 AI 데이터센터가 구상이 아닌 **규제 통과 완료 단계의 실전 산업**으로 진입함! 단기 거버넌스 악재가 있는 엔비디아 직접 추격 대신 **파운드리 독점 TSMC({{LIVE:tsm}} · 1Q×4 {{LIVE:tsm_per1qx4}}) · 우주용 고신뢰 HBM 수혜 삼성전자/SK하이닉스 · 위성 광통신/방열/우주태양광 밸류체인**을 중장기 핵심 성장축으로 편입할 것.",
        "implicationHistory": [
            {"time": "11/23 08:00", "text": "🟢 스타십 15차 우주선 상단(Ship 42) 세계 최초 젓가락 공중 포획 대성공"},
            {"time": "12/01 20:00", "text": "🟢 엔비디아 × 스페이스X, 우주 궤도 AI 데이터센터 'Kyber Galaxy(우주용 베라 루빈 NVL72)' 공식 발표!"},
            {"time": "12/05 20:00", "text": "🚀 미 FCC, 스페이스X '프로젝트 스타마인드' 궤도 AI 데이터센터 위성 최대 100만 기 조건부 승인(2040년 로드맵)!"}
        ],
        "actionPoints": [
            "FCC 스타마인드 100만 위성 승인 — 단기 AI 급락장을 활용해 TSMC({{LIVE:tsm}})·K-메모리(우주 고신뢰 HBM) 중장기 성장축 분할 매집",
            "위성 레이저 광통신·우주 태양광·방사선 차폐 반도체·진공 방열판 관련 한·미 우주항공 핵심 부품주 중장기 워치리스트 최상단 배치"
        ],
        "sources": ["TBS News / CASRAI / Anadolu Agency (Dec 5 U.S. FCC grants SpaceX conditional authorization for Project Starmind orbital AI data center network of up to 1 million satellites through 2040)", "NVIDIA Official / StreetInsider (Dec 1 GTC Washington: NVIDIA Space Computing & Kyber Galaxy space-qualified Vera Rubin NVL72 codesigned with SpaceX)"]
    },
    {
        "id": "agenda_13",
        "asOfDate": "2026-12-03",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 한·미 SMR·군용 원자로 상용화 급가속! (삼성물산·DS투자 × 미 Elementl Power 'BWRX-300 SMR' 수억 달러 연합 + 미 육군 '야누스(Janus)' 군용 마이크로원자로 계약 본격화!)",
        "title": "[12/03 이브닝] 삼성물산·미 Elementl Power 'BWRX-300 SMR' 연합 & 미 육군 '야누스(Janus)' 군용 마이크로원자로 가동: 원전 슈퍼사이클 확장",
        "subtitle": "미 NRC 다우·엑스에너지 롱모트 SMR(18개월 초고속 승인)에 이어 AI 데이터센터·미군 기지용 SMR·마이크로원자로 발주 봇물!",
        "chartImage": "assets/charts/agenda_13.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/03 글로벌 SMR · 군용 마이크로원자로 상용화 4대 핵심 돌파구 (민간 AI + 미군 전력 안보)",
            "subtitle": "민간 AI 데이터센터(BWRX-300 · Xe-100)에 이어 미 육군 기지 전력망(Janus)까지 원전으로 편입되며 10년 수주 슈퍼사이클 확정",
            "center_label": "SMR × 군용 원자로\n상용화 동시 폭발",
            "badge_text": "SMR · JANUS",
            "nodes": [
                {"title": "삼성물산·DS × Elementl Power", "metric": "BWRX-300 수억 달러 투자", "desc": "삼성물산·DS투자파트너스 등 한국 컨소시엄이 미국 Elementl Power와 손잡고 미·유럽 BWRX-300 SMR 사전건설 착수!", "color": "#059669"},
                {"title": "미 육군 '야누스(Janus)' 원자로", "metric": "BWXT · 웨스팅하우스 · GA", "desc": "미 육군이 핵심 군사기지 독립 기저전력 확보를 위해 BWXT·웨스팅하우스·제너럴아토믹스와 마이크로원자로 계약 가속!", "color": "#0284c7"},
                {"title": "NRC 롱모트 SMR 초고속 허가", "metric": "단 18개월 심사 · 320MW", "desc": "미 NRC의 다우·엑스에너지(Xe-100 4기) 18개월 건설허가 돌파가 산업단지·데이터센터 SMR 인허가 병목 해소", "color": "#7c3aed"},
                {"title": "K-원전 · 우라늄 구조 수혜", "metric": "두산에너빌리티 · 삼성물산 · URA", "desc": "IEA 2035년 연 $1,350억 원전 투자 전망 + 한국 825조 예산 7대 전략산업(SMR) 확정으로 수주 가시성 극대화", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "한·미 SMR 신동맹 (12/03)", "value": "삼성물산·DS × Elementl Power", "change": "미국·유럽 BWRX-300 SMR 배포 사전건설(Pre-construction)에 수억 달러 규모 공동 자금 투입!"},
            {"label": "미군 전력 안보 (Janus)", "value": "미 육군 기지용 마이크로원자로 계약", "change": "BWXT · 웨스팅하우스 · 제너럴아토믹스 등 2020년대 후반 군사기지 독립 기저전력 구축 본격화"},
            {"label": "한국 정책 · 수혜 밸류체인", "value": "825조 예산 SMR 지원 · 두산/삼성물산", "change": "엑스에너지 주기기 파트너 두산에너빌리티 · 삼성물산 · 우라늄(URA·URNM) 10년 슈퍼사이클"}
        ],
        "facts": [
            "AI 데이터센터와 국방 전력 안보가 맞물리며 글로벌 소형모듈원전(SMR) 상용화가 초고속 본궤도에 올랐습니다. 최신 원전 업계 보도(NEI Magazine)에 따르면 **삼성물산과 DS투자파트너스 등 한국 자본이 미국 첨단 원전 개발사 '엘리멘틀 파워(Elementl Power)'와 손잡고 미국·유럽 BWRX-300 SMR 사전건설 프로젝트에 수억 달러 규모의 자금을 투입**하고 있습니다.",
            "민간 데이터센터를 넘어 국방 영역에서도 원자로 발주가 본격화됐습니다. **미 육군의 '야누스 프로그램(Janus Program)'**이 핵심 군사기지의 외부 전력망 의존을 끊기 위해 **BWXT·웨스팅하우스·제너럴아토믹스** 등과 마이크로원자로 계약을 가속 중입니다(World Nuclear News·NucNet).",
            "앞서 미 NRC가 다우·엑스에너지 '롱모트 SMR(Xe-100 4기)'을 단 18개월 만에 건설 승인한 데 이어 오늘 한국 국회 825조 원 슈퍼예산에도 SMR 전략산업 육성이 포함되면서, **두산에너빌리티·삼성물산·글로벌 우라늄(URA·URNM)**의 중장기 수주 해자가 한층 두터워졌습니다."
        ],
        "previousImplication": "미 NRC의 롱모트 SMR 18개월 초고속 건설허가로 두산에너빌리티·우라늄 코어 유지를 제시함 (11/23).",
        "newCatalyst": "12/3 삼성물산·DS투자 × 미국 Elementl Power BWRX-300 SMR 수억 달러 투자 연합 & 미 육군 '야누스(Janus)' 군용 마이크로원자로 계약 가속.",
        "updatedImplication": "SMR 수요가 민간 AI 데이터센터를 넘어 **미 육군 군사기지(Janus)와 한·미 BWRX-300 컨소시엄(삼성물산)**으로 전방위 확장됨! 기술주 변동성(엔비디아 청문회 등)과 무관하게 **두산에너빌리티·삼성물산·초고압 변압기·우라늄(URA)**을 포트폴리오 핵심 전력축으로 유지해야 함.",
        "implicationHistory": [
            {"time": "11/23 08:00", "text": "🟢 미 NRC 롱모트 SMR 18개월 초고속 건설허가 & IEA 연 $1,350억 원전 투자 전망"},
            {"time": "12/03 20:00", "text": "🟢 삼성물산·DS × 미 Elementl Power BWRX-300 SMR 연합 & 미 육군 '야누스' 군용 원자로 계약 가속!"}
        ],
        "actionPoints": [
            "글로벌 SMR 파운드리·시공 핵심축(두산에너빌리티·삼성물산) 및 초고압 변압기 중장기 코어 유지",
            "우라늄(URA · URNM · 카메코) 및 미 국방 원자로(BWXT 등) 글로벌 에너지 안보 분산 보유"
        ],
        "sources": ["NEI Magazine (Samsung C&T, DS Investment Partners & Elementl Power BWRX-300 SMR pre-construction)", "World Nuclear News / NucNet (U.S. Army Janus Program microreactors with BWXT, Westinghouse, General Atomics)"]
    },
    {
        "id": "agenda_14",
        "asOfDate": "2026-11-23",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 피지컬 AI 공장 상륙 폭발! (보스턴다이내믹스 아틀라스, 글로벌파운드리스 반도체 팹 최초 진입 + 제네시스 AI $5억(가치 $35억) + 테슬라 베를린 €30억·옵티머스 기가프레스!)",
        "title": "[11/23] 피지컬 AI 반도체 팹 상륙! 보스턴다이내믹스 '글로벌파운드리스 아틀라스 투입' & 제네시스 AI $5억 · 테슬라 옵티머스 기가프레스",
        "subtitle": "자동차 공장을 넘어 초정밀 반도체 팹으로 확산되는 휴머노이드… 소프트웨어 AI 거품론 속 실물 제조 혁명 입증",
        "chartImage": "assets/charts/agenda_14.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "2026년 11월 피지컬 AI · 산업용 휴머노이드 3대 상용화 돌파구",
            "subtitle": "보스턴다이내믹스(현대차)·제네시스 AI(엔비디아/삼성넥스트)·테슬라(옵티머스/사이버캡)의 실물 배치 경쟁 가속",
            "center_label": "휴머노이드\n반도체 팹 진입",
            "badge_text": "PHYSICAL AI BOOM",
            "nodes": [
                {"title": "GF × 보스턴다이내믹스", "metric": "비자동차 최초 Atlas 계약", "desc": "글로벌파운드리스가 자동차 외 최초 고객사로 아틀라스(2027 초 테스트) 및 4개국 팹 Spot 확대", "color": "#0284c7"},
                {"title": "제네시스 AI $5억 펀딩", "metric": "시리즈A 가치 $35억", "desc": "엔비디아·AMD벤처스·삼성넥스트 참여! 센서 장갑 학습 범용 로봇 'Eno' 대량 배치 가속", "color": "#7c3aed"},
                {"title": "테슬라 베를린·텍사스", "metric": "€30억 공장 · 기가프레스", "desc": "베를린 연 100만 대 사이버캡 투자 + 기가 텍사스 옵티머스 전용 IDRA 기가프레스 착공 포착", "color": "#059669"},
                {"title": "한국 로봇 부품 수혜", "metric": "현대차·정밀 감속기·센서", "desc": "보스턴다이내믹스 대주주 현대차그룹 지분 가치 재평가 및 촉각센서·액추에이터 부품주 부각", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "보스턴다이내믹스 돌파구", "value": "글로벌파운드리스(GF) Atlas 채택", "change": "자동차 외 제조사 최초 휴머노이드 계약 · 뉴욕·독일·싱가포르 팹 Spot 동시 확대"},
            {"label": "제네시스 AI 메가 투자", "value": "시리즈A $5억 (기업가치 $35억)", "change": "엔비디아·삼성넥스트·코슬라 참여 · 센서 장갑 기반 범용 로봇 'Eno' 상용화"},
            {"label": "테슬라 피지컬 AI", "value": "베를린 €30억 · 텍사스 기가프레스", "change": "사이버캡 1,500대+ 가동 · 옵티머스 일체형 주조 양산 인프라 실물 착공"}
        ],
        "facts": [
            "현대차그룹 계열 **보스턴다이내믹스**가 글로벌 파운드리 **글로벌파운드리스(GF)**와 파트너십을 확대해 뉴욕·버몬트·독일 드레스덴·싱가포르 반도체 팹에 사족보행 로봇 스팟(Spot)을 확대 배치하고, **자동차 산업 외 최초 고객사로 '아틀라스(Atlas) 휴머노이드'** 현장 테스트(2027 초)를 확정했습니다.",
            "피지컬 AI 스타트업 **제네시스 AI(Genesis AI)**는 엔비디아·AMD벤처스·삼성넥스트 등이 참여한 가운데 **기업가치 $35억에 $5억 시리즈 A 투자**를 유치하며 센서 장갑 기반 범용 로봇 '에노(Eno)' 양산에 나섰습니다.",
            "동시에 테슬라는 **독일 베를린 €30억(연 100만 대 사이버캡 공장)** 투자 발표와 **기가 텍사스 옵티머스 전용 IDRA 기가프레스 기초 공사**가 드론으로 포착되며 실물 제조 원가 혁명을 증명하고 있습니다."
        ],
        "previousImplication": "테슬라 사이버캡·옵티머스 중심의 피지컬 AI 상용화가 점진적으로 진행 중이었음.",
        "newCatalyst": "보스턴다이내믹스 아틀라스의 글로벌파운드리스 반도체 팹 최초 진출, 제네시스 AI $5억 투자 및 테슬라 베를린·기가프레스 착공.",
        "updatedImplication": "소프트웨어 챗봇 AI의 수익성이 의심받는 시점에, **24시간 가동되는 고마진 반도체 팹으로 휴머노이드가 상용 진출**한 것은 거대한 전환점임. 현대차그룹(보스턴다이내믹스)·테슬라·국내 정밀 감속기/촉각센서 부품주의 중장기 재평가 근거가 확실함.",
        "implicationHistory": [
            {"time": "11/22 20:00", "text": "🟢 보스턴다이내믹스 아틀라스 GF 팹 진입 & 제네시스 AI $5억 펀딩 확인"}
        ],
        "actionPoints": [
            "단순 챗봇 테마보다 실제 반도체 팹·자동차 공장 레퍼런스를 확보한 피지컬 AI 리더(현대차·테슬라·로봇 액추에이터 부품사) 집중",
            "제네시스 AI 사례가 입증한 촉각·센서 장갑 및 정밀 그리퍼 생태계 중장기 추적"
        ],
        "sources": ["Boston Dynamics Official (GF Atlas/Spot)", "PR Newswire (Genesis AI $500M)", "EV Powered / TeslaNorth"]
    },
    {
        "id": "agenda_15",
        "asOfDate": "2026-11-23",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 AI 폭락장 최강 성장 방어축! (일라이 릴리 2026 매출 가이던스 $91~92B · 캐나다 먹는 비만약 '파운다요' 승인 · 마운자로 심혈관 적응증 · $74억 바이오텍 연속 M&A!)",
        "title": "[11/23] AI 폭락장에 빛나는 비만·항암 황제주 일라이 릴리: 캐나다 경구용 '파운다요' 승인 & $74억 연속 빅딜 해부",
        "subtitle": "연간 매출 122조 원($91~92B) 현금창출력으로 중국·캐나다 먹는 비만약 독식 + Stipple Bio($59억)·Calytrix($15억) M&A",
        "chartImage": "assets/charts/agenda_15.svg",
        "chartConfig": {
            "type": "bar",
            "title": "일라이 릴리 2026년 하반기 매출 가이던스 및 연속 항암·혈액 빅딜 규모 ($B)",
            "subtitle": "AI 거품론과 무관하게 연간 $91.5B 현금흐름을 창출하며 포스트-비만약 파이프라인까지 선점",
            "categories": ["2026 매출 가이던스", "Stipple Bio 항암 딜", "Calytrix Bio 인수"],
            "series_name_1": "규모 (십억 달러, $B)",
            "values_1": [91.5, 5.9, 1.5],
            "color_1": "#059669",
            "unit": "$B"
        },
        "keyMetrics": [
            {"label": "경구용 GLP-1 연쇄 승인", "value": "중국 이어 캐나다 '파운다요' 허가", "change": "하루 1알 먹는 비만·당뇨약(오포글리프론) 북미 첫 관문 통과 + 젭바운드 청소년 임상 성공"},
            {"label": "마운자로 적응증 확장", "value": "심혈관 위험 감소 적응증 추가", "change": "단순 체중감량 넘어 심혈관 보호 공인 ➔ 글로벌 보험 급여·장기 처방 확대"},
            {"label": "연속 빅딜 M&A", "value": "총 $74억 ($59억 + $15억)", "change": "2026 가이던스 $91~92B 현금 기반 Stipple Bio(항암)·Calytrix Bio(희귀혈액) 선점"}
        ],
        "facts": [
            "글로벌 증시가 AI 거품론과 금리 우려로 급락하는 와중에도 바이오 대장주 **일라이 릴리(Eli Lilly)**는 중국에 이어 **캐나다 보건부로부터 1일 1회 경구용 GLP-1 비만·당뇨약 '파운다요(Foundayo)' 공식 승인**을 획득하고, 주사제 **마운자로에 심혈관 위험 감소 적응증**을 추가했습니다.",
            "또한 2026년 연간 매출 가이던스 **$91B~$92B(약 122조 원)**에서 창출되는 압도적 현금흐름을 바탕으로 **Stipple Bio($59억 다중 표적 항암 제휴)** 및 **Calytrix Bio($15억 희귀혈액질환 인수)** 등 총 $74억 연속 빅딜을 단행했습니다.",
            "엔비디아 Nemotron 기반 아르곤국립연구소 신약 단백질 설계 등 **AI-바이오 융합**도 가속화되며 헬스케어 섹터가 AI 변동성과 무관한 핵심 성장 방어축으로 부각되고 있습니다."
        ],
        "previousImplication": "일라이 릴리가 2026 매출 가이던스 상향과 중국 먹는 비만약 승인으로 독주 중이었음.",
        "newCatalyst": "캐나다 경구용 '파운다요' 공식 승인, 마운자로 심혈관 적응증 추가 및 총 $74억 연속 항암·혈액 M&A 성사.",
        "updatedImplication": "포트폴리오가 반도체·AI 빅테크에만 100% 편중되어 있으면 최근 같은 투매장에서 방어가 불가능함. AI와 상관관계가 낮으면서 확실한 실적 성장을 증명하는 **글로벌 비만·항암 바이오 대장주(일라이 릴리·XLV·국내 ADC/CDMO 우량주)**를 10~15% 분산 축으로 편입할 가치가 극대화됨.",
        "implicationHistory": [
            {"time": "11/22 20:00", "text": "🟢 일라이 릴리 캐나다 파운다요 승인 + 마운자로 심혈관 + $74억 연속 빅딜 확인"}
        ],
        "actionPoints": [
            "반도체·AI 편중 포트폴리오 변동성 완화를 위해 헬스케어·비만약 황제주(일라이 릴리·XLV) 10~15% 분산 축 검토",
            "경구용 GLP-1 북미·중국 확산에 따른 국내 CDMO·제형 플랫폼 수혜 기업 실적 추이 추적"
        ],
        "sources": ["CityNews / Newswire Canada (Health Canada Foundayo & Mounjaro CV)", "BioSpace / Morningstar ($7.4B deals)"]
    },
    {
        "id": "agenda_16",
        "asOfDate": "2026-11-23",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 전력망·양자 2대 돌파구! (스페이스X 텍사스 '100% 독자발전(Off-Grid) 초대형 AI 슈퍼컴' 추진 + 인스브루크 51큐비트 양자 오류검증 · Q-CTRL $2.9억 펀딩!)",
        "title": "[11/23] 스페이스X '독자발전(Off-Grid) 초대형 AI 슈퍼컴퓨터' 착수 & 51큐비트 양자 오류검증·Q-CTRL $2.9억 투자 돌파",
        "subtitle": "공공 전력망 마찰을 원천 차단하는 자가발전 슈퍼컴퓨터 표준 제시 + 고전 컴퓨터 검증 한계를 넘은 양자 신뢰도 기술 돌파",
        "chartImage": "assets/charts/agenda_16.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "차세대 컴퓨팅 2대 프런티어: Off-Grid 자가발전 AI 슈퍼컴 & 결함허용 양자컴퓨팅",
            "subtitle": "스페이스X의 독립 전력 슈퍼컴퓨터와 오스트리아 인스브루크·Q-CTRL의 양자 상용화 돌파구가 동시 가속",
            "center_label": "Off-Grid 슈퍼컴 &\n양자 오류검증 돌파",
            "badge_text": "NEXT COMPUTE",
            "nodes": [
                {"title": "스페이스X Off-Grid 슈퍼컴", "metric": "텍사스 브라운즈빌 추진", "desc": "공공 전력망을 전혀 쓰지 않는 100% 독립 발전 설비로 초대형 AI·바이오 슈퍼컴 구축", "color": "#0284c7"},
                {"title": "Nuclear-NASA 2030", "metric": "달 표면 원자로·우주 원전", "desc": "NASA·DOE가 2030년 달 원자로 및 핵추진 우주선 가속(2026 첫 상업 원자력 위성 발사 연계)", "color": "#059669"},
                {"title": "51큐비트 양자 검증 돌파", "metric": "인스브루크 연구진 성과", "desc": "고전 슈퍼컴으로 검산 불가능한 51큐비트 양자 프로세서의 오차 한계 측정 기술 세계 첫 입증", "color": "#7c3aed"},
                {"title": "Q-CTRL $2.9억 메가펀딩", "metric": "결함허용 양자 + AI 보안", "desc": "양자 제어 소프트웨어 Q-CTRL $2.9억 조달 + 우주·방산 엣지 AI·양자내성암호(PQC) 표준화", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "스페이스X 신규 인프라", "value": "스타베이스 Off-Grid AI 슈퍼컴", "change": "공공 전력망 부담·가정 전기료 인상 반발(안건 44)을 원천 우회하는 자가발전 모델"},
            {"label": "양자컴퓨팅 돌파구", "value": "51큐비트 오류 검증 · Q-CTRL $2.9억", "change": "오스트리아 인스브루크 연구진 양자 불확실성 검증법 입증 + 양자 SW 대규모 VC 유입"},
            {"label": "투자 수혜 연결고리", "value": "자가발전 가스터빈·SMR·ESS·PQC", "change": "공공망 송전 변압기 넘어 데이터센터 직결 자가발전(BTM) 전력기기·양자보안 부각"}
        ],
        "facts": [
            "스페이스X가 텍사스 스타베이스 및 브라운즈빌 항 인근에 **공공 전력망에 의존하지 않고 자체 발전 설비로 전력을 생산하는 '100% 독자발전(Off-Grid) 초대형 AI 슈퍼컴퓨팅 시설'** 구축을 본격 추진 중입니다.",
            "동시에 양자컴퓨팅 분야에서는 오스트리아 **인스브루크 연구진이 51큐비트 양자 시스템에서 고전 컴퓨터의 검증 한계를 넘어서는 오류·불확실성 정량 검증 기법**을 세계 최초로 시연했고, 양자 제어 인프라 기업 **Q-CTRL이 $2.9억 대규모 투자 유치**에 성공하며 결함허용 양자컴퓨팅(FTQC)과 AI 워크플로 통합이 급물살을 타고 있습니다.",
            "또한 NASA-DOE의 **2030년 달 표면 원자로('Nuclear-NASA')**와 우주·방산 업계의 **양자내성보안(Quantum-Ready Security)** 도입이 맞물리며 자가발전 에너지·우주원전·양자보안이 차세대 딥테크 핵심 축을 형성하고 있습니다."
        ],
        "previousImplication": "IBM Nighthawk 등 양자컴퓨팅 스케일링과 AI 전력 인프라 병목이 장기 성장 테마로 부상 중이었음.",
        "newCatalyst": "스페이스X의 100% Off-Grid 자가발전 AI 슈퍼컴 추진, 51큐비트 양자 오류검증 돌파 및 Q-CTRL $2.9억 투자 유치.",
        "updatedImplication": "향후 AI 인프라 수혜는 공공 전력망 송전 변압기뿐만 아니라 **데이터센터 직결 자가발전(가스터빈·SMR·연료전지·ESS)**으로 확장됨. 양자컴퓨팅은 단기 변동성이 큰 소형 하드웨어주보다 **양자내성보안(PQC)·빅테크 클라우드 양자 생태계** 중심으로 선별 접근해야 함.",
        "implicationHistory": [
            {"time": "11/23 08:00", "text": "🟢 스페이스X Off-Grid AI 슈퍼컴 + 51큐비트 양자 오류검증·Q-CTRL $2.9억 돌파 확인"}
        ],
        "actionPoints": [
            "AI 전력 포트폴리오에 공공 변압기(HD현대일렉트릭·효성중공업)와 자가발전(두산에너빌리티 가스터빈/SMR·ESS) 양대 축 동시 편입",
            "양자컴퓨팅은 무리한 소형 테마주 추격보다 빅테크·양자내성암호(PQC) 보안 인프라 중심으로 중장기 관찰"
        ],
        "sources": ["SpaceX Official (Starbase off-grid supercomputer)", "ScienceDaily (Innsbruck 51-qubit verification)", "Q-CTRL ($290M) / World Nuclear News"]
    }
]
