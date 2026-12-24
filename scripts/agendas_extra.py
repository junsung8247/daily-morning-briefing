# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 회차 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 거시경제 · 금리 & 금($/oz): 성탄 이브 뉴욕 3대 지수 사상 최고 산타랠리! 다우 50,539(+0.86%) · S&P 7,430(+0.71%) · 나스닥 25,187(+0.63%) & 금 $3,646 반등 · WTI $80.9 진정 (agenda_337)
    # ==========================================
    {
        "id": "agenda_337",
        "asOfDate": "2026-12-25",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🎄 [12/25 성탄절 축포·뉴욕 3대 지수 성탄 이브 단축장서 일제 사상 최고 산타랠리!] 다우 {{LIVE:dow}}({{LIVE:dow_chg}} · 50,500선 첫 돌파) · S&P 500 {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})! 미 10년물 {{LIVE:us10y}} 유지 속 달러 약세({{LIVE:dxy_chg}})에 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) · 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) 동반 강세 & WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 추가 진정!",
        "title": "[12/25 모닝·뉴욕 3대 지수 성탄 이브 사상 최고 산타랠리!] 다우 {{LIVE:dow}} · S&P {{LIVE:sp500}} · 나스닥 {{LIVE:nasdaq}} 일제 돌파 — 금 {{LIVE:gold}}({{LIVE:gold_chg}}) 강세 · WTI {{LIVE:wti}} 진정",
        "subtitle": "미·중 무역휴전 6개월 연장 훈풍과 달러 약세·유가 안정이 5.03% 국채금리 부담을 압도… 오늘(12/25) 한국·미국 증시 성탄절 전면 휴장!",
        "chartImage": "assets/charts/agenda_337.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "sp500",
            "title": "S&P 500 지수(^GSPC) 성탄 이브 산타랠리 7,430선 사상 최고 돌파 추이 ({{LIVE:sp500}})",
            "subtitle": "실시간 API 연동 차트 · 미중 무역휴전 연장·AI 훈풍으로 13:00 ET 조기 폐장서 {{LIVE:sp500}}({{LIVE:sp500_chg}}) 신고가 마감!",
            "labels": ["12/15", "12/16", "12/17", "12/18", "12/19", "12/20", "12/21", "12/22", "12/23", "12/24"],
            "values": [7195, 7220, 7255, 7301, 7301, 7301, 7349, 7318, 7378, 7431],
            "unit": "pt",
            "color": "#059669",
            "benchmark_val": 7400.0,
            "benchmark_label": "돌파한 신고가 7,400pt",
            "badge_text": "LIVE {{LIVE:sp500}}"
        },
        "keyMetrics": [
            {"label": "12/24 성탄 이브 뉴욕 3대 지수 조기 폐장", "value": "S&P 500 {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) · 다우 {{LIVE:dow}}({{LIVE:dow_chg}})", "change": "다우 +430pt 급등하며 하루 만에 50,500선까지 돌파 — 전통적 '산타클로스 랠리' 구간 완벽 개막!"},
            {"label": "금리 · 달러 · 환율 성탄절 마감 기준", "value": "미 10년물 {{LIVE:us10y}} · 달러인덱스 {{LIVE:dxy}}({{LIVE:dxy_chg}}) · 원/달러 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})", "change": "5.03% 고금리에도 달러인덱스 106.0선 하락 진정이 글로벌 위험자산·안전자산 동반 랠리 지원!"},
            {"label": "국제 금($/oz) · 원유 · 구리 실시간 시세", "value": "국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) · WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 구리 {{LIVE:copper}}({{LIVE:copper_chg}})", "change": "국제 금 1개월 +3.14% · 구리 +3.39% 강세 vs WTI 유가 1개월 -3.29% 진정(미 원유재고 증가)!"}
        ],
        "facts": [
            "성탄절 휴장을 앞두고 미 동부 오후 1시에 조기 폐장한 **12월 24일(목) 뉴욕증시가 3대 지수 일제 사상 최고치를 경신하며 전통적 '산타클로스 랠리' 구간의 완벽한 막을 열었습니다**(Motley Fool·FinanceFeeds·Nasdaq). **다우존스 산업평균지수가 약 430포인트({{LIVE:dow_chg}}) 급등한 {{LIVE:dow}}**로 50,500선까지 단숨에 넘었고, **S&P 500은 {{LIVE:sp500}}({{LIVE:sp500_chg}})**, **나스닥 종합지수는 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})**으로 25,180선을 돌파했습니다.",
            "랠리를 떠받친 2대 축은 **미·중 무역휴전 6개월 연장(2027/7/10)에 따른 관세 불확실성 해소**와 **국제 유가의 추가 하락**이었습니다. **WTI 원유 선물은 예상보다 많은 미국 상업 원유재고와 중동 즉각 공습 보류 기조에 {{LIVE:wti_chg}} 내린 배럴당 {{LIVE:wti}}**로 진정되며 인플레이션 압력을 덜어냈습니다(Forbes).",
            "미국 10년물 국채금리가 {{LIVE:us10y}}에서 움직이지 않았음에도 **달러인덱스({{LIVE:dxy}}, {{LIVE:dxy_chg}})**가 106.0선으로 소폭 내려서자 귀금속과 산업금속도 동반 상승했습니다. **국제 금(Gold) 선물은 {{LIVE:gold_chg}} 오른 온스당 {{LIVE:gold}}**(최근 1개월 +3.14%), **구리 선물은 {{LIVE:copper_chg}} 뛴 {{LIVE:copper}}**로 마감했습니다(Edge Consultancy)."
        ],
        "previousImplication": "다우 50,000 돌파와 유가 급락 훈풍 속에서도 1월 FOMC 25bp 인상 확률(85%)과 10년물 5.03% 고금리를 감안해 저PER 실적주·금·구리 균형 전략을 유지할 것을 권고함 (12/24 모닝).",
        "newCatalyst": "12/24 성탄 이브 뉴욕증시 조기 폐장서 S&P {{LIVE:sp500}} · 다우 {{LIVE:dow}}(50,500 돌파) · 나스닥 {{LIVE:nasdaq}} 일제 신고가 마감 + 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) · 구리 {{LIVE:copper}} 강세 · WTI {{LIVE:wti}} 추가 하락.",
        "updatedImplication": "**'유가 진정($80.9) + 달러 약세(106.0) + 미·중 6개월 무역휴전'** 조합이 5.03% 국채금리마저 무력화하며 2026년 연말 산타랠리를 완성하는 중임! 특히 **주식(S&P·다우 신고가)과 국제 금({{LIVE:gold}}, +3.14%/1M)·구리({{LIVE:copper}}, +3.39%/1M)가 동시에 오르는 전형적 '인플레·유동성 자산 랠리'**가 전개되고 있으므로, 오늘 성탄절 휴장일 동안 **2027년 1월 FOMC(인상 경계) 대비 현금 여력만 10~15% 확보한 채 핵심 주식·금·구리 포트폴리오를 굳건히 유지**할 것!",
        "implicationHistory": [
            {"time": "12/25 08:00", "text": "🎄 성탄 이브 뉴욕 3대 지수 사상 최고 산타랠리! 다우 {{LIVE:dow}}(50,500 돌파)·S&P {{LIVE:sp500}}·나스닥 {{LIVE:nasdaq}} — 금 {{LIVE:gold}} 강세 · WTI {{LIVE:wti}} 진정!"}
        ],
        "actionPoints": [
            "오늘(12/25) 한국·미국 증시 성탄절 전면 휴장 — 다음 거래일(미국 12/26, 한국 12/28) 산타랠리 연장 흐름 대비",
            "국제 금({{LIVE:gold}})·구리({{LIVE:copper}}) 동반 강세 추세 유지 — 1월 FOMC 변수 대비 현금 여력(10~15%) 확보"
        ],
        "sources": ["Motley Fool / FinanceFeeds / Nasdaq / Forbes / Edge Consultancy (Dec 24 Christmas Eve early close 1:00 PM ET: S&P 500 ~7,431-7,433 +0.71%, Nasdaq 25,187 +0.63%, Dow 50,539 +0.86%; US 10Y 5.03%; Gold rises +0.78% to ~$3,646-$3,651/oz; WTI settles near $80.91 -0.44% on higher US inventories; US & KR markets closed Dec 25)", "Yahoo Finance 실시간 ^GSPC ({{LIVE:sp500}}) / ^IXIC ({{LIVE:nasdaq}}) / ^DJI ({{LIVE:dow}}) / ^TNX ({{LIVE:us10y}}) / DX-Y.NYB ({{LIVE:dxy}}) / GC=F ({{LIVE:gold}}) / CL=F ({{LIVE:wti}}) / HG=F ({{LIVE:copper}})"]
    },

    # ==========================================
    # 2. 반도체 · AI 빅테크: 트럼프 대통령, NBC 인터뷰서 입장 전격 선회 — 대중 AI칩 통제법 'S.6088' 거부권 없이 서명 선언! SOX -0.90%·AMD -1.34% vs 구글 +1.21%·앤트로픽 +2.71%·NVDA +0.72% (agenda_338)
    # ==========================================
    {
        "id": "agenda_338",
        "asOfDate": "2026-12-25",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "⚖️ [12/25 중대 번복·트럼프 대통령, NBC 뉴스 인터뷰서 '수출통제 현대화법(S.6088)' 거부권 행사 없이 최종 서명하겠다 전격 선언!] 어제까지 무역전쟁 우려로 주저하던 입장 180도 선회 ➔ 의회 331-0 대중 AI칩·원격 클라우드·동맹 장비 통제 영구 법제화 확정! 성탄 이브 SOX {{LIVE:sox}}({{LIVE:sox_chg}})·AMD {{LIVE:amd_chg}}·TSMC {{LIVE:tsm_chg}} 약세 vs 구글 {{LIVE:google_chg}}·앤트로픽 {{LIVE:anthropic_chg}}·NVDA {{LIVE:nvda_chg}} 차별화!",
        "title": "[12/25 모닝·트럼프, 대중 AI칩 통제법 'S.6088' 서명 전격 선언(입장 선회)!] 거부권 포기·법제화 확정 — 성탄 이브 SOX {{LIVE:sox_chg}}·AMD {{LIVE:amd_chg}} 약세 vs 구글 {{LIVE:google_chg}}·앤트로픽 {{LIVE:anthropic_chg}}·NVDA {{LIVE:nvda_chg}} 강세",
        "subtitle": "상·하원 331-0 만장일치 통과에 거부권 무력화 인정하고 서명 결단… 불확실성 해소 속 '미국 본토 AI 플랫폼·최강자' 중심의 극명한 옥석 가리기!",
        "chartImage": "assets/charts/agenda_338.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/25 트럼프 'S.6088 서명 선언' 확정: 법제화 4대 영향 & 성탄 이브 빅테크 5종목 명암",
            "subtitle": "트럼프 대통령의 NBC 인터뷰 서명 공식화로 대중 AI칩·장비·클라우드 원격 접속 봉쇄가 마침내 미국 연방법으로 확정!",
            "center_label": "트럼프 S.6088 서명 선언\nSOX -0.90% vs 구글·NVDA 강세",
            "badge_text": "12/25 트럼프 서명 확정",
            "nodes": [
                {"title": "트럼프 '거부권 없다 · 서명하겠다'", "metric": "12/24 NBC 뉴스 인터뷰 전격 발표", "desc": "무역전쟁 우려로 서명을 망설이던 기존 태도를 뒤집어, 의회 331-0 만장일치 법안에 거부권을 쓰지 않고 서명하겠다고 공식화!", "color": "#e11d48"},
                {"title": "BIS 영구 법제화 · 4대 규제 발효 초읽기", "metric": "칩 위치추적 · 원격 클라우드 · 동맹 150일", "desc": "상무부 산업안보국(BIS) 체계로 대중 첨단 GPU 수출 금지, 위치 검증, 원격 클라우드 통제, 한·일·네덜란드 장비 공조가 법률로 고정!", "color": "#ea580c"},
                {"title": "플랫폼 · 최강자 상승 (구글 · ANT · NVDA)", "metric": "구글 {{LIVE:google_chg}} · ANT {{LIVE:anthropic_chg}} · NVDA {{LIVE:nvda_chg}}", "desc": "BLADE 모델 보호 수혜와 압도적 본토 수요에 힘입어 구글({{LIVE:google}})·앤트로픽({{LIVE:anthropic}})·엔비디아({{LIVE:nvda}})는 상승 마감!", "color": "#059669"},
                {"title": "반도체 지수 · 후발/파운드리 숨고르기", "metric": "SOX {{LIVE:sox_chg}} · AMD {{LIVE:amd_chg}} · TSM {{LIVE:tsm_chg}}", "desc": "필라델피아 반도체({{LIVE:sox}})와 고PER AMD({{LIVE:amd_per1qx4}}), 동맹 규제 부담이 걸린 TSMC({{LIVE:tsm}})는 소폭 약세로 차별화!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "트럼프 대통령 S.6088 최종 입장 확정 (NBC News)", "value": "'거부권 행사하지 않고 서명할 것' 12/24 공식 선언 (의회 331-0 수용)", "change": "백악관 서명 여부를 둘러싼 열흘간의 정치 불확실성 종결 — 미·중 AI 반도체 법적 디커플링 최종 확정!"},
            {"label": "12/24 성탄 이브 뉴욕장 반도체·AI 5종목 마감", "value": "앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) · 구글 {{LIVE:google}}({{LIVE:google_chg}}) · NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}})", "change": "반면 SOX {{LIVE:sox}}({{LIVE:sox_chg}}) · AMD {{LIVE:amd}}({{LIVE:amd_chg}}) · TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}) 약세로 엇갈림!"},
            {"label": "글로벌 7대 반도체·AI 최신 분기 PER 현황", "value": "NVDA 1Q×4 {{LIVE:nvda_per1qx4}} · 구글 4Q {{LIVE:google_per4q}} · TSM {{LIVE:tsm_per1qx4}} · 삼성 {{LIVE:samsung_per1qx4}} · SK {{LIVE:skhynix_per4q}}", "change": "엔비디아·구글·삼성·SK는 4~15배대 저평가 구간 vs AMD(1Q×4 {{LIVE:amd_per1qx4}})·앤트로픽(적자) 고밸류 대비 뚜렷!"}
        ],
        "facts": [
            "며칠간 마러라고에서 '대규모 무역전쟁 촉발 우려'를 이유로 서명을 주저하던 **도널드 트럼프 미국 대통령이 12월 24일 NBC 뉴스 인터뷰에서 대중국 AI 반도체 수출통제 패키지 법안(S.6088)에 거부권을 행사하지 않고 최종 서명하겠다고 전격 선언**했습니다(Storm Media·Baker McKenzie). 상·하원 만장일치(하원 331-0)로 통과돼 거부권 무력화가 확실시되자 의회의 강경 입법을 수용하기로 결단한 것입니다.",
            "대통령 서명이 공식화됨에 따라 상무부 산업안보국(BIS) 주도의 **① 블랙웰급 등 첨단 AI 칩 대중 수출 법정 금지 및 원격 클라우드 접속 규제, ② 칩 위치 검증·추적 의무화(Chip Security Act), ③ 네덜란드·일본·한국 등 동맹국 장비사(노광·HBM 본딩 장비 등) 150일 공조 압박(MATCH Act), ④ 미국 프런티어 AI 모델 무단 증류 차단(BLADE Act)**이 영구적인 미국 연방법으로 자리 잡게 됐습니다(TechTarget·TheLec).",
            "서명 공식화 직후 성탄 이브 단축장에서 뉴욕 반도체·AI 종목들은 극명한 옥석 가리기를 보였습니다. **필라델피아 반도체지수({{LIVE:sox}}, {{LIVE:sox_chg}})**와 **AMD({{LIVE:amd}}, {{LIVE:amd_chg}})**, **TSMC({{LIVE:tsm}}, {{LIVE:tsm_chg}})**가 규제 부담으로 소폭 하락한 반면, 미국 AI 모델 보호 수혜와 본토 하이퍼스케일 수요를 확보한 **구글({{LIVE:google}}, {{LIVE:google_chg}})**과 **앤트로픽({{LIVE:anthropic}}, {{LIVE:anthropic_chg}})**, 그리고 **엔비디아({{LIVE:nvda}}, {{LIVE:nvda_chg}})**는 상승 마감하며 불확실성 해소 반응을 보였습니다."
        ],
        "previousImplication": "트럼프 대통령의 S.6088 서명·거부권 결정과 HBM 본딩·패키징 장비사 영향을 최우선 모니터링하면서 5대 실적 코어를 유지할 것을 권고함 (12/24 이브닝).",
        "newCatalyst": "12/24 트럼프 NBC 뉴스 인터뷰서 S.6088 거부권 포기 및 최종 서명 전격 선언 ➔ SOX {{LIVE:sox_chg}}·AMD {{LIVE:amd_chg}}·TSMC {{LIVE:tsm_chg}} 약세 vs 구글 {{LIVE:google_chg}}·앤트로픽 {{LIVE:anthropic_chg}}·NVDA {{LIVE:nvda_chg}} 상승.",
        "updatedImplication": "**'트럼프 서명 공식화 = S.6088 정치 불확실성의 완전한 해소'**임! 게다가 **일반 관세·희토류는 6개월 휴전 연장(2027/7/10)으로 안전장치를 걸어둔 상태에서 최첨단 AI 칩·모델만 법적으로 분리**하는 정교한 투트랙이 완성됨! 성탄 이브 장세가 증명했듯, **① 구글(4Q {{LIVE:google_per4q}}, 자체 TPU+클라우드+BLADE 보호)과 엔비디아(1Q×4 {{LIVE:nvda_per1qx4}})**의 지배력은 끄떡없고, **② 한국장(12/28 개장)에선 대중 수출 비중이 높은 중소 장비주만 경계하되 미국 빅테크 직결 삼성(1Q×4 {{LIVE:samsung_per1qx4}})·SK(4Q {{LIVE:skhynix_per4q}})·TSMC({{LIVE:tsm_per1qx4}}) 5대 코어**를 2027년 핵심 축으로 굳건히 가져갈 것!",
        "implicationHistory": [
            {"time": "12/25 08:00", "text": "⚖️ 트럼프 대통령 NBC 인터뷰서 'S.6088 거부권 없이 서명' 전격 선언! 성탄 이브 SOX {{LIVE:sox_chg}}·AMD 약세 vs 구글 {{LIVE:google_chg}}·앤트로픽 {{LIVE:anthropic_chg}}·NVDA {{LIVE:nvda_chg}} 상승!"}
        ],
        "actionPoints": [
            "트럼프 대통령 S.6088 공식 서명 직후 중국 상무부의 반응(부산 무역휴전 6개월 연장과 충돌 여부) 점검",
            "12/28(월) 한국장 개장 시 MATCH Act 영향권 중소 반도체 장비주 주의 — NVDA·구글·TSMC·삼성·SK 5대 실적 코어 중심 유지"
        ],
        "sources": ["Storm Media / Baker McKenzie / TechTarget / TheLec / VLSI.kr (Dec 24 President Trump tells NBC News he will not veto S.6088 Export Controls Modernization Act and intends to sign it, reversing earlier Mar-a-Lago hesitation; codifies BIS advanced AI chip bans, remote cloud access curbs, Chip Security tracking, MATCH allied tool alignment & BLADE AI model protection)", "Yahoo Finance 실시간 ^SOX ({{LIVE:sox}}) / NVDA ({{LIVE:nvda}}) / GOOGL ({{LIVE:google}}) / ANT ({{LIVE:anthropic}}) / AMD ({{LIVE:amd}}) / TSM ({{LIVE:tsm}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}})"]
    },

    # ==========================================
    # 3. 비트코인 95%+: 성탄절(12/25) 데리빗 '$93억~$96억'(전 거래소 최대 $126억) 초대형 옵션 만기 D-Day! 6,541만원(+4.07% · $49,043) '$49K' 전격 돌파! (agenda_339)
    # ==========================================
    {
        "id": "agenda_339",
        "asOfDate": "2026-12-25",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🎆 [12/25 성탄절 D-Day·데리빗 '$93억~$96.3억'(전 거래소 합산 최대 $126억) 연중 최대 분기 옵션 만기 결제!] 전통 금융·현물 ETF 전면 휴장 속 초박막 오더북·마켓메이커 헤지 언와인딩이 맞물리며 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 단숨에 6,540만원 · '$49,000' 전격 돌파!",
        "title": "[12/25 모닝·'$100억+' 성탄절 분기 옵션 만기 D-Day!] 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) '$49K · 6,540만원' 전격 돌파 — 결제 직후 마켓메이커 휩소 주의",
        "subtitle": "데리빗 미결제약정 40~43% 일괄 만기(콜 편중 · 맥스 페인 $60K~$62K)… ETF 휴장일 초박막 유동성 장세, 추격·레버리지 절대 금지!",
        "chartImage": "assets/charts/agenda_339.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인(BTC-KRW, 만원) 12/25 성탄절 초대형 옵션 만기 D-Day 6,540만원 돌파 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · 전통 시장 휴장 속 옵션 결제 직전 상방 쏠림으로 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 급등!",
            "labels": ["12/16", "12/17", "12/18", "12/19", "12/20", "12/21", "12/22", "12/23", "12/24", "12/25"],
            "values": [5929, 6110, 6010, 6336, 6226, 6016, 6103, 6312, 6432, 6541],
            "unit": "만원",
            "color": "#059669",
            "benchmark_val": 6500.0,
            "benchmark_label": "재돌파한 6,500만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "비트코인 성탄절 아침 실시간 급등 시세", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) · 최근 1개월 {{LIVE:btc_1m}}", "change": "사흘 전 5,999만원 바닥에서 +542만원 급반등하며 6,540만원 · $49,000선 전격 돌파!"},
            {"label": "12/25 글로벌 분기 옵션 만기 구조 (TradingView)", "value": "데리빗 $93억~$96.3억(미결제 40~43%) · 전 거래소 합산 최대 $126억 만기", "change": "Put/Call 비율 0.59~0.74(콜 편중) · 맥스 페인 기준선 $60,000~$62,000 구간 · 하방 풋 지지선 $40,000~$45,000 구간!"},
            {"label": "성탄절 휴장일 특수 유동성 & ETF 변수", "value": "오늘(12/25) 미 현물 ETF 휴장(12월 누적 약 -$20억 유출) vs 크립토 24시간 단독 거래", "change": "전통 유동성이 사라진 상태에서 대규모 옵션 만기·헤지 해제 물량이 겹쳐 결제 직후 격렬한 변동성 예고!"}
        ],
        "facts": [
            "글로벌 가상자산 시장의 올해 최대 파생상품 이벤트인 **12월 25일(성탄절) 분기 옵션 만기 D-Day**를 맞아 **비트코인이 {{LIVE:btc_chg}} 급등한 {{LIVE:btc}}({{LIVE:btc_usd}})**로 6,540만 원과 49,000달러 고지를 단숨에 돌파했습니다(Yahoo Finance). 최근 1개월 낙폭도 {{LIVE:btc_1m}}까지 빠르게 만회하며 50,000달러 저항선 재도전에 나섰습니다.",
            "이번 만기는 **데리빗(Deribit) 단독 약 93억~96억 3,000만 달러(전체 미결제약정의 40~43%), 글로벌 거래소 합산 최대 126억 달러**에 달하는 초대형 결제입니다(TradingView·AltcoinBuzz·TokenPost). 데리빗 풋/콜 비율은 0.59~0.74로 콜옵션 비중이 높고 **맥스 페인(Max Pain) 기준선은 $60,000~$62,000 구간**, 하방 풋 방어 지지선은 $40,000~$45,000 구간에 형성돼 있습니다(FXNX).",
            "다만 **오늘 성탄절 당일은 미국·한국 주식시장과 미국 현물 비트코인 ETF(12월 누적 약 20억 달러 순유출)가 전면 휴장**한 채 크립토 시장만 24시간 단독으로 열리는 날입니다(Business Times·Zaobao). 애널리스트들은 옵션 만기 결제 직후 마켓메이커들이 기존 감마 헤지 포지션을 대거 해소(언와인딩)하는 과정에서 초박막 호가창을 뚫고 거친 양방향 급등락이 나타날 수 있다고 경고하고 있습니다."
        ],
        "previousImplication": "12/25 데리빗 초대형 옵션 만기 결제 완료 전까지 선물·레버리지·추격 매수를 전면 금지하고 12/26 이후 안착 여부를 확인할 것을 권고함 (12/24 이브닝).",
        "newCatalyst": "12/25 성탄절 데리빗 $93억~$96.3억(합산 최대 $126억) 분기 옵션 만기 D-Day 도래 ➔ 전통 증시·ETF 휴장 속 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $49K 전격 돌파.",
        "updatedImplication": "사흘 전 **5,999만 원 이탈 위기에서 공포 투매를 막고 비트코인 95%+ 현물 코어를 지킨 원칙이 성탄절 아침 6,541만 원(+542만 원 급반등)이라는 최고의 선물**로 돌아옴! 그러나 **오늘 옵션 결제(한국시간 17:00 UTC 08:00 만기 정산) 전후**는 마켓메이커 헤지 해제로 가장 거친 흔들기가 나올 수 있고 바로 위에 **$50,000(6,700만 원) 강력한 매물 저항선**이 버티고 있음! **절대 $49K 추격 매수나 레버리지·알트코인에 손대지 말고, 오늘 오후 만기 정산 통과 및 내일(12/26) 6,400만 원($48K) 안착을 차분히 확인**할 것!",
        "implicationHistory": [
            {"time": "12/25 08:00", "text": "🎆 '$100억+' 성탄절 분기 옵션 만기 D-Day! 전통 시장 휴장 속 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) '$49K · 6,540만원' 전격 돌파!"}
        ],
        "actionPoints": [
            "오늘(12/25) 오후 데리빗 $96억 분기 옵션 만기 정산 전후 마켓메이커 헤지 해소 급등락 주의 — 레버리지·알트코인 금지",
            "$49K~$50K 저항선 추격 금지 — 내일(12/26) 결제 여진 종료 후 6,400만원($48K) 지지 안착 여부 확인"
        ],
        "sources": ["TradingView / AltcoinBuzz / TokenPost / FXNX / Zaobao / Business Times (Dec 25 Christmas Day quarterly BTC options expiry: $9.3B-$9.63B on Deribit [40-43% OI] and up to $12.6B across exchanges; Put/Call ratio 0.59-0.74, Max Pain ~$60K-$62K, downside puts $40K-$45K; Dec US spot ETF outflows ~$2B; thin holiday liquidity & post-expiry market-maker hedge unwinding risk)", "Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}}) / BTC-USD ({{LIVE:btc_usd}})"]
    },

    # ==========================================
    # 4. 미래기술 · 우주 · 로봇 · SMR · 양자: 중국, 12/29 발효 '고속 보행·휴머노이드 로봇(시속 20km 초과)' 광범위 수출통제 발표! 미 S.6088 맞불로 피지컬 AI 패권전 확대 (agenda_340)
    # ==========================================
    {
        "id": "agenda_340",
        "asOfDate": "2026-12-25",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "NEW",
        "deltaLabel": "🤖 [12/25 미래기술·안보 속보·중국, 12월 29일 발효 '고속 다족·이족 휴머노이드 로봇(시속 20km 초과 및 첨단 보행 제어)' 광범위 수출통제 전격 발표!] 미 S.6088 반도체 봉쇄 속 '피지컬 AI · 군민겸용 로봇'으로 미-중 기술 통제 전선 확장! + 2027년 R&D 핵심 예산 SMR·핵융합·EU 양자법(Quantum Act) 본격화!",
        "title": "[12/25 모닝·중국, 12/29부터 '고속 보행·휴머노이드 로봇' 수출통제 전격 시행!] 피지컬 AI로 번진 미-중 기술전 — 2027 SMR·핵융합 R&D & EU 양자법(Quantum Act) 가속",
        "subtitle": "시속 20km 초과 다족로봇·이족 제어 시스템의 군사 전용 경계… 1월 CES 2027 앞두고 한국·미국·일본 독자 피지컬 AI·로봇 밸류체인 반사이익 부각!",
        "chartImage": "assets/charts/agenda_340.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/25 2027년 4대 프런티어 테크 변곡점: 중국 로봇 수출통제 · SMR · 양자 · AI 바이오",
            "subtitle": "반도체에 이어 피지컬 AI(로봇)까지 국가안보 수출통제 영역으로 편입되며 동맹국 독자 공급망과 SMR·양자 투자가 급가속!",
            "center_label": "중, 12/29 로봇 수출통제\n피지컬 AI · SMR · 양자 가속",
            "badge_text": "12/25 프런티어 테크",
            "nodes": [
                {"title": "중국, 12/29 '고속 로봇' 수출통제 발효", "metric": "시속 20km 초과 다족 · 이족 제어", "desc": "중국이 국가안보·군민겸용 우려를 이유로 고기동 다족로봇 및 첨단 이족보행 제어 시스템의 광범위한 수출통제를 12/29부터 시행!", "color": "#e11d48"},
                {"title": "한·미·일 '피지컬 AI' 반사이익 부각", "metric": "1월 CES 2027 앞두고 탈중국 공급망", "desc": "현대차(보스턴다이내믹스)·테슬라·일본 로봇 진영 등 서방·한국 독자 휴머노이드·액추에이터·감속기 생태계의 전략적 가치 급상승!", "color": "#059669"},
                {"title": "2027 R&D 최우선: SMR · 핵융합", "metric": "AI 데이터센터 기저전력 핵심", "desc": "연말 확정 중인 2027년 국가 R&D 실행 예산에서 소형모듈원전(SMR)과 핵융합이 AI 전력난 해법으로 최우선 전략 자금 배정!", "color": "#0284c7"},
                {"title": "EU 양자법(Quantum Act) & AI 바이오", "metric": "EuroHPC 양자 배치 · 단백질 접힘 AI", "desc": "유럽이 양자컴퓨터 시범 배치와 양자법 추진으로 상용화 궤도에 올랐고, AI 로봇 기반 단백질·신약 결합 동역학 측정 기술도 급진전!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "중국 첨단 로봇 수출통제 시행 (IEEE RAS)", "value": "2026년 12월 29일 발효 — 시속 20km 초과 다족로봇 & 첨단 이족보행 제어 시스템", "change": "미국의 S.6088 반도체 봉쇄와 맞물려 '피지컬 AI·로봇'이 차세대 전략 수출통제 품목으로 공식 격상!"},
            {"label": "SMR · 핵융합 2027 전략 투자 (뉴스웍스)", "value": "2027년 국가 전략 R&D 실행 계획서 SMR·핵융합·첨단소재·양자 최우선 편성", "change": "폭증하는 AI 데이터센터 전력 수요 해결사로서 원전·SMR 밸류체인의 2027년 실적 가시성 확대!"},
            {"label": "양자컴퓨팅 · AI 바이오 상용화 진전", "value": "EU 'Quantum Act' 및 EuroHPC 시범 양자 노드 가동 / AI 로봇 주도 신약·단백질 연구 가속", "change": "양자·바이오 모두 연구실 단계에서 국가 인프라·AI 자동화 플랫폼 단계로 전환 가속!"}
        ],
        "facts": [
            "반도체에 이어 **피지컬 AI(첨단 로봇)** 분야까지 미·중 기술 수출통제 전선이 공식 확대됐습니다(IEEE Robotics & Automation Society). 중국 당국은 국가안보와 군민겸용(Dual-use) 우려를 이유로 **성탄절 직후인 12월 29일부터 시속 20km를 초과하는 고기동 다족로봇과 첨단 이족보행 제어 시스템에 대한 광범위한 수출통제를 시행**한다고 발표했습니다. 내년 1월 CES 2027을 앞두고 글로벌 로봇 공급망의 탈중국·동맹국 재편 속도가 빨라질 전망입니다.",
            "AI 데이터센터의 핵심 병목인 에너지 분야에서는 **소형모듈원전(SMR)과 핵융합**이 2027년 국가 전략 R&D 예산의 최우선 축으로 자리 잡았습니다(뉴스웍스). 연말 확정 중인 2027년 기술 실행 계획들은 SMR·핵융합을 양자 시스템·첨단소재와 함께 핵심 전략 투자 대상으로 못 박으며 원전·전력기기 산업의 장기 성장성을 뒷받침했습니다.",
            "양자컴퓨팅과 바이오 분야도 인프라 상용화 단계에 진입하고 있습니다. 유럽연합(EU)은 **'유럽 양자법(Quantum Act)'** 추진과 함께 EuroHPC 슈퍼컴퓨팅 거점에 파일럿 양자컴퓨터를 배치하며 이론 연구에서 실전 운용 체계로 이동했고(Europa.eu·Quantum Computing Report), 연말 열린 AI 로봇 기반 과학 심포지엄에서는 **AI와 자동화 로봇을 결합해 단백질 접힘과 신약 결합 동역학을 직접 가속 측정하는 바이오 혁신 성과**가 집중 조명됐습니다(AIRDS)."
        ],
        "previousImplication": "현대차·현대모비스의 피지컬 AI·CES 2027 모멘텀과 SpaceX 궤도 AI 데이터센터 등 차세대 기술 축을 연초 핵심 순환매 테마로 주목할 것을 권고함 (12/24 이브닝).",
        "newCatalyst": "12/25 중국 12/29 발효 '고속 다족·이족 휴머노이드 로봇(시속 20km 초과)' 수출통제 발표 + 2027년 SMR·핵융합 전략 R&D 및 EU Quantum Act·AI 바이오 진전.",
        "updatedImplication": "**'중국 저가 로봇의 서방 수출 자진 통제(12/29 시행) + 미국 S.6088 반도체 봉쇄 + 1월 초 CES 2027 개막'**이 맞물리며, 2027년 1분기 글로벌 증시에서 **'한국·미국·일본 독자 피지컬 AI·휴머노이드(현대차그룹·일본 로봇·미국 AI)'와 'AI 전력 기저 해법(SMR·원전·전력기기)'**이 반도체를 보완하는 양대 핵심 성장 테마로 급부상함! 단기 적자 로봇 테마주보다 **현대차·현대모비스·검증된 원전/전력 대형주** 중심으로 1월 CES·수주 모멘텀에 올라타는 전략이 유리함!",
        "implicationHistory": [
            {"time": "12/25 08:00", "text": "🤖 중국, 12/29부터 '시속 20km 초과 다족·이족 휴머노이드 로봇' 수출통제 전격 시행! 피지컬 AI로 번진 기술전 속 2027 SMR·EU 양자법 가속!"}
        ],
        "actionPoints": [
            "12/29 중국 로봇 수출통제 발효 및 1월 초 CES 2027 개막 앞두고 한국(현대차그룹)·미국·일본 피지컬 AI 핵심주 주목",
            "2027년 전략 예산 집중되는 원전·SMR·전력기기 대형주 바벨 비중 점검 (적자 소형 테마주 추격은 금지)"
        ],
        "sources": ["IEEE Robotics & Automation Society (China announces broad export controls effective Dec 29, 2026 targeting high-mobility legged robots >20 km/h and advanced bipedal control systems over dual-use security concerns)", "뉴스웍스 / Europa.eu / Quantum Computing Report / AIRDS / ScienceDaily (Late Dec 2026: 2027 R&D budgets prioritize SMRs & nuclear fusion for AI power; EU Quantum Act & EuroHPC pilot quantum nodes; AI robot-driven breakthroughs in protein folding & drug binding kinetics)"]
    },

    # ==========================================
    # 5. 전쟁 · 지정학 · 방산: 후티, 사우디 수도 리야드·얀부 에너지 시설 타격 ➔ 사우디 예멘 즉각 보복 공습! 러-우 48시간 성탄 휴전 오늘(12/25) 만료 임박 (agenda_341)
    # ==========================================
    {
        "id": "agenda_341",
        "asOfDate": "2026-12-25",
        "category": "geopolitics",
        "categoryLabel": "전쟁 · 지정학 · 방산 · 원자재",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "⚔️ [12/25 성탄절 전선 긴급·후티, 사우디 수도 리야드 & 홍해 핵심 원유 수출항 '얀부(Yanbu)' 에너지 시설 드론·미사일 타격 ➔ 사우디, 예멘 후티 군사·산업 거점 즉각 보복 공습!] 우크라–러시아 '48시간 성탄 휴전'(12/23~25) 오늘 만료 앞 크렘린 '2주 휴전 연장' 일축 & 양측 국지 위반 공방!",
        "title": "[12/25 모닝·후티, 사우디 리야드·얀부 에너지 시설 타격 ➔ 사우디 예멘 즉각 보복 공습!] 우크라 '48시간 성탄 휴전' 오늘 만료 앞 크렘린 2주 연장 일축",
        "subtitle": "사우디-후티 상호 타격전 격화와 호르무즈 기뢰 지속… 단기 유가({{LIVE:wti}})는 미 재고 증가로 진정됐으나 성탄 이후 양대 전선 재충돌 경계!",
        "chartImage": "assets/charts/agenda_341.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/25 성탄절 양대 전쟁 전선 최신 전황: 사우디–후티 보복 공습 & 러–우 휴전 만료",
            "subtitle": "크리스마스 당일에도 중동(리야드·얀부 타격 및 예멘 보복 공습)과 동유럽(48시간 휴전 만료 임박) 모두 살얼음판 대치!",
            "center_label": "리야드·얀부 타격 ➔ 보복 공습\n우크라 48h 휴전 오늘 만료",
            "badge_text": "12/25 전선 긴급",
            "nodes": [
                {"title": "후티, 사우디 리야드·얀부 에너지 타격", "metric": "수도 및 홍해 핵심 수출항 정조준", "desc": "이란 지원을 받는 예멘 후티 반군이 사우디 수도 리야드와 동서 송유관 종착지인 홍해 얀부(Yanbu) 에너지·경제 인프라에 드론·미사일 감행!", "color": "#e11d48"},
                {"title": "사우디, 예멘 후티 거점 즉각 보복 공습", "metric": "군사·산업 표적 타격 · 방공 작전 지속", "desc": "사우디군이 즉각 예멘 내 후티 군사·산업 시설을 보복 공습하며 '메카 협정' 등 역내 안보 공조와 독자 방공 작전을 동시 가동!", "color": "#ea580c"},
                {"title": "러-우 48시간 성탄 휴전 오늘(12/25) 만료", "metric": "크렘린 '2주 연속 휴전' 연장 회의적", "desc": "12/23 밤 발효된 1차 성탄 휴전이 오늘 만료를 앞둔 가운데 양측이 국지 위반을 비난했고, 크렘린은 젤렌스키의 2주 연장 제안을 일축!", "color": "#7c3aed"},
                {"title": "유가 진정 vs 방산·금 중장기 명분 유지", "metric": "WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 금 {{LIVE:gold}}({{LIVE:gold_chg}})", "desc": "미국 원유재고 증가로 단기 WTI는 $80.9에 진정됐으나, 성탄 휴전 만료 및 중동 보복전 재점화로 금·K-방산 방어 가치는 견조!", "color": "#0284c7"}
            ]
        },
        "keyMetrics": [
            {"label": "중동 사우디–후티 상호 타격전 (ISW·Breaking Defense)", "value": "후티 리야드·얀부(Yanbu) 에너지 시설 공격 ➔ 사우디 예멘 후티 군사·산업 표적 보복 공습", "change": "얀부는 호르무즈 우회 동서 송유관의 최종 수출항 — 사우디 방공망 보강 및 중동 전쟁 장기화 리스크 부각!"},
            {"label": "동유럽 48시간 성탄 휴전 만료 (TPR·Guardian)", "value": "12/23 23:01 발효 ➔ 오늘(12/25) 만료 예정 (크렘린, 2주 연속 휴전 제안 냉담)", "change": "신년·정교회 성탄절 추가 단기 휴전 일정은 남아 있으나 당장 12/26(토) 전선 재격화 위험 상존!"},
            {"label": "에너지 · 안전자산 성탄절 실시간 시세", "value": "WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) · 구리 {{LIVE:copper}}({{LIVE:copper_chg}})", "change": "내일(12/26) 미국 상품·선물시장 재개장 시 사우디 보복 공습 및 우크라 휴전 만료 여파 반영 여부 주시!"}
        ],
        "facts": [
            "미 전쟁연구소(ISW)와 디펜스 매체 보도에 따르면 **이란의 지원을 받는 예멘 후티 반군이 사우디아라비아 수도 리야드와 홍해 핵심 원유 수출항인 얀부(Yanbu)의 전략 에너지·경제 인프라를 겨냥해 새로운 드론·미사일 공격**을 감행했습니다(ISW·Breaking Defense). 이에 **사우디아라비아는 즉각 예멘 내 후티 군사·산업 거점을 향해 보복 공습**으로 맞대응하며 아라비아반도 군사 긴장이 다시 치솟았습니다.",
            "동유럽 전선에서는 **12월 23일 밤(현지 23:01) 발효된 미국 중재 48시간 성탄 휴전이 오늘(12월 25일) 만료**를 앞두고 있습니다(TPR·The Guardian). 젤렌스키 우크라이나 대통령과 유럽 정상들이 휴전을 '2주 연속 휴전'으로 늘리자고 촉구했으나 크렘린궁은 연장 가능성을 일축했고, 휴전 기간 중에도 양측의 국지 교전 위반 상호 비난이 끊이지 않았습니다.",
            "호르무즈 해협 기뢰·해상 대치까지 겹친 상황이나, 미국 상업 원유재고 증가와 연휴 단축 거래 영향으로 **WTI 유가는 {{LIVE:wti}}({{LIVE:wti_chg}})**에 진정됐습니다. 반면 **국제 금은 {{LIVE:gold}}({{LIVE:gold_chg}})**으로 강한 안전자산 방어력을 유지했습니다."
        ],
        "previousImplication": "우크라 2주 휴전 제안 수용 여부와 중동 걸프 방공·방산 다변화 수주 모멘텀을 추적하며 K-방산·금 헤지 비중을 유지할 것을 권고함 (12/24 이브닝).",
        "newCatalyst": "12/25 후티의 사우디 리야드·얀부 에너지 시설 타격 및 사우디의 예멘 보복 공습 + 러-우 48시간 성탄 휴전 오늘 만료(크렘린 2주 연장 일축).",
        "updatedImplication": "**호르무즈 우회 송유관의 최종 종착지인 '얀부(Yanbu)'와 수도 리야드가 동시에 겨냥되고 사우디가 예멘 보복 공습에 나선 것**은 중동 방공·미사일 요격전(K-방산 천궁-II·요격미사일 핵심 수요처)이 2027년에도 한층 치열해질 것임을 예고함! 게다가 **오늘 만료되는 우크라 48시간 휴전의 2주 연장을 크렘린이 사실상 거부**했으므로 내일(12/26) 유가·방산 변동성이 재개될 수 있음 — **국제 금({{LIVE:gold}})·K-방산 핵심 비중을 연말에도 절대 축소하지 말고 유지**할 것!",
        "implicationHistory": [
            {"time": "12/25 08:00", "text": "⚔️ 후티, 사우디 리야드·얀부 에너지 시설 타격 ➔ 사우디 예멘 즉각 보복 공습! 러-우 48시간 성탄 휴전 오늘 만료 앞 크렘린 2주 연장 일축!"}
        ],
        "actionPoints": [
            "오늘(12/25) 밤 러-우 48시간 성탄 휴전 만료 직후 대규모 교전 재개 여부 및 12/26 국제 유가({{LIVE:wti}}) 반응 확인",
            "사우디 리야드·얀부 방공 수요 재확인 — K-방산·국제 금({{LIVE:gold}}) 중장기 헤지 포지션 유지"
        ],
        "sources": ["ISW (Institute for the Study of War) / Breaking Defense / Defense News / Middle East Monitor (Dec 24-25 Iran-backed Houthis launch drone & missile strikes targeting Saudi infrastructure in Riyadh and Yanbu, prompting retaliatory Saudi airstrikes against Houthi military/industrial targets in Yemen; Hormuz mine standoff continues)", "TPR / The Guardian / Xinhua (US-brokered 48-hour Russia-Ukraine Christmas ceasefire from Dec 23 23:01 expires Dec 25 amid mutual violation claims; Kremlin downplays Zelensky's push for a two-week extension)", "Yahoo Finance 실시간 CL=F ({{LIVE:wti}}) / GC=F ({{LIVE:gold}}) / HG=F ({{LIVE:copper}})"]
    },

    # ==========================================
    # 6. 한·미 증시 · 산업 · 세테크 & 부동산 일정: 12/25 한·미 휴장 — 2026년 최종 폐장(12/30)·배당 마지막 매수(12/28)·배당락(12/29)·새해 1주택 전세대출 규제(1/1) 실전 체크리스트! (agenda_342)
    # ==========================================
    {
        "id": "agenda_342",
        "asOfDate": "2026-12-25",
        "category": "equities",
        "categoryLabel": "한·미 증시 · 산업 · 세테크",
        "importance": "HIGH",
        "deltaStatus": "MAINTAINED",
        "deltaLabel": "📅 [12/25 성탄 휴장 · 2026 연말 폐장·배당·절세·부동산 D-7 실전 타임라인 총정리!] ① 12/28(월) 12월 결산 배당 마지막 매수일(고배당 분리과세 첫 적용 연말!), ② 12/29(화) 배당락일, ③ 12/30(수) 2026 증시 최종 폐장일(12/31 휴장 · 2027/1/4 오전 10시 개장), ④ 2027/1/1 비거주 1주택 전세대출 차단 & 보증비율 80%→70% 축소 시행!",
        "title": "[12/25 모닝·성탄 휴장 실전 캘린더!] 12/28 배당 막차('고배당 분리과세' 첫 연말) · 12/29 배당락 · 12/30 최종 폐장 — 1/1 전세대출 규제 D-7 총점검",
        "subtitle": "코스피 {{LIVE:kospi}} 2연승 · 뉴욕 3대 지수 신고가 훈풍 속 남은 2026년 한국 거래일은 단 3일(12/28~30)… 세테크·배당·전세대출 실수 제로 가이드!",
        "chartImage": "assets/charts/agenda_342.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/25~2027/1/4 연말·연초 투자자 필수 4대 데드라인(배당 · 폐장 · 절세 · 부동산)",
            "subtitle": "2026년 한국 증시 거래일은 단 3영업일(12/28·29·30) 남았습니다 — T+2 결제 기준일과 새해 정책 시행일을 반드시 구분하세요!",
            "center_label": "2026 남은 거래일 단 3일\n12/28 배당 막차 · 12/30 폐장",
            "badge_text": "12/25 연말 실전 캘린더",
            "nodes": [
                {"title": "12/28(월): 12월 배당 마지막 매수일", "metric": "T+2 결제 · 고배당 분리과세 첫 적용", "desc": "12/31 배당기준일 종목은 12/28(월) 장 마감까지 매수해야 배당 권리 확보! 올해부터 고배당기업 배당소득 분리과세 혜택이 처음 적용!", "color": "#059669"},
                {"title": "12/29(화): 배당락일 (공시 개별 확인)", "metric": "2~3월 분산 배당기준일 종목 구분 필수", "desc": "12월 결산 종목은 12/29 배당락 적용! 단 '선 배당확정·후 기준일' 기업은 내년 2~3월이 기준일이므로 보유 종목 공시 개별 확인 필수!", "color": "#0284c7"},
                {"title": "12/30(수): 2026 폐장 · ISA/연금 마감", "metric": "12/31 휴장 · 2027/1/4 10:00 개장", "desc": "12/30이 올해 최종 거래일! 연금저축·IRP 세액공제 한도와 ISA 납입, 해외주식 양도세 손익통산(미 증시 결제일 감안) 최종 점검!", "color": "#7c3aed"},
                {"title": "2027/1/1(금): 전세대출 규제 D-7 시행", "metric": "수도권 1주택 보증 80% ➔ 70% 축소", "desc": "새해 첫날부터 수도권·규제지역 비거주 1주택자 전세대출 신규·만기연장 원칙 제한 및 보증비율 70% 축소 발효 — 대상자 사전 확인 필수!", "color": "#e11d48"}
            ]
        },
        "keyMetrics": [
            {"label": "2026년 말 ~ 2027년 초 한국 증시 일정", "value": "12/25(금) 성탄 휴장 · 12/28(월) 배당 막차 · 12/29(화) 배당락 · 12/30(수) 최종 폐장", "change": "12/31(목) 연말 휴장 ➔ 2027년 1월 4일(월) 오전 10:00 새해 첫 개장(평소보다 1시간 늦게 시작)!"},
            {"label": "올해 첫 적용 '고배당 분리과세' & 절세 체크", "value": "고배당기업 배당소득 분리과세 첫 연말 + 연금저축·IRP·ISA 연간 한도 마감 D-5", "change": "선배당액 확정·후기준일 지정(내년 2~3월) 기업이 대폭 늘었으므로 12/28 무작정 매수 전 배당기준일 공시 필수 확인!"},
            {"label": "성탄 휴장 기준 국내 핵심 지표 & 1/1 부동산 규제", "value": "코스피 {{LIVE:kospi}}({{LIVE:kospi_chg}}) · 삼성 {{LIVE:samsung}}(1Q×4 {{LIVE:samsung_per1qx4}}) · SK {{LIVE:skhynix}}(4Q {{LIVE:skhynix_per4q}})", "change": "원/달러 {{LIVE:usdkrw}} 안정 + 2027/1/1 수도권 1주택 전세대출 보증 80%→70% 축소 · 비거주 1주택 연장 제한 D-7!"}
        ],
        "facts": [
            "**12월 25일(금) 성탄절을 맞아 한국과 미국 증시가 모두 휴장**에 들어간 가운데, 이제 **2026년 국내 증시 거래일은 다음 주 12월 28일(월)·29일(화)·30일(수) 단 3거래일**만 남았습니다(공실뉴스·다이어리포인트). 12월 31일(목)은 연말 휴장일이며, 2027년 첫 거래일인 **1월 4일(월)에는 정규장이 평소보다 1시간 늦은 오전 10시에 개장**합니다.",
            "연말 배당 투자와 세테크 일정이 겹치는 다음 주 월요일이 핵심 분수령입니다(토스뱅크·파이낸셜뉴스). T+2 결제 제도와 12월 31일 휴장을 반영해 12월 말 배당기준일 종목의 배당을 받으려면 **12월 28일(월)까지 매수**해야 하며 **12월 29일(화)이 배당락일**입니다. 특히 **올해는 고배당기업 배당소득 분리과세 혜택이 처음 적용되는 연말**인 만큼 절세 매력이 커졌으나, '선 배당액 확정·후 기준일 지정' 제도 확산으로 기준일이 내년 2~3월인 기업도 많아 개별 공시 확인이 필수입니다.",
            "한편 부동산 시장에서는 서울 아파트 매매가 4주 연속 하락(-0.11%)과 전셋값 고공행진의 디커플링 속에서, 불과 7일 뒤인 **2027년 1월 1일부터 수도권·규제지역 1주택자 전세대출 보증비율 축소(80%→70%) 및 비거주 1주택자 전세대출 신규·만기연장 원칙 제한**이 시행됩니다(파이낸셜뉴스·CBC뉴스)."
        ],
        "previousImplication": "성탄 이브 코스피 5,246(+0.44%) 2연승 마감 속 다음 주 폐장일·배당락·절세 마감과 1월 초 CES 2027 피지컬 AI 모멘텀에 대비할 것을 권고함 (12/24 이브닝).",
        "newCatalyst": "12/25 한·미 성탄 휴장 도래 ➔ 다음 주 12/28 배당 막차(고배당 분리과세 첫 적용)·12/29 배당락·12/30 최종 폐장 및 2027/1/1 전세대출 규제 D-7 최종 체크.",
        "updatedImplication": "성탄 이브 **뉴욕 3대 지수 일제 사상 최고치(다우 50,539·S&P 7,430·나스닥 25,187)**라는 최고의 대외 선물을 안고 **12월 28일(월) 한국장**을 맞게 됨! 오늘 성탄절 휴장일에 할 일은 명확함: ① **12/28(월) 배당 막차 대상 종목(금융·고배당 분리과세 수혜주)의 실제 배당기준일이 12월 말인지 내년 2~3월인지 미리 확인**, ② **12/30(수) 폐장 전 연금저축·IRP·ISA 연간 납입 한도와 해외주식 양도세 손익통산 최종 점검**, ③ **1/1 전세대출 보증 축소 대상 가구라면 연내 은행 확인 완료** — 이 세 가지만 챙기면 2026년 연말 투자 마무리는 완벽함!",
        "implicationHistory": [
            {"time": "12/25 08:00", "text": "📅 성탄 휴장 실전 캘린더: 12/28 배당 막차(고배당 분리과세 첫 적용)·12/29 배당락·12/30 최종 폐장(2027/1/4 10시 개장) & 1/1 전세대출 보증 70% 축소 D-7!"}
        ],
        "actionPoints": [
            "보유·관심 배당주의 실제 배당기준일(12/31 vs 2027년 2~3월) 공시 및 고배당기업 배당소득 분리과세 대상 여부 오늘 미리 확인",
            "12/30(수) 폐장 전 연금저축·IRP·ISA 세액공제 납입 완료 및 2027/1/1 비거주 1주택 전세대출 규제 해당 여부 최종 점검"
        ],
        "sources": ["공실뉴스 / 다이어리포인트 / 토스뱅크 / 파이낸셜뉴스 / CBC뉴스 (2026.12.25 한·미 성탄 휴장; 12/28 12월 결산 배당 마지막 매수일·고배당기업 배당소득 분리과세 첫 적용 연말; 12/29 배당락일·2~3월 기준일 분산 공시 확인 필요; 12/30 2026 증시 폐장일·12/31 휴장·2027/1/4 오전 10시 개장; 2027/1/1 수도권 1주택 전세대출 보증비율 80%→70% 축소·비거주 1주택 제한 시행)", "Yahoo Finance/Naver 실시간 ^KS11 ({{LIVE:kospi}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}}) / KRW=X ({{LIVE:usdkrw}})"]
    }
]
