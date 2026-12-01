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
        "asOfDate": "2026-12-01",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 사이버먼데이 뉴욕 연쇄 랠리! (나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) · SOX {{LIVE:sox}}({{LIVE:sox_chg}}) 9,438 돌파 · S&P {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 구글 +7.35% · 앤트로픽 +15.86%! 단, 11월 월간은 S&P -3.1%·나스닥 -3.8% 마감!)",
        "title": "[12/01 모닝] 뉴욕 사이버먼데이 AI 대반격 마감(나스닥 {{LIVE:nasdaq_chg}} · SOX {{LIVE:sox_chg}} · 구글 +7.35%): 11월 월간 조정(-3.1%) 털고 12월 랠리 시동!",
        "subtitle": "사이버먼데이 온라인 매출 $152억~$157억 예상치 돌파 신기록… 앤트로픽 $106.45(+15.86%) 상장 후 최고 마감 & TSMC +3.40% 동반 폭등!",
        "chartImage": "assets/charts/agenda_01.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "sp500",
            "title": "S&P 500 지수 최근 10거래일 실시간 추이 ({{LIVE:sp500}})",
            "subtitle": "실시간 API 연동 차트 · 11/30 사이버먼데이 {{LIVE:sp500_chg}} 추가 상승({{LIVE:sp500}})하며 11월 마감(월간 -3.1%)",
            "labels": ["11/13", "11/16", "11/17", "11/18", "11/19", "11/24", "11/25", "11/26", "11/27", "11/30"],
            "values": [7510.0, 7418.0, 7340.5, 7323.6, 7175.8, 7201.1, 7182.8, 7182.8, 7297.5, 7344.7],
            "unit": "pt",
            "color": "#0284c7",
            "benchmark_val": 7300.0,
            "benchmark_label": "안착 돌파선 7,300pt",
            "badge_text": "LIVE {{LIVE:sp500}}"
        },
        "keyMetrics": [
            {"label": "뉴욕 3대 지수 (11/30 마감)", "value": "S&P {{LIVE:sp500}} / 나스닥 {{LIVE:nasdaq}}", "change": "S&P {{LIVE:sp500_chg}}(11월 -3.1%) · 나스닥 {{LIVE:nasdaq_chg}}(11월 -3.8%) · 다우 {{LIVE:dow}}({{LIVE:dow_chg}}, 11월 -1.8%)"},
            {"label": "반도체·AI 빅테크 폭발", "value": "SOX {{LIVE:sox}} ({{LIVE:sox_chg}})", "change": "구글 +7.35%($295.16) · 앤트로픽 +15.86%($106.45 사상최고!) · TSMC +3.40%($365.37) · NVDA +1.37%"},
            {"label": "사이버먼데이 소비 신기록", "value": "어도비 $152억~$157억 (예상 돌파)", "change": "당초 예상($151억) 초과하며 2026년 최대 온라인 쇼핑일 등극 — 가계 소비 탄력 입증"}
        ],
        "facts": [
            "11월의 마지막 거래일인 11월 30일(현지시간) 뉴욕 증시는 빅테크·반도체 주도의 강한 연쇄 반등으로 마감했습니다. **S&P 500은 {{LIVE:sp500_chg}} 오른 {{LIVE:sp500}}, 나스닥 종합은 {{LIVE:nasdaq_chg}} 급등한 {{LIVE:nasdaq}}, 다우는 {{LIVE:dow_chg}} 상승한 {{LIVE:dow}}**를 기록했고, **필라델피아 반도체(SOX) 지수는 {{LIVE:sox_chg}} 폭등한 {{LIVE:sox}}**로 9,400선까지 돌파했습니다(TradingKey·BigGo).",
            "다만 11월 중순의 AI 거품론과 엔비디아(-25%+, 2022년 이후 최악의 월간 성적) 급락 여파로 월간 기준으로는 **S&P 500 -3.1%, 나스닥 -3.8%, 다우 -1.8%** 하락 마감했습니다. 그러나 11월 말 막판 2거래일 동안 **구글({{LIVE:google}}, {{LIVE:google_chg}})·앤트로픽({{LIVE:anthropic}}, {{LIVE:anthropic_chg}})·TSMC({{LIVE:tsm}}, {{LIVE:tsm_chg}})**가 폭발하며 12월 추세 반전의 강력한 발판을 깔았습니다.",
            "실물 소비도 예상을 뛰어넘었습니다. 어도비 애널리틱스 집계상 **사이버먼데이(11/30) 온라인 매출은 당초 전망($151억)을 웃도는 $152억~$157억**을 기록하며 올해 최대 쇼핑일로 등극했습니다(Euronext)."
        ],
        "previousImplication": "블랙프라이데이 주간 +5.6% 폭등에 이어 12월 첫 주 슈퍼 고용 위크와 사이버먼데이 본장 반응을 주목함 (11/28).",
        "newCatalyst": "11/30 사이버먼데이 뉴욕 나스닥 +1.45%·SOX +2.74%·구글 +7.35%·앤트로픽 +15.86% 연쇄 폭등 & 사이버먼데이 $152~157억 예상치 돌파.",
        "updatedImplication": "11월 한 달간 기술주를 짓눌렀던 AI 거품론과 강제 청산이 **구글 +7.35% · 앤트로픽 +15.86%($106) · SOX 9,438 돌파**로 완전히 반전됨! 오늘(12/1) 한국 증시도 **11:00 11월 수출(+90~95% 전망)**과 맞물려 추가 강세 기반이 탄탄하나, 12/4 미 고용보고서(NFP) 앞둔 현금 20% 바벨은 유지해야 함.",
        "implicationHistory": [
            {"time": "11/28 08:00", "text": "🟢 블프 단축장 S&P 7,297(+1.60%, 주간 +5.6%)·나스닥 +2.31%·SOX +4.69% 전면 폭등"},
            {"time": "12/01 08:00", "text": "🟢 사이버먼데이 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})·SOX {{LIVE:sox}}({{LIVE:sox_chg}})·구글 +7.35%·ANT +15.86% 연쇄 돌파!"}
        ],
        "actionPoints": [
            "SOX +2.74%·TSMC +3.40%·구글 +7.35% 연쇄 랠리 확인 ➔ 한·미 AI 반도체·빅테크 핵심 코어 보유 유지",
            "이번 주 금요일(12/4) 미 11월 NFP 고용보고서 및 12/8~9 FOMC 앞둔 현금·1배수 미국채 20% 바벨 규율 사수"
        ],
        "sources": ["Yahoo Finance 실시간 ^DJI ({{LIVE:dow}}) / ^GSPC ({{LIVE:sp500}}) / ^IXIC ({{LIVE:nasdaq}}) / ^SOX ({{LIVE:sox}})", "TradingKey / BigGo / Motley Fool / Euronext (Nov 30 close: S&P +0.65% Nov -3.1%, Nasdaq +1.45% Nov -3.8%, GOOGL +7.35%, ANT +15.86%, Cyber Monday $15.2B-$15.7B)"]
    },
    {
        "id": "agenda_02",
        "asOfDate": "2026-12-01",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "MAINTAINED",
        "deltaLabel": "🟡 12월 FOMC 25bp 인상 '92% 기정사실' · DXY '{{LIVE:dxy}}({{LIVE:dxy_chg}})' 숨고르기! (미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 5% 턱밑 대치 · 오늘 밤 미 JOLTS 구인건수 740만 & ISM 제조업 55.0 분수령!)",
        "title": "[12/01 이브닝] 12월 FOMC 25bp 인상 92% 반영 · DXY '{{LIVE:dxy}}({{LIVE:dxy_chg}})' 숨고르기: 오늘 밤 미 JOLTS·ISM 제조업 PMI 대기",
        "subtitle": "미 10년물 금리 {{LIVE:us10y}}({{LIVE:us10y_chg}})·선물 지수 +0.25%대 강보합 출발… 금요일 12/4 미 NFP 앞두고 채권·달러 변동성 예열!",
        "chartImage": "assets/charts/agenda_02.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "us10y",
            "title": "미국 10년물 국채금리(^TNX) 최근 10거래일 실시간 추이 ({{LIVE:us10y}})",
            "subtitle": "실시간 API 연동 차트 · 12/1 미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) — 오늘 밤 JOLTS·ISM 제조업 대기",
            "labels": ["11/13", "11/16", "11/17", "11/18", "11/19", "11/24", "11/25", "11/26", "11/27", "12/01"],
            "values": [5.08, 5.06, 5.04, 5.05, 5.02, 4.90, 4.85, 4.85, 4.94, 4.92],
            "unit": "%",
            "color": "#0284c7",
            "benchmark_val": 5.00,
            "benchmark_label": "핵심 경계선 5.00%",
            "badge_text": "LIVE {{LIVE:us10y}}"
        },
        "keyMetrics": [
            {"label": "미 10년물 금리 (실시간)", "value": "{{LIVE:us10y}} ({{LIVE:us10y_chg}})", "change": "1개월 {{LIVE:us10y_1m}} · 12월 FOMC +25bp 인상 확률 92% 반영 속 5.00% 경계선 공방"},
            {"label": "달러 인덱스 (DXY)", "value": "{{LIVE:dxy}} ({{LIVE:dxy_chg}})", "change": "20개월 최고치 부근(104.4) 터치 후 소폭 숨고르기 — 반면 달러/엔은 160엔 심리선 압박"},
            {"label": "오늘 밤 2대 미 거시지표", "value": "JOLTS 740만 · ISM 제조업 55.0 예상", "change": "미 근원 PCE ~3.1% 고착 속 고용·제조업 강세 시 2027년 초 연준 추가 긴축 우려 부각"}
        ],
        "facts": [
            "12월 1일(화) 저녁 뉴욕 개장을 앞두고 **미 증시 선물(S&P +0.27% · 나스닥 +0.24% · 다우 +0.26%)은 완만한 상승세**를 보이는 가운데, 채권시장은 **12월 8~9일 FOMC의 25bp 금리 인상 확률을 약 92%**로 사실상 기정사실화한 채 **미 10년물 국채금리 {{LIVE:us10y}}({{LIVE:us10y_chg}})** 부근에서 5.00% 돌파 여부를 저울질하고 있습니다(FXStreet·TradingView·Saxo).",
            "글로벌 **달러 인덱스(DXY)는 20개월 최고치 부근(104.4) 터치 후 {{LIVE:dxy}}({{LIVE:dxy_chg}})**로 소폭 숨을 고르고 있으며, **원/달러 환율은 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})**의 초강세 수준을 지켜내고 있습니다.",
            "오늘 밤(12/1) 발표되는 **미국 10월 JOLTS 구인건수(컨센서스 740만 건, 전월 750만)**와 **11월 ISM 제조업 PMI(컨센서스 55.0, 전월 55.5)**가 금요일(12/4) 핵심 **비농업 고용보고서(NFP)**의 전초전 역할을 하며 2027년 초 연준 추가 긴축 여부를 가늠할 분수령이 됩니다."
        ],
        "previousImplication": "11/30 10년물 4.92% 안정과 원/달러 1,325원 강세 괴리를 활용한 1배수 미국채 바벨 확보를 권고함 (12/01 모닝).",
        "newCatalyst": "12/1 FOMC +25bp 인상 확률 92% · DXY {{LIVE:dxy}}({{LIVE:dxy_chg}}) 숨고르기 · 오늘 밤 미 JOLTS(740만) & ISM 제조업(55.0) 발표 임박.",
        "updatedImplication": "연준 12월 25bp 인상은 이미 시장에 92% 선반영되어 핵심은 **'2027년 초 추가 인상 여부'**를 가를 오늘 밤 JOLTS·ISM과 금요일(12/4) NFP임! 원/달러 {{LIVE:usdkrw}} 강세 구간을 활용해 **연 ~5%대 1배수 미국채·초단기채(SGOV) 바벨 20~30%**를 흔들림 없이 유지해야 함.",
        "implicationHistory": [
            {"time": "12/01 08:00", "text": "🟡 미 10년물 4.92% 5% 아래 진정 vs DXY 104.4 20개월 최고 육박"},
            {"time": "12/01 20:00", "text": "🟡 12월 FOMC 25bp 인상 92% 반영 · DXY {{LIVE:dxy}}({{LIVE:dxy_chg}}) 숨고르기! 오늘 밤 JOLTS·ISM 제조업 대기!"}
        ],
        "actionPoints": [
            "원/달러 {{LIVE:usdkrw}} 강세 괴리를 활용해 연 {{LIVE:us10y}} 1배수 미국채·단기채(SGOV/BIL) 바벨 20~30% 분할 유지",
            "오늘 밤(12/1) 미 JOLTS(740만)·ISM 제조업(55.0) ➔ 12/2 ADP ➔ 12/4 NFP 확인 전까지 3배 레버리지 채권 배제"
        ],
        "sources": ["Yahoo Finance 실시간 ^TNX ({{LIVE:us10y}}) & DX-Y.NYB ({{LIVE:dxy}})", "FXStreet / TradingView / Saxo / Pluang (Dec 1 US futures +0.25%, Fed Dec hike ~92% priced, JOLTS est 7.4M, ISM Mfg est 55.0)"]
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
        "asOfDate": "2026-12-01",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 서울 원/달러 '1,326.1원' 1,320원대 굳히기! (실시간 역외 {{LIVE:usdkrw}}, {{LIVE:usdkrw_chg}}! 11월 무역수지 '+$486.1억' 3개월 연속 $400억대 흑자 폭탄이 원화 초강세 견인!)",
        "title": "[12/01 마감] 서울 원/달러 '1,326.1원'(실시간 {{LIVE:usdkrw}}) 1,320원대 안착: 월 $486억 무역흑자 폭탄 속 달러 환전 골든타임!",
        "subtitle": "일본 엔화가 160엔 위협받는 강달러 국면서 한국 원화만 사상 첫 연간 수출 $1조·월간 $486억 흑자 힘으로 나홀로 초강세!",
        "chartImage": "assets/charts/agenda_05.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "usdkrw",
            "title": "원/달러 환율(USD/KRW) 최근 10거래일 실시간 추이 ({{LIVE:usdkrw}})",
            "subtitle": "실시간 API 연동 차트 · 12/1 서울 종가 1,326.1원(+1.3원) · 역외 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}}) 1,320원대 굳히기!",
            "labels": ["11/16", "11/17", "11/18", "11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01"],
            "values": [1333.0, 1334.8, 1332.5, 1330.0, 1342.4, 1343.2, 1342.7, 1337.9, 1324.8, 1326.1],
            "unit": "원",
            "color": "#10b981",
            "benchmark_val": 1330.0,
            "benchmark_label": "하향 돌파선 1,330원",
            "badge_text": "LIVE {{LIVE:usdkrw}}"
        },
        "keyMetrics": [
            {"label": "12/01 서울 종가 / 실시간", "value": "종가 1,326.1원(+1.3원) / {{LIVE:usdkrw}}", "change": "역외 {{LIVE:usdkrw_chg}} · 전일 급락(-13.1원) 이후에도 1,320원대 중반 단단히 안착!"},
            {"label": "원화 초강세 실물 엔진", "value": "11월 무역흑자 +$486.1억 (22개월 연속)", "change": "오늘(12/1) 확정: 3개월 연속 $400억대 역대급 달러 흑자 + 외인 4거래일 연속 코스피 순매수"},
            {"label": "엔화(160엔)와 극명한 대조", "value": "DXY {{LIVE:dxy}} · USD/JPY ~160 위협", "change": "글로벌 강달러·엔저 압박 속 원화만 1,326원 초강세 ➔ 미국채·미 AI 주식 분할 환전 호기"}
        ],
        "facts": [
            "12월 1일(화) 서울 외환시장에서 **원/달러 환율은 전일 대비 1.3원 오른 1,326.1원**(오후 3시 30분 종가)에 거래를 마치며 1,320원대 중반 안착을 굳혔습니다(에프오이코노미·인포스탁데일리). 저녁 역외 시장에서도 **실시간 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})**로 하향 안정 흐름을 유지 중입니다.",
            "원화가 글로벌 달러 강세(**DXY {{LIVE:dxy}}**)와 일본 엔화의 **달러당 160엔 위협**을 정면으로 이겨낸 구조적 원동력은 오늘 오전 확정된 **11월 무역수지 +$486.1억 흑자(3개월 연속 $400억대·22개월 연속 흑자)**와 외국인 주식 매수세입니다. 한국으로 막대한 달러가 실물 유입되고 있습니다.",
            "이처럼 실물 달러 흑자가 원화 가치를 끌어올려 놓은 **1,320원대 환율**은, 한국 개인투자자가 **연 ~5% 1배수 미국채·달러 RP·엔비디아/TSMC/구글 현물**을 환율 할인까지 받아 분할 매입할 수 있는 드문 골든타임입니다."
        ],
        "previousImplication": "11/30 외인 +2.89조 순매수로 1,324.8원 진입 시 2차 달러 분할 환전 실행을 권고함 (11/30).",
        "newCatalyst": "12/1 서울 원/달러 1,326.1원 안착(역외 {{LIVE:usdkrw}}) & 11월 무역수지 +$486.1억 사상 최대급 달러 유입 확정.",
        "updatedImplication": "연간 수출 1조 달러·월간 $486억 흑자라는 실물 펀더멘털이 원/달러를 **1,320원대({{LIVE:usdkrw}})**로 눌러주고 있음! 12/4 미 NFP·12/8~9 FOMC·12/17~18 BOJ 변동성에 앞서 **1,320원대 달러 자산(미국채·미 AI 코어·달러 RP) 분할 환전**을 꾸준히 이어가는 전략이 유리함.",
        "implicationHistory": [
            {"time": "11/30 20:00", "text": "🟢 외인 +2.89조 쓰나미·월말 네고에 서울 1,324.8원(-13.1원, 한 달 최저) 돌파!"},
            {"time": "12/01 20:00", "text": "🟢 서울 1,326.1원(역외 {{LIVE:usdkrw}}) 1,320원대 굳히기! 11월 무역흑자 +$486.1억 달러 폭탄 확정!"}
        ],
        "actionPoints": [
            "1,320원대({{LIVE:usdkrw}}) 실물 흑자발 원화 강세 구간 — 연 {{LIVE:us10y}} 미국채·미 AI 코어용 달러 분할 환전 지속",
            "12/4 미 NFP·12/17~18 BOJ(엔화 160엔 개입 경계) 변동성 대비 1,320원 초반 추가 환전 탄약 확보"
        ],
        "sources": ["Yahoo Finance 실시간 KRW=X ({{LIVE:usdkrw}}) & DX-Y.NYB ({{LIVE:dxy}})", "에프오이코노미 / 인포스탁데일리 / 산업통상자원부 (12/01 원/달러 1,326.1원 마감, 11월 무역수지 +$486.1억 흑자)"]
    },

    # ==========================================
    # 섹션 2: 반도체 & AI 빅테크 (06~11)
    # ==========================================
    {
        "id": "agenda_06",
        "asOfDate": "2026-12-01",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 젠슨 황 CEO 오늘(12/1) 미 의회(하원 외교위·미중특위) 청문회 출석! + 엔비디아 × 세레브라스(Cerebras) '에이전틱 AI 분산 추론' 다년 제휴 전격 발표! (NVDA {{LIVE:nvda}}, 1Q×4 PER {{LIVE:nvda_per1qx4}}!)",
        "title": "[12/01 이브닝] 젠슨 황 미 의회 청문회 정면 돌파('Fleet Intelligence' 칩 추적 의무화) & 세레브라스(Cerebras) 초고속 AI 추론 동맹 전격 발표!",
        "subtitle": "하원 외교위·미중특위 비공개 증언(상원 은행위 공개청문회 예고) vs GB300 NVL72(Prefill)+Cerebras CS-3(Decode) 파격 제휴 · NVDA 1Q×4 PER {{LIVE:nvda_per1qx4}}!",
        "chartImage": "assets/charts/agenda_06.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "nvda",
            "title": "엔비디아(NVDA) 최근 10거래일 실시간 주가 추이 ({{LIVE:nvda}})",
            "subtitle": "실시간 API 연동 차트 · 12/1 젠슨 황 미 의회 증언 & 세레브라스·스페이스X 초대형 제휴 발표({{LIVE:nvda}}, 1Q×4 {{LIVE:nvda_per1qx4}})",
            "labels": ["11/13", "11/16", "11/17", "11/18", "11/19", "11/24", "11/25", "11/26", "11/27", "11/30"],
            "values": [162.0, 158.0, 155.0, 151.0, 146.0, 155.38, 149.30, 149.30, 150.49, 152.55],
            "unit": "$",
            "color": "#22c55e",
            "benchmark_val": 150.0,
            "benchmark_label": "지지 기준선 $150",
            "badge_text": "LIVE {{LIVE:nvda}}"
        },
        "keyMetrics": [
            {"label": "12/01 의회 청문회 리스크", "value": "하원 외교위·미중특위 비공개 증언", "change": "중국 우회 유출·수출통제 검증 ➔ 'Fleet Intelligence' 칩 추적 의무화·CCO 신설(상원 은행위 공개청문회 예정)"},
            {"label": "파격 신동맹 (12/1 발표)", "value": "엔비디아 × 세레브라스(Cerebras) 다년 제휴", "change": "GB300 NVL72(Prefill) + CS-3 웨이퍼엔진(Decode) 분산 추론 + Dynamo/KVPortal (2027 베라 루빈 확장)"},
            {"label": "주가 · 실시간 분기 PER", "value": "{{LIVE:nvda}} ({{LIVE:nvda_chg}}) / 1Q×4 {{LIVE:nvda_per1qx4}}", "change": "4Q {{LIVE:nvda_per4q}} · 11월 -25% 월간 폭락 후 정치 노이즈 정점 통과 + 우주·추론 생태계 확장!"}
        ],
        "facts": [
            "12월 1일(현지시간) 워싱턴 D.C.에서 **복귀한 엔비디아 젠슨 황(Jensen Huang) CEO가 미 하원 외교위원회와 미중전략경쟁특별위원회 합동 비공개 청문회(녹취 증언)**에 출석했습니다(Quartz·WUSA9·뉴스1). 의원들은 첨단 AI 칩의 대중국 우회 유출 및 최종사용자(End-user) 관리 책임을 강도 높게 추궁 중이며, 젠슨 황은 **상원 은행위원회 공개 청문회** 출석도 앞두고 있습니다.",
            "엔비디아는 청문회에 앞서 해외 네오클라우드에 자사 **'Fleet Intelligence' 칩 위치·사용 추적 도구 도입을 의무화**하고 전담 최고준법감시인(CCO)을 신설하는 대대적 컴플라이언스 개편안을 선제 제시하며 워싱턴 규제 리스크 진화에 나섰습니다.",
            "동시에 엔비디아는 같은 날 **라이벌이었던 웨이퍼 스케일 AI 칩 기업 '세레브라스(Cerebras)'와의 다년 전략 제휴**를 전격 발표했습니다(NVIDIA 공식). 에이전틱 AI 추론 작업을 둘로 나눠 **긴 프롬프트 처리(Prefill)는 엔비디아 GB300 NVL72가, 초고속 토큰 생성(Decode)은 세레브라스 CS-3가 맡고 엔비디아 Dynamo·KVPortal 소프트웨어로 통합**하는 파격적 개방 전략입니다(2027년 베라 루빈·CS-4/CS-5로 확장)."
        ],
        "previousImplication": "동남아 4국 서버 출하 중단 노이즈로 $150에 묶인 엔비디아를 1Q×4 PER 14배대 역발상 분할 매집 구간으로 평가함 (11/28).",
        "newCatalyst": "12/1 젠슨 황 하원 외교위·미중특위 청문회 출석('Fleet Intelligence' 칩 추적 의무화) & 세레브라스 에이전틱 AI 분산 추론 다년 제휴 공식 발표.",
        "updatedImplication": "11월 한 달간 -25% 폭락을 유발했던 **워싱턴 수출통제·의회 청문회 불확실성이 오늘 젠슨 황 증언과 'Fleet Intelligence' 개편으로 '악재의 정점'을 통과 중**임! 게다가 경쟁사 세레브라스까지 자사 Dynamo 생태계로 흡수하고 스페이스X와 우주 컴퓨팅까지 출격한 **1Q×4 PER {{LIVE:nvda_per1qx4}} 엔비디아**는 공포를 기회로 삼아 **TSMC·구글·K-메모리와 4분산 보유**할 핵심 축임.",
        "implicationHistory": [
            {"time": "11/28 08:00", "text": "🟡 NVDA $150 회복했으나 BIS 동남아 4국 서버 출하 중단으로 SOX 대비 소외"},
            {"time": "12/01 20:00", "text": "🚨 젠슨 황 미 하원 청문회 출석('Fleet Intelligence' 추적 의무화) & 세레브라스 분산 추론 다년 동맹 전격 발표!"}
        ],
        "actionPoints": [
            "젠슨 황 하원·상원 청문회 헤드라인 변동성 시 투매 금지 — 1Q×4 PER {{LIVE:nvda_per1qx4}} 구간 현물 분할 매집 유지",
            "단일 기업 정치 노이즈 분산 차원에서 TSMC({{LIVE:tsm}})·구글({{LIVE:google}})·K-메모리(삼성·SK) 4분산 코어 고수"
        ],
        "sources": ["Yahoo Finance / CNBC 실시간 NVDA ({{LIVE:nvda}})", "NVIDIA Official / Quartz / WUSA9 / StreetInsider / 뉴스1 (Dec 1 Jensen Huang House Foreign Affairs & CCP Select Committee testimony, Fleet Intelligence tracking, NVIDIA-Cerebras multiyear disaggregated agentic AI inference partnership)"]
    },
    {
        "id": "agenda_07",
        "asOfDate": "2026-12-01",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 삼성전자 12/1 정규 '193,200원(+0.78%)' · 실시간 {{LIVE:samsung}}({{LIVE:samsung_chg}}) 연승! 11월 한국 반도체 수출 '$629.8억(+264.9% · 비중 51.8% 사상 최초 절반 돌파)' 실물 증명!",
        "title": "[12/01 마감] 삼성전자 193,200원(+0.78% · 실시간 {{LIVE:samsung}}) 4연승 질주: 11월 반도체 수출 $629.8억(+264.9%) 폭증에도 1Q×4 PER {{LIVE:samsung_per1qx4}}!",
        "subtitle": "글로벌 AI 데이터센터 D램 고정가 강세·HBM·eSSD 초과수요로 월간 반도체 수출 630억 달러 신기원… 1Q×4 PER 4배대 초저평가 지속!",
        "chartImage": "assets/charts/agenda_07.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "samsung",
            "title": "삼성전자(005930) 최근 10거래일 실시간 주가 추이 ({{LIVE:samsung}})",
            "subtitle": "실시간 API 연동 차트 · 12/1 정규 193,200원(+0.78%) · 실시간 {{LIVE:samsung}}({{LIVE:samsung_chg}}) 상승세 지속!",
            "labels": ["11/16", "11/17", "11/18", "11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01"],
            "values": [202000, 199000, 197000, 195000, 189400, 170700, 171300, 179100, 191700, 193200],
            "unit": "원",
            "color": "#3b82f6",
            "benchmark_val": 190000.0,
            "benchmark_label": "안착 성공선 190,000원",
            "badge_text": "LIVE {{LIVE:samsung}}"
        },
        "keyMetrics": [
            {"label": "12/01 정규 종가 / 실시간", "value": "정규 193,200원(+0.78%) / {{LIVE:samsung}}", "change": "실시간 {{LIVE:samsung_chg}} · 전일 +7% 폭등 차익매물 소화하고 4거래일 연속 상승 마감!"},
            {"label": "오늘 확정된 역대급 수출", "value": "11월 반도체 수출 $629.8억 (+264.9%)", "change": "월간 사상 최대 · 전체 수출 비중 51.8% 첫 절반 돌파! eSSD(컴퓨터) 수출도 +410.3% 폭증!"},
            {"label": "실시간 분기 PER (보통+우선)", "value": "4Q {{LIVE:samsung_per4q}} / 1Q×4 {{LIVE:samsung_per1qx4}}", "change": "반도체 수출이 전년비 3.6배로 뛰는데 1Q×4 PER 4.2배·4Q PER 5.9배는 여전한 글로벌 최저평가"}
        ],
        "facts": [
            "12월 1일(화) 삼성전자가 전일 대폭등에 따른 오후 차익실현 매물을 너끈히 이겨내고 **KRX 정규장 193,200원(+0.78%, 실시간 {{LIVE:samsung}} {{LIVE:samsung_chg}})**으로 4거래일 연속 상승 마감했습니다(Investing.com·뉴스1).",
            "주가 안착을 떠받친 가장 압도적인 실물 증거는 오늘 오전 11시 산업통상자원부가 발표한 **'11월 반도체 수출 $629.8억(전년 동월 대비 +264.9% 폭증!)'**이었습니다. 석 달 연속 $500억을 넘겼을 뿐 아니라 **전체 한국 수출에서 반도체가 차지하는 비중이 51.8%로 사상 처음 절반을 돌파**했습니다.",
            "특히 글로벌 AI 데이터센터 발 **D램 고정가격 강세, HBM, 그리고 삼성전자가 강점을 가진 AI 서버용 기업용 SSD(eSSD · 컴퓨터 부문 수출 +410.3% 폭증!)**가 동반 초과수요를 일으키고 있습니다. 그럼에도 삼성전자(보통+우선 통합)의 **최근 1분기×4 PER은 {{LIVE:samsung_per1qx4}}(4Q {{LIVE:samsung_per4q}})**에 불과해 중장기 리레이팅 여력이 막대합니다."
        ],
        "previousImplication": "11/30 +7.04% 폭등으로 19만 원선을 탈환했으며 추격 매수만 피하고 코어 물량 보유를 권고함 (11/30).",
        "newCatalyst": "12/1 정규 193,200원(+0.78% · 실시간 {{LIVE:samsung}}) 4연승 & 11월 한국 반도체 수출 $629.8억(+264.9% · eSSD +410.3%) 역대 최대 확정.",
        "updatedImplication": "월간 반도체 수출이 **$630억(+264.9%)·eSSD(컴퓨터) +410.3%**로 폭증했다는 공식 통관 데이터가 'AI 메모리 과잉론'을 숫자로 완전 분쇄함! **1Q×4 PER {{LIVE:samsung_per1qx4}}** 코어 물량을 단단히 보유하되, 단기 4연승 피로에 따른 12/4 미 NFP 전후 눌림목에서만 차분히 분할 추가하는 전략이 완벽함.",
        "implicationHistory": [
            {"time": "11/30 20:00", "text": "🟢 11/30 +7.04% 폭등! 19만 원선 단숨에 돌파 · 외인 +2.89조 쓰나미!"},
            {"time": "12/01 20:00", "text": "🟢 12/1 정규 193,200원(실시간 {{LIVE:samsung}}) 4연승! 11월 반도체 수출 $629.8억(+264.9% · 비중 51.8%) 사상 최대 확정!"}
        ],
        "actionPoints": [
            "11월 반도체 수출 +264.9% · eSSD +410.3% 실물 호황 확인 ➔ 삼성전자(1Q×4 PER {{LIVE:samsung_per1qx4}}) 핵심 코어 보유",
            "4거래일 연속 급등 직후 신용·추격 매수 금지 — 12/4 미 NFP·12/8~9 FOMC 눌림 시 분할 추가"
        ],
        "sources": ["Naver / Yahoo Finance 실시간 005930 ({{LIVE:samsung}})", "산업통상자원부 / Investing.com / 뉴스1 (12/01 삼성전자 정규 193,200원 +0.78%, 11월 반도체 수출 $629.8억 +264.9% · 컴퓨터/SSD +410.3%)"]
    },
    {
        "id": "agenda_08",
        "asOfDate": "2026-11-28",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 TSMC '$353' 탈환({{LIVE:tsm}}, {{LIVE:tsm_chg}}) & 'AI 디자인 키트(ADK · 설계효율 5배)' · 'A14(1.4나노) 고객 설계 개방' 동시 출격! (1Q×4 PER {{LIVE:tsm_per1qx4}} · 앤트로픽/오픈AI 지분동맹 시너지!)",
        "title": "[11/28 모닝] TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}) $350 돌파! 'AI 디자인 키트(ADK · 칩개발 12개월 단축)' & 1.4나노(A14) 설계 개방으로 파운드리 초격차 굳히기",
        "subtitle": "전날 앤트로픽·오픈AI 각 $5억 지분 동맹에 이어 파운드리 독점 데이터를 AI EDA에 직결… 미 BIS 제3국 OSAT 우회 규제 강화도 TSMC 독점력 강화",
        "chartImage": "assets/charts/agenda_08.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "tsm",
            "title": "TSMC(TSM) 최근 10거래일 실시간 주가 추이 ({{LIVE:tsm}})",
            "subtitle": "실시간 API 연동 차트 · 11/27 {{LIVE:tsm_chg}} 급등하며 $350 돌파({{LIVE:tsm}}, 1Q×4 {{LIVE:tsm_per1qx4}})",
            "labels": ["11/12", "11/13", "11/16", "11/17", "11/18", "11/19", "11/24", "11/25", "11/26", "11/27"],
            "values": [375.0, 368.0, 362.0, 358.0, 355.0, 352.0, 349.20, 342.34, 342.34, 353.34],
            "unit": "$",
            "color": "#06b6d4",
            "benchmark_val": 350.0,
            "benchmark_label": "재돌파 기준선 $350",
            "badge_text": "LIVE {{LIVE:tsm}}"
        },
        "keyMetrics": [
            {"label": "TSMC 주가 & 분기 PER", "value": "{{LIVE:tsm}} ({{LIVE:tsm_chg}})", "change": "4Q PER {{LIVE:tsm_per4q}} · 1Q×4 PER {{LIVE:tsm_per1qx4}} — 단숨에 $350 돌파하며 19배대 견조한 저평가"},
            {"label": "AI 디자인 키트(ADK) & A14", "value": "설계효율 5배↑ · 개발기간 12개월", "change": "TSMC 공정 지식을 AI EDA에 직결(ADK) + 차세대 A14(1.4나노급) 초기 고객 칩 설계 공식 개방!"},
            {"label": "지분동맹 · BIS 규제 수혜", "value": "앤트로픽/오픈AI 각 $5억 + OSAT 통제", "change": "미 상무부 BIS의 제3국 패스트트랙 OSAT 규제 강화 속 선단 패키징·공정 통행세 지위 절대화"}
        ],
        "facts": [
            "11월 27일(현지시간) 블랙프라이데이 뉴욕 장에서 **TSMC(TSM)가 {{LIVE:tsm_chg}} 급등한 {{LIVE:tsm}}**로 마감하며 $350 저항선을 단숨에 뚫고 올라섰습니다. 최근 1분기×4 PER은 **{{LIVE:tsm_per1qx4}}**(4Q **{{LIVE:tsm_per4q}}**)로 글로벌 선단 파운드리 독점 프리미엄 대비 여전히 합리적입니다.",
            "주가 급반등에 불을 붙인 기술 호재는 TSMC가 공식 출격시킨 **'AI 디자인 키트(ADK)'와 'A14(1.4나노급) 초기 설계 개방'**입니다. ADK는 TSMC 고유의 선단 공정 데이터를 AI 기반 전자설계자동화(EDA)에 직접 연결하는 '기술 지식 계층'으로, **디지털 칩 설계 효율을 최대 5배 끌어올리고 차세대 AI 칩 개발 주기를 12개월 수준으로 단축**시킵니다(CryptoBriefing·DigiTimes).",
            "여기에 어제 확인된 **앤트로픽·오픈AI 각 $5억 지분 동맹**과 미 상무부 BIS의 **제3국 우회 OSAT(후공정) 규제 강화**까지 맞물리며, 커스텀 AI 칩(구글·오픈AI·앤트로픽)과 GPU(엔비디아·AMD) 어느 진영이 이기든 최종 제조·패키징 이익은 TSMC로 수렴하는 독점 해자가 완벽히 굳어졌습니다."
        ],
        "previousImplication": "TSMC가 앤트로픽·오픈AI 각 $5억 지분 동맹으로 AI 자체 칩설계 시대의 최종 승자로 부각됨 (11/27).",
        "newCatalyst": "TSMC AI 디자인 키트(ADK · 설계효율 5배↑) 공식 출시 · A14(1.4나노) 고객 설계 개방 및 11/27 {{LIVE:tsm}}({{LIVE:tsm_chg}}) $350 돌파.",
        "updatedImplication": "엔비디아가 동남아 서버 출하 중단 노이즈로 +0.80%에 그친 날, **TSMC는 ADK·A14 기술 초격차로 +3.21%($353.34) 돌파**하며 '중립 파운드리 최상위 코어' 위상을 증명함! **1Q×4 PER {{LIVE:tsm_per1qx4}}**는 중장기 AI 인프라의 가장 안전한 핵심 축이므로 흔들림 없이 보유해야 함.",
        "implicationHistory": [
            {"time": "11/27 08:00", "text": "🆕 TSMC 사상 첫 중립 관행 깨고 앤트로픽·오픈AI 각 $5억 지분 동맹! AI 자체 칩설계 확산 최종 승자"},
            {"time": "11/28 08:00", "text": "🟢 TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}) $350 돌파! AI 디자인 키트(ADK · 5배 효율) & A14(1.4나노) 설계 개방!"}
        ],
        "actionPoints": [
            "글로벌 AI 반도체 포트폴리오 최상위 중립 코어로 TSMC({{LIVE:tsm}}, 1Q×4 {{LIVE:tsm_per1qx4}}) 핵심 보유 유지",
            "TSMC ADK 수혜 EDA 소프트웨어(시놉시스·케이던스) 및 선단 패키징 장비주 중장기 연동 관찰"
        ],
        "sources": ["Yahoo Finance / CNBC 실시간 TSM ({{LIVE:tsm}})", "CryptoBriefing / DigiTimes / ETNews (TSMC AI Design Kit ADK up to 5x efficiency, A14 early design readiness, BIS third-country OSAT tightening)"]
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
        "asOfDate": "2026-12-01",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 구글(Alphabet) 대폭발! '{{LIVE:google}}({{LIVE:google_chg}})' 하루 +7.35% 급등으로 $295 돌파! (블프 제미나이 쇼핑 ROI + 자체 TPU 8i Max·HBM 직거래 원가 혁명 · 여전히 4Q PER {{LIVE:google_per4q}} 15배!)",
        "title": "[12/01 모닝] 구글(Alphabet) +7.35% 폭등({{LIVE:google}}) 메가캡 AI 반격 주도! 제미나이 쇼핑 ROI & 자체 TPU 8i Max로 4Q PER {{LIVE:google_per4q}} 재평가",
        "subtitle": "엔비디아(-25% 월간 부진)에서 빅테크 AI 자금 대이동… 대량 거래 동반하며 $300 턱밑 돌파 & 알파벳 A+C 통합 4Q PER 15배대!",
        "chartImage": "assets/charts/agenda_10.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/01 구글(Alphabet 통합) +7.35%($295.16) 폭발 4대 핵심 동력 & AI 생태계 우위",
            "subtitle": "자체 TPU 8i Max·HBM 직거래 원가 절감 + 제미나이 블프 커머스 수익화 입증으로 메가캡 AI 대장주 복귀!",
            "center_label": "구글 +7.35% 폭등\n$295 돌파 · 4Q 15배",
            "badge_text": "GOOGL {{LIVE:google}}",
            "nodes": [
                {"title": "하루 +7.35% 대량 거래 돌파", "metric": "{{LIVE:google}} ({{LIVE:google_chg}})", "desc": "11/30 뉴욕 정규장서 대량 거래량을 동반하며 +7.35% 급등 — 메가캡 AI 생태계 자금 회귀 주도!", "color": "#4285f4"},
                {"title": "제미나이 블프·사이버먼데이 ROI", "metric": "전환율·객단가(AOV) 급증", "desc": "블프($130~134억)·사이버먼데이($152~157억)서 제미나이 쇼핑 추천 트래픽이 직접 AI 수익화 증명", "color": "#059669"},
                {"title": "TPU 8i Max · HBM 직거래", "metric": "브로드컴 마진 15~20% 제거", "desc": "자체 8세대 TPU(미디어텍·AMD EPYC 결합) 및 SK/삼성 HBM 직조달로 AI 인프라 원가 압도적 우위", "color": "#ec4899"},
                {"title": "앤트로픽 $100억 지분 잭팟", "metric": "4Q PER {{LIVE:google_per4q}} 저평가", "desc": "앤트로픽(ANT {{LIVE:anthropic}}, +15.86%) 상장 후 최고가 급등으로 구글 $100억 투자 지분가치도 동반 폭증!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "구글 주가 (11/30 마감)", "value": "{{LIVE:google}} ({{LIVE:google_chg}})", "change": "단숨에 $295.16 돌파하며 $300 고지 코앞! 11월 눌림목 분할 매수 전략 압도적 적중"},
            {"label": "실시간 분기 PER (A+C통합)", "value": "4Q {{LIVE:google_per4q}} / 1Q×4 {{LIVE:google_per1qx4}}", "change": "+7.35% 급등하고도 알파벳 통합 4Q PER 15배대 — 여전히 메가캡 빅테크 최상위 밸류 매력"},
            {"label": "앤트로픽 지분 시너지", "value": "구글 $100억 투자 ➔ ANT $106.45", "change": "공모가($83) 대비 앤트로픽 +28% 급등으로 구글의 AI 생태계 투자 수익·클라우드 락인 동시 강화"}
        ],
        "facts": [
            "11월 30일(현지시간) 뉴욕 증시에서 **구글(Alphabet)이 대량 거래량을 동반하며 하루 만에 {{LIVE:google_chg}} 폭등한 {{LIVE:google}}**로 마감, $300 고지 턱밑까지 단숨에 뛰어올랐습니다(Motley Fool).",
            "구글로 메가캡 AI 자금이 거세게 몰린 이유는 네 가지 팩트가 동시에 터졌기 때문입니다: ① 블랙프라이데이($130~134억)와 사이버먼데이($152~157억)에서 **제미나이(Gemini) 기반 AI 쇼핑 추천이 직접 매출 ROI**를 증명했고, ② 자체 **TPU 8i Max/8tx·HBM 직거래**로 엔비디아·브로드컴 중개 비용을 절감 중이며, ③ 구글이 $100억을 투자한 **앤트로픽(ANT)이 $106.45(+15.86%)로 폭등**하며 지분 평가이익까지 터졌고, ④ 그러고도 **알파벳 통합 4Q PER이 {{LIVE:google_per4q}}(15배대)**에 불과하기 때문입니다.",
            "11월 23일부터 'AI 거품론 장세에서 가장 안전한 빅테크 최우선 1순위'로 강조한 구글이 정확히 기대대로 메가캡 반격의 선봉에 섰습니다."
        ],
        "previousImplication": "엔비디아 세금과 ASIC 마크업을 모두 아끼는 구글(4Q PER 14배대)을 AI 빅테크 조정장 1순위 분할 매수 코어로 제시함 (11/23).",
        "newCatalyst": "11/30 구글 {{LIVE:google}}({{LIVE:google_chg}}) +7.35% 대량 거래 폭등 · 제미나이 블프 ROI 증명 · 앤트로픽($106.45) 지분 가치 급등.",
        "updatedImplication": "11월 조정장 최우선 픽이었던 **구글이 하루 +7.35%($295.16)**로 완벽히 증명됨! **4Q PER {{LIVE:google_per4q}}(15배대)**로 여전히 비싸지 않으므로 기존 핵심 코어를 굳건히 보유하되, 하루 +7% 급등 직후 추격보다 $285~$290 눌림 시에만 추가 분할해야 함.",
        "implicationHistory": [
            {"time": "11/23 18:00", "text": "🟢 폭락장 속 구글(-2.7%) 최고 방어력 & 브로드컴 패싱·HBM 직거래 확인 (1순위 코어 제시)"},
            {"time": "12/01 08:00", "text": "🟢 구글 {{LIVE:google}}({{LIVE:google_chg}}) +7.35% 대폭발! 제미나이 커머스 ROI & 앤트로픽($106) 지분 잭팟!"}
        ],
        "actionPoints": [
            "알파벳(구글 · 4Q PER {{LIVE:google_per4q}})을 미국 AI 빅테크 최상위 핵심 코어로 추세 보유 유지",
            "하루 +7.35% 급등 직후 추격 매수 자제 — $300 저항선 돌파 공방 및 12/4 NFP 변동성 시 분할 추가"
        ],
        "sources": ["Yahoo Finance / CNBC 실시간 GOOGL ({{LIVE:google}})", "Motley Fool / TradingKey (Nov 30 Alphabet +7.35% surge to $295.16 on heavy volume leading mega-cap AI rotation)"]
    },
    {
        "id": "agenda_11",
        "asOfDate": "2026-12-01",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 앤트로픽(ANT) '{{LIVE:anthropic}}({{LIVE:anthropic_chg}})' 하루 +15.86% 폭등 · '$106.45' 상장 후 최고 마감! (이틀 연속 +28% 대폭발! vs AMD {{LIVE:amd}}({{LIVE:amd_chg}}) · 1Q×4 PER {{LIVE:amd_per1qx4}} 견조!)",
        "title": "[12/01 모닝] 앤트로픽(ANT) +15.86%({{LIVE:anthropic}}) 상장 후 사상 최고 마감($100 돌파!): AI 거품론 종결 신호 & AMD({{LIVE:amd}})·하드웨어 낙수 점검",
        "subtitle": "금요일 +10.98%에 이어 월요일 +15.86% 폭등으로 공모가($83) 대비 +28%… GAAP 적자({{LIVE:anthropic_per4q}}) 추격은 경계하되 AI 인프라 발주 안도!",
        "chartImage": "assets/charts/agenda_11.svg",
        "chartConfig": {
            "type": "bar",
            "title": "앤트로픽(ANT) 주가 V자 대반전($) 및 핵심 재무·현금 규모($B) 비교",
            "subtitle": "공모가($83) 하회 공포를 딛고 이틀간 +28% 폭등하며 $106.45 상장 후 최고 종가 경신!",
            "categories": ["ANT 공모가($)", "11/26 저점($)", "11/27 종가($)", "11/30 사상최고($)", "보유 현금고($2B단위)"],
            "series_name_1": "주가($) / 현금 지표",
            "values_1": [83.0, 81.9, 91.88, 106.45, 100.0],
            "color_1": "#d97706",
            "unit": ""
        },
        "keyMetrics": [
            {"label": "앤트로픽(ANT) 사상최고", "value": "{{LIVE:anthropic}} ({{LIVE:anthropic_chg}})", "change": "금 +10.98% ➔ 월 +15.86% 연쇄 폭등! 공모가($83) 대비 +28% · 상장 후 최고가 마감(적자 {{LIVE:anthropic_per4q}})"},
            {"label": "AMD 주가 · 분기 PER", "value": "{{LIVE:amd}} ({{LIVE:amd_chg}})", "change": "4Q PER {{LIVE:amd_per4q}} ➔ 1Q×4 PER {{LIVE:amd_per1qx4}} · MI450X/455X·6세대 EPYC·PsiQuantum 확장 지속"},
            {"label": "하드웨어 4대장 낙수효과", "value": "ANT 현금 $2,000억 ➔ 칩 발주 확정", "change": "앤트로픽 시총·주가 급등은 TSMC({{LIVE:tsm}})·구글({{LIVE:google}})·삼성·SK의 2027~28 주문 안전판"}
        ],
        "facts": [
            "11월 30일(현지시간) 뉴욕 나스닥에서 **앤트로픽(ANT)이 하루 만에 {{LIVE:anthropic_chg}} 폭등한 {{LIVE:anthropic}}**로 마감하며 $100 벽을 단숨에 뚫고 **상장 후 최고 종가(Post-IPO High)**를 갈아치웠습니다(TradingKey·BigGo). 직전 블랙프라이데이(+10.98%)에 이어 단 2거래일 만에 +28.5%를 쏘아 올린 극적인 대반전입니다.",
            "지난주 공모가($83) 붕괴로 전 세계 기술주에 'AI 모델 거품 붕괴' 공포를 뿌렸던 앤트로픽이 오히려 상장 최고가로 솟구치면서, 월가의 AI 수익성 회의론이 빠르게 걷히고 있습니다. 특히 앤트로픽 $260억 사모에 참여한 **구글($100억)·엔비디아($100억)·AMD($25억)·TSMC($5억)·마이크론($10억)** 등 7대 컨소시엄의 지분 가치와 2027년 하드웨어 발주 신뢰도가 동시에 급상승했습니다.",
            "한편 **AMD({{LIVE:amd}}, {{LIVE:amd_chg}})**도 6세대 EPYC·MI450X/455X 가속기와 양자컴퓨팅(PsiQuantum) 투자 확장을 발판으로 4Q PER({{LIVE:amd_per4q}}) 대비 1Q×4 PER({{LIVE:amd_per1qx4}}) 개선 추세를 이어가고 있습니다. 다만 앤트로픽 자체는 여전히 GAAP 적자({{LIVE:anthropic_per4q}}) 변동성 구간이므로 직접 추격보다는 확정 이익 하드웨어 4대장으로 수혜를 챙기는 전략이 안전합니다."
        ],
        "previousImplication": "앤트로픽의 $2,000억 현금고를 하드웨어 발주 보증수표로 보되 GAAP 적자 구간 ANT 추격 매수는 자제함 (11/23).",
        "newCatalyst": "11/30 앤트로픽(ANT) {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) +15.86% 폭등으로 $100 돌파 및 상장 후 최고 종가 경신.",
        "updatedImplication": "앤트로픽 $106 돌파는 **'AI 모델 산업의 자금조달·투자심리 붕괴 우려가 완전히 끝났다'**는 시장의 선언임! 다만 이틀간 +28% 폭등한 적자주 ANT를 지금 따라잡기보다는, 앤트로픽의 $2,000억 실탄이 실제 매출·순이익으로 꽂히는 **구글(4Q 15배)·TSMC(1Q×4 20배)·NVDA(1Q×4 14배)·K-메모리(4~5배)**에 집중하는 것이 리스크 대비 수익률 압승 공식임.",
        "implicationHistory": [
            {"time": "11/23 18:00", "text": "🟢 AMD·앤트로픽($2,000억 현금고) 실시간 PER 대조 추적 가동"},
            {"time": "12/01 08:00", "text": "🟢 앤트로픽(ANT) {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) +15.86% 상장 최고가 돌파! AI 거품론 정면 해소!"}
        ],
        "actionPoints": [
            "앤트로픽(ANT) 이틀 +28% 폭등 직후 추격 금지(GAAP 적자 {{LIVE:anthropic_per4q}}) — 하드웨어 수혜주(TSMC·구글·삼성·SK·NVDA)로 수익화",
            "AMD({{LIVE:amd}})는 우측 시세보드에서 1Q×4 PER({{LIVE:amd_per1qx4}}) 하락 추세를 추적하며 눌림목 대응"
        ],
        "sources": ["CNBC / Yahoo Finance 실시간 ANT ({{LIVE:anthropic}}) & AMD ({{LIVE:amd}})", "TradingKey / BigGo / DistillIntelligence (Nov 30 Anthropic surges ~16% to post-IPO high close $106.45; AMD 6th-gen EPYC & MI450X/MI455X rollout)"]
    },

    # ==========================================
    # 섹션 3: 미래기술 · 우주 · 로봇 · 원전 · 바이오 (12~16)
    # ==========================================
    {
        "id": "agenda_12",
        "asOfDate": "2026-12-01",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 인류 첫 '우주 궤도 AI 데이터센터' 공식 출범! (12/1 GTC 워싱턴: 엔비디아 × 스페이스X 'NVIDIA Space Computing · Kyber Galaxy(우주용 Vera Rubin NVL72)' 공동 발표!)",
        "title": "[12/01 이브닝] 엔비디아 × 스페이스X, 궤도 AI 데이터센터 'Kyber Galaxy(우주용 베라 루빈 NVL72)' 공식 발표: 태양광 우주 컴퓨팅 시대 개막",
        "subtitle": "72 Rubin GPU + 36 Vera CPU를 지상 대비 1/3 초소형·무케이블 방사선 차폐 설계로 스페이스X 저궤도 위성에 탑재… 스타십 대량 발사 연계!",
        "chartImage": "assets/charts/agenda_12.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/01 GTC 워싱턴 발표 'NVIDIA Space Computing × SpaceX' 궤도 AI 데이터센터 4대 혁신",
            "subtitle": "스타십 상단 포획 성공(11월)이 열어젖힌 저비용 궤도 발사가 엔비디아의 우주용 베라 루빈 NVL72(Kyber Galaxy)로 즉각 사업화!",
            "center_label": "엔비디아 × 스페이스X\n궤도 AI 'Kyber Galaxy'",
            "badge_text": "SPACE COMPUTING",
            "nodes": [
                {"title": "우주용 베라 루빈 'Kyber Galaxy'", "metric": "72 Rubin GPU + 36 Vera CPU", "desc": "스페이스X와 공동 설계한 우주 인증 베라 루빈 NVL72 — 지상 시스템의 1/3 크기 초소형·무케이블·NVLink 일체화", "color": "#22c55e"},
                {"title": "극한 우주환경 생존 공학", "metric": "방사선 차폐 · 진공 액체냉각", "desc": "우주 방사선 비트플립(SEU) 자동 보정 + 진공 환경 전용 액체냉각 루프·전개형 방열판으로 열관리 완성", "color": "#0284c7"},
                {"title": "100% 태양광 · 스타십 투입", "metric": "지상 전력망 병목 완전 우회", "desc": "저궤도(LEO) 스페이스X 위성 태양광 전력 100% 가동 + 스타십 대량 수송으로 우주 AI 클러스터 초고속 확장", "color": "#7c3aed"},
                {"title": "우주 전용 AI 소프트웨어 스택", "metric": "GeoNeMo · cuGeo · cuRF", "desc": "표준 CUDA + 지구관측·기후 데이터를 지상 전송 없이 궤도에서 실시간 AI 처리하는 GeoNeMo 툴킷 동시 공개", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "12/01 GTC 워싱턴 발표", "value": "NVIDIA Space Computing (Kyber Galaxy)", "change": "엔비디아·스페이스X 공동 설계 우주 궤도 AI 데이터센터 풀스택 플랫폼 공식 발표!"},
            {"label": "초소형 우주 하드웨어 스펙", "value": "72 Rubin GPU + 36 Vera CPU (크기 1/3)", "change": "무케이블 NVLink 아키텍처 + 방사선 내성 + 진공 액체냉각 루프 & 전개형 라디에이터 탑재"},
            {"label": "산업·투자 파급 효과", "value": "스타십 발사 + 우주태양광·방열·위성", "change": "스페이스X-테슬라 합병 관측(AI5 옵티머스)과 맞물려 우주 컴퓨팅·방사선 내성 부품·HBM 수요 확장"}
        ],
        "facts": [
            "12월 1일(현지시간) 워싱턴 D.C.에서 열린 GTC 행사에서 **엔비디아(NVIDIA)와 스페이스X(SpaceX)가 우주 궤도 AI 데이터센터를 위한 풀스택 플랫폼 'NVIDIA Space Computing'을 공식 발표**했습니다(NVIDIA 공식·StreetInsider).",
            "핵심 하드웨어인 **'카이베르 갤럭시(Kyber Galaxy)'**는 스페이스X와 공동 설계한 **우주 인증형 '베라 루빈(Vera Rubin) NVL72'** 시스템으로, **72개의 Rubin GPU와 36개의 Vera CPU를 NVLink로 통합**하면서도 크기를 지상 서버의 **3분의 1 수준**인 무케이블 구조로 줄였습니다. 우주 방사선으로 인한 연산 오류(비트 플립) 대응과 진공 액체냉각 루프·전개형 방열판 기술이 집약됐습니다.",
            "저궤도(LEO) 스페이스X 위성의 **100% 태양광 전력**을 사용하고 최근 상단 포획에 성공한 **스타십(Starship)**으로 대량 배치할 수 있어, 지상 데이터센터의 최대 병목인 전력망·부지 한계를 정면 돌파합니다. 표준 CUDA와 함께 궤도 지구관측·기후 데이터를 현지 처리하는 **GeoNeMo·cuGeo·cuRF** 소프트웨어 스택도 함께 공개됐습니다."
        ],
        "previousImplication": "스타십 15차 비행 상단 공중 포획 성공으로 완전 재사용 우주경제와 위성 생태계 독점화를 분석함 (11/23).",
        "newCatalyst": "12/1 GTC 워싱턴 엔비디아 × 스페이스X 'NVIDIA Space Computing(Kyber Galaxy · 우주용 베라 루빈 NVL72)' 궤도 AI 데이터센터 공식 발표.",
        "updatedImplication": "스타십 재사용 기술이 불과 몇 주 만에 **'태양광 궤도 AI 데이터센터(Kyber Galaxy)'**라는 실질 빅테크 수요로 직결됨! **엔비디아(1Q×4 {{LIVE:nvda_per1qx4}})·TSMC·K-메모리(우주용 고신뢰 HBM)**의 장기 TAM이 지상에서 우주로 넓어졌으며, 우주항공 부품·위성통신·특수합금·태양광 밸류체인도 중장기 구조 수혜축으로 격상됨.",
        "implicationHistory": [
            {"time": "11/23 08:00", "text": "🟢 스타십 15차 우주선 상단(Ship 42) 세계 최초 젓가락 공중 포획 대성공"},
            {"time": "12/01 20:00", "text": "🟢 엔비디아 × 스페이스X, 우주 궤도 AI 데이터센터 'Kyber Galaxy(우주용 베라 루빈 NVL72)' 공식 발표!"}
        ],
        "actionPoints": [
            "우주 궤도 AI 컴퓨팅 신시장 개막 — 엔비디아({{LIVE:nvda}})·TSMC({{LIVE:tsm}})·K-메모리 장기 성장축 재평가",
            "위성통신·우주항공 부품·특수합금·방열/우주 태양광 관련 글로벌 및 국내 우주 밸류체인 중장기 추적"
        ],
        "sources": ["NVIDIA Official / StreetInsider / MLQ.ai / The Defiant (Dec 1 GTC Washington D.C.: NVIDIA Space Computing & Kyber Galaxy space-qualified Vera Rubin NVL72 codesigned with SpaceX, GeoNeMo/cuGeo/cuRF)"]
    },
    {
        "id": "agenda_13",
        "asOfDate": "2026-11-23",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 미국 SMR 규제 빗장 해제! (미 NRC, 다우·엑스에너지 '롱모트 산업용 SMR' 18개월 초고속 건설허가 — 60년 만의 고온가스로 & IEA 연 $1,350억 원전 투자!)",
        "title": "[11/23] 미 NRC '다우·엑스에너지 산업용 SMR(롱모트)' 18개월 초고속 건설허가! 60년 만의 고온가스로 돌파와 두산에너빌리티 수혜",
        "subtitle": "텍사스 화학단지에 Xe-100 SMR 4기(320MW+공정열) 건설 승인 + IEA '2035년까지 연 $1,350억 원전 투자' 전망",
        "chartImage": "assets/charts/agenda_13.svg",
        "chartConfig": {
            "type": "bar",
            "title": "다우·엑스에너지 '롱모트 SMR' 건설 허가 핵심 지표 및 IEA 원전 투자 전망",
            "subtitle": "과거 수년~10년 걸리던 미국 원전 인허가가 18개월로 단축되며 산업·데이터센터 전용 SMR 시대 개막",
            "categories": ["NRC 심사기간(개월)", "Xe-100 원자로(×10기)", "총 발전용량(×10MW)", "IEA 연 원전투자($10B)"],
            "series_name_1": "핵심 규모 지표",
            "values_1": [18.0, 40.0, 32.0, 13.5],
            "color_1": "#059669",
            "unit": ""
        },
        "keyMetrics": [
            {"label": "미 NRC 건설 허가", "value": "다우·X-energy '롱모트' 승인", "change": "미국 산업단지 최초 첨단 원전 · 근 60년 만의 고온가스로(HTGR)·첫 페블베드 승인"},
            {"label": "심사 속도 혁명", "value": "단 18개월 초고속 안전 심사", "change": "미 DOE ARDP 지원 하에 규제 병목 획기적 단축 · 뉴스케일도 AI 심사 최적화 추진"},
            {"label": "IEA 글로벌 투자 전망", "value": "2035년까지 연 $1,350억 투자", "change": "엑스에너지 핵심 주기기 파트너 두산에너빌리티·우라늄($90.1/lb) 구조적 수혜"}
        ],
        "facts": [
            "미국 원자력규제위원회(NRC)가 글로벌 화학 대기업 **다우(Dow)**와 **엑스에너지(X-energy)**의 텍사스 **'롱모트(Long Mott) 발전소'(Xe-100 고온가스로 SMR 4기, 320MW + 고온 공정 스팀)** 건설 허가를 공식 승인했습니다.",
            "이번 승인은 **미국 산업단지 내 최초 첨단 SMR, 약 60년 만의 고온가스로, 사상 첫 페블베드 노심 승인**이라는 3관왕을 단 **18개월 초고속 심사**로 통과했다는 점에서 미국 SMR 상용화의 최대 걸림돌이었던 인허가 불확실성을 깨뜨렸습니다.",
            "국제에너지기구(IEA) 역시 최신 세계에너지전망에서 **2035년까지 글로벌 원자력 투자가 연 $1,350억 규모로 확대**될 것으로 전망해, 엑스에너지 지분 투자자이자 주기기 제작 파트너인 **두산에너빌리티**와 글로벌 우라늄 밸류체인의 10년 수주 가시성이 확고해졌습니다."
        ],
        "previousImplication": "AI 데이터센터 전력 부족이 SMR과 초고압 변압기 슈퍼사이클을 견인 중이었음.",
        "newCatalyst": "미 NRC의 다우·엑스에너지 롱모트 SMR(Xe-100 4기) 18개월 초고속 건설 허가 승인 및 IEA 연 $1,350억 원전 투자 전망.",
        "updatedImplication": "미국 SMR이 '계획 단계'를 넘어 **18개월 만에 건설 허가가 나오는 현실 산업**으로 격상됨. 엑스에너지·뉴스케일·테라파워 핵심 주기기를 공급하는 **두산에너빌리티**와 우라늄(URA·URNM) 핵심 비중을 기술주 변동성과 무관하게 유지해야 함.",
        "implicationHistory": [
            {"time": "11/22 20:00", "text": "🟢 미 NRC 롱모트 SMR 18개월 초고속 승인 & IEA 연 $1,350억 원전 투자 전망 확인"}
        ],
        "actionPoints": [
            "글로벌 SMR 주기기 파운드리 '두산에너빌리티' 및 초고압 변압기(HD현대일렉트릭·효성중공업) 중장기 코어 유지",
            "우라늄 현물($90.10/lb) 및 차세대 HALEU 연료 공급망 밸류체인 분산 보유"
        ],
        "sources": ["U.S. DOE / NRC Official (Long Mott Xe-100 SMR permit)", "IEA World Energy Outlook / NucNet ($135B/yr)"]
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
