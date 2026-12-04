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
        "asOfDate": "2026-12-04",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🚀 필라델피아 반도체(SOX) '{{LIVE:sox}}({{LIVE:sox_chg}})' 10,000선 전격 돌파 대폭발! 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})·S&P {{LIVE:sp500}}({{LIVE:sp500_chg}}) vs 다우 {{LIVE:dow}}({{LIVE:dow_chg}}) — 오늘 밤 11월 비농업고용(NFP) D-DAY!",
        "title": "[12/04 모닝] SOX {{LIVE:sox}}({{LIVE:sox_chg}}) '10,000선 대돌파' 반도체 혁명! 주간 실업수당 18.1만 건(57년 최저!) 속 오늘 밤(12/4) 미 11월 NFP D-DAY",
        "subtitle": "젠슨 황 상원 청문회로 NVDA(-0.76%)만 소폭 밀렸을 뿐 AMD +7.14%·마이크론 +5.8%·앤트로픽 +8.28%·팔로알토 +14% 대폭등!",
        "chartImage": "assets/charts/agenda_01.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "sp500",
            "title": "S&P 500 지수 최근 10거래일 실시간 추이 ({{LIVE:sp500}})",
            "subtitle": "실시간 API 연동 차트 · 12/3 SOX +3.90%(10,002) 대폭발에 S&P {{LIVE:sp500}}({{LIVE:sp500_chg}})·나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) 동반 강세!",
            "labels": ["11/18", "11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03"],
            "values": [7323.6, 7175.8, 7201.1, 7182.8, 7182.8, 7297.5, 7344.7, 7404.2, 7401.3, 7406.0],
            "unit": "pt",
            "color": "#059669",
            "benchmark_val": 7400.0,
            "benchmark_label": "안착 기준선 7,400pt",
            "badge_text": "LIVE {{LIVE:sp500}}"
        },
        "keyMetrics": [
            {"label": "뉴욕 3대 지수 (12/03 마감)", "value": "나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) / S&P {{LIVE:sp500}}({{LIVE:sp500_chg}})", "change": "다우 {{LIVE:dow}}({{LIVE:dow_chg}}) 소폭 숨고르기 속 기술·반도체로 강력 순환매 재점화!"},
            {"label": "SOX 10,000선 대돌파!", "value": "SOX {{LIVE:sox}} ({{LIVE:sox_chg}})", "change": "AMD +7.14% · 마이크론 +5.8%(골드만 매수 상향) · TSMC +1.47% · 팔로알토(보안) +14% 폭등!"},
            {"label": "고용 초강세 & 오늘 밤 NFP", "value": "신규 실업수당 18.1만 건 (57년 최저!)", "change": "1969년 5월 이후 최저! 오늘 밤 11월 NFP(+9.0~9.2만 명 · 실업률 4.1% 예상)가 12/9 FOMC 결정타!"}
        ],
        "facts": [
            "12월 3일(현지시간) 뉴욕 증시는 젠슨 황 상원 공개청문회·양자보안 경고 등 대형 이벤트가 동시다발로 터진 가운데 **반도체와 사이버보안 대폭발**로 마감했습니다. **필라델피아 반도체(SOX) 지수가 하루 만에 {{LIVE:sox_chg}} 급등한 {{LIVE:sox}}**로 꿈의 10,000선을 단숨에 돌파했고, **나스닥은 {{LIVE:nasdaq_chg}} 오른 {{LIVE:nasdaq}}**, **S&P 500은 {{LIVE:sp500_chg}} 상승한 {{LIVE:sp500}}**로 7,400선에 안착했습니다(다우는 {{LIVE:dow_chg}} 내린 {{LIVE:dow}}, Nasdaq·BigGo).",
            "엔비디아({{LIVE:nvda}}, {{LIVE:nvda_chg}})가 4시간 상원 청문회 질타로 소폭 밀린 사이 자금이 비엔비디아 AI·메모리·보안주로 거세게 회전했습니다. **AMD(+7.14%)·마이크론(+5.8%, 골드만삭스 투자의견 상향)·앤트로픽(+8.28% 신고가)·팔로알토 네트웍스(+14%, 양자내성암호 수혜)**가 폭등한 반면, 실적 전망을 철회한 **C3.ai(-34%+)** 등 레거시 소프트웨어주는 급락했습니다.",
            "한편 거시 지표는 극명한 줄다리기를 예고했습니다. 12/3 발표된 **미 주간 신규 실업수당 청구건수가 18만 1,000건으로 1969년 5월 이후 무려 57년 만에 최저치**를 기록하며 고용 강세를 과시한 반면(계속 청구건수 173만 건), 앞선 ADP 민간고용(+7.6만)은 둔화됐습니다. **오늘 밤(12/4 22:30 KST) 발표될 11월 비농업고용(NFP · 컨센서스 +9.0~9.2만 명 · 실업률 4.1% · 임금 전월비 +0.3%)**이 다음 주 12/9 FOMC의 운명을 가를 최대 분수령입니다."
        ],
        "previousImplication": "12/2 SOX -2.59% 조정 직후 투매를 금지하고 12/3 젠슨 황 청문회·12/4 NFP 변동성을 분할 기회로 삼자고 권고함 (12/03 모닝).",
        "newCatalyst": "12/3 SOX {{LIVE:sox}}({{LIVE:sox_chg}}) 10,000선 돌파 · 마이크론 +5.8% · AMD +7.14% · 팔로알토 +14% 폭등 + 주간 실업수당 18.1만 건(57년 최저) 및 오늘 밤 NFP D-DAY.",
        "updatedImplication": "어제 SOX -2.59% 조정에서 공포 매도를 막아둔 전략이 하루 만에 **SOX +3.90%(10,002) 대폭발·마이크론 +5.8% 급등**으로 완벽히 적중함! 오늘 코스피는 6연승(+17.5%) 위에 마이크론 훈풍을 업고 강세 개장이 예상되나, **오늘 밤 11월 NFP(주간 실업수당 57년 최저 직후)**와 미 10년물 **{{LIVE:us10y}}** 부담이 남아 있으므로 **추격 매수·신용 금지 + 현금 20% 바벨** 규율을 반드시 지켜야 함.",
        "implicationHistory": [
            {"time": "12/03 08:00", "text": "🟡 다우 51,257(+0.63%) vs SOX -2.59% 반도체 조정! 12/3 젠슨 황 청문회 D-DAY"},
            {"time": "12/04 08:00", "text": "🚀 SOX {{LIVE:sox}}({{LIVE:sox_chg}}) 10,000선 대돌파! 마이크론 +5.8%·AMD +7.14%·팔로알토 +14% & 오늘 밤 11월 NFP D-DAY!"}
        ],
        "actionPoints": [
            "간밤 SOX +3.90%·마이크론 +5.8% 훈풍 ➔ 코스피 6연승 직후 개장 갭상승 추격·신용 매수 금지, 코어 보유 즐기기",
            "오늘 밤(12/4 22:30 KST) 미 11월 NFP(+9.0~9.2만 명 컨센서스) 서프라이즈 발 금리 변동성 대비 현금 20% 바벨 사수"
        ],
        "sources": ["Yahoo Finance 실시간 ^SOX ({{LIVE:sox}}) / ^IXIC ({{LIVE:nasdaq}}) / ^GSPC ({{LIVE:sp500}}) / ^DJI ({{LIVE:dow}})", "Nasdaq / BigGo / Staffing Industry / Axios / MUFG (Dec 3 close: SOX +3.90%, Micron +5.8% on GS upgrade, AMD +7.1%, PANW +14%, C3.ai -34%; Initial jobless claims 181K lowest since May 1969; Nov NFP consensus ~90-92K, 4.1% unemployment)"]
    },
    {
        "id": "agenda_02",
        "asOfDate": "2026-12-02",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 미 10년물 '{{LIVE:us10y}}({{LIVE:us10y_chg}})' 5% 고착 · DXY '{{LIVE:dxy}}' 21개월 신고가 · 미 나스닥 선물 '-0.8%' 눌림! (마벨 가이던스 부진 + 오늘 밤 미 ADP 고용 대기 vs 유로존 근원 CPI 2.4% 둔화!)",
        "title": "[12/02 이브닝] 미 10년물 {{LIVE:us10y}} 5% 고착 · 나스닥 선물 -0.8% 경계(마벨 부진·ADP 대기) vs 유로존 근원 CPI 2.4% 둔화",
        "subtitle": "미 3분기 GDP 4.3%·JOLTS 774만(2.5년 최대) 과열로 연준 12월 인상 기정사실화… 달러/엔 160.99엔 돌파 속 연 5% 미국채 바벨 유지!",
        "chartImage": "assets/charts/agenda_02.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "us10y",
            "title": "미국 10년물 국채금리(^TNX) 최근 10거래일 실시간 추이 ({{LIVE:us10y}})",
            "subtitle": "실시간 API 연동 차트 · 12/2 미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 5%대 고착 · 오늘 밤 ADP 고용 주목",
            "labels": ["11/16", "11/17", "11/18", "11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/02"],
            "values": [5.06, 5.04, 5.05, 5.02, 4.90, 4.85, 4.85, 4.94, 4.92, 5.05],
            "unit": "%",
            "color": "#f43f5e",
            "benchmark_val": 5.00,
            "benchmark_label": "돌파 경계선 5.00%",
            "badge_text": "LIVE {{LIVE:us10y}}"
        },
        "keyMetrics": [
            {"label": "미 10년물 · 2년물 고착", "value": "10년물 {{LIVE:us10y}} ({{LIVE:us10y_chg}}) / 2년물 4.84%", "change": "3분기 GDP 4.3%·10월 JOLTS 774만(2.5년 최대) 호조로 12월 FOMC 인상 기정사실화"},
            {"label": "뉴욕 선물·유로존 대조", "value": "나스닥 선물 -0.8% / 유로 근원 CPI 2.4%", "change": "마벨(Marvell) 매출 가이던스 부진·엔비디아 청문회 경계 vs 유로존 물가 둔화·S&P 프랑스 전망 하향"},
            {"label": "달러 21개월 신고가 vs 원화", "value": "DXY {{LIVE:dxy}} ({{LIVE:dxy_chg}}) / 원화 {{LIVE:usdkrw}}", "change": "엔화가 160.99엔으로 무너지는 와중에도 원/달러는 1,320원대 유지 ➔ 연 5% 미국채 확보 호기"}
        ],
        "facts": [
            "12월 2일(수) 저녁 뉴욕 개장을 앞두고 **S&P 500 선물은 -0.2~0.3%, 나스닥 100 선물은 -0.8~0.9% 하락**하며 숨 고르기에 들어갔습니다(InvestingLive·Moomoo). 어제 +4.71% 폭등했던 반도체 섹터가 **마벨 테크놀로지(Marvell)의 부진한 매출 전망**과 내일(12/3) 젠슨 황 엔비디아 CEO의 상원 공개 청문회 경계감에 장전 압박을 받는 데다, **미 10년물 국채금리가 {{LIVE:us10y}}({{LIVE:us10y_chg}})·2년물 4.84%**로 5%대 고금리가 굳어졌기 때문입니다.",
            "채권시장에서는 미국 3분기 GDP 4.3% 확정과 10월 JOLTS 구인건수 774만(2년 반 최대)에 이어 오늘 밤 **11월 ADP 민간고용**과 금요일(12/4) **비농업 고용보고서(NFP)**까지 강할 경우 2027년 초 연준 추가 긴축이 현실화될 수 있다는 경계가 짙습니다(Euronext·Benzinga).",
            "반면 유럽에서는 **유로존 근원 소비자물가(CPI)가 2.4%로 예상보다 낮게 둔화**되며 ECB 긴축 부담을 덜었으나(FXStreet·StoneX), S&P의 프랑스 신용등급 전망 하향이 유럽 채권 변동성을 키웠습니다. 고금리 5% 시대가 길어지는 만큼 **3배 채권 레버리지 금지 + 1배수 미국채/SGOV 20~30% 바벨** 원칙이 빛을 발합니다."
        ],
        "previousImplication": "JOLTS 773.9만·ISM 55.4 더블 서프라이즈로 10년물 5.05% 돌파를 확인하며 1배수 미국채 바벨 유지를 권고함 (12/02 모닝).",
        "newCatalyst": "12/2 미 10년물 5.05% 고착 · 마벨 부진에 나스닥 선물 -0.8% 하락 · 오늘 밤 미 ADP 대기 · 유로존 근원 CPI 2.4% 둔화.",
        "updatedImplication": "어제 SOX +4.71% 폭등 직후 **오늘 밤 마벨(Marvell) 가이던스 부진·10년물 5.05%·ADP 경계로 나스닥 선물이 -0.8% 눌림목**을 주는 전형적 변동성 장세임! 12/4 NFP 전까지 추격 매수를 자제하고 **연 5.05% 1배수 미국채·단기채 바벨 20~30%**를 지켜야 함.",
        "implicationHistory": [
            {"time": "12/02 08:00", "text": "🚨 JOLTS 773.9만·ISM 55.4 더블 호조! 미 10년물 5.05% 5% 돌파 & DXY 신고가!"},
            {"time": "12/02 20:00", "text": "🚨 미 10년물 {{LIVE:us10y}} 5% 고착 · 마벨 부진에 나스닥 선물 -0.8% 눌림 · 유로존 근원 CPI 2.4% 둔화!"}
        ],
        "actionPoints": [
            "미 10년물 5.05%·원/달러 {{LIVE:usdkrw}} 구간 — 연 5% 무위험 1배수 미국채·단기채(SGOV/BIL) 바벨 20~30% 유지",
            "오늘 밤(12/2) 미 ADP 민간고용 ➔ 내일(12/3) 젠슨 황 상원 청문회 ➔ 금(12/4) NFP 확인 전까지 레버리지 배제"
        ],
        "sources": ["Yahoo Finance 실시간 ^TNX ({{LIVE:us10y}}) & DX-Y.NYB ({{LIVE:dxy}})", "InvestingLive / Moomoo / Euronext / FXStreet / StoneX (Dec 2 Nasdaq futures -0.8% on Marvell outlook, US 10Y >5.05%, ADP ahead, Eurozone core CPI 2.4%, S&P France outlook cut)"]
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
        "asOfDate": "2026-12-04",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "MAINTAINED",
        "deltaLabel": "🟡 서울 원/달러 장중 '1,314원대(2년 2개월 최저!)' 찍고 '오픈AI 쇼크' 외인 투매에 '1,322.7원(+1.4원)' 반등 마감! (실시간 {{LIVE:usdkrw}}, DXY {{LIVE:dxy}} 2025년 3월 이후 최고!)",
        "title": "[12/04 마감] 서울 원/달러 장중 1,314원대 찍고 '오픈AI 쇼크'에 1,322.7원(+1.4원) 반전 마감(실시간 {{LIVE:usdkrw}}): DXY 105.28·오늘 밤 NFP 경계!",
        "subtitle": "장중 1,314원 초강세 기록 후 오후 양시장 동시 사이드카·외인 현물 9,579억 매도에 상승 반전… 그래도 1,320원 초강세 방어력 입증!",
        "chartImage": "assets/charts/agenda_05.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "usdkrw",
            "title": "원/달러 환율(USD/KRW) 최근 10거래일 실시간 추이 ({{LIVE:usdkrw}})",
            "subtitle": "실시간 API 연동 차트 · 12/4 장중 1,314원 최저 찍고 사이드카 충격에 서울 1,322.7원(+1.4원) 마감 · 역외 {{LIVE:usdkrw}}",
            "labels": ["11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04"],
            "values": [1330.0, 1342.4, 1343.2, 1342.7, 1337.9, 1324.8, 1326.1, 1326.2, 1321.3, 1322.7],
            "unit": "원",
            "color": "#10b981",
            "benchmark_val": 1320.0,
            "benchmark_label": "핵심 분기선 1,320원",
            "badge_text": "LIVE {{LIVE:usdkrw}}"
        },
        "keyMetrics": [
            {"label": "12/04 서울 종가 / 장중 저점", "value": "종가 1,322.7원(+1.4원) / 장중 1,314원대", "change": "오전 2년 2개월 최저(1,314원대) 경신 후 오후 양시장 사이드카·외인 이탈로 소폭 반등(역외 {{LIVE:usdkrw}})"},
            {"label": "글로벌 강달러 폭발", "value": "DXY {{LIVE:dxy}} ({{LIVE:dxy_chg}}) · 2025.3來 최고", "change": "DXY가 105.28까지 치솟고 코스피가 -5% 폭락했는데도 원/달러는 겨우 +1.4원 상승 그쳐 경이로운 방어력!"},
            {"label": "오늘 밤 NFP(22:30) 변수", "value": "NFP +9.0~9.2만 명 컨센서스 대기", "change": "125~150K 이상 과열 시 DXY·엔화(162엔 테스트) 재자극 가능 ➔ 1,320원 초반 분할 환전 전략 여전히 유효!"}
        ],
        "facts": [
            "12월 4일(금) 서울 외환시장에서 **원/달러 환율은 전일 대비 1.4원 오른 1,322.7원**(주간 종가 · 저녁 역외 {{LIVE:usdkrw}})에 마감했습니다(뉴시스·산경투데이). 장 초반에는 코스피 5,680 돌파와 함께 무려 **1,314원대(2년 2개월 만의 최저치)**까지 밀렸으나, 정오 이후 '오픈AI 쇼크'로 양 시장에 동시 매도 사이드카가 발동되고 외국인이 현물 9,579억 원을 순매도하자 상승 반전했습니다.",
            "그럼에도 외환시장이 주목한 것은 원화의 압도적인 하방 경직성(강세 체력)입니다. 같은 시각 **달러 인덱스(DXY {{LIVE:dxy}}, {{LIVE:dxy_chg}})**가 2025년 3월 이후 최고치권인 **105.28**로 치솟고 코스피가 하루 만에 -5.01% 폭락했는데도 원/달러 환율은 겨우 +1.4원 상승에 그치며 1,320원 초반대를 철벽 방어했습니다.",
            "다만 **잠시 후 22:30 KST 발표될 미국 11월 비농업고용(NFP · 예상 +9.0~9.2만 명)**이 125~150K 이상으로 과열될 경우 미 10년물({{LIVE:us10y}})과 달러/엔(162엔 테스트)이 다시 튈 수 있습니다. **1,320원 초반대 극강 원화**는 연 5.08% 1배수 미국채·달러 자산 분할 환전의 여전히 매력적인 구간입니다."
        ],
        "previousImplication": "역외 원/달러 1,317원(1,320원 하향 붕괴) 구간을 활용해 연 5.08% 미국채·미국 빅테크 분할 환전을 권고함 (12/04 모닝).",
        "newCatalyst": "12/4 장중 1,314원대(2년 2개월 최저) 터치 후 오픈AI 쇼크·사이드카 외인 매도로 서울 1,322.7원(+1.4원) 마감 · DXY {{LIVE:dxy}}(105.28) 강세.",
        "updatedImplication": "코스피 -5.01% 사이드카 폭락과 DXY 105.28 강달러 겹악재 속에서도 **원/달러가 겨우 1,322.7원(+1.4원)에 머문 것은 한국 무역흑자($486억) 기반의 체질 변화**를 증명함! 잠시 후 **22:30 미 NFP** 전후 환율 변동성에 대비해 **1,320원대 연 5.08% 1배수 미국채·달러 RP 분할 환전** 원칙을 꾸준히 이어가야 함.",
        "implicationHistory": [
            {"time": "12/04 08:00", "text": "🏆 역외 원/달러 1,317.46원 1,320원 붕괴! DXY 105 돌파 속 초강세 원화"},
            {"time": "12/04 20:00", "text": "🟡 장중 1,314원대 찍고 사이드카 충격에 1,322.7원(+1.4원) 마감 — DXY 105.28 속 철벽 방어!"}
        ],
        "actionPoints": [
            "코스피 -5% 폭락에도 1,322원대 유지({{LIVE:usdkrw}}) — 연 {{LIVE:us10y}} 1배수 미국채·달러 RP용 분할 환전 지속 유효",
            "잠시 후 22:30 미 11월 NFP 과열 시 DXY·엔화 급변동 가능성 경계 — 단기 환투기·레버리지 절대 금지"
        ],
        "sources": ["Yahoo Finance 실시간 KRW=X ({{LIVE:usdkrw}}) & DX-Y.NYB ({{LIVE:dxy}})", "뉴시스 / 산경투데이 / Admiral Markets (12/04 서울 원/달러 장중 1,314원대 최저 후 종가 1,322.7원 +1.4원 마감; DXY 105.28 highest since March 2025)"]
    },

    # ==========================================
    # 섹션 2: 반도체 & AI 빅테크 (06~11)
    # ==========================================
    {
        "id": "agenda_06",
        "asOfDate": "2026-12-04",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 젠슨 황 4시간 상원 TV 공개청문회 종료 — '첨단 칩 대중 밀반입 선서 인정' & 초당적 '고의적 묵인' 맹폭 + 2023년 이후 전 기록 보존 명령·이사회 소환장 경고! (SOX +3.90% 폭등 속 NVDA만 {{LIVE:nvda}} {{LIVE:nvda_chg}} 소외!)",
        "title": "[12/04 모닝] 젠슨 황 4시간 상원 청문회 '초당적 맹폭' & 이사회 소환장 경고: SOX +3.90% 폭등 속 NVDA만 {{LIVE:nvda}}({{LIVE:nvda_chg}}) 나홀로 소외!",
        "subtitle": "대중 밀반입 선서 시인 + 앨리스 황 사적 관계 미신고 인정… 팀 스콧 위원장 '은폐조냐 수습조냐' 직격 vs 1Q×4 PER {{LIVE:nvda_per1qx4}}(13.9배) 밸류 공방!",
        "chartImage": "assets/charts/agenda_06.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "nvda",
            "title": "엔비디아(NVDA) 최근 10거래일 실시간 주가 추이 ({{LIVE:nvda}})",
            "subtitle": "실시간 API 연동 차트 · 12/3 SOX +3.90% 대폭발 속 상원 청문회 질타로 NVDA만 {{LIVE:nvda}}({{LIVE:nvda_chg}}, 1Q×4 {{LIVE:nvda_per1qx4}}) $150 공방",
            "labels": ["11/18", "11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03"],
            "values": [151.0, 146.0, 155.38, 149.30, 149.30, 150.49, 152.55, 156.67, 151.72, 150.57],
            "unit": "$",
            "color": "#ef4444",
            "benchmark_val": 150.0,
            "benchmark_label": "핵심 지지선 $150",
            "badge_text": "LIVE {{LIVE:nvda}}"
        },
        "keyMetrics": [
            {"label": "12/03 상원 청문회 핵심 결과", "value": "대중 밀반입 선서 인정 · 사적 관계 미신고 시인", "change": "고의 직접 판매는 부인했으나 '제한 칩 탑재 컴퓨터의 대중 밀반입' 시인 + 앨리스 황 관계 이사회·정부 미신고 인정"},
            {"label": "미 상원 강경 후속 조치", "value": "2023년~ 전 기록 보존 명령 · 이사회 소환장 경고", "change": "팀 스콧(공화)·엘리자베스 워런(민주) 초당적 '고의적 묵인(Willful Blindness)' 질타 — 싱가포르 경유 추궁!"},
            {"label": "SOX +3.90% 속 나홀로 소외", "value": "{{LIVE:nvda}} ({{LIVE:nvda_chg}}) / 1Q×4 {{LIVE:nvda_per1qx4}}", "change": "4Q {{LIVE:nvda_per4q}} · AMD +7.14%·마이크론 +5.8% 폭등장서 NVDA만 하락! 4분산 전략의 위력 재증명"}
        ],
        "facts": [
            "12월 3일(현지시간) 약 4시간에 걸쳐 진행된 **미 상원 은행위원회 공개 청문회('미국의 AI 우위 보호: 수출통제 감독')**에서 **젠슨 황 엔비디아 CEO**는 여야 의원들의 매서운 초당적 십자포화를 맞았습니다(CBS News·Business Insider·The Guardian). 청문회 여파로 간밤 SOX가 +3.90%(10,002) 폭등하고 AMD(+7.14%)·마이크론(+5.8%)이 급등하는 동안 **엔비디아({{LIVE:nvda}})만 {{LIVE:nvda_chg}} 밀리며 나홀로 소외**됐습니다.",
            "황 CEO는 선서 하에 **'제한 대상 첨단 AI 칩이 탑재된 컴퓨터가 중국으로 밀반입(smuggled)되고 있다고 믿는다'**고 시인하면서도, 엔비디아가 수출통제를 위반해 유령회사에 고의로 공급한 적은 없다고 항변했습니다. 그러나 공화당 **팀 스콧 위원장**은 '수습조(cleanup crew)가 될지 은폐조(cover-up crew)가 될지 선택하라'고 직격했고, 민주당 **엘리자베스 워런 의원** 등은 싱가포르 중개사(Megaspeed International) 등에 대한 경영진의 **'고의적 묵인(Willful Blindness)'**을 질타했습니다.",
            "더불어 황 CEO는 미 정보당국이 중국 정보기관 연계를 의심하는 고객사 임원(앨리스 황)과의 사적 관계를 보안 인가 보유 상태에서도 **이사회와 미 정부에 신고하지 않았음을 인정**했습니다. 상원 은행위는 엔비디아에 **2023년 1월 1일 이후 모든 내부 기록·컴플라이언스 문서 보존을 공식 명령**하고 이사회 소환장 발부 가능성까지 경고했습니다(LawCommentary). 1Q×4 PER **{{LIVE:nvda_per1qx4}}(13.9배)**의 극단적 저평가에도 사법·거버넌스 리스크가 남아 있으므로, **단독 몰빵 금지 + TSMC·구글·K-메모리 4분산**이 절대 진리입니다."
        ],
        "previousImplication": "상원 공개청문회 모두발언의 타협 노선을 평가하면서도 생중계 질의응답 변동성 대비 4분산 원칙 고수를 권고함 (12/03 이브닝).",
        "newCatalyst": "12/3 4시간 상원 청문회 종료 — 대중 밀반입·사적 관계 미신고 시인, 2023년 이후 전 기록 보존 명령·이사회 소환장 경고 속 SOX +3.90%장서 NVDA만 {{LIVE:nvda_chg}} 소외.",
        "updatedImplication": "간밤 SOX가 +3.90%(10,002) 폭등하는데 **NVDA만 -0.76% 소외**된 사실은, 우리가 11월 말부터 강조해 온 **'엔비디아 단독 집중 탈피 ➔ TSMC·구글·삼성·SK 4분산'**이 얼마나 탁월한 리스크 관리였는지 완벽히 입증함! 다만 청문회 4시간 질타 속에서도 **$150.57(1Q×4 {{LIVE:nvda_per1qx4}} 13.9배)**에서 $150 지지선을 지켜낸 점은 하방 경직성을 보여주므로, **신규 추격은 보류하고 기존 4분산 비중만 침착히 유지**할 것.",
        "implicationHistory": [
            {"time": "12/03 20:00", "text": "🚨 젠슨 황 상원 공개청문회 모두발언 공개('지정학 안목 부족' 사과 · 타협 노선)"},
            {"time": "12/04 08:00", "text": "🚨 4시간 상원 청문회 초당적 질타 & 2023년~ 기록보존 명령! SOX +3.90% 폭등 속 NVDA만 {{LIVE:nvda}}({{LIVE:nvda_chg}}) 소외!"}
        ],
        "actionPoints": [
            "상원 기록보존 명령·이사회 소환장 리스크 잔존 ➔ 엔비디아 단독 비중 확대 금지, $145~$150 지지선 관찰",
            "단일 기업 정치·사법 리스크에서 자유로운 TSMC({{LIVE:tsm}})·구글(4Q {{LIVE:google_per4q}})·삼성·SK 4분산 코어 유지"
        ],
        "sources": ["Yahoo Finance / CNBC 실시간 NVDA ({{LIVE:nvda}})", "CBS News / Business Insider / The Guardian / LawCommentary / NPR (Dec 3 4-hour Senate Banking Committee hearing: Huang admits China chip smuggling under oath & undisclosed relationship; committee demands record preservation back to Jan 2023 & warns of board subpoenas)"]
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
        "asOfDate": "2026-12-04",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 TSMC '{{LIVE:tsm}}({{LIVE:tsm_chg}})' $376선 즉각 반등! (NVDA 상원 청문회 하락 속에도 SOX +3.90%·AMD +7.14%·구글 2027 AI 서버 추월 전망의 유일한 최종 파운드리 통행세 승자 · 1Q×4 PER {{LIVE:tsm_per1qx4}}!)",
        "title": "[12/04 모닝] TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}) 하루 만에 $376 반등! NVDA 독주 균열(AMD +7.1% · 구글 서버 추월 전망) 속 파운드리 독점 해자 극대화",
        "subtitle": "엔비디아 상원 질타(-0.76%) 날에도 AMD·구글 TPU·커스텀 ASIC 수혜를 고스란히 흡수하며 반등… 1Q×4 PER {{LIVE:tsm_per1qx4}} 최상위 코어!",
        "chartImage": "assets/charts/agenda_08.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "tsm",
            "title": "TSMC(TSM) 최근 10거래일 실시간 주가 추이 ({{LIVE:tsm}})",
            "subtitle": "실시간 API 연동 차트 · 12/3 SOX +3.90% 랠리에 힘입어 하루 만에 {{LIVE:tsm}}({{LIVE:tsm_chg}}, 1Q×4 {{LIVE:tsm_per1qx4}}) 즉각 반등!",
            "labels": ["11/18", "11/19", "11/24", "11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03"],
            "values": [358.0, 355.0, 349.20, 342.34, 342.34, 353.34, 365.37, 378.32, 370.61, 376.05],
            "unit": "$",
            "color": "#06b6d4",
            "benchmark_val": 370.0,
            "benchmark_label": "돌파 지지선 $370",
            "badge_text": "LIVE {{LIVE:tsm}}"
        },
        "keyMetrics": [
            {"label": "TSMC 반등 & 분기 PER", "value": "{{LIVE:tsm}} ({{LIVE:tsm_chg}})", "change": "4Q PER {{LIVE:tsm_per4q}} · 1Q×4 PER {{LIVE:tsm_per1qx4}} — 전일 조정 하루 만에 $376선 즉각 회복!"},
            {"label": "멀티벤더 전쟁의 절대 수혜", "value": "AMD +7.14% · 구글 AI 서버 2027 추월 전망", "change": "엔비디아 정치 노이즈로 비엔비디아 칩(AMD·구글 TPU·브로드컴) 주문이 폭증할수록 TSMC 선단 캐파 독식!"},
            {"label": "파운드리 초격차 실물", "value": "$409.3억 증설 · ADK(5배 효율) · A14", "change": "2나노·CoWoS 증설 + 앤트로픽·오픈AI 각 $5억 동맹으로 단일 칩사 리스크 완전 초월"}
        ],
        "facts": [
            "12월 3일(현지시간) 뉴욕 증시에서 필라델피아 반도체(SOX) 지수가 +3.90%(10,002) 대폭발한 가운데, **TSMC(TSM)는 {{LIVE:tsm_chg}} 반등한 {{LIVE:tsm}}**로 전일 숨고르기를 하루 만에 만회하며 $376 고지를 회복했습니다.",
            "간밤 엔비디아(-0.76%)가 4시간 상원 청문회 질타에 주춤한 사이 **AMD가 +7.14%($490.43) 폭등**했고, DigiTimes는 **구글(Alphabet)이 자체 AI 가속기(TPU) 외부 확장에 힘입어 2027년 고급 AI 서버 출하량에서 엔비디아를 추월할 것**이라는 전망을 내놓았습니다. 누가 AI 칩 왕좌를 차지하든 모든 선단 칩을 도맡아 제조하는 최종 병목은 TSMC입니다.",
            "**$409.3억(약 55조 원) 2나노·첨단 패키징 증설**, 설계 효율 5배의 **ADK**, **1.4나노(A14) 설계 개방**이라는 압도적 해자 대비 **1Q×4 PER {{LIVE:tsm_per1qx4}}**는 여전히 합리적인 구간으로, 글로벌 AI 포트폴리오 최상위 중립 코어 지위가 더욱 단단해졌습니다."
        ],
        "previousImplication": "전일 SOX -2.59% 조정 속 $370선을 지지한 TSMC를 최상위 중립 코어로 유지·눌림 매수 대기할 것을 권고함 (12/03 모닝).",
        "newCatalyst": "12/3 SOX +3.90%·AMD +7.14%·구글 2027 AI 서버 추월 전망 속 TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}) 즉각 $376 반등.",
        "updatedImplication": "엔비디아가 워싱턴 청문회로 흔들리는 날, **AMD(+7.14%)와 구글 TPU로 쏠리는 모든 멀티벤더 물량이 결국 TSMC 2나노·CoWoS로 귀결된다는 사실이 주가({{LIVE:tsm}}, {{LIVE:tsm_chg}})로 재증명**됨! 최상위 중립 코어로 흔들림 없이 보유하고 오늘 밤 NFP 단기 눌림 시 분할 보강할 것.",
        "implicationHistory": [
            {"time": "12/03 08:00", "text": "🟡 SOX -2.59% 급락 속 TSMC $370선 건강한 숨고르기 · 중립 코어 지위 절대화"},
            {"time": "12/04 08:00", "text": "🟢 멀티벤더(AMD +7.1%·구글 TPU) 수혜 흡수하며 TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}) 하루 만에 $376 반등!"}
        ],
        "actionPoints": [
            "글로벌 AI 반도체 포트폴리오 최상위 중립 코어로 TSMC({{LIVE:tsm}}, 1Q×4 {{LIVE:tsm_per1qx4}}) 핵심 보유 유지",
            "오늘 밤(12/4) 미 11월 NFP 변동성으로 $365~$370 구간 되돌림 출현 시 분할 보강 우선 검토"
        ],
        "sources": ["Yahoo Finance / CNBC 실시간 TSM ({{LIVE:tsm}})", "BigGo / DigiTimes (Dec 3 TSM rebounds +1.47% to $376.05 on SOX +3.90% rally; Google projected to surpass Nvidia in high-end AI server shipments into 2027)"]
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
        "asOfDate": "2026-12-04",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 구글(Alphabet 통합) '{{LIVE:google}}({{LIVE:google_chg}})' $291선 지지 & '4Q PER {{LIVE:google_per4q}}(14.8배!)' 초저평가 + 디지타임스 '2027년 고급 AI 서버 출하량 엔비디아 추월 전망' + 앤트로픽 지분(+8.28% 신고가!) 급등!",
        "title": "[12/04 모닝] 구글(Alphabet) {{LIVE:google}}({{LIVE:google_chg}}) 4Q PER {{LIVE:google_per4q}} 초가성비: '2027 고급 AI 서버 출하 엔비디아 추월' 전망 & 앤트로픽 +8.3% 겹호재",
        "subtitle": "자체 TPU 가속기 외부 데이터센터 확장 + $100억 투자한 앤트로픽({{LIVE:anthropic}}) 연일 사상 최고가… 메가캡 최강 안전마진!",
        "chartImage": "assets/charts/agenda_10.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/04 구글(Alphabet 통합 · {{LIVE:google}}, 4Q PER {{LIVE:google_per4q}}) 4대 핵심 펀더멘털 점검",
            "subtitle": "엔비디아 상원 청문회 리스크가 부각될수록 구글의 자체 TPU 외부 확장·4Q PER 14.8배 안전마진·앤트로픽 지분 가치가 돋보임",
            "center_label": "구글 {{LIVE:google}}\n2027 AI 서버 추월!",
            "badge_text": "GOOGL {{LIVE:google}}",
            "nodes": [
                {"title": "2027 AI 서버 출하 엔비디아 추월", "metric": "DigiTimes 단독 전망", "desc": "자체 AI 가속기(TPU)를 내부 클라우드 넘어 외부 데이터센터로 확장하며 2027년 고급 AI 서버 출하 1위 도약 전망!", "color": "#4285f4"},
                {"title": "4Q PER 14배대 절대 안전마진", "metric": "4Q {{LIVE:google_per4q}} / 1Q×4 {{LIVE:google_per1qx4}}", "desc": "알파벳 A+C 통합 기준 4Q PER 14배대 — SOX +3.90% 폭등장 속 아직 과열 없는 미국 빅테크 최강 가성비!", "color": "#059669"},
                {"title": "앤트로픽 +8.28% 사상 최고가", "metric": "구글 $100억 지분 급등", "desc": "구글이 초기 $100억을 투자한 앤트로픽({{LIVE:anthropic}})이 간밤 +8.28% 폭등하며 5연승 신고가 경신!", "color": "#d97706"},
                {"title": "8대 빅테크 PQC · 웨이모 동맹", "metric": "차세대 보안·로보택시 선도", "desc": "양자내성암호(PQC) 전환 공동성명 주도 + 자회사 웨이모 로보택시 확장으로 단일 칩 정치 리스크 완전 우회", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "구글 주가 (12/03 마감)", "value": "{{LIVE:google}} ({{LIVE:google_chg}})", "change": "전일 숨고르기 뒤 $291선 단단히 지지 — $300 돌파 재도전 에너지를 축적하는 건강한 횡보 구간"},
            {"label": "실시간 분기 PER (A+C통합)", "value": "4Q {{LIVE:google_per4q}} / 1Q×4 {{LIVE:google_per1qx4}}", "change": "미국 메가캡 빅테크 중 가장 매력적인 4Q 14배대 실적 가성비 — 오늘 밤 NFP 변동성 시 1순위 분할 대상"},
            {"label": "생태계 대형 호재 (12/04)", "value": "2027 AI 서버 추월 전망 · ANT {{LIVE:anthropic}}", "change": "DigiTimes '2027 구글 AI 서버 출하 엔비디아 추월' 전망 + 지분 보유 앤트로픽 간밤 +8.28% 폭발!"}
        ],
        "facts": [
            "12월 3일(현지시간) 뉴욕 증시에서 **구글(Alphabet A+C 통합)은 {{LIVE:google_chg}} 강보합인 {{LIVE:google}}**로 마감하며 $290 지지선을 견고하게 다졌습니다. 알파벳 A+C 통합 **최근 4분기 PER은 여전히 {{LIVE:google_per4q}}(14.8배)**에 불과해 메가캡 빅테크 중 최강의 밸류에이션 안전마진을 유지 중입니다.",
            "간밤 업계 전문매체 DigiTimes는 **구글이 자체 맞춤형 AI 가속기(TPU)를 내부 클라우드 넘어 외부 데이터센터 공급망으로 본격 확장함에 따라, 2027년 고급 AI 서버 출하량에서 엔비디아를 추월할 것**이라는 파격 전망을 내놓았습니다. 엔비디아의 워싱턴 청문회 리스크가 불거질수록 '탈엔비디아 풀스택 AI'의 최종 승자로 구글이 부각되고 있습니다.",
            "여기에 구글이 핵심 지분($100억 투자)을 보유한 **앤트로픽(ANT)이 간밤 {{LIVE:anthropic_chg}} 폭등한 {{LIVE:anthropic}}**로 5연승 사상 최고가를 경신해 평가익도 불어나고 있습니다. **$285~$292 구간**은 오늘 밤 NFP 변동성을 활용한 최우선 분할 매수 타점입니다."
        ],
        "previousImplication": "$300 저항 앞 숨고르기로 4Q PER 14배대에 재진입한 $285~$292 구간을 분할 매수 기회로 제시함 (12/03 모닝).",
        "newCatalyst": "12/3 구글 {{LIVE:google}}({{LIVE:google_chg}}) $291 지지 + DigiTimes '2027 고급 AI 서버 출하 엔비디아 추월' 전망 + 앤트로픽 +8.28% 폭등.",
        "updatedImplication": "AMD(+7.14%)·앤트로픽(+8.28%)이 수직 폭등하는 사이 **구글은 4Q PER {{LIVE:google_per4q}}(14.8배)의 편안한 자리({{LIVE:google}})**에서 2027년 AI 서버 출하 1위 전망과 앤트로픽 지분 급등이라는 실물 호재를 차곡차곡 쌓고 있음! 과열된 종목 추격 대신 **구글·TSMC·K-메모리 코어**에 무게를 싣는 전략이 압도적으로 유리함.",
        "implicationHistory": [
            {"time": "12/03 08:00", "text": "🟡 $300 저항 앞 숨고르기($291) ➔ 4Q PER 14배대 재진입 분할 기회"},
            {"time": "12/04 08:00", "text": "🟢 구글 {{LIVE:google}}({{LIVE:google_chg}}) $291 지지 · '2027 AI 서버 출하 엔비디아 추월' 전망 & 앤트로픽 +8.28% 겹호재!"}
        ],
        "actionPoints": [
            "알파벳(구글 · 4Q PER {{LIVE:google_per4q}}) 핵심 코어 유지 및 오늘 밤 NFP 변동성 $285~$292 구간 분할 추가",
            "원/달러 {{LIVE:usdkrw}}(1,317원대) 초강세 환율과 결합해 저PER 미국 AI 메가캡 비중 효율적 확대"
        ],
        "sources": ["Yahoo Finance / CNBC 실시간 GOOGL ({{LIVE:google}}) & ANT ({{LIVE:anthropic}})", "DigiTimes (Dec 3 Google forecasted to surpass Nvidia in high-end AI server shipments into 2027 as custom accelerators expand externally)"]
    },
    {
        "id": "agenda_11",
        "asOfDate": "2026-12-04",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🚀 '비엔비디아 AI 쌍두마차' 대폭발! 앤트로픽(ANT) '{{LIVE:anthropic}}({{LIVE:anthropic_chg}})' 5연승 역대최고가($121 돌파!) & AMD '{{LIVE:amd}}({{LIVE:amd_chg}})' $490 폭등! (NVDA 청문회 소외 자금 대거 유입!)",
        "title": "[12/04 모닝] 앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) $121 돌파 5연승 신화 & AMD {{LIVE:amd}}({{LIVE:amd_chg}}) $490 대폭발: '탈엔비디아 AI 자금' 대이동!",
        "subtitle": "앤트로픽 양자보안 AI 연구·지수 편입 기대에 공모가 대비 +45.8% 질주 · AMD 데이터센터·웨이모 수주 폭발… 단, 초고밸류 추격 경계!",
        "chartImage": "assets/charts/agenda_11.svg",
        "chartConfig": {
            "type": "bar",
            "title": "12/03 뉴욕 AI·반도체 6대장 희비 (%) — 앤트로픽(+8.28%)·AMD(+7.14%)·마이크론(+5.80%) 대폭발 vs NVDA(-0.76%)",
            "subtitle": "젠슨 황 상원 청문회로 엔비디아만 -0.76% 밀린 사이, 비엔비디아 AI·메모리 진영으로 글로벌 자금이 폭포수처럼 유입!",
            "categories": ["앤트로픽($121)", "AMD($490)", "마이크론(MU)", "SOX(10,002)", "TSMC($376)", "엔비디아($150)"],
            "series_name_1": "12월 3일 뉴욕 정규장 등락률 (%)",
            "values_1": [8.28, 7.14, 5.80, 3.90, 1.47, -0.76],
            "color_1": "#059669",
            "unit": "%"
        },
        "keyMetrics": [
            {"label": "앤트로픽(ANT) 5연승 역대최고", "value": "{{LIVE:anthropic}} ({{LIVE:anthropic_chg}})", "change": "공모가($83) 대비 +45.8% 폭주! AI 양자암호(PQC) 연구·엔터프라이즈 클로드·지수 편입 기대 총폭발!"},
            {"label": "AMD $490 돌파 대폭등", "value": "{{LIVE:amd}} ({{LIVE:amd_chg}})", "change": "엔비디아 청문회 반사이익 + AI 데이터센터 클러스터·웨이모 자율주행 칩 계약 모멘텀으로 $500 턱밑!"},
            {"label": "실시간 분기 PER 경고등", "value": "AMD 1Q×4 {{LIVE:amd_per1qx4}} / ANT {{LIVE:anthropic_per4q}}", "change": "AMD 4Q {{LIVE:amd_per4q}}(105배!) · 앤트로픽 GAAP 적자 구간 ➔ 추격 금지, 수혜 통행세 TSMC·K-메모리 집중!"}
        ],
        "facts": [
            "12월 3일(현지시간) 뉴욕 증시에서 엔비디아(-0.76%)가 4시간 상원 공개청문회 포화에 묶인 사이, **비엔비디아 AI 진영의 쌍두마차가 역사적인 대폭발**을 일으켰습니다. **앤트로픽(ANT)은 하루 만에 {{LIVE:anthropic_chg}} 급등한 {{LIVE:anthropic}}**로 5연승 사상 최고가($121 돌파 · 공모가 $83 대비 +45.8%)를 썼고, **AMD 역시 {{LIVE:amd_chg}} 폭등한 {{LIVE:amd}}**로 $500 고지 턱밑까지 치솟았습니다(BigGo·Motley Fool·MLQ).",
            "**앤트로픽**은 8대 빅테크 양자내성암호(PQC) 공동성명 핵심 주체로 AI 보안 연구 리더십이 부각된 데다, 오는 **12월 14일 침묵기간 종료(월가 첫 리포트 개시) 및 러셀 미국 지수 편입**에 따른 기관 패시브 매수 기대감이 주가를 밀어 올렸습니다(Morningstar·Invezz).",
            "**AMD**는 엔비디아의 정치·수출통제 리스크가 부각될수록 데이터센터 고객사들이 '제2의 AI 칩 공급선(MI 시리즈 · 웨이모 자율주행 칩)'으로 발주를 다변화한다는 기대가 폭발했습니다. 다만 **AMD 4Q PER {{LIVE:amd_per4q}}(105배) · 1Q×4 {{LIVE:amd_per1qx4}}(82배)**와 적자주 **앤트로픽({{LIVE:anthropic_per4q}})**은 단기 과열이 극심하므로, 이들의 폭등을 **TSMC(21배)·구글(14.8배)·삼성·SK(4~5배)**의 확고한 수요 보증서로 활용하는 전략이 정석입니다."
        ],
        "previousImplication": "SOX 조정 속 앤트로픽 4연승을 AI 수요 건재 신호로 해석하며 고PER 추격 대신 TSMC·구글·K-메모리 집중을 권고함 (12/03 모닝).",
        "newCatalyst": "12/3 앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) 5연승 $121 역대최고가 & AMD {{LIVE:amd}}({{LIVE:amd_chg}}) $490 폭등!",
        "updatedImplication": "앤트로픽(+8.28%)과 AMD(+7.14%)의 동반 폭등은 **'엔비디아 정치 리스크 = AI 버블 붕괴'가 아니라 'AI 인프라 지출의 멀티벤더 확산'**임을 100% 확정함! 다만 5연승 적자주(ANT)와 105배 고밸류(AMD)를 지금 추격하면 12/4 NFP·12/14 이후 차익 매물에 물릴 수 있으므로, **구글(앤트로픽 $100억 지분·4Q 14.8배)·TSMC(AMD 위탁생산·1Q×4 21배)·K-메모리(4~5배)**로 안전하게 과실을 수확할 것!",
        "implicationHistory": [
            {"time": "12/03 08:00", "text": "🟢 반도체 -2.59% 급락 속 앤트로픽($111.78) 나홀로 4연승 신고가!"},
            {"time": "12/04 08:00", "text": "🚀 앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) $121 5연승 신화 & AMD {{LIVE:amd}}({{LIVE:amd_chg}}) $490 대폭발!"}
        ],
        "actionPoints": [
            "앤트로픽 5연승(+45.8% · 적자 {{LIVE:anthropic_per4q}}) · AMD 4Q {{LIVE:amd_per4q}}(105배) 단기 과열 구간 추격 매수 절대 자제",
            "멀티벤더 AI 폭증의 저PER 수혜주(TSMC · 구글 · 삼성전자 · SK하이닉스) 코어 비중으로 안전하게 수익 향유"
        ],
        "sources": ["CNBC / Yahoo Finance 실시간 ANT ({{LIVE:anthropic}}) & AMD ({{LIVE:amd}})", "BigGo / Motley Fool / Morningstar / Invezz (Dec 3 Anthropic surges +8.28% to $121.04 ATH on index inclusion & PQC AI spotlight; AMD jumps +7.14% to $490.43 on data center & Waymo momentum)"]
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
