# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 회차 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 한·미 증시 · 마감: 뉴욕 3연승! S&P 7,301(+1.46%)·나스닥 24,888(+1.92%)·다우 49,574(+600pt)! 270억 주 '네 마녀의 날' 소화 (agenda_269)
    # ==========================================
    {
        "id": "agenda_269",
        "asOfDate": "2026-12-19",
        "category": "equities",
        "categoryLabel": "한·미 증시 · 산업 · 세테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🔥 [뉴욕 3연속 랠리 · S&P500 '7,300' 돌파!] 올해 최대 '네 마녀의 날(거래량 270억 주)' 속 S&P500 {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) · 다우 {{LIVE:dow}}({{LIVE:dow_chg}}) 일제히 상승! 마이크론 -6.2% 차익매물에도 NVDA {{LIVE:nvda_chg}}($141) 돌파 & SOX 10,000선 안착!",
        "title": "[12/19 모닝·뉴욕 3연승 & S&P 7,300 돌파!] 270억 주 '네 마녀의 날' 속 나스닥 {{LIVE:nasdaq_chg}}(24,888)·다우 +600pt! 마이크론 -6.2% 딛고 NVDA {{LIVE:nvda_chg}}($141) · SOX 10,194 안착",
        "subtitle": "나스닥 25,000 · 다우 50,000 사상 첫 마디 턱밑까지 진격… BoJ 1.50%·마이크론 차익매물·네 마녀의 날 3대 악재 모두 완승 돌파!",
        "chartImage": "assets/charts/agenda_269.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "sp500",
            "title": "미국 S&P 500 지수 7,300 돌파 실시간 추이 ({{LIVE:sp500}})",
            "subtitle": "실시간 API 연동 차트 · 3거래일 연속 랠리와 270억 주 네 마녀의 날 리밸런싱 소화 끝에 {{LIVE:sp500}}({{LIVE:sp500_chg}}) 7,300 탈환!",
            "labels": ["12/08", "12/09", "12/10", "12/11", "12/14", "12/15", "12/16", "12/17", "12/18", "12/19"],
            "values": [7120.0, 7145.0, 7090.0, 7050.0, 7065.0, 6893.5, 6974.1, 7196.6, 7301.3, 7301.3],
            "unit": "pt",
            "color": "#059669",
            "benchmark_val": 7300.0,
            "benchmark_label": "재탈환 마디 7,300pt",
            "badge_text": "LIVE {{LIVE:sp500}}"
        },
        "keyMetrics": [
            {"label": "12/18(금) 뉴욕 3대 지수 3연승 마감", "value": "S&P500 {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})", "change": "다우 {{LIVE:dow}}({{LIVE:dow_chg}}, +600pt+) — 나스닥 25,000 · 다우 50,000 역사적 고지 바로 턱밑!"},
            {"label": "네 마녀의 날(Quadruple Witching) 수급", "value": "미 증시 전체 거래량 약 270억 주 폭발 · 지수 리밸런싱 완료", "change": "파생 4중 만기·연말 기관 리밸런싱 물량을 매수세가 깔끔하게 흡수하며 3거래일 연속 상승세 완성!"},
            {"label": "반도체 내부 온도차 (NVDA vs 마이크론)", "value": "SOX {{LIVE:sox}}({{LIVE:sox_chg}}) · NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}}) vs 마이크론 -6.22%", "change": "마이크론이 대중 수출통제·데이터센터 규정 경계로 장중 -8%➔-6.2% 눌렸으나 NVDA·AMD 상승이 SOX 10,194 방어!"}
        ],
        "facts": [
            "12월 18일(현지시간) 뉴욕증시가 2026년 마지막 '네 마녀의 날(Quadruple Witching)' 초대형 파생 만기와 지수 리밸런싱을 소화하며 **3거래일 연속 상승 마감**에 성공했습니다(Straits Times·Economic Times·Nasdaq). **S&P 500은 {{LIVE:sp500_chg}} 오른 {{LIVE:sp500}}**로 7,300선을 되찾았고, **나스닥은 {{LIVE:nasdaq_chg}} 뛴 {{LIVE:nasdaq}}**(25,000 턱밑), **다우존스는 {{LIVE:dow_chg}}(+600포인트 이상) 상승한 {{LIVE:dow}}**(50,000 턱밑)로 마감했습니다. 이날 미 증시 전체 거래량은 약 **270억 주**에 달했습니다.",
            "반도체 섹터 내부에서는 뚜렷한 손바뀜이 일어났습니다. 어제 사상 최대 실적을 발표했던 **마이크론(MU)**은 장 초반 최대 -8%까지 밀린 끝에 **-6.22%**로 마감했습니다(StockTitan·BigGo). 직전 급등에 따른 전형적인 '뉴스에 팔아라' 차익실현에 더해 미국의 대중 수출통제·중국 수요 둔화·데이터센터 규정 강화 등 보수적 리스크 언급이 메모리주 전반에 제동을 걸었습니다.",
            "그럼에도 **엔비디아({{LIVE:nvda}}, {{LIVE:nvda_chg}} · 1Q×4 {{LIVE:nvda_per1qx4}})**와 **AMD({{LIVE:amd}}, {{LIVE:amd_chg}})**가 반등 흐름을 이어가며 **필라델피아 반도체 지수(SOX)를 {{LIVE:sox}}({{LIVE:sox_chg}})**로 10,000선 위에 굳건히 안착시켰습니다."
        ],
        "previousImplication": "코스피 5,150선 철벽 방어와 외국인 매도 90% 급감 속 오늘 밤 미 네 마녀의 날 통과 시 다음 주 성탄절 랠리를 주목함 (12/18 이브닝).",
        "newCatalyst": "12/18 뉴욕 270억 주 네 마녀의 날 속 S&P 7,301(+1.46%)·나스닥 24,888(+1.92%)·다우 49,574(+1.23%) 3연승 + NVDA +2.5% vs 마이크론 -6.22%.",
        "updatedImplication": "이번 주 **FOMC 여진 ➔ BoE·ECB·BoJ 3연타 ➔ 마이크론 실적 ➔ 270억 주 네 마녀의 날**까지 2026년 연말의 모든 지뢰밭을 S&P 7,300 돌파와 SOX 10,194 안착으로 완벽히 통과함! 월요일 한국장에서는 **마이크론 -6.2% 여진보다 뉴욕 3대 지수 3연승·NVDA $141 돌파·외국인 매도 고갈** 효과가 더 크게 작용할 가능성이 높으므로, **삼성전자(1Q×4 {{LIVE:samsung_per1qx4}})·SK하이닉스(4Q {{LIVE:skhynix_per4q}})·NVDA·TSM·구글 5대 실적 코어**를 그대로 쥐고 성탄절 주간을 맞이할 것!",
        "implicationHistory": [
            {"time": "12/19 08:00", "text": "🔥 S&P 7,301(+1.46%)·나스닥 24,888(+1.92%)·다우 +600pt 3연승! 270억 주 네 마녀의 날 소화 & NVDA $141 돌파(마이크론 -6.2%)!"}
        ],
        "actionPoints": [
            "월요일(12/21) 한국장 개장 시 마이크론 -6.2% 여파로 삼성·SK가 장 초반 눌림을 주더라도 3~5배대 PER 코어 매도 금지",
            "나스닥 25,000·다우 50,000 돌파 시도와 다음 주 성탄 전 미 PCE 물가 발표를 앞두고 과도한 추격 매수보다 기존 코어 유지"
        ],
        "sources": ["Yahoo Finance/CNBC 실시간 ^GSPC ({{LIVE:sp500}}) / ^IXIC ({{LIVE:nasdaq}}) / ^DJI ({{LIVE:dow}}) / ^SOX ({{LIVE:sox}}) / NVDA ({{LIVE:nvda}}) / AMD ({{LIVE:amd}})", "Straits Times / Economic Times / Nasdaq / StockTitan / BigGo (Dec 18 close: 3-day winning streak, ~27B US volume on Quadruple Witching; S&P 500 reclaims 7,300, Nasdaq 24,888, Dow +600pt+; Micron -6.22% after -8% open drop on sell-the-news & China/export caution while NVDA +2.50% to $141.22)"]
    },

    # ==========================================
    # 2. 반도체 · AI: 앤트로픽 +12.78%($155) 폭등 & '$260억 순환 공급망 출자 내역' 전격 해부 + 구글 'Gemini Helium' 출시! (agenda_270)
    # ==========================================
    {
        "id": "agenda_270",
        "asOfDate": "2026-12-19",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "NEW",
        "deltaLabel": "🧠 [앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) 폭등 & '$260억 빅테크 출자 내역' 공개!] 구글 $100억 · 엔비디아 $100억 · AMD $25억 · 마이크론 $10억 · TSMC $5억 'AI 순환 공급망 동맹' 확인 + 구글 코딩 특화 경량 모델 'Gemini Helium' 12/18 전격 출시!",
        "title": "[12/19 모닝·앤트로픽 {{LIVE:anthropic_chg}} 폭등 & $260억 출자 지도 해부!] 구글·엔비디아 각 $100억 · AMD $25억 · 마이크론 $10억 · TSMC $5억 결속 + 구글 코딩 특화 'Gemini Helium' 출시",
        "subtitle": "엔비디아·구글·TSMC가 앤트로픽 지분을 직접 쥐고 다년간 칩·파운드리 수요를 묶어두는 '순환 동맹' 완성… 단 적자(-17배) 추격은 경계!",
        "chartImage": "assets/charts/agenda_270.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/19 공개된 앤트로픽 '$260억 사모 출자 지도' & 구글 'Gemini Helium' 4대 핵심",
            "subtitle": "AI 모델 기업과 글로벌 핵심 반도체·클라우드 진영이 지분으로 묶이며 다년간 인프라 수요 가시성을 확보!",
            "center_label": "앤트로픽 $260억 출자 지도\n& 구글 'Gemini Helium'",
            "badge_text": "12/19 AI 빅테크 해부",
            "nodes": [
                {"title": "구글·엔비디아 각 '$100억' 앵커", "metric": "합계 $200억 (전체의 77% 주도)", "desc": "구글({{LIVE:google}} · 4Q {{LIVE:google_per4q}})과 엔비디아({{LIVE:nvda}} · 1Q×4 {{LIVE:nvda_per1qx4}})가 각각 100억 달러씩 출자해 최상위 클라우드·GPU 동맹 구축!", "color": "#059669"},
                {"title": "AMD $25억 · 마이크론 $10억 · TSMC $5억", "metric": "칩·메모리·파운드리 수직 결속", "desc": "AMD($25억)·마이크론 등($10억)·TSMC($5억)까지 지분 참여로 다년간 가속기·HBM·첨단 파운드리 공급 물량 직결!", "color": "#0284c7"},
                {"title": "앤트로픽 {{LIVE:anthropic}} ({{LIVE:anthropic_chg}}) 급등", "metric": "4Q {{LIVE:anthropic_per4q}} · 1Q×4 {{LIVE:anthropic_per1qx4}}", "desc": "거대 빅테크 연합 지분 결속 확인에 하루 +12.78% 폭등했으나, GAAP 적자 상태여서 고점 추격 시 변동성 위험 매우 큼!", "color": "#e11d48"},
                {"title": "구글 12/18 'Gemini Helium' 출시", "metric": "코딩 워크로드 특화 · 초고속·저비용", "desc": "구글이 12/18 기업용 코딩 개발에 최적화한 저비용·고속 모델 'Gemini Helium'을 전격 공개하며 Claude·GPT 정면 승부!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "앤트로픽 $260억 Class N 사모 배정 세부 내역", "value": "구글 $100억 · 엔비디아 $100억 · AMD $25억 · 마이크론 $10억 · TSMC $5억", "change": "브로드컴·MS까지 합세한 전례 없는 '순환 금융 공급망' — AI 인프라 수요 붕괴 우려를 정면 차단!"},
            {"label": "미국 AI·반도체 5종목 실시간 주가 & 분기 PER", "value": "ANT {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) · NVDA {{LIVE:nvda}}({{LIVE:nvda_per1qx4}}) · 구글 {{LIVE:google}}(4Q {{LIVE:google_per4q}})", "change": "AMD {{LIVE:amd}}(1Q×4 {{LIVE:amd_per1qx4}}) · TSMC {{LIVE:tsm}}(1Q×4 {{LIVE:tsm_per1qx4}}) — 실적 대비 저평가는 NVDA·구글·TSMC 압도!"},
            {"label": "구글 소프트웨어 공세 (12/18 발표)", "value": "코딩 특화 경량·고속 AI 모델 'Gemini Helium' 전격 출시", "change": "자체 TPU 인프라+앤트로픽 $100억 지분+Gemini Helium까지 하드웨어·소프트웨어 양수겸장 전략 가속!"}
        ],
        "facts": [
            "12월 18일(현지시간) 뉴욕증시에서 **앤트로픽(ANT)이 하루 만에 {{LIVE:anthropic_chg}} 폭등한 {{LIVE:anthropic}}**로 마감했습니다(Longbridge·QuantiSnow). 최근 공시된 260억 달러 규모 Class N 동시 사모배정의 **기업별 세부 출자 내역**이 공개되며 거대 빅테크 결속력이 재조명된 결과입니다. 세부적으로는 **구글과 엔비디아가 각각 100억 달러씩** 핵심 앵커로 참여했고, **AMD 25억 달러, 마이크론 및 브로드컴·MS 등이 각 10억 달러 수준, TSMC가 5억 달러**를 출자한 것으로 확인됐습니다.",
            "월가는 이를 두고 AI 모델 개발사와 GPU·메모리·파운드리 공급사가 서로의 지분과 다년 구매 계약을 엮어두는 전례 없는 **'순환 금융 공급망(Circular Financing Web)'**으로 평가하고 있습니다. 하드웨어 공급사 입장에서는 다년간 안정적인 AI 인프라 수요 가시성을 확보하는 효과가 있지만, 반대로 향후 AI 수익화가 지연될 경우 리스크가 동반 전이될 수 있다는 양면성도 지적됩니다.",
            "한편 **구글(알파벳, {{LIVE:google}} · {{LIVE:google_chg}})**은 12월 18일 소프트웨어 전선에서도 기업용 코딩 업무에 특화해 속도를 높이고 비용을 낮춘 신형 모델 **'Gemini Helium'**을 전격 출시하며 앤트로픽·오픈AI와의 엔터프라이즈 개발자 생태계 패권 경쟁을 한층 끌어올렸습니다(Briefs.co)."
        ],
        "previousImplication": "마이크론 역대급 실적과 SOX 10,000 돌파 속 AMD·앤트로픽 추격 대신 NVDA·TSM·구글·삼성·SK 실적 코어 유지를 권고함 (12/18 모닝).",
        "newCatalyst": "12/18~19 앤트로픽 $260억 출자 세부 내역(구글·NVDA 각 $100억·AMD $25억·TSMC $5억) 공개로 ANT +12.78% 폭등 + 구글 코딩 특화 'Gemini Helium' 출시.",
        "updatedImplication": "**'앤트로픽에 $100억씩 투자한 구글(4Q {{LIVE:google_per4q}})과 엔비디아(1Q×4 {{LIVE:nvda_per1qx4}}), 그리고 $5억 넣고 전량 위탁생산하는 TSMC(1Q×4 {{LIVE:tsm_per1qx4}})'** — 결국 앤트로픽(+12.78% · 적자 {{LIVE:anthropic_per4q}})이 잘되면 지분 평가익과 칩 매출을 동시에 쓸어 담는 진짜 승자는 **구글·엔비디아·TSMC(그리고 HBM 공급하는 삼성·SK)**임! 적자 기업인 앤트로픽을 급등 구간에 직접 추격할 필요 없이, **구글·NVDA·TSMC를 보유하는 것만으로 앤트로픽 성장 과실과 탄탄한 실적 안전마진을 동시에 확보**하는 전략이 최선임!",
        "implicationHistory": [
            {"time": "12/19 08:00", "text": "🧠 앤트로픽 {{LIVE:anthropic_chg}}($155) 폭등! '$260억 출자 지도'(구글·NVDA 각 $100억·AMD $25억·TSMC $5억) 확인 + 구글 'Gemini Helium' 출시!"}
        ],
        "actionPoints": [
            "앤트로픽({{LIVE:anthropic_chg}}, 적자 {{LIVE:anthropic_per4q}}) 급등 추격 금지 — 구글($100억 출자·Gemini Helium)·NVDA($100억)·TSMC 코어로 간접 수혜·실적 방어 동시 확보",
            "순환 공급망 구조상 빅테크 클라우드 AI 매출 성장률이 2027년 1분기 실적 시즌의 핵심 검증 지표임을 기억"
        ],
        "sources": ["Yahoo Finance/CNBC 실시간 ANT ({{LIVE:anthropic}}) / GOOGL ({{LIVE:google}}) / NVDA ({{LIVE:nvda}}) / AMD ({{LIVE:amd}}) / TSM ({{LIVE:tsm}})", "Longbridge / QuantiSnow / Briefs.co (Dec 18-19 Anthropic $26B private placement breakdown: Google $10B, Nvidia $10B, AMD $2.5B, Micron/others ~$1B each, TSMC $500M; Google launches faster, cheaper coding-optimized Gemini Helium on Dec 18)"]
    },

    # ==========================================
    # 3. 첨단기술 · 우주: SpaceX Starship 16차 발사 D-1! 한국시간 12/21 새벽 06:00 사상 첫 '더블 캐치' & Starlink V3 24기 (agenda_271)
    # ==========================================
    {
        "id": "agenda_271",
        "asOfDate": "2026-12-19",
        "category": "frontier",
        "categoryLabel": "첨단기술 · 우주 · 로봇 · SMR · 양자",
        "importance": "HIGH",
        "deltaStatus": "NEW",
        "deltaLabel": "🚀 [SpaceX Starship 16차 발사 D-1 최종 카운트다운!] 현지 12/20 15:00 CT(한국시간 12/21 월 새벽 06:00) 75분 발사창 개시! '발사 6분 30초 부스터 포획 + 22시간 30분 상단 우주선 포획' 인류 사상 첫 더블 캐치 & Starlink V3 24기 전개!",
        "title": "[12/19 모닝·SpaceX Starship 16차 발사 D-1!] 한국시간 12/21 새벽 06:00 발사창 — '6.5분 부스터 + 22.5시간 우주선' 사상 첫 동시 포획(더블 캐치) & Starlink V3 24기 도전!",
        "subtitle": "15차 비행 저연료 조기 컷오프 결함 보완 완료(상승 궤적·추진제 여유량 상향)… 성공 시 완전 재사용 우주 수송 시대 공식 개막!",
        "chartImage": "assets/charts/agenda_271.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "D-1 최종 브리핑: SpaceX Starship Flight 16 사상 첫 '더블 캐치' 4대 타임라인",
            "subtitle": "현지 12월 20일(일) 오후 3시 CT(한국시간 12/21 새벽 6시) — 인류 항공우주 역사상 최초의 1·2단 동시 로봇팔 회수 도전!",
            "center_label": "Starship 16차(12/21 06:00 KST)\n인류 최초 '더블 캐치' D-1",
            "badge_text": "발사 D-1 카운트다운",
            "nodes": [
                {"title": "발사창 & 예비 일정 확정", "metric": "12/21(월) 06:00 KST (75분 창)", "desc": "텍사스 Starbase서 현지 12/20 15:00 CT(21:00 UTC) 발사 목표! 기상·승인 변수 시 성탄 연휴 전 12/21~22 예비일 대기!", "color": "#0284c7"},
                {"title": "1차 포획: Super Heavy 부스터", "metric": "이륙 후 약 6분 30초 경과 시점", "desc": "15차 비행서 발생한 부스트백·착륙 연료 조기 컷오프 문제를 해결하기 위해 상승 궤적 조정 및 착륙 추진제 예비량을 대폭 상향!", "color": "#059669"},
                {"title": "탑재체: Starlink V3 위성 24기", "metric": "차세대 초고속 위성 궤도 전개", "desc": "기존 Falcon 9으로 실을 수 없던 초대형 차세대 Starlink V3 위성 24기를 단일 발사로 대량 전개해 위성통신 단가 혁신 입증!", "color": "#7c3aed"},
                {"title": "2차 포획: Starship 상단 우주선", "metric": "이륙 후 약 22시간 30분 뒤 귀환", "desc": "15차 비행 첫 상단 포획 성공에 이어, 궤도 임무 완료 후 발사탑 Mechazilla 로봇팔로 상단 우주선까지 완벽 회수 도전!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "Starship 16차 발사 일시 (한국시간)", "value": "2026년 12월 21일(월) 오전 06:00 KST (75분 발사창)", "change": "현지 12월 20일(일) 15:00 CT(21:00 UTC) · 텍사스 Starbase 발사 — 예비 발사창 12/21~22!"},
            {"label": "사상 최초 '더블 캐치' 미션 타임라인", "value": "부스터 포획(T+6.5분) ➔ Starlink V3 24기 전개 ➔ 상단 포획(T+22.5시간)", "change": "1단(Super Heavy)과 2단(Ship)을 모두 로봇팔(Mechazilla)로 잡는 완전 재사용 로켓의 역사적 분수령!"},
            {"label": "15차 비행 대비 핵심 기술 업그레이드", "value": "상승 프로필 최적화 + 부스터 착륙 추진제 예비량 증대", "change": "15차 비행의 연료 부족 조기 엔진 정지 결함 해소 — 성공 시 글로벌 우주·위성·방산 밸류체인 모멘텀 폭발!"}
        ],
        "facts": [
            "**SpaceX**가 현지시간 내일(**12월 20일 일요일 오후 3시 CT / 21:00 UTC, 한국시간 12월 21일 월요일 오전 6시**) 텍사스 Starbase에서 **Starship 16차 시험비행(Flight 16)**을 발사하기 위한 최종 카운트다운에 돌입했습니다(SpaceX·Teslarati). 75분 발사창이 열리며 성탄 연휴 돌입 전 12월 21~22일이 예비 발사일로 확보돼 있습니다.",
            "이번 비행의 핵심 목표는 인류 우주개발 역사상 최초의 **'더블 캐치(Double Catch)'**입니다. 직전 15차 비행에서 상단 우주선(Ship)의 첫 공중 포획에 성공한 데 이어, 16차 비행에서는 **발사 약 6분 30초 뒤 Super Heavy 부스터를 1차로 발사탑 로봇팔(Mechazilla)로 회수**하고, **약 22시간 30분 뒤 궤도 임무를 마친 상단 우주선까지 발사탑으로 다시 회수**하는 완전 재사용 사이클을 시연합니다.",
            "탑재체로는 **차세대 Starlink V3 위성 24기**가 실려 궤도에 전개될 예정입니다. SpaceX는 15차 비행 당시 부스터 복귀 과정에서 나타났던 저연료 조기 엔진 정지 문제를 해결하기 위해 이번 16차 비행에서 **상승 프로필을 조정하고 착륙용 추진제 예비량을 대폭 늘리는 업그레이드**를 적용했습니다."
        ],
        "previousImplication": "X-energy 1.92GW SMR 구속력 협약과 함께 12/20 SpaceX Starship 16차 '더블 캐치' 일정을 주목함 (12/17 모닝).",
        "newCatalyst": "12/19 SpaceX Starship 16차 발사 D-1 최종 확정 — 한국시간 12/21 06:00 발사창, T+6.5분 부스터·T+22.5시간 상단 더블 캐치 타임라인 및 연료 업그레이드 공개.",
        "updatedImplication": "한국시간 **월요일(12/21) 새벽 6시 발사와 6분 30초 뒤 부스터 포획, 화요일 새벽 상단 포획**까지 성공할 경우, 인류 최초로 초대형 로켓의 1·2단 완전 재사용이 증명되며 **위성통신(Starlink V3)·우주 AI 데이터센터·방산·항공우주 소부장** 섹터 전반에 강력한 연말·연초 테마 모멘텀이 불어닥칠 전망! 월요일 한국장 개장 직전 발사 결과를 실시간 확인해 우주·방산 위성 자산 대응에 활용할 것!",
        "implicationHistory": [
            {"time": "12/19 08:00", "text": "🚀 SpaceX Starship 16차 발사 D-1! 한국시간 12/21 새벽 06:00 발사창 — T+6.5분 부스터·T+22.5시간 상단 사상 첫 더블 캐치 도전!"}
        ],
        "actionPoints": [
            "한국시간 12월 21일(월) 오전 06:00 Starship 16차 발사 및 T+6분 30초 부스터 포획·Starlink V3 24기 전개 결과 실시간 확인",
            "우주항공·위성통신·방산 관련주 단기 급등 추격보다 SpaceX 밸류체인 핵심 실적주 중심 선별 대응"
        ],
        "sources": ["SpaceX 공식 / Teslarati / Wikipedia (Starship Flight 16 targeted Dec 20 3:00 PM CT / 21:00 UTC [Dec 21 06:00 KST], 75-min window, backups Dec 21-22; historic double catch T+6.5 min booster & T+22.5 hr Ship; 24 Starlink V3 satellites; upgraded ascent profile & propellant reserves)"]
    },

    # ==========================================
    # 4. 거시경제 · 원자재 · 금: 미 10년물 4.98% '5%' 2bp 육박 & WTI $81 돌파 vs DXY 106.44 강세에 금 $3,675 눌림 (agenda_272)
    # ==========================================
    {
        "id": "agenda_272",
        "asOfDate": "2026-12-19",
        "category": "macro",
        "categoryLabel": "거시경제 · 금 · 원자재",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "📊 [미 10년물 {{LIVE:us10y}}(4.98%) '5%' 2bp 앞 & WTI {{LIVE:wti}}($81) 돌파!] 중동 상선·유조선 공격 속 유가 $81 안착 · DXY {{LIVE:dxy}}({{LIVE:dxy_chg}}) 재강세에 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,675 눌림 vs 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) 강세! 다음 주 성탄 전 미 PCE 물가 분수령!",
        "title": "[12/19 모닝·미 10년물 4.98% '5%' 턱밑 & WTI $81 돌파!] DXY 106.44 강세·연준 2027 매파 경계에 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,675 눌림 vs 구리 {{LIVE:copper}} 강세",
        "subtitle": "증시 3연승·유가 $81 돌파가 채권금리를 4.98%까지 밀어 올렸다… 다음 주 성탄 전 미국 PCE 물가가 5% 돌파 여부를 가르는 최종 관문!",
        "chartImage": "assets/charts/agenda_272.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "us10y",
            "title": "미국 10년물 국채금리(%) 5.00% 턱밑 실시간 추이 ({{LIVE:us10y}})",
            "subtitle": "실시간 API 연동 차트 · 유가 $81 돌파·연준 2027년 초 추가 인상 경계감에 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 5% 경계선 직전!",
            "labels": ["12/08", "12/09", "12/10", "12/11", "12/14", "12/15", "12/16", "12/17", "12/18", "12/19"],
            "values": [4.86, 4.89, 4.92, 4.88, 4.87, 4.84, 4.84, 4.89, 4.97, 4.98],
            "unit": "%",
            "color": "#e11d48",
            "benchmark_val": 5.00,
            "benchmark_label": "임계 저항선 5.00%",
            "badge_text": "LIVE {{LIVE:us10y}}"
        },
        "keyMetrics": [
            {"label": "미 국채금리 & 달러인덱스 압박", "value": "미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) / DXY {{LIVE:dxy}}({{LIVE:dxy_chg}})", "change": "연준의 2027년 초 매파 경로 반영에 10년물이 5.00%까지 단 2bp! 단 원/달러는 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}}) 안정!"},
            {"label": "국제 금($/oz) 지지선 테스트", "value": "국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) — 핵심 지지 구간 $3,650~$3,675", "change": "DXY 106.44 재상승과 4.98% 고금리 역풍에 $3,700 돌파 실패 후 하단 지지력 재점검 중!"},
            {"label": "에너지 $81 돌파 & 구리 강세", "value": "WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 브렌트 $90 근접 / 구리 {{LIVE:copper}}({{LIVE:copper_chg}})", "change": "중동 복수 상선·유조선 피격에 WTI $81대 안착(2027 공급과잉 상단 제약) · 구리는 제련소 공급 타이트 속 +1% 강세!"}
        ],
        "facts": [
            "12월 18일(현지시간) 뉴욕 금융시장에서 **미국 10년물 국채금리가 {{LIVE:us10y}}({{LIVE:us10y_chg}})**까지 오르며 마의 5.00% 저항선까지 불과 2bp만을 남겨뒀습니다(CEO Economy·TradingPedia). 3대 중앙은행(ECB 2.75%·BoE 동결·BoJ 1.50%) 결정을 모두 소화한 뒤에도 시장이 **2027년 초 연준의 매파적 금리 경로**를 경계하며 **달러인덱스(DXY)가 {{LIVE:dxy}}({{LIVE:dxy_chg}})**로 다시 고개를 들었습니다.",
            "원자재 시장에서는 중동 주요 항로에서 복수의 상선·유조선이 표적 공격을 받았다는 소식에 **WTI 원유가 {{LIVE:wti}}**(한때 81.51달러 안착 시도)로 배럴당 81달러대에 올라섰고 브렌트유도 90달러 턱밑을 두드렸습니다(FXEmpire). 다만 2027년 글로벌 원유 공급과잉 우려가 추세적 폭등을 막으며 장중 차익매물({{LIVE:wti_chg}})이 출회됐습니다. 반면 **구리는 제련 수수료 압박과 전기화 수요 속에 {{LIVE:copper}}({{LIVE:copper_chg}})**로 강세를 유지했습니다(UBS·HANetf).",
            "이처럼 강달러(106.44)와 4.98% 고금리가 겹치자 **국제 금 선물은 {{LIVE:gold_chg}} 밀린 {{LIVE:gold}}**로 내려와 3,650~3,675달러 지지 구간을 다시 테스트하고 있습니다(Markets.com). 이제 다음 주 성탄절 직전 발표될 **미국 PCE 물가지수**가 10년물 5% 돌파 여부와 연말 금·달러 방향을 가르는 최종 심판대가 됩니다."
        ],
        "previousImplication": "BoJ 1.50% 직후 금 $3,666 재조정 국면에서 KRX 금현물 기존 보유 및 다음 주 미 PCE 전후 분할 대응을 권고함 (12/18 이브닝).",
        "newCatalyst": "12/18~19 미 10년물 4.98%(5% 2bp 앞)·DXY 106.44 상승 + WTI $81대 안착(중동 유조선 공격) ➔ 금 $3,675(-1.59%) 지지선 테스트 & 구리 +1.01%.",
        "updatedImplication": "뉴욕증시가 3연승을 달리는 이면에서 **'미 10년물 4.98% + WTI $81 + DXY 106.44'**라는 인플레이션 경계등이 동시에 깜빡이고 있음! 다음 주 **미국 PCE 물가지수가 예상보다 높게 나와 미 10년물이 5.00%를 뚫고 안착하면** 증시 단기 숨고르기와 금 $3,650 테스트가 동시에 올 수 있으므로, **KRX 금현물($3,650~$3,675 분할 구간)과 단기 채권·현금 방패를 적절히 유지하며 다음 주 PCE를 맞이**할 것!",
        "implicationHistory": [
            {"time": "12/19 08:00", "text": "📊 미 10년물 {{LIVE:us10y}}(4.98%) '5%' 2bp 육박 · WTI {{LIVE:wti}}($81) 돌파 · DXY 106.44 강세에 금 {{LIVE:gold}} $3,675 지지선 테스트!"}
        ],
        "actionPoints": [
            "다음 주 성탄 전 발표될 미국 PCE 물가지수에서 미 10년물({{LIVE:us10y}}) 5.00% 돌파·안착 여부 집중 점검",
            "국제 금({{LIVE:gold}}) $3,650~$3,675 지지 구간 — KRX 금현물 장기 코어 유지 및 PCE 변동성 시 소액 분할 매수"
        ],
        "sources": ["Yahoo Finance 실시간 ^TNX ({{LIVE:us10y}}) / DX-Y.NYB ({{LIVE:dxy}}) / CL=F ({{LIVE:wti}}) / GC=F ({{LIVE:gold}}) / HG=F ({{LIVE:copper}}) / KRW=X ({{LIVE:usdkrw}})", "FXEmpire / CEO Economy / TradingPedia / Markets.com / UBS / HANetf (Dec 18-19 WTI near $81 & Brent near $90 on Middle East tanker strikes vs 2027 surplus cap; DXY near 106.45 & hawkish Fed 2027 pricing pressuring gold to $3,650-$3,675 support; US 10Y at 4.98% ahead of next week's PCE)"]
    },

    # ==========================================
    # 5. 비트코인 95%+: BoJ 쇼크 하루 만에 털고 6,141만원(+2.37% · $45,651) 재반등! (agenda_273)
    # ==========================================
    {
        "id": "agenda_273",
        "asOfDate": "2026-12-19",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "⚡ [비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 6,100만원선 재탈환!] 어제 저녁 BoJ 1.50% 인상 눌림(6,010만원 · $44.6K)을 하룻밤 만에 털어내며 뉴욕 기술주 3연승에 동조! 단 주말 거래량 박약·연말 현물 ETF 유출 추이 주시!",
        "title": "[12/19 모닝·비트코인 {{LIVE:btc}}({{LIVE:btc_usd}}) 재반등!] BoJ 1.50% 충격 하루 만에 극복하며 {{LIVE:btc_chg}} 상승 — 6,000만원 바닥 신뢰도 강화 vs 연말 ETF 유출·주말 호가 경계",
        "subtitle": "나스닥 3연승(+1.92%)·NVDA $141 돌파에 힘입어 $45,600대 회복… 연말 기관 자금 안정화 여부가 2027년 1월 추세 결정!",
        "chartImage": "assets/charts/agenda_273.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인(BTC-KRW, 만원) 6,100만원선 재반등 실시간 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · BoJ 인상 직후 6,010만원 눌림을 하루 만에 되돌리며 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 회복!",
            "labels": ["12/10", "12/11", "12/12", "12/13", "12/14", "12/15", "12/16", "12/17", "12/18", "12/19"],
            "values": [6220, 6259, 6315, 6326, 6214, 6088, 5929, 6110, 6010, 6141],
            "unit": "만원",
            "color": "#059669",
            "benchmark_val": 6000.0,
            "benchmark_label": "검증된 지지선 6,000만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "비트코인 실시간 시세 (BoJ 눌림 복구)", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}} · {{LIVE:btc_usd}})", "change": "어제 저녁 6,010만원($44.6K)에서 하룻밤 새 +130만원 반등하며 6,000만원선 지지력을 다시 한번 입증!"},
            {"label": "반등 동력 (기술주 3연승 연동)", "value": "나스닥 {{LIVE:nasdaq_chg}} · NVDA {{LIVE:nvda_chg}} · 원/달러 {{LIVE:usdkrw}}", "change": "BoJ 1.50% 인상 이후에도 글로벌 엔캐리 대청산이 발생하지 않자 위험자산 선호가 비트코인으로 즉각 확산!"},
            {"label": "연말 최종 관문", "value": "현물 ETF 자금 유출 진정 여부 + 12/25 데리빗 대형 옵션 만기", "change": "주말 유동성이 얇고 DXY(106.44)·미 10년물(4.98%) 부담이 남아 있어 성탄 전후 박스권 흔들림 대비 필요!"}
        ],
        "facts": [
            "12월 19일 토요일 아침 **비트코인이 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}})**로 반등하며 어제 저녁 일본은행(BoJ) 1.50% 인상 직후 밀렸던 6,010만 원(44,600달러) 구간에서 단숨에 130만 원 이상을 되찾았습니다(Yahoo Finance).",
            "일본의 31년 만의 최고금리 인상에도 글로벌 엔캐리 발작이 일어나지 않았고, 간밤 뉴욕증시가 **나스닥 +1.92%·S&P 500 +1.46%로 3거래일 연속 랠리**를 펼치자 유동성 민감 자산인 비트코인에도 저가 매수세가 즉각 유입됐습니다.",
            "다만 외신들은 지난 수 주간 누적된 **미국 현물 크립토 ETF의 대규모 순유출과 강달러(DXY 106.44)·고금리(미 10년물 4.98%) 역풍**이 완전히 해소된 것은 아니며, 연말 현물 수요 지표와 기관 트레저리 자금이 순유입으로 안착하는지를 확인해야 추세적 회복이 가능하다고 강조했습니다(BeInCrypto·FXStreet)."
        ],
        "previousImplication": "BoJ 1.50% 소화 속 6,000만원선 공방에서 패닉 붕괴가 없는 점을 긍정적으로 평가하며 주말 무레버리지 현물 유지를 권고함 (12/18 이브닝).",
        "newCatalyst": "12/19 아침 비트코인 6,010만원($44.6K) ➔ {{LIVE:btc}}({{LIVE:btc_usd}}, {{LIVE:btc_chg}}) 빠른 재반등으로 BoJ 쇼크 하루 만에 극복.",
        "updatedImplication": "이번 주 **FOMC 여진·BoE·ECB·BoJ 1.50% 인상·ETF 유출·양자 이주 공포**를 모두 맞고도 비트코인이 **5,900만~6,000만 원선에서 끈질기게 되튀어 오르며 {{LIVE:btc}}까지 복구**한 것은 12월 바닥 다지기가 상당히 진행됐음을 보여줌! 다만 다음 주 **크리스마스 대형 옵션 만기(12/25)와 미 PCE 물가**가 남아 있으므로, 주말 반등에 추격하지 말고 **기존 비트코인 95%+ 현물 보유 유지 · 눌림 시 소액 시간 분산** 원칙을 이어갈 것!",
        "implicationHistory": [
            {"time": "12/19 08:00", "text": "⚡ 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 재반등! BoJ 1.50% 충격 하루 만에 극복하며 6,000만원 바닥 신뢰도 강화!"}
        ],
        "actionPoints": [
            "주말 반등 구간 FOMO 추격 금지 — 기존 비트코인 95%+ 현물 코어 보유 유지 및 알트코인·레버리지 배제",
            "다음 주 미국 현물 BTC ETF 순유입 전환 여부와 12/25 크리스마스 옵션 만기 전후 변동성 모니터링"
        ],
        "sources": ["Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}}) / BTC-USD ({{LIVE:btc_usd}}) / ^IXIC ({{LIVE:nasdaq}})", "BeInCrypto / FXStreet (Dec 18-19 crypto tracking year-end spot demand metrics & institutional ETF flows amid DXY 106.44 and post-BoJ liquidity stabilization)"]
    },

    # ==========================================
    # 6. 한국 부동산 · 세테크: 토허제 연장 후폭풍('바닥 오신호 차단') & 연말정산·ISA(2,000만)·일시적 2주택 D-12 최종 체크! (agenda_274)
    # ==========================================
    {
        "id": "agenda_274",
        "asOfDate": "2026-12-19",
        "category": "realestate",
        "categoryLabel": "한국 부동산 · 세테크 · ISA",
        "importance": "HIGH",
        "deltaStatus": "MAINTAINED",
        "deltaLabel": "📋 [주말 실전 체크·토허제 연장 후폭풍 & 연말 세테크 D-12!] 정부 '바닥 통과 오신호 방지' 6개월 연장 ➔ 무주택 세입자 주택 실거주 유예(2027년 말)·일시적 2주택 2년 처분 기한 & 12/31 마감 ISA(연 2,000만)·연금저축·월세 세액공제 최종 점검!",
        "title": "[12/19 주말 실전·토허제 연장 후폭풍 & 연말 세테크 D-12!] 무주택 실거주 유예·일시적 2주택 2년 기한 & 12/31 마감 ISA(2,000만)·연금저축·IRP 절세 한도 최종 점검",
        "subtitle": "부동산 빗장(토허제·DSR·후순위·조건부 전세대출 통제)은 내년 6월 말까지 굳어졌다… 남은 12일, 연말 절세 계좌 완납이 가장 확실한 수익!",
        "chartImage": "assets/charts/agenda_274.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/19 주말 실전 가이드: 토허제 연장 이후 부동산·연말 세테크(D-12) 4대 체크리스트",
            "subtitle": "2026년 마감까지 딱 12일 — 부동산 세무 예외 기한과 비과세·세액공제 한도를 놓치면 내년 1월엔 되돌릴 수 없다!",
            "center_label": "토허제 연장 실전 셈법 &\n12/31 연말 절세 D-12",
            "badge_text": "12/31 마감 D-12",
            "nodes": [
                {"title": "정부 토허제 연장 속내 & 은행 빗장", "metric": "'바닥 통과' 잘못된 시그널 원천 차단", "desc": "서울 3주 하락에도 규제 해제 시 집값 재자극 우려로 2027/6/30 연장! 은행권도 후순위 대출·조건부 전세대출·스트레스 DSR 엄격 관리!", "color": "#e11d48"},
                {"title": "토허제 예외 & 일시적 2주택 기한", "metric": "실거주 유예(2027 말) · 2년 처분 필수", "desc": "무주택자의 세입자 주택 매수 시 실거주 의무 유예 기한(2027년 말 연장분)과 조정대상지역 내 일시적 2주택 2년 처분 기한 철저 확인!", "color": "#ea580c"},
                {"title": "ISA 연간 '2,000만 원' 한도 완납", "metric": "12/31 마감 · 미납 시 내년 이월 가능", "desc": "비과세·9.9% 분리과세·손익통산 혜택의 핵심! 국내투자형 포함 연말 전 계좌 개설·납입으로 올해 2,000만 원 한도 우선 확보 필수!", "color": "#059669"},
                {"title": "연금저축·IRP·월세 세액공제 점검", "metric": "연말정산 환급액 최종 확정 D-12", "desc": "연금저축(600만)·IRP 합산 900만 원 세액공제 한도와 맞벌이 부부 월세 세액공제 중복 적용 여부 등 12/31 전 최종 점검!", "color": "#0284c7"}
            ]
        },
        "keyMetrics": [
            {"label": "토허제 연장 후 시장·은행 실무 기조", "value": "서울 전역·경기 12곳 2027/6/30 연장 + 후순위·조건부 전세대출 엄격 통제", "change": "정부 '규제 해제 시 바닥 통과 오신호 우려' 공식화 — 실수요자 자금 조달 문턱 내년 상반기에도 고수!"},
            {"label": "부동산 보유·매수자 2대 세무·의무 기한", "value": "무주택 세입자 주택 실거주 유예(2027년 말) / 조정지역 일시적 2주택 2년 처분", "change": "규제지역 유지로 일시적 2주택 비과세 처분 기한(2년) 위반 시 양도세 중과 폭탄 주의 필수!"},
            {"label": "2026년 12월 31일 마감 절세 콤보 (D-12)", "value": "ISA 연간 2,000만 원 한도 + 연금저축·IRP 최대 900만 원 + 월세 세액공제", "change": "올해 납입 기한(12/31)을 넘기면 연말정산 세액공제는 소멸 — 주말 동안 계좌 잔여 한도 즉시 점검!"}
        ],
        "facts": [
            "12월 18일 국토교통부의 서울 25개구 전역·경기 12개 지역 토지거래허가구역 6개월 연장(2027년 6월 30일) 발표 이후, 주말 부동산 시장에서는 실수요자와 1주택 갈아타기 수요자들의 셈법이 한층 복잡해졌습니다(매일경제·MBC). 정부는 최근 서울 아파트값이 3주 연속 하락했음에도 규제를 풀 경우 시장에 **'집값 바닥 통과'라는 잘못된 시그널**을 줄 수 있다고 판단해 규제지역(투기과열·조정대상지역)과 2년 실거주 의무를 고수했습니다.",
            "금융권 역시 스트레스 DSR·지역별 LTV 한도 관리와 더불어 **세입자가 있는 주택의 후순위 대출 및 조건부 전세대출 모니터링을 엄격하게 유지**하고 있습니다. 이에 따라 실수요·갈아타기 투자자는 **무주택자가 세입자 있는 주택을 매수할 때 적용되는 실거주 의무 유예 기한(2027년 말 연장분)**과 **조정대상지역 유지에 따른 일시적 2주택 2년 처분 기한**을 반드시 캘린더에 표시해 둬야 합니다(매일경제).",
            "한편 부동산 규제가 내년 상반기까지 굳어진 가운데 **2026년 연말정산 및 절세 마감(12월 31일)이 딱 12일 앞**으로 다가오며, 금융권에서는 **ISA(개인종합자산관리계좌) 연간 2,000만 원 납입 한도**를 채우고 **연금저축·IRP 세액공제 및 부부 월세 세액공제 요건**을 최종 점검하려는 막바지 자금 이동이 활발해지고 있습니다."
        ],
        "previousImplication": "국토부 토허제 6개월 연장 확정 직후 2027년 1~2분기 보유세 급매 장세까지 매수 보류를 권고함 (12/18 이브닝).",
        "newCatalyst": "12/19 주말 토허제 연장 후폭풍('바닥 오신호 차단'·후순위/전세대출 통제) + 무주택 실거주 유예·일시적 2주택 2년 처분 기한 & 12/31 ISA(2,000만)·연말정산 마감 D-12.",
        "updatedImplication": "주말 동안 투자자가 당장 실행해서 **리스크 0%로 확정 수익(절세)**을 챙길 수 있는 가장 똑똑한 행동은 딱 세 가지임! ① **ISA 계좌 미보유 시 즉시 개설·기존 보유자는 올해 2,000만 원 한도 점검(2026년분 확보)** ② **연금저축·IRP 세액공제 한도(900만 원) 12/31 전 완납** ③ **1주택 갈아타기 계획자는 조정대상지역 유지에 따른 '일시적 2주택 2년 처분 기한'과 '2027년 상반기 실입주 가능 자금' 재설계!**",
        "implicationHistory": [
            {"time": "12/19 08:00", "text": "📋 토허제 연장('바닥 오신호 차단') 후폭풍 & 연말 세테크 D-12! 12/31 전 ISA(2,000만)·연금저축·일시적 2주택 2년 기한 최종 체크!"}
        ],
        "actionPoints": [
            "12월 31일 마감 전(영업일 기준 8거래일 남음) ISA 연간 2,000만 원 납입 한도 및 연금저축·IRP 세액공제 잔여 한도 최종 점검",
            "조정대상지역 유지에 따른 일시적 2주택 2년 처분 기한 및 부부 월세 세액공제 등 연말정산 증빙 자료 사전 정리"
        ],
        "sources": ["매일경제 / MBC / 국토교통부 (2026.12.18~19 서울 전역·경기 12곳 토허제 2027.6.30 연장 배경 '바닥 통과 오신호 차단'; 은행권 후순위·조건부 전세대출 엄격 관리; 무주택 세입자 주택 실거주 유예 2027년 말·조정지역 일시적 2주택 2년 처분 기한; 연말 ISA 2,000만 원·연금저축·IRP·월세 세액공제 마감 D-12)"]
    }
]
