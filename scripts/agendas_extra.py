# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 회차 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 반도체 · AI: SOX +5.99% 대폭발! 앤트로픽 $260억 빅테크 연합 공시 + 엔비디아 $170억 금융 + 애플-마이크론 $85억 (agenda_245)
    # ==========================================
    {
        "id": "agenda_245",
        "asOfDate": "2026-12-17",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🚀 [필라델피아 반도체(SOX) {{LIVE:sox_chg}} 대폭발!] 앤트로픽 $260억 사모배정(AMD·엔비디아·TSMC·구글·마이크론 동시 참여) 8-K 공시 + 엔비디아-앤트로픽 $170억 칩 금융 협상 + 애플-마이크론 $85억 미 본토 메모리 계약 ➔ AMD {{LIVE:amd_chg}} · TSM {{LIVE:tsm_chg}} · NVDA {{LIVE:nvda_chg}} 폭등!",
        "title": "[12/17 모닝·반도체 SOX {{LIVE:sox_chg}} 대폭발!] 앤트로픽 $260억 빅테크 연합 8-K 공시 & 애플-마이크론 $85억 계약 ➔ AMD {{LIVE:amd_chg}} · TSM {{LIVE:tsm_chg}} · NVDA {{LIVE:nvda_chg}} 랠리!",
        "subtitle": "엔비디아·골드만·아폴로의 $170억 GPU 금융 논의까지 가세하며 'AI 자금 경색론' 단숨에 격파… 오늘 밤 마이크론 실적 기대감 최고조!",
        "chartImage": "assets/charts/agenda_245.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "sox",
            "title": "필라델피아 반도체 지수(SOX) 실시간 추이 ({{LIVE:sox}})",
            "subtitle": "실시간 API 연동 차트 · 앤트로픽 $260억 연합 공시·애플-마이크론 $85억 계약에 하루 만에 {{LIVE:sox_chg}} 급반등!",
            "labels": ["12/04", "12/07", "12/08", "12/09", "12/10", "12/11", "12/14", "12/15", "12/16", "12/17"],
            "values": [9580.0, 9490.0, 9320.0, 9410.0, 9260.0, 9120.0, 9167.0, 8840.2, 8840.2, 9369.9],
            "unit": "pt",
            "color": "#059669",
            "benchmark_val": 9000.0,
            "benchmark_label": "돌파 탈환선 9,000pt",
            "badge_text": "LIVE {{LIVE:sox}}"
        },
        "keyMetrics": [
            {"label": "간밤 미국 반도체 주가 대폭발", "value": "SOX {{LIVE:sox}}({{LIVE:sox_chg}}) · AMD {{LIVE:amd}}({{LIVE:amd_chg}}) · TSM {{LIVE:tsm}}({{LIVE:tsm_chg}})", "change": "NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}}, 1Q×4 {{LIVE:nvda_per1qx4}}) · 구글 {{LIVE:google}}({{LIVE:google_chg}}, 4Q {{LIVE:google_per4q}}) · ANT {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) 동반 상승!"},
            {"label": "앤트로픽 $260억 사모 + $170억 GPU 금융", "value": "SEC 8-K 공시: AMD·엔비디아·TSMC·구글·마이크론·MS·브로드컴 참여", "change": "골드만삭스·아폴로와 $170억 규모 엔비디아 GPU 금융(엔비디아 일부 잔존가치 보증) 논의까지 부각!"},
            {"label": "애플-마이크론 $85억 미 본토 메모리 계약", "value": "버지니아 매너서스 팹서 맞춤형 LPDDR5X 생산 (2028~2030년+)", "change": "애플 자체 5G 모뎀용 첫 미국 내 첨단 LPDDR5X 생산 확정 — 오늘 밤(12/17 장후) 마이크론 Q1 실적 화룡점정 대기!"}
        ],
        "facts": [
            "12월 16일(현지시간) 뉴욕 반도체 업종이 **필라델피아 반도체 지수(SOX) {{LIVE:sox}}({{LIVE:sox_chg}})**로 폭발적인 반등에 성공했습니다(Nasdaq·StockTitan·QuantiSnow). 기폭제는 나스닥 상장(ANT) 직후 **앤트로픽이 SEC Form 8-K로 공시한 260억 달러 규모의 동시 사모배정(Class N)**이었습니다. 핵심 매수자 명단에 **AMD, 브로드컴, 구글(알파벳), 마이크론, 마이크로소프트, 엔비디아, TSMC 파트너스**가 총출동한 사실이 확인되자, 시장은 AI 생태계 핵심 하드웨어 연합의 결속을 재확인하며 **AMD {{LIVE:amd}}({{LIVE:amd_chg}}), TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}, 1Q×4 {{LIVE:tsm_per1qx4}}), 엔비디아 {{LIVE:nvda}}({{LIVE:nvda_chg}}, 1Q×4 {{LIVE:nvda_per1qx4}})**를 일제히 끌어올렸습니다.",
            "여기에 **엔비디아가 골드만삭스·아폴로 글로벌 매니지먼트 등 월가 대형 금융기관과 손잡고 앤트로픽에 약 170억 달러 규모의 AI 칩 판매·금융 패키지**를 논의 중이라는 보도도 나왔습니다(InvestingLive·TradingKey). 엔비디아가 추진 중인 5,000억 달러 규모 제3자 컴퓨팅 인프라 자본 동원 구상의 첫 대형 프로젝트로, 대주단이 앤트로픽 신용을 토대로 자금을 대되 엔비디아가 칩 잔존가치 일부를 보증하는 구조입니다.",
            "메모리 진영에서도 **애플과 마이크론이 약 85억 달러 규모의 다년 전략 파트너십**을 공식 발표했습니다(Micron·Tom's Hardware). 마이크론은 버지니아주 매너서스 공장에서 애플 자체 5G 셀룰러 모뎀용 맞춤형 **LPDDR5X 저전력 DRAM**을 2028년부터 2030년 이후까지 생산할 예정이며, 이는 미국 본토 최초의 첨단 LPDDR5X 양산 사례로 오늘 밤(12/17 장후) 마이크론 실적 발표를 앞둔 투자 심리에 불을 붙였습니다."
        ],
        "previousImplication": "TSMC 텍사스 $226억 2나노 확정과 엔비디아 대중 칩 중단 엇박자 속 TSMC·구글·삼성·SK 코어 유지를 권고함 (12/16 이브닝).",
        "newCatalyst": "12/16 앤트로픽 $260억 8-K 빅테크 연합 공시 + 엔비디아-골드만-아폴로 $170억 GPU 금융 협의 + 애플-마이크론 $85억 미 본토 LPDDR5X 계약 ➔ SOX +5.99% · AMD +9.30% · TSM +5.04% 폭등.",
        "updatedImplication": "지난 사흘간 시장을 짓눌렀던 **'AI 데이터센터 자금 경색론'과 '대중 칩 규제 공포'를 앤트로픽 $260억 연합·엔비디아 $170억 금융·애플 $85억 메모리 계약 3연타가 하루 만에 뒤집음!** 특히 급등 뒤에도 **NVDA(1Q×4 {{LIVE:nvda_per1qx4}})·TSM(1Q×4 {{LIVE:tsm_per1qx4}})·구글(4Q {{LIVE:google_per4q}})**은 여전히 10배대 초중반의 압도적 실적 밸류에이션이며, 고PER인 **AMD(1Q×4 {{LIVE:amd_per1qx4}})**나 적자인 **앤트로픽(4Q {{LIVE:anthropic_per4q}})** 추격보다는 **실적·저평가 1군 코어(TSM·NVDA·구글 + 국내 삼성·SK) 중심 보유 전략**이 정석임!",
        "implicationHistory": [
            {"time": "12/17 08:00", "text": "🚀 SOX {{LIVE:sox_chg}} 대폭발! 앤트로픽 $260억 빅테크 연합·엔비디아 $170억 금융·애플-마이크론 $85억 계약으로 AI 공포 완전 반전!"}
        ],
        "actionPoints": [
            "AMD({{LIVE:amd_chg}}, 1Q×4 {{LIVE:amd_per1qx4}}) 단기 급등 추격보다 실적·저평가 코어인 TSM({{LIVE:tsm_per1qx4}})·NVDA({{LIVE:nvda_per1qx4}})·구글({{LIVE:google_per4q}}) 보유 유지",
            "오늘 밤(12/17 미 장후 · 내일 새벽 KST) 마이크론 Q1 실적 및 HBM/자사주 가이던스로 글로벌 메모리 랠리 지속 여부 검증"
        ],
        "sources": ["Yahoo Finance/CNBC 실시간 ^SOX ({{LIVE:sox}}) / AMD ({{LIVE:amd}}) / TSM ({{LIVE:tsm}}) / NVDA ({{LIVE:nvda}}) / GOOGL ({{LIVE:google}}) / ANT ({{LIVE:anthropic}})", "SEC Form 8-K / PRNewswire / StockTitan / QuantiSnow / InvestingLive / Micron / Tom's Hardware (Dec 16 Anthropic $26B concurrent private placement with AMD, Broadcom, Google, Micron, Microsoft, Nvidia, TSMC Partners; Nvidia-Goldman-Apollo ~$17B GPU financing talks; Apple-Micron ~$8.5B Virginia LPDDR5X memory deal ahead of Dec 17 earnings)"]
    },

    # ==========================================
    # 2. 거시경제 · 슈퍼목요일 D-Day! 미 11월 소매판매 '주유소 제외 +0.5%' 견조 ➔ 뉴욕 3대지수 반등 vs 미 10년물 4.89% · DXY 106.57 (agenda_246)
    # ==========================================
    {
        "id": "agenda_246",
        "asOfDate": "2026-12-17",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🏦 [슈퍼목요일 D-Day!] 미 11월 소매판매 '헤드라인 0.0% · 주유소 제외 +0.5%' 연말 소비 건재 확인 ➔ S&P500 {{LIVE:sp500_chg}}·나스닥 {{LIVE:nasdaq_chg}} 반등! vs 미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}})·DXY {{LIVE:dxy}}({{LIVE:dxy_chg}}) 동반 상승 — 오늘 밤 BoE·ECB · 내일 BoJ 결전!",
        "title": "[12/17 모닝·슈퍼목요일 D-Day!] 미 11월 소매판매 주유소 제외 +0.5% 견조 ➔ S&P {{LIVE:sp500_chg}}·나스닥 {{LIVE:nasdaq_chg}} 반등 vs 미 10년물 {{LIVE:us10y}}·DXY {{LIVE:dxy}} 재상승! 오늘 밤 BoE·ECB 연쇄 인상 대기",
        "subtitle": "유가 하락(-5.3% 주유소 매출) 걷어낸 미국 연말 소비는 튼튼했다… 오늘 밤 21:00 BoE(4.25%) · 22:15 ECB(2.75%) · 내일 BoJ(1.5%) G7 동시 긴축 시험대!",
        "chartImage": "assets/charts/agenda_246.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "us10y",
            "title": "미국 10년물 국채금리(%) 최근 10거래일 실시간 추이 ({{LIVE:us10y}})",
            "subtitle": "실시간 API 연동 차트 · 견조한 미 근원 소매판매(+0.5%)·G7 긴축 경계에 {{LIVE:us10y}}({{LIVE:us10y_chg}})로 4.9%선 근접!",
            "labels": ["12/04", "12/07", "12/08", "12/09", "12/10", "12/11", "12/14", "12/15", "12/16", "12/17"],
            "values": [4.95, 4.91, 4.86, 4.89, 4.92, 4.88, 4.87, 4.84, 4.84, 4.89],
            "unit": "%",
            "color": "#e11d48",
            "benchmark_val": 5.00,
            "benchmark_label": "경계 저항선 5.00%",
            "badge_text": "LIVE {{LIVE:us10y}}"
        },
        "keyMetrics": [
            {"label": "12/16 뉴욕 3대 지수 반등 마감", "value": "S&P500 {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})", "change": "다우 {{LIVE:dow}}({{LIVE:dow_chg}}) · 공포지수(VIX) -6% 이상 급락 — 사흘 만의 기술주 주도 강한 반격!"},
            {"label": "미국 11월 소매판매 확정 (미 상무부)", "value": "헤드라인 0.0%($7,487억 · 전년비 +6.2%) / 주유소 제외 +0.5%", "change": "휘발유가 하락(-5.3% 주유소 매출) 제외 시 연말 소비 체력 건재 확인 ➔ 경기침체 공포 진정!"},
            {"label": "채권·외환 긴장 & 슈퍼목요일 시간표", "value": "미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) · DXY {{LIVE:dxy}}({{LIVE:dxy_chg}}) · 원/달러 {{LIVE:usdkrw}}", "change": "오늘 밤 21:00 BoE(4.25% 확률 74%) · 22:15 ECB(2.75%) · 내일(12/18) BoJ(1.5%, 올해 3번째 인상) 3연타!"}
        ],
        "facts": [
            "간밤 미국 상무부 인구조사국이 발표한 **2026년 11월 미국 소매판매**는 전월 대비 **헤드라인 0.0%(7,487억 달러, 전년 동월 대비 +6.2%)**로 시장 예상에 부합했습니다(Census.gov·ABA). 특히 주유소 매출이 유가 하락 여파로 -5.3% 급감한 착시를 걷어낸 **주유소 제외 근원 소매판매는 전월 대비 +0.5%** 증가해, 고금리 속에서도 미국 소비자의 연말 쇼핑 체력이 여전히 튼튼함을 증명했습니다(The Business Journal).",
            "소비 견조와 반도체 대형 호재가 맞물리며 뉴욕증시는 **S&P 500 {{LIVE:sp500}}({{LIVE:sp500_chg}}), 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}), 다우 {{LIVE:dow}}({{LIVE:dow_chg}})**로 일제히 반등했고 VIX 지수는 6% 넘게 떨어졌습니다(CEO Economy). 다만 강한 근원 소비와 G7 동시 긴축 경계감이 겹치며 **미 10년물 국채금리가 {{LIVE:us10y}}({{LIVE:us10y_chg}})**로 올라 4.9% 턱밑에 섰고, **달러인덱스(DXY)도 {{LIVE:dxy}}({{LIVE:dxy_chg}})**로 강세를 확장했습니다.",
            "이제 글로벌 금융시장은 **오늘 밤 '슈퍼목요일' 중앙은행 릴레이**에 돌입합니다(BigGo·StoneX). 한국시간 **오늘 밤 21:00 영란은행(BoE, 4.25%로 +25bp 인상 확률 74%·이코노미스트 의견 팽팽)**과 **22:15 유럽중앙은행(ECB, 에너지발 물가 압력 속 예금금리 2.75%로 +25bp 인상 유력)**이 잇따라 금리를 결정하며, 내일(12/18)은 **일본은행(BoJ, 올해 3번째 인상인 1.5% 전망)**이 엔저 방어를 위해 바통을 이어받습니다."
        ],
        "previousImplication": "영국 CPI 하회 발 DXY 106 돌파 국면에서 오늘 밤 미 소매판매와 BoE·ECB·BoJ 통과 시 강달러 피크아웃 가능성을 점검할 것을 제시함 (12/16 이브닝).",
        "newCatalyst": "12/16 미 11월 근원 소매판매(주유소 제외 +0.5%) 견조 ➔ 뉴욕 3대 지수 반등 + 미 10년물 4.89%·DXY 106.57 상승 속 오늘 밤 BoE·ECB 슈퍼목요일 개막.",
        "updatedImplication": "**'소비 견조(+0.5%) + VIX -6% 급락 + 미 10년물 4.89% 5% 미만 억제'**는 위험자산에 꽤 우호적인 골디락스 조합임! 다만 **DXY {{LIVE:dxy}}와 미 10년물 {{LIVE:us10y}}가 5.0% 경계선에 바짝 붙은 상태**이므로, 오늘 밤 **BoE·ECB의 매파/비둘기 톤(추가 인상 종료 시사 여부)**과 내일 **BoJ 1.5% 인상 직후 엔캐리 변동성**을 확인한 뒤 채권·환율 포지션을 조정하는 신중한 리스크 관리가 필수임!",
        "implicationHistory": [
            {"time": "12/17 08:00", "text": "🏦 미 11월 주유소 제외 소매판매 +0.5% 견조 ➔ 뉴욕 3대지수 반등 vs 미 10년물 {{LIVE:us10y}}·DXY {{LIVE:dxy}} 재상승! 오늘 밤 BoE·ECB 슈퍼목요일 결전!"}
        ],
        "actionPoints": [
            "오늘 밤 21:00 BoE · 22:15 ECB 결정 및 라가르드 기자회견에서 미 10년물({{LIVE:us10y}}) 5.0% 돌파 여부 및 DXY({{LIVE:dxy}}) 꺾임 체크",
            "원/달러 {{LIVE:usdkrw}} 고점 권역 추격 환전 자제 — 내일 BoJ(1.5%) 인상 직후 엔화·원화 동반 강세 전환 가능성 주시"
        ],
        "sources": ["Yahoo Finance 실시간 ^GSPC ({{LIVE:sp500}}) / ^IXIC ({{LIVE:nasdaq}}) / ^DJI ({{LIVE:dow}}) / ^TNX ({{LIVE:us10y}}) / DX-Y.NYB ({{LIVE:dxy}}) / KRW=X ({{LIVE:usdkrw}})", "US Census Bureau / ABA / The Business Journal / CEO Economy / StoneX / BigGo (Dec 16 US Nov retail sales headline 0.0% $748.7B, +6.2% YoY, ex-gas stations +0.5% after -5.3% pump drop; S&P 500 +1.17%, Nasdaq +1.48%, VIX -6%+; Dec 17 BoE 4.25% 74% odds & ECB 2.75% hike, Dec 18 BoJ 1.5% hike)"]
    },

    # ==========================================
    # 3. 첨단기술 · 우주·SMR·양자·로봇: X-energy·Tract 960MW SMR 2기 구속력 협약 & SpaceX Starship 16차 '더블 캐치' D-3 (agenda_247)
    # ==========================================
    {
        "id": "agenda_247",
        "asOfDate": "2026-12-17",
        "category": "frontier",
        "categoryLabel": "첨단기술 · 우주 · 로봇 · SMR · 양자",
        "importance": "HIGH",
        "deltaStatus": "NEW",
        "deltaLabel": "🛰️ [AI 데이터센터 SMR 1.92GW 빅딜 & SpaceX 사상 첫 '더블 캐치' D-3!] X-energy·Tract 미 서부 AI 데이터센터용 960MW Xe-100 SMR 최대 2기 구속력 협약 체결! SpaceX Starship 16차(12/20) 부스터+우주선 동시 포획 & Starlink V3 24기 탑재 예고!",
        "title": "[12/17 모닝·우주 & SMR 더블 빅딜!] X-energy·Tract '960MW SMR 2기(1.92GW)' AI 데이터센터 구속력 협약 + SpaceX Starship 16차(12/20) 사상 첫 '더블 캐치' & 양자내성암호(PQC) 전환 가속",
        "subtitle": "AI 전력 병목을 뚫는 소형모듈원전(SMR) 상용화·차세대 Starlink V3 궤도 대량 배치·NSA 양자보안 지침이 동시에 현실 산업으로 진입!",
        "chartImage": "assets/charts/agenda_247.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/17 4대 차세대 첨단기술(SMR · 우주 · 휴머노이드 · 양자보안) 상용화 이정표",
            "subtitle": "AI 데이터센터의 전력·통신·물리 자동화·보안 병목을 해결하는 프런티어 기술들이 연말 실전 계약 단계로 도약!",
            "center_label": "X-energy 1.92GW SMR &\nStarship 16차 '더블 캐치'",
            "badge_text": "12/17 프런티어 속보",
            "nodes": [
                {"title": "X-energy·Tract 'SMR 2기' 구속력 협약", "metric": "960MW Xe-100 × 최대 2기(1.92GW)", "desc": "12/16 공식 발표! 미국 서부 AI 데이터센터 캠퍼스 전용 고온가스로 SMR 배치 협약 체결 — 2026년 글로벌 SMR 시장 $69억 돌파!", "color": "#059669"},
                {"title": "SpaceX Starship 16차 '더블 캐치' D-3", "metric": "12/20(일) 발사 목표 · Starlink V3 24기", "desc": "15차 상단 첫 포획 성공에 이어 Super Heavy V3 부스터와 상단 우주선 모두 발사탑 로봇팔로 동시 회수하는 역사적 비행 도전!", "color": "#0284c7"},
                {"title": "휴머노이드 로봇 '공장 실전 배치'", "metric": "시범(파일럿) ➔ 제조·물류 양산 투입", "desc": "UBTECH Walker S2·AgiBot·Agility Digit 등이 제조·물류 현장에 본격 투입되며 Tesla Optimus·Figure AI와 상용화 경쟁 가속!", "color": "#d97706"},
                {"title": "NSA·글로벌 '양자내성암호(PQC)' 가속", "metric": "12월 보안 지침 갱신 · 선제 이주 권고", "desc": "IBM 모듈형 오류정정 로드맵 진전 속 NSA 및 글로벌 보안기관이 금융·인프라 기업에 양자내성암호 조기 전환을 공식 독려!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "AI 전력 게임체인저 (SMR)", "value": "X-energy · Tract 960MW Xe-100 최대 2기 (총 1.92GW) 구속력 협약", "change": "미국 서부 초대형 AI 데이터센터 전용 무탄소 기저전원 확보 — 원전·전력기기 밸류체인 장기 수주 가시화!"},
            {"label": "우주항공 역사적 분수령 (D-3)", "value": "SpaceX Starship Flight 16 (12/20 목표 · 예비일 12/21~22)", "change": "부스터+상단 '더블 캐치' 동시 성공 및 Starlink V3 위성 24기 전개 시 우주 발사 단가 혁명 완성!"},
            {"label": "피지컬 AI & 양자보안(PQC) 상용화", "value": "휴머노이드 제조·물류 실전 투입 + NSA 12월 PQC 전환 가속 지침", "change": "비트코인 양자 이주 논란과 맞물려 2027년 글로벌 보안·방산·양자암호 인프라 투자 본격화!"}
        ],
        "facts": [
            "12월 16일 차세대 원전 분야에서 초대형 상용화 소식이 전해졌습니다. 소형모듈원전(SMR) 선도기업 **X-energy와 디지털 인프라 개발사 Tract가 미국 서부 데이터센터 캠퍼스에 960MW급 Xe-100 고온가스로 SMR 발전소를 최대 2기(총 1.92GW)까지 배치하기 위한 구속력 있는 전략 파트너십**을 공식 체결했습니다(Morningstar·Business Insider). 글로벌 SMR 시장은 AI 데이터센터 전력 수요 급증에 힘입어 올해 약 69억 달러 규모로 올라서며 2030년대를 향한 핵심 에너지원으로 자리 잡고 있습니다.",
            "우주 분야에서는 **SpaceX가 이번 주 일요일(12월 20일, 예비일 21~22일) 텍사스 Starbase에서 Starship 16차 시험비행(Flight 16)**을 목표로 최종 카운트다운에 돌입했습니다(SpaceX·Light Reading·India Today). 직전 15차 비행에서 사상 최초로 상단 우주선(Ship) 포획에 성공한 데 이어, 이번 16차 비행에서는 **Super Heavy V3 부스터와 상단 우주선을 모두 발사탑 로봇팔(Mechazilla)로 회수하는 사상 초유의 '더블 캐치(Double Catch)'**를 시도하며 **차세대 Starlink V3 위성 24기**도 궤도에 전개할 예정입니다.",
            "한편 피지컬 AI·양자 분야에서도 12월 중순 리포트에 따르면 **휴머노이드 로봇(UBTECH Walker S2·AgiBot·Agility Digit 등)이 시범 단계를 넘어 실제 제조·물류 현장 투입**으로 빠르게 넘어가고 있으며(GlobeNewswire), **미국 국가안보국(NSA)과 글로벌 자문사들은 12월 최신 보안 지침을 통해 기업·기관의 양자내성암호(PQC) 조기 전환**을 강력히 권고했습니다(IBM·KPMG)."
        ],
        "previousImplication": "한국 기재부의 SMR·양자 'SEED' 메가프로젝트 가속과 비트코인 양자내성 업그레이드 논의를 주목함 (12/16 이브닝).",
        "newCatalyst": "12/16 X-energy·Tract 미 서부 AI 데이터센터용 960MW SMR 2기(1.92GW) 구속력 협약 + 12/20 SpaceX Starship 16차 '더블 캐치' & Starlink V3 24기 예고 + NSA 12월 PQC 가속 지침.",
        "updatedImplication": "**'AI 반도체(1막) ➔ 데이터센터 전력 SMR(2막) ➔ 우주 궤도 통신·피지컬 AI·양자보안(3막)'**으로 메가트렌드가 정확히 이어지고 있음! 특히 **X-energy의 1.92GW 구속력 협약**은 SMR이 구호에서 실제 AI 데이터센터 계약으로 넘어왔음을 보여주는 결정적 증거이므로, **한국 원전·SMR 주기기·전력기기(변압기) 및 글로벌 우주·양자보안 코어 밸류체인**을 2027년 핵심 성장 위성 자산으로 추적할 것!",
        "implicationHistory": [
            {"time": "12/17 08:00", "text": "🛰️ X-energy·Tract 미 서부 데이터센터용 1.92GW SMR 구속력 협약 + 12/20 SpaceX Starship 16차 '더블 캐치' D-3!"}
        ],
        "actionPoints": [
            "X-energy 1.92GW SMR 협약 수혜가 연결되는 한·미 원전 주기기·SMR·초고압 전력기기 밸류체인 조정 시 분할 관심",
            "12월 20일(일) SpaceX Starship 16차 '더블 캐치' 및 Starlink V3 24기 전개 성공 여부 실시간 체크"
        ],
        "sources": ["Morningstar / Business Insider (Dec 16 X-energy & Tract binding strategic partnership for up to two 960MW Xe-100 SMR plants powering western US data centers; ~$6.9B 2026 global SMR market)", "SpaceX / Light Reading / India Today (Dec 20 target for Starship Flight 16 historic Super Heavy V3 + Ship double catch & 24 Starlink V3 satellites)", "GlobeNewswire / IBM / KPMG (Mid-Dec 2026 commercial humanoid deployments scaling from pilot to enterprise; NSA & advisory Dec 2026 post-quantum cryptography acceleration guidance)"]
    },

    # ==========================================
    # 4. 지정학 · 원자재 · 금: WTI $78.72(+3.47%) 급반등! 바스라·호르무즈 유조선 피격 + API 재고 -143만 배럴 vs 금 $3,676(-1.65%) (agenda_248)
    # ==========================================
    {
        "id": "agenda_248",
        "asOfDate": "2026-12-17",
        "category": "geopolitics",
        "categoryLabel": "전쟁 · 지정학 · 원자재 · 금",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🛢️ [WTI 원유 {{LIVE:wti}}({{LIVE:wti_chg}}) 급반등!] 이라크 바스라·호르무즈 동부 유조선 드론/기뢰 피격 + 미 API 원유재고 -143만 배럴 깜짝 감소 ➔ 유가·구리 {{LIVE:copper}}({{LIVE:copper_chg}}) 동반 랠리! vs 강달러(DXY {{LIVE:dxy}})에 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) 약세 지속!",
        "title": "[12/17 모닝·WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 급반등!] 바스라·호르무즈 유조선 피격 + API 재고 '-143만 배럴' 쇼크! 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) 강세 vs 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) 강달러 압박",
        "subtitle": "4개월 저점(WTI $76 하회)에서 페르시아만 해상 공격과 러 정유설비 타격이 전쟁 프리미엄 재점화… 금은 원/달러 1,354원이 방어!",
        "chartImage": "assets/charts/agenda_248.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "wti",
            "title": "WTI 국제 유가($/배럴) 최근 10거래일 실시간 추이 ({{LIVE:wti}})",
            "subtitle": "실시간 API 연동 차트 · 바스라·호르무즈 유조선 피격 및 API 원유재고 -143만 배럴 깜짝 감소에 {{LIVE:wti}}({{LIVE:wti_chg}}) 반등!",
            "labels": ["12/04", "12/07", "12/08", "12/09", "12/10", "12/11", "12/14", "12/15", "12/16", "12/17"],
            "values": [81.4, 80.8, 82.1, 80.5, 79.2, 78.0, 76.9, 76.1, 76.8, 78.72],
            "unit": "$",
            "color": "#ea580c",
            "benchmark_val": 80.0,
            "benchmark_label": "인플레 경계선 $80",
            "badge_text": "LIVE {{LIVE:wti}}"
        },
        "keyMetrics": [
            {"label": "국제 유가 급반등 (WTI)", "value": "{{LIVE:wti}} ({{LIVE:wti_chg}})", "change": "주초 4개월 저점($76 하회)에서 이라크 바스라·호르무즈 유조선 피격 + API 재고 -143만 배럴로 단숨에 $78대 후반 회복!"},
            {"label": "산업금속·전쟁 리스크 겹침", "value": "구리 {{LIVE:copper}}({{LIVE:copper_chg}}) · 러 정유 가동률 수십년 최저", "change": "우크라이나 드론의 러 정유·수출 인프라 타격 지속 vs IEA/EIA 2027년 공급과잉 전망이 $80 상단 제약!"},
            {"label": "국제 금($/oz) vs 원화 환율 헤지", "value": "국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) / 원/달러 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})", "change": "DXY {{LIVE:dxy}}·미 10년물 {{LIVE:us10y}} 상승에 달러 금값은 $3,670대 횡보, 단 원/달러 급등이 국내 금 자산 방어 지속!"}
        ],
        "facts": [
            "주초 2027년 글로벌 공급과잉 우려로 4개월 저점(76달러 하회)까지 밀렸던 **WTI 국제 유가가 간밤 {{LIVE:wti}}({{LIVE:wti_chg}})**로 강하게 반등했습니다(AA·Nasdaq·Buttondown). 가장 큰 기폭제는 중동 페르시아만의 물리적 충돌 소식이었습니다. **이라크 남부 바스라(Basra) 정박지 인근과 호르무즈 해협 동부 해역에서 유조선이 드론·기뢰 공격**을 받았다는 보도가 전해지며 핵심 원유 수송로 봉쇄 우려가 다시 고개를 들었습니다.",
            "수급 데이터도 유가 반등에 불을 지폈습니다. **미국석유협회(API) 주간 원유재고가 시장의 증가 예상을 깨고 143만 배럴 깜짝 감소**한 것으로 집계되며 공식 EIA 재고 발표를 앞두고 저가 매수세를 유입시켰습니다. 동시에 **우크라이나의 대러 정유·수출 인프라 드론 타격**이 이어지며 러시아 정유 가동률이 수십 년 만의 최저권에 머물러 있는 점도 하단을 받쳤습니다(IEA).",
            "다만 IEA·EIA의 **2027년 구조적 공급과잉 경고**와 중국 정제마진 둔화가 80달러 상단을 여전히 누르고 있습니다. 한편 **구리 선물은 AI 데이터센터·전력망 수요에 힘입어 {{LIVE:copper}}({{LIVE:copper_chg}})**로 강세를 이어갔고, **국제 금 선물은 강달러(DXY {{LIVE:dxy}})와 미 10년물({{LIVE:us10y}}) 상승 압박으로 {{LIVE:gold}}({{LIVE:gold_chg}})**에 머물렀습니다."
        ],
        "previousImplication": "트럼프-시진핑 만찬 유화 기류 속 구리·WTI 반등과 DXY 급등에 따른 금 눌림(원/달러 헤지)을 점검함 (12/16 이브닝).",
        "newCatalyst": "12/16 바스라·호르무즈 유조선 드론/기뢰 피격 + API 원유재고 -143만 배럴 깜짝 감소 ➔ WTI +3.47%($78.72) 반등 · 구리 +1.78%($5.34) · 금 -1.65%($3,676.5).",
        "updatedImplication": "**WTI {{LIVE:wti}} 반등이 80달러를 뚫느냐 마느냐**가 미 10년물 국채금리({{LIVE:us10y}}) 5% 돌파 여부를 가를 숨은 변수임! 중동 해상 리스크로 유가가 단기 튀었으나 2027년 공급과잉 전망으로 $80 중반 돌파는 쉽지 않으므로 **에너지주 추격보다 구리({{LIVE:copper}})·방산·전력 인프라 비중 유지**가 유리하며, **국제 금 {{LIVE:gold}}($3,670대)**은 오늘 밤 BoE·ECB 통과 후 강달러 진정 시 재반등할 저점 분할 구간으로 유지할 것!",
        "implicationHistory": [
            {"time": "12/17 08:00", "text": "🛢️ 바스라·호르무즈 유조선 피격 + API 재고 -143만 배럴에 WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 급반등! 구리 {{LIVE:copper}} 강세 vs 금 {{LIVE:gold}} 강달러 압박!"}
        ],
        "actionPoints": [
            "오늘 밤 발표될 미국 공식 EIA 주간 원유재고 및 페르시아만 유조선 후속 소식으로 WTI({{LIVE:wti}}) $80 돌파 여부 모니터링",
            "국제 금({{LIVE:gold}})은 원/달러({{LIVE:usdkrw}}) 자연 헤지 작동 중 — KRX 금현물 기존 보유 유지 및 BoE·ECB 직후 변동성 분할 대응"
        ],
        "sources": ["Yahoo Finance 실시간 CL=F ({{LIVE:wti}}) / HG=F ({{LIVE:copper}}) / GC=F ({{LIVE:gold}}) / DX-Y.NYB ({{LIVE:dxy}})", "Anadolu Agency(aa.com.tr) / Nasdaq / Buttondown / IEA / Commoplast (Dec 16 oil tanker drone/mine attack near Basra Iraq & eastern Strait of Hormuz; API surprise -1.43M bbl crude draw; Ukrainian strikes keeping Russian refinery runs near multi-decade lows vs 2027 surplus outlook)"]
    },

    # ==========================================
    # 5. 비트코인 95%+: 미 현물 ETF 4~5일 연속 '-$7.8억' 순유출 & $44K 하회 공방 vs 코인베이스 미 주식·ETF 무기한 선물 57종 출시! (agenda_249)
    # ==========================================
    {
        "id": "agenda_249",
        "asOfDate": "2026-12-17",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "📉 [미 비트코인 현물 ETF 4~5일 연속 '-$7.8억' 유출!] 나스닥 +1.48%·SOX +5.99% 폭등에도 IBIT·FBTC 이탈에 비트코인 {{LIVE:btc}}({{LIVE:btc_usd}}) $44K 아래 발목! vs 코인베이스 미국 주식·ETF 무기한 선물 57종(SPY·QQQ) 전격 출시!",
        "title": "[12/17 모닝·BTC ETF '-$7.8억' 연속 유출!] 나스닥·반도체 폭등서 소외된 비트코인 {{LIVE:btc}}({{LIVE:btc_usd}}) $44K 하회 공방! vs 코인베이스 'SPY·QQQ 등 미 주식 무기한 선물 57종' 론칭",
        "subtitle": "블랙록 IBIT·피델리티 FBTC 연말 환매로 12월 초 유입분 거의 반납… 단 거래소 인프라는 월가 주식과 24시간 융합 가속!",
        "chartImage": "assets/charts/agenda_249.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인(BTC-KRW, 만원) 최근 10거래일 실시간 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · 미 현물 ETF -$7.8억 연속 순유출 여파에 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 6,000만원 하회 횡보!",
            "labels": ["12/08", "12/09", "12/10", "12/11", "12/12", "12/13", "12/14", "12/15", "12/16", "12/17"],
            "values": [6410, 6390, 6220, 6259, 6315, 6326, 6214, 6088, 5929, 5944],
            "unit": "만원",
            "color": "#e11d48",
            "benchmark_val": 6000.0,
            "benchmark_label": "단기 회복선 6,000만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "비트코인 실시간 시세 (증시 디커플링)", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}} · {{LIVE:btc_usd}})", "change": "간밤 SOX +5.99%·나스닥 +1.48% 급등에도 달러 $44,000·원화 6,000만원 문턱서 기관 수급에 발목!"},
            {"label": "미 현물 BTC ETF 4~5거래일 연속 순유출", "value": "누적 약 -$7.78억 ~ -$7.82억 이탈 (단일일 IBIT·FBTC -$2.52억)", "change": "블랙록 IBIT·피델리티 FBTC가 환매를 주도하며 12월 초 반짝 기관 유입분을 사실상 전액 반납!"},
            {"label": "코인베이스 월가 침투 (무기한 선물 57종)", "value": "SPY·QQQ 등 미국 전통 주식·ETF 연동 무기한 선물(Perps) 출시", "change": "크립토 고유 상품인 무기한 선물을 미국 규제권 내 주류 주식시장으로 확장하는 구조적 마일스톤!"}
        ],
        "facts": [
            "간밤 뉴욕 기술주와 반도체가 폭발적으로 반등했지만 **비트코인은 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}})**로 여전히 44,000달러와 원화 6,000만 원 아래에 묶여 있습니다(Cointelegraph·Motley Fool). 발목을 잡은 핵심 원인은 기관 자금 이탈입니다. **미국 비트코인 현물 ETF는 4~5거래일 연속 순유출을 기록하며 약 7억 7,800만~7억 8,200만 달러**가 빠져나가 12월 초 반짝 유입분을 거의 모두 지웠습니다(The Defiant).",
            "특히 최근 단일 거래일에서만 **블랙록 IBIT와 피델리티 FBTC 등 대형 ETF에서 2억 5,200만 달러가 동반 이탈**하는 등 연준의 최근 금리 인상, 추가 긴축 경계, 오늘~내일 이어지는 BoE·ECB·BoJ 금리 결정을 앞두고 기관들이 가장 먼저 크립토 비중을 덜어내는 패턴이 뚜렷합니다(Bitcoin.com).",
            "다만 가격 약세와 별개로 크립토 금융 인프라의 월가 융합은 속도를 내고 있습니다. **코인베이스 파생상품 거래소는 미국 시장에 S&P500(SPY)·나스닥100(QQQ) 등 미국 주류 주식 및 ETF와 연동된 57종의 무기한 선물(Perpetual Futures)을 전격 출시**하며 전통 금융과 24시간 크립토 트레이딩의 경계를 허물었습니다(ETF Express)."
        ],
        "previousImplication": "BTC 6,000만원 재이탈과 2011년 휴면 지갑 이동·양자 전환 딜레마 속 12월 초 저점($40,860)까지 열어둔 초보수 분할을 권고함 (12/16 이브닝).",
        "newCatalyst": "12/16~17 미 현물 BTC ETF 4~5일 연속 -$7.8억 순유출(IBIT·FBTC 주도)로 증시 랠리서 소외 + 코인베이스 미국 주식·ETF 무기한 선물 57종 출시.",
        "updatedImplication": "**'나스닥 +1.48%·SOX +5.99% 날에도 비트코인만 {{LIVE:btc}}({{LIVE:btc_usd}}) 제자리'**라는 사실이 현재 크립토 약세의 본질(**연말 기관 ETF 절세·위험축소 매도 + G7 긴축 경계 + 양자 이주 불확실성**)을 정확히 보여줌! IBIT·FBTC의 연속 순유출 행진이 순유입으로 돌아서는 날이 진짜 추세 전환점이므로, **그 전까지는 5,500만~6,000만 원 구간에서 현물 극소액 적립만 유지하고 알트코인·레버리지는 일절 배제**할 것!",
        "implicationHistory": [
            {"time": "12/17 08:00", "text": "📉 미 현물 BTC ETF 4~5일 연속 -$7.8억 유출에 증시 폭등서 소외({{LIVE:btc}} · {{LIVE:btc_usd}})! 코인베이스는 미 주식·ETF 무기한 선물 57종 출시!"}
        ],
        "actionPoints": [
            "블랙록 IBIT·피델리티 FBTC 일간 순유출(-$7.8억 누적)이 순유입으로 반전되는지 매일 수급 확인 전까지 공격적 추격 금지",
            "비트코인 95%+ 현물 비중 원칙 고수 — 5,500만~6,000만 원 구간 소액 시간 분산만 허용"
        ],
        "sources": ["Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}}) / BTC-USD ({{LIVE:btc_usd}})", "Motley Fool / Cointelegraph / The Defiant / Bitcoin.com / ETF Express (Dec 16-17 US spot Bitcoin ETFs 4-5 day losing streak totaling ~$778M-$782M led by BlackRock IBIT & Fidelity FBTC; BTC pinned below $44K; Coinbase launches 57 US equity & ETF perpetual futures including SPY & QQQ)"]
    },

    # ==========================================
    # 6. 한국 증시 & 부동산 D-Day: K-반도체 SOX +5.99% 훈풍 개장 + 오늘 '디에이치 반포124' 공고 공개 & 12/31 토허제 연장 기로 (agenda_250)
    # ==========================================
    {
        "id": "agenda_250",
        "asOfDate": "2026-12-17",
        "category": "equities",
        "categoryLabel": "한·미 증시 · 부동산 · 정책",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🇰🇷 [12/17 한국장 개장 & 부동산 D-Day!] 간밤 SOX +5.99%·애플-마이크론 $85억 훈풍에 삼성({{LIVE:samsung}} · 1Q×4 {{LIVE:samsung_per1qx4}})·SK({{LIVE:skhynix}} · 4Q {{LIVE:skhynix_per4q}}) 반격 시도! 부동산은 오늘 '디에이치 반포124' 모집공고 공개 · 12/31 토허제 기한 D-14 · 집단대출 주담대 증가!",
        "title": "[12/17 모닝·K-반도체 반격 & '반포124' 공고 D-Day!] 간밤 SOX {{LIVE:sox_chg}}·애플-마이크론 $85억 훈풍 속 코스피({{LIVE:kospi}}) 상승 시도 vs 오늘 반포124 공고·12/31 토허제 기한 D-14",
        "subtitle": "외국인 9거래일 매도 사슬 끊어낼 절호의 기회! 부동산은 분양·입주 집단대출로 주담대 잔액·금리 동시 상승 압박!",
        "chartImage": "assets/charts/agenda_250.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/17(목) 한국 증시 개장 핵심 변수 & 연말 부동산 2대 관전 포인트",
            "subtitle": "글로벌 반도체 +5.99% 폭발이 5,000선 바닥을 다진 코스피의 추세 반전을 시험하는 날, 부동산은 반포124 공고와 12/31 토허제 분수령!",
            "center_label": "12/17 한국장(SOX +5.99%) &\n반포124 공고 · 토허제 D-14",
            "badge_text": "12/17 개장·부동산 체크",
            "nodes": [
                {"title": "K-반도체 훈풍 (삼성·SK 초저평가)", "metric": "삼성 1Q×4 {{LIVE:samsung_per1qx4}} · SK 4Q {{LIVE:skhynix_per4q}}", "desc": "간밤 SOX +5.99% · AMD +9.30% · 애플-마이크론 $85억 메모리 계약! 어제 4,860➔5,039 V자 반전 뒤 외국인 순매수 전환 여부가 핵심!", "color": "#059669"},
                {"title": "환율·마이크론·BoE/ECB 3대 체크", "metric": "원/달러 {{LIVE:usdkrw}} · 오늘 밤 마이크론", "desc": "역외 환율이 1,354원대로 높아 장중 외국인 수급과 오늘 밤 BoE·ECB·마이크론 Q1 실적 통과가 5,200선 안착의 관건!", "color": "#0284c7"},
                {"title": "오늘(12/17) '반포124' 공고 공개", "metric": "일반 1,801가구 · 평당 9,768만 원", "desc": "분상제 역대 최고가(84㎡ 약 33억) 단지 모집공고 오늘 공개! 59㎡ 25억 이하 대출 구간 여부와 실거주·계약금 조건 최종 확인!", "color": "#d97706"},
                {"title": "12/31 토허제 기한 D-14 & 주담대", "metric": "규제 연장 촉각 · 집단대출 잔액 증가", "desc": "서울·수도권 토지거래허가구역·규제지역 12/31 기한 임박! 매매 둔화에도 분양·입주 집단대출 확대와 금리 상승이 차주 압박!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "오늘(12/17) 코스피·반도체 개장 포인트", "value": "코스피 직전 {{LIVE:kospi}} / 삼성 {{LIVE:samsung}} · SK {{LIVE:skhynix}}", "change": "SOX {{LIVE:sox_chg}} + 애플-마이크론 $85억 호재로 외국인 9거래일 연속 매도 종료 및 5,100선 돌파 시험!"},
            {"label": "오늘(12/17) '디에이치 반포124' 모집공고", "value": "총 5,007가구(일반 1,801) · 평당 9,768만(84㎡ 약 33억 · 현금 30억+)", "change": "12/28 특별공급 앞두고 오늘 공식 공고문 공개 — 평형별 확정 분양가·계약금·중도금 대출 한도 최종 확인!"},
            {"label": "연말 부동산 금융·규제 2대 압박", "value": "12/31 수도권 토허제·규제지역 기한 D-14 / 은행 주담대·금리 상승", "change": "고강도 DSR·한도 제한에도 분양·입주 집단대출로 주담대 잔액 소폭 증가 & 기준금리 인상 압박에 이자 부담 확대!"}
        ],
        "facts": [
            "12월 17일(목) 한국 증시는 간밤 **미국 SOX {{LIVE:sox_chg}}·AMD {{LIVE:amd_chg}}·TSMC {{LIVE:tsm_chg}} 폭등과 애플-마이크론 85억 달러 메모리 계약**이라는 초대형 호재를 안고 개장합니다(전자신문·한국금융신문). 어제 장중 4,860선까지 밀렸다가 **{{LIVE:kospi}}**로 V자 반전하며 5,000선 바닥을 재확인한 직후여서, **삼성전자({{LIVE:samsung}} · 1Q×4 {{LIVE:samsung_per1qx4}})와 SK하이닉스({{LIVE:skhynix}} · 4Q {{LIVE:skhynix_per4q}})**를 중심으로 9거래일 연속 이어진 외국인 순매도 사슬을 끊어낼지 주목됩니다.",
            "부동산 시장에서는 오늘(12월 17일) 올해 최대어인 서초구 **'디에이치 반포124'(총 5,007가구 · 일반분양 1,801가구 · 3.3㎡당 9,768만 원)**의 입주자모집공고가 공식 공개됩니다(머니투데이·한국경제). 전용 84㎡ 약 33억 원 안팎의 역대 최고 분양가와 대출 규제 탓에 현금 30억 원 이상을 자체 조달해야 하는 '현금 부자 리그'로 좁혀진 만큼, 오늘 공개되는 공고문에서 **전용 59㎡의 25억 원 이하 구간 해당 여부와 중도금·잔금 일정**이 최대 관심사입니다.",
            "한편 수도권 주택금융 시장에서는 매매 거래 위축에도 **분양·입주 관련 집단대출 취급이 늘어나며 은행권 주담대 잔액이 소폭 증가세**를 이어가고 있고, 기준금리 인상 압박과 맞물린 주담대 금리 상승이 차주 이자 부담을 키우고 있습니다(KB금융). 동시에 **서울·수도권 토지거래허가구역 및 규제지역의 12월 31일 한시 지정 기한이 2주 앞으로 다가오면서** 정부의 연장 및 추가 안정화 대책 여부에 시장의 촉각이 곤두서 있습니다."
        ],
        "previousImplication": "어제 코스피 4,860➔5,039 V자 반전과 내일 반포124 모집공고 점검을 예고함 (12/16 이브닝).",
        "newCatalyst": "12/17 개장 전 SOX +5.99%·애플-마이크론 $85억 호재 유입 + '디에이치 반포124' 모집공고 당일 공개 + 12/31 토허제 기한 D-14 및 집단대출 주담대 증가.",
        "updatedImplication": "오늘 한국장은 **'5,000선 진바닥 확인 + SOX +5.99% + 오늘 밤 마이크론 실적 대기'**가 겹치는 반격의 날임! 단 **원/달러 환율({{LIVE:usdkrw}})이 아직 1,354원대**로 높으므로 장 초반 급등 시 추격 매수보다 **기존 삼성·SK 현물 코어 보유 & 외국인 순매수 전환 확인**이 현명함! 부동산 역시 연말 **토허제 연장 여부(12/31)와 주담대 금리 부담**이 뚜렷하므로, 반포124 현금 청약 대상자가 아니라면 **12월 31일 마감인 ISA·연금저축 연말 절세 한도 채우기**에 우선 집중할 것!",
        "implicationHistory": [
            {"time": "12/17 08:00", "text": "🇰🇷 SOX +5.99%·애플-마이크론 $85억 훈풍 속 K-반도체 반격 개장! 오늘 '디에이치 반포124' 공고 공개 & 12/31 토허제 D-14!"}
        ],
        "actionPoints": [
            "오늘 장 초반 반도체 갭상승 시 추격보다 외국인 9일 연속 매도 중단 여부와 원/달러({{LIVE:usdkrw}}) 하락 전환 여부 점검",
            "오늘 공개되는 '디에이치 반포124' 모집공고 확정가 확인 & 12/31 마감 ISA·연금저축 세액공제 납입 한도 최종 점검"
        ],
        "sources": ["Yahoo Finance/Naver 실시간 ^KS11 ({{LIVE:kospi}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}}) / ^SOX ({{LIVE:sox}}) / KRW=X ({{LIVE:usdkrw}})", "머니투데이 / 한국경제 / 전자신문 / 한국금융신문 / KB금융 (2026.12.17 '디에이치 반포124' 입주자모집공고 예정·평당 9,768만·일반 1,801가구; 12/31 수도권 토허제·규제지역 기한 임박; 분양·입주 집단대출로 주담대 잔액 증가 및 금리 상승; 코스피 5,039.69 마감 후 SOX +5.99% 반등 유입)"]
    }
]
