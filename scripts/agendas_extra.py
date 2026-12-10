# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 회차 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 거시경제 · FOMC 최종 결과 (agenda_149)
    # ==========================================
    {
        "id": "agenda_149",
        "asOfDate": "2026-12-10",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🔥 [FOMC 만장일치 '+25bp(4.00~4.25%)' & 2027 점도표 '4.625%(2회 추가 인상!)' 매파 충격 — 그런데 미 10년물 '{{LIVE:us10y}}({{LIVE:us10y_chg}})' 5% 붕괴 & SOX '{{LIVE:sox}}({{LIVE:sox_chg}})' 폭등 반전!]",
        "title": "[12/10 모닝·FOMC] 연준 12-0 만장일치 '+25bp(4.00~4.25%)' & 2027 점도표 '4.625%(+2회!)' 매파 쇼크 뚫고 미 10년물 {{LIVE:us10y}} 5% 붕괴 · SOX {{LIVE:sox_chg}} 폭등!",
        "subtitle": "워시 의장 '완화 제거' 침착한 중립 회견에 롤러코스터 장세 완전 반전… S&P {{LIVE:sp500}} · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) · 달러({{LIVE:dxy}}) 약세!",
        "chartImage": "assets/charts/agenda_149.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "us10y",
            "title": "미국 10년물 국채금리(^TNX) 최근 10거래일 실시간 추이 ({{LIVE:us10y}})",
            "subtitle": "실시간 API 연동 차트 · 12/9 FOMC 매파 점도표(4.625%)에도 불확실성 해소·워시 중립 발언에 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 5.00% 하향 돌파!",
            "labels": ["11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/08", "12/09", "12/10AM"],
            "values": [4.85, 4.94, 4.92, 5.05, 5.08, 5.08, 5.02, 5.00, 5.00, 4.94],
            "unit": "%",
            "color": "#0284c7",
            "benchmark_val": 5.00,
            "benchmark_label": "핵심 분기선 5.00%",
            "badge_text": "LIVE {{LIVE:us10y}}"
        },
        "keyMetrics": [
            {"label": "12/09 FOMC 금리 결정 (12-0 만장일치)", "value": "+25bp 인상 ➔ 기준금리 4.00~4.25%", "change": "9월에 이어 2026년 2번째 인상! 백악관 인하 압박(이메일 논란)에도 만장일치(12-0)로 연준 독립성 입증!"},
            {"label": "2027 점도표 & 수정 경제전망(SEP)", "value": "2027 말 4.625%(+2회 추가!) · 26년 GDP 2.9%", "change": "9월 점도표(4.125%) 대비 +50bp 상향(일부 위원 3회 인상 전망)! 2027 GDP 2.5% · 근원 PCE 2.7% 상향!"},
            {"label": "시장 역설적 반전 (장기금리↓ · 반도체↑)", "value": "10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) / SOX {{LIVE:sox}}({{LIVE:sox_chg}})", "change": "워시 의장 차분한 '완화 제거(removing accommodation)' 회견에 10년물 5% 하회 · DXY {{LIVE:dxy}} 약세 · 반도체 폭등!"}
        ],
        "facts": [
            "12월 9일(현지시간, 한국 12/10 새벽) 열린 2026년 마지막 FOMC에서 케빈 워시(Kevin Warsh) 의장 체제의 연준은 **만장일치(12 대 0)로 기준금리를 25bp 인상한 연 4.00%~4.25%**로 결정했습니다(Federal Reserve·The Guardian·AP). 백악관의 노골적인 금리 인하 압박을 정면 돌파하며 9월에 이어 올해 두 번째 인상을 단행해 중앙은행 독립성을 과시했습니다.",
            "함께 공개된 수정 경제전망(SEP)과 **점도표(Dot Plot)는 시장 예상보다 훨씬 매파적**이었습니다(MUFG·XTB·InvestingLive). **2027년 말 기준금리 중간값이 9월(4.125%)에서 4.625%로 50bp나 뛰며 내년 최소 2회 추가 인상(일부 위원은 3회!)**을 예고했고, 2026년 GDP 성장률 전망 2.9%·2027년 2.5%·2027년 근원 PCE 2.7%로 강한 성장 속 끈적한 물가를 반영했습니다.",
            "발표 직후 출렁였던 뉴욕 증시는 **워시 의장이 기자회견에서 '과도한 긴축이 아닌 완화적 기조 제거(removing accommodation)'라는 차분한 중립 톤**을 유지하자 극적인 역전 랠리를 펼쳤습니다. **미 10년물 국채금리는 오히려 {{LIVE:us10y_chg}} 급락해 {{LIVE:us10y}}(5% 선 하향 돌파!)**로 내려앉았고, **달러인덱스({{LIVE:dxy}})** 약세 속에 **S&P 500 {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) · 필라델피아 반도체(SOX) {{LIVE:sox}}({{LIVE:sox_chg}})**로 불확실성 해소를 만끽했습니다."
        ],
        "previousImplication": "오늘 새벽 FOMC +25bp와 2027 점도표 확인 전까지 현금 20~25%와 연 5% 미국채 바벨 사수를 권고함 (12/09).",
        "newCatalyst": "12/09 FOMC 만장일치(12-0) +25bp(4.00~4.25%) 및 2027 점도표 4.625%(+2회) 매파 서프라이즈에도 워시 중립 회견에 10년물 4.94%(5% 붕괴!) · SOX +3.29% 반전.",
        "updatedImplication": "가장 두려워했던 **'2027년 2회 추가 인상(4.625%)' 매파 점도표**가 실제로 나왔음에도 **미 10년물 금리가 5% 아래({{LIVE:us10y}})로 꺾이고 SOX가 +3.29% 폭등**한 것은, 지난 2주간의 투매가 이미 매파 시나리오를 과도하게 선반영했음을 증명하는 강력한 바닥 탈출 신호임! **연 5%대 고점서 확보한 1배수 미국채 바벨의 평가이익**이 시작된 동시에, 아껴둔 **현금 20~25% 탄약을 오늘~내일(12/10~11) 핵심 우량주에 본격 분할 집행할 시점**이 열렸음!",
        "implicationHistory": [
            {"time": "12/10 08:00", "text": "🔥 FOMC 12-0 +25bp & 2027 점도표 4.625%(+2회) 매파 쇼크 뚫고 10년물 {{LIVE:us10y}} 5% 붕괴 · SOX +3.29% 대반전!"}
        ],
        "actionPoints": [
            "최대 거시 불확실성(FOMC) 통과 & 10년물 5% 하회 확인 — 아껴둔 현금 20~25%를 12/10~11(목·금) 핵심 코어 1~2차 분할 매집 개시",
            "2027 점도표 4.625%(고금리 장기화)는 상존 — 신용/레버리지 0% 원칙 및 연 5% 1배수 미국채 바벨(20~30%) 유지"
        ],
        "sources": ["Yahoo Finance 실시간 ^TNX ({{LIVE:us10y}}) / ^GSPC ({{LIVE:sp500}}) / ^IXIC ({{LIVE:nasdaq}}) / ^SOX ({{LIVE:sox}}) / DX-Y.NYB ({{LIVE:dxy}})", "Federal Reserve / The Guardian / MUFG / XTB / AP (Dec 9 FOMC votes unanimously 12-0 to hike +25bp to 4.00-4.25%; 2027 dot plot median jumps to 4.625% signaling two more hikes; 2026 GDP 2.9%, 2027 GDP 2.5%, Core PCE 2.7%; Chair Warsh calm presser sends 10Y below 5% & stocks higher)"]
    },

    # ==========================================
    # 2. 반도체 · AI 빅테크 (agenda_150 ~ 151)
    # ==========================================
    {
        "id": "agenda_150",
        "asOfDate": "2026-12-10",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🚀 [브로드컴(AVGO) 'AI 피크론' 완전 분쇄!] FY26 Q4 매출 '$354.4억(+97% YoY)' · AI 반도체 '$223억(+245% 폭증! · 전체의 63%)' · 다음 분기 가이던스 '$387억(AI만 $260억!)' 어닝 서프라이즈 ➔ 시간외 급등 & 한·미 반도체 랠리 점화!",
        "title": "[12/10 모닝·어닝폭발] 브로드컴(AVGO) AI 매출 '+245%($223억)' · 다음 분기 AI만 '$260억' 초특급 가이던스! 'AI 피크론' 완전 종결 & 한·미 반도체 랠리 점화",
        "subtitle": "조정 EPS $3.91(+101% YoY) · 총매출 $354.4억(+97%) 컨센서스 압도… 하이퍼스케일러 맞춤형 AI 칩(XPU) 폭주 ➔ TSMC·K-메모리 직결 호재!",
        "chartImage": "assets/charts/agenda_150.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/09 장마감 후 브로드컴(AVGO) FY26 Q4 실적 4대 충격 숫자와 밸류체인 수혜",
            "subtitle": "AI 버블·수요 둔화 공포를 단 1장의 실적표(AI +245%, 차기분기 AI $260억!)로 완벽하게 박살 낸 역사적 어닝 서프라이즈!",
            "center_label": "브로드컴 AI +245%!\n차기 AI 가이던스 $260억!",
            "badge_text": "AVGO AI +245% YoY",
            "nodes": [
                {"title": "Q4 매출 $354.4억 (+97% YoY)", "metric": "EPS $3.91 (+101% YoY)", "desc": "컨센서스($349억·$3.82)를 가볍게 압도하며 분기 사상 최대 실적 달성 — 빅테크 AI CapEx 둔화설 전면 반박!", "color": "#059669"},
                {"title": "AI 반도체 $223억 (+245%!)", "metric": "전체 매출의 63% 차지!", "desc": "구글·메타·오픈AI·앤트로픽용 맞춤형 AI 가속기(XPU) 폭발에 단일 분기 AI 칩 매출이 전년비 3.45배 폭증!", "color": "#0284c7"},
                {"title": "Q1 FY27 초특급 가이던스", "metric": "총 $387억 · AI 칩만 $260억!", "desc": "다음 분기 매출 $387억(+9% QoQ), AI 반도체만 $260억 전망 — 'AI 피크'가 아니라 '기하급수 가속' 단계임을 증명!", "color": "#7c3aed"},
                {"title": "최대 낙수효과: TSMC·K-메모리", "metric": "TSM 1Q×4 {{LIVE:tsm_per1qx4}} · SK 4Q {{LIVE:skhynix_per4q}}", "desc": "브로드컴 XPU 전량은 TSMC 선단공정 + 삼성·SK HBM으로 제조! 오늘 한국장 삼성(+3.5%)·SK(+4.4%) 폭등의 직접 촉매!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "브로드컴 FY26 Q4 실적 (12/09 장마감)", "value": "매출 $354.4억(+97%) / Non-GAAP EPS $3.91(+101%)", "change": "시장 컨센서스(매출 ~$349억 · EPS $3.82~3.83)를 매출·이익 전 부문에서 완벽히 상회!"},
            {"label": "AI 반도체 성장 & Q1 FY27 가이던스", "value": "Q4 AI $223억(+245%) ➔ Q1 가이던스 AI $260억!", "change": "총매출 가이던스 $387억으로 월가 예상치 대폭 상회 — 맞춤형 AI 칩(XPU) 수요 폭발 확인 후 시간외 주가 강세!"},
            {"label": "공급망 직결 밸류에이션", "value": "TSMC 1Q×4 {{LIVE:tsm_per1qx4}}배 · 삼성 1Q×4 {{LIVE:samsung_per1qx4}}배 · SK 4Q {{LIVE:skhynix_per4q}}배", "change": "TSMC 애리조나 '줄 웨이퍼 없다' 발언과 완벽 합치 — AI 인프라 3대 독점 축(TSMC·삼성·SK) 실적 가시성 100% 확증!"}
        ],
        "facts": [
            "12월 9일(현지시간) 뉴욕 장 마감 후 발표된 **브로드컴(Broadcom · AVGO)의 회계연도 2026년 4분기 실적**이 지난 2주간 글로벌 증시를 괴롭혔던 'AI 피크론'을 단숨에 분쇄했습니다(Broadcom·TheStreet·StockTitan). **4분기 연결 매출은 전년 동기 대비 97% 폭증한 354억 4,000만 달러**(예상 349억 달러), **조정 주당순이익(EPS)은 101% 급증한 3.91달러**(예상 3.82~3.83달러)를 기록했습니다.",
            "가장 경이로운 수치는 AI 부문입니다. **4분기 AI 반도체 매출이 전년 동기 대비 무려 245% 폭증한 223억 달러**에 달해 회사 전체 매출의 **63%**를 차지했습니다. 나아가 **2027 회계연도 1분기 매출 가이던스로 387억 달러(이 중 AI 반도체 매출만 260억 달러!)**를 제시하며 하이퍼스케일러 맞춤형 AI 가속기(XPU) 수요가 꺾이기는커녕 분기마다 수십억 달러씩 추가 가속되고 있음을 입증했습니다.",
            "실적 발표 직후 브로드컴 주가가 시간외 거래에서 강세를 보이며 오늘(12/10) 한국장 **삼성전자({{LIVE:samsung}}, {{LIVE:samsung_chg}}) · SK하이닉스({{LIVE:skhynix}}, {{LIVE:skhynix_chg}})** 급등 랠리에 불을 붙였습니다. 브로드컴의 $260억 XPU 역시 100% **TSMC({{LIVE:tsm}}, 1Q×4 {{LIVE:tsm_per1qx4}}배)** 파운드리와 **K-메모리 HBM**에 의존하므로 AI 공급망 핵심 코어의 투자 논리가 완전히 확증됐습니다."
        ],
        "previousImplication": "12/09 장마감 후 브로드컴 Q4 실적과 2027 AI 가이던스가 'AI 피크론'을 종식할 최종 심판대임을 강조함 (12/09).",
        "newCatalyst": "12/09 장마감 브로드컴 Q4 매출 $354.4억(+97%)·AI 반도체 $223억(+245%)·Q1 가이던스 $387억(AI $260억!) 어닝 서프라이즈 및 시간외 상승.",
        "updatedImplication": "월가가 공포에 떨던 'AI 투자 둔화'는 **완벽한 기우였음이 브로드컴 AI +245% · 차기 분기 $260억 가이던스로 100% 입증됨!** 지금 시장은 엔비디아 단독 독주에서 **브로드컴·구글·AMD·엔비디아 멀티 칩 시대**로 진화하며 **TSMC(1Q×4 {{LIVE:tsm_per1qx4}}배)와 삼성(1Q×4 {{LIVE:samsung_per1qx4}}배)·SK하이닉스(4Q {{LIVE:skhynix_per4q}}배)**의 수요 파이만 더 커지는 최상의 국면임! 확인 매집 신호 확정!",
        "implicationHistory": [
            {"time": "12/10 08:00", "text": "🚀 브로드컴 AI 매출 +245%($223억) · Q1 가이던스 AI $260억 폭발! AI 피크론 완전 분쇄 & 한·미 반도체 랠리 점화!"}
        ],
        "actionPoints": [
            "AI CapEx 가속 확증 — 아껴둔 현금 20~25% 중 1차 분할 탄약을 TSMC(1Q×4 {{LIVE:tsm_per1qx4}})·삼성(1Q×4 {{LIVE:samsung_per1qx4}})·SK(4Q {{LIVE:skhynix_per4q}})·브로드컴에 배치",
            "장 초반 +4~5% 급등 추격은 분할(2~3회)로 속도 조절하며 12/10(목) 만기일 장중 눌림 활용"
        ],
        "sources": ["Yahoo Finance 실시간 TSM ({{LIVE:tsm}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}})", "Broadcom IR / TheStreet / StockTitan / MLQ.ai / Nasdaq (Dec 9 Broadcom FY26 Q4 revenue $35.44B +97% YoY, AI semiconductor revenue $22.3B +245% YoY or 63% of total, Non-GAAP EPS $3.91 +101%; Q1 FY27 guidance $38.7B total / $26B AI chips; stock climbs after-hours)"]
    },
    {
        "id": "agenda_151",
        "asOfDate": "2026-12-10",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🛡️ [엔비디아 10-Q 마감일 제출 완료 · 나스닥 규정 위반 해소!] '과거 재무제표 왜곡 없음' 확인 + 젠슨 황 '$1.89억 미확정 주식 몰수 · 연봉 $1 · FY28까지 보너스 포기' 전격 공시 ➔ NVDA '{{LIVE:nvda}}({{LIVE:nvda_chg}})' · AMD '{{LIVE:amd}}({{LIVE:amd_chg}})' 급반등!",
        "title": "[12/10 모닝·엔비디아] 엔비디아 Form 10-Q 기한 내 제출 성공(나스닥 결격 리스크 해소!) & 젠슨 황 '$1.89억 주식 반납 · 연봉 $1' 자숙 공시 ➔ NVDA {{LIVE:nvda_chg}} · AMD {{LIVE:amd_chg}} 급등!",
        "subtitle": "재무제표 수치 왜곡 없음 확인에 안도 랠리 폭발… 단 내부통제 취약점·싱가포르 대배심 소환장·대만 출하 조사는 중장기 오버행으로 잔존!",
        "chartImage": "assets/charts/agenda_151.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "nvda",
            "title": "엔비디아(NVDA) 최근 10거래일 실시간 추이 ({{LIVE:nvda}})",
            "subtitle": "실시간 API 연동 차트 · 12/9 Form 10-Q 기한 내 제출 완료에 {{LIVE:nvda}}({{LIVE:nvda_chg}}) $132대 회복(1Q×4 PER {{LIVE:nvda_per1qx4}}배)!",
            "labels": ["11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08", "12/09"],
            "values": [149.0, 152.5, 154.0, 156.0, 153.5, 150.2, 138.8, 130.9, 129.9, 132.8],
            "unit": "$",
            "color": "#059669",
            "benchmark_val": 130.0,
            "benchmark_label": "회복 지지선 $130",
            "badge_text": "LIVE {{LIVE:nvda}}"
        },
        "keyMetrics": [
            {"label": "엔비디아 Form 10-Q 최종 통과", "value": "12/09 기한 내 SEC 제출 완료 (재무 왜곡 없음!)", "change": "가장 치명적이던 '나스닥 상장결격 통보·분식회계' 최악 시나리오 완전 해소 ➔ NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}}) 즉각 반등!"},
            {"label": "젠슨 황 CEO 파격 징계·보상 삭감", "value": "주식 $1.89억 몰수 · 연봉 $1 · FY28 보너스 0원", "change": "이사회 독립조사·일시 사임 후 복귀 조건으로 미확정 주식 전량 반납 + 2028 회계연도까지 현금·주식 보상 포기 공시!"},
            {"label": "반도체 빅칩 동반 반등 & PER", "value": "NVDA 1Q×4 {{LIVE:nvda_per1qx4}}배 / AMD {{LIVE:amd}}({{LIVE:amd_chg}})", "change": "SOX {{LIVE:sox}}({{LIVE:sox_chg}}) · TSM {{LIVE:tsm}}({{LIVE:tsm_chg}}) · ANT {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) 동반 강세(구글 {{LIVE:google_chg}} 숨고르기)"}
        ],
        "facts": [
            "12월 9일(현지시간) **엔비디아(NVDA)**가 5일 연장 유예기간의 마지막 날에 **회계연도 2027년 3분기 Form 10-Q 분기보고서를 SEC에 정식 제출**하며 시장의 최대 공포였던 나스닥 상장규정 위반 위기를 넘겼습니다(Fortune·SEC.gov·Investing.com). 보고서는 내부 재무보고 통제의 '중대 취약점(material weaknesses)'을 인정하면서도 **과거 재무제표 숫자의 실제 왜곡(misstatement)은 없었다**고 못 박았습니다.",
            "동시에 공개된 지배구조 문서는 충격적인 내부 징계 수위를 드러냈습니다. 개인적 행위에 대한 이사회 독립 조사와 짧은 사임·복귀 과정을 거친 **젠슨 황 CEO는 약 1억 8,900만 달러 규모의 미확정(unvested) 주식 보상 전량을 몰수당하고, 기본 연봉을 1달러로 삭감하며, 2028 회계연도까지 모든 현금 인센티브와 신규 주식 보상을 포기**하기로 합의했습니다.",
            "다만 대만 제품 인도 조사, 네오클라우드 자금조달 지연, 싱가포르 '메가스피드(Megaspeed)' 관련 대배심 소환장 등 규제 오버행은 여전히 진행 중입니다. 최악의 분식·미제출 공포가 사라지자 **NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}}, 1Q×4 {{LIVE:nvda_per1qx4}}배)**와 **AMD {{LIVE:amd}}({{LIVE:amd_chg}})**·**TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}})**가 일제히 급반등했으나, 거버넌스 청정도에서는 여전히 **TSMC·구글(4Q {{LIVE:google_per4q}}배)·K-메모리**가 한 수 위입니다."
        ],
        "previousImplication": "엔비디아 10-Q 기한 내 정상 제출 여부와 재무제표 이상 없음 확인 전까지 도박성 매수 금지를 권고함 (12/09).",
        "newCatalyst": "12/09 엔비디아 Form 10-Q 기한 내 SEC 제출 완료(재무 왜곡 없음) + 젠슨 황 $1.89억 주식 몰수·연봉 $1 공시 ➔ NVDA +2.28% · AMD +4.51% · SOX +3.29% 급반등.",
        "updatedImplication": "**'나스닥 규정 위반·분식회계'라는 최악의 테일리스크가 10-Q 제출로 공식 제거**되며 AI 반도체 전반의 투심이 단숨에 살아남! 다만 대배심 소환장·내부통제 개선 과제가 남아 있으므로 엔비디아({{LIVE:nvda_per1qx4}}배)는 단기 과매도 반등 트레이딩·보조 비중으로만 두고, 포트폴리오 메인 코어는 거버넌스가 완벽한 **TSMC(1Q×4 {{LIVE:tsm_per1qx4}}배)·구글(4Q {{LIVE:google_per4q}}배)·삼성·SK하이닉스** 중심으로 유지할 것!",
        "implicationHistory": [
            {"time": "12/10 08:00", "text": "🛡️ 엔비디아 Form 10-Q 기한 내 제출 성공(재무 왜곡 없음) + 젠슨 황 $1.89억 주식 몰수·연봉 $1 공시 ➔ NVDA +2.28% · AMD +4.51% 급반등!"}
        ],
        "actionPoints": [
            "엔비디아 10-Q 최악 시나리오(미제출·분식) 해소 확인 — AI 반도체 섹터 전반 투심 회복 랠리 동참",
            "규제·대배심 오버행이 남는 엔비디아 단독 몰빵보다 거버넌스 청정 코어(TSMC·구글·삼성·SK·브로드컴) 중심 비중 배분"
        ],
        "sources": ["Yahoo Finance 실시간 NVDA ({{LIVE:nvda}}) / AMD ({{LIVE:amd}}) / TSM ({{LIVE:tsm}}) / GOOGL ({{LIVE:google}})", "SEC.gov / Fortune / Business Times / Investing.com / 뉴스1 (Dec 9 Nvidia files delayed Form 10-Q on final grace day with no historical misstatements; discloses internal control material weaknesses, Megaspeed grand jury subpoenas & CEO Jensen Huang forfeiting ~$189M unvested equity, taking $1 salary & foregoing incentives through FY28)"]
    },

    # ==========================================
    # 3. 한·미 증시 · 국내장 슈퍼 목요일 (agenda_152)
    # ==========================================
    {
        "id": "agenda_152",
        "asOfDate": "2026-12-10",
        "category": "equities",
        "categoryLabel": "한·미 증시 · 산업 · 세테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🔥 [12/10 슈퍼 목요일 대폭발!] 코스피 5,424(+3.10%) 갭상승 출발 ➔ 실시간 '{{LIVE:kospi}}({{LIVE:kospi_chg}})' · 코스닥 '{{LIVE:kosdaq}}({{LIVE:kosdaq_chg}})' 급등! 삼성 '{{LIVE:samsung}}({{LIVE:samsung_chg}})' · SK '{{LIVE:skhynix}}({{LIVE:skhynix_chg}})' 폭등 + 철도 총파업 자정 극적 타결 정상 운행!",
        "title": "[12/10 모닝·대폭발] 코스피 {{LIVE:kospi}}({{LIVE:kospi_chg}}) 5,400 돌파 시도! 삼성 {{LIVE:samsung_chg}} · SK {{LIVE:skhynix_chg}} 폭등 & 철도파업 '23:50 극적 타결' 전면 정상 운행",
        "subtitle": "FOMC 불확실성 해소(10년물 4.94%) + 브로드컴 AI +245% + NVDA 10-Q 통과 3중 호재 폭발! 원/달러 {{LIVE:usdkrw}} 안정 & 오늘 네 마녀의 날·국방반도체법 시행!",
        "chartImage": "assets/charts/agenda_152.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "kospi",
            "title": "코스피(KOSPI) 최근 10거래일 실시간 추이 ({{LIVE:kospi}})",
            "subtitle": "실시간 API 연동 차트 · 12/10 FOMC·브로드컴·NVDA 10-Q 3중 통과에 개장 5,424(+3.10%) ➔ 실시간 {{LIVE:kospi}}({{LIVE:kospi_chg}}) 급등!",
            "labels": ["11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08", "12/09", "12/10AM"],
            "values": [4915.68, 5221.17, 5284.58, 5348.86, 5518.27, 5241.55, 5223.94, 5328.41, 5260.88, 5386.68],
            "unit": "pt",
            "color": "#059669",
            "benchmark_val": 5300.0,
            "benchmark_label": "돌파 안착선 5,300pt",
            "badge_text": "LIVE {{LIVE:kospi}}"
        },
        "keyMetrics": [
            {"label": "12/10 코스피 · 코스닥 실시간 폭발", "value": "코스피 {{LIVE:kospi}}({{LIVE:kospi_chg}}) / 코스닥 {{LIVE:kosdaq}}({{LIVE:kosdaq_chg}})", "change": "전일 대비 +163.35p(+3.10%) 오른 5,424.23 갭상승 출발 후 강세 지속 — 5,300선 하루 만에 완벽 재탈환!"},
            {"label": "K-반도체 투톱 폭등 & 초저평가", "value": "삼성 {{LIVE:samsung}}({{LIVE:samsung_chg}} · 1Q×4 {{LIVE:samsung_per1qx4}}) / SK {{LIVE:skhynix}}({{LIVE:skhynix_chg}} · 4Q {{LIVE:skhynix_per4q}})", "change": "브로드컴 AI +245%·SOX +3.29% 직결 수혜로 장중 3~6%대 폭등! 올라도 여전히 4배대 초저평가 밸류!"},
            {"label": "환율 안정 & 철도파업 극적 타결", "value": "원/달러 {{LIVE:usdkrw}} · 코레일 23:50 잠정합의", "change": "파업 9시간 전 극적 타결로 KTX·수도권 전철 100% 정상 운행! + 오늘 한국 선물·옵션 동시 만기일·국방반도체법 시행!"}
        ],
        "facts": [
            "12월 10일(목) 한국 증시가 FOMC·브로드컴 실적·엔비디아 10-Q라는 3대 관문을 모두 뚫어내며 **역대급 안도 랠리**를 펼치고 있습니다(한국경제·서울신문·뉴스핌). **코스피는 전 거래일 대비 +163.35p(+3.10%) 치솟은 5,424.23에 갭상승 출발해 실시간 {{LIVE:kospi}}({{LIVE:kospi_chg}})**, **코스닥은 {{LIVE:kosdaq}}({{LIVE:kosdaq_chg}})** 급등세를 기록 중입니다.",
            "랠리의 선봉장은 단연 K-반도체 투톱입니다. 어제 장마감 기준 1Q×4 PER 3.95배까지 눌렸던 **삼성전자는 {{LIVE:samsung}}({{LIVE:samsung_chg}}, 1Q×4 {{LIVE:samsung_per1qx4}}배)**, **SK하이닉스는 {{LIVE:skhynix}}({{LIVE:skhynix_chg}}, 4Q {{LIVE:skhynix_per4q}}배)**로 3~5%대 강세를 뿜어내고 있으며, 미 10년물 5% 하회 덕분에 **원/달러 환율도 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})**로 1,310원대 안정 흐름을 되찾았습니다.",
            "국내 실물·물류 최대 악재로 우려되던 **철도 총파업도 어젯밤(12/9) 11시 50분, 파업 돌입 9시간을 앞두고 코레일과 철도노조가 임단협 잠정 합의안을 극적으로 도출**하며 파업이 유보돼 오늘 KTX·수도권 전철·화물열차가 100% 정상 운행 중입니다(연합뉴스·매일경제). 다만 오늘은 **한국 12월 선물·옵션 동시 만기일('네 마녀의 날')**이므로 장중 갭상승 추격 몰빵보다 장중·동시호가 변동성을 노린 **2~3회 분할 매집**이 현명합니다."
        ],
        "previousImplication": "어제 코스피 5,260 조정과 삼성 3.95배 구간을 확인하며 오늘(12/10) 슈퍼 목요일 확인 후 분할 매집 개시를 예고함 (12/09 이브닝).",
        "newCatalyst": "12/10 코스피 5,424(+3.10%) 갭상승 ➔ 실시간 {{LIVE:kospi}}({{LIVE:kospi_chg}}) · 삼성 {{LIVE:samsung_chg}} · SK {{LIVE:skhynix_chg}} 폭등 + 코레일 철도파업 23:50 극적 타결 정상 운행 + 국방반도체법 시행.",
        "updatedImplication": "지난 일주일간 **'FOMC·브로드컴·10-Q 통과(12/10)까지 현금 20~25% 사수 ➔ 확인 후 분할 매집'** 전략이 완벽하게 들어맞았음! 오늘 급등 출발에도 **삼성 1Q×4 {{LIVE:samsung_per1qx4}}배·SK 4Q {{LIVE:skhynix_per4q}}배**는 여전히 압도적 저평가이므로, **오늘(12/10 네 마녀의 날 장중·장마감 동시호가 변동성)과 내일(12/11) 이틀에 걸쳐 아껴둔 현금으로 삼성·SK·K-방산·TSMC·구글을 분할 배치**할 것!",
        "implicationHistory": [
            {"time": "12/10 08:00", "text": "🔥 슈퍼 목요일 대폭발! 코스피 {{LIVE:kospi}}({{LIVE:kospi_chg}}) · 삼성 {{LIVE:samsung_chg}} · SK {{LIVE:skhynix_chg}} 폭등 + 철도파업 자정 극적 타결!"}
        ],
        "actionPoints": [
            "오늘(12/10) 네 마녀의 날 장중 변동성 및 동시호가 수급 출렁임을 활용해 현금 20~25%의 1차 분할 매집 개시(삼성·SK·K-방산)",
            "시초가 급등 추격 몰빵 금지 — 오늘(12/10)과 내일(12/11) 2~3회 분할로 평균 단가 안정화"
        ],
        "sources": ["Naver Finance 실시간 KRX KOSPI ({{LIVE:kospi}}) / KOSDAQ ({{LIVE:kosdaq}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}})", "한국경제 / 서울신문 / 뉴스핌 / 머니투데이 (12/10 코스피 5,424.23 +3.10% 갭상승 출발, 삼성·SK 3~6%대 급등, 원/달러 1,310원대 안정)", "연합뉴스 / 매일경제 / 조선일보 (12/09 23:50 철도노사 극적 잠정합의 도출로 12/10 09시 총파업 유보·전 열차 정상 운행)"]
    },

    # ==========================================
    # 4. 전쟁 · 지정학 · 중동 정권교체 (agenda_153)
    # ==========================================
    {
        "id": "agenda_153",
        "asOfDate": "2026-12-10",
        "category": "geopolitics",
        "categoryLabel": "전쟁 · 지정학 · 방산 · 원자재",
        "importance": "CRITICAL",
        "deltaStatus": "NEW",
        "deltaLabel": "🚨 [중동 지각변동 D-DAY!] 이스라엘 오늘(12/10 현지 17:30 · 한국 12/11 00:30) 크네세트 신임투표! 아이젠코트 '초정통파 UTJ 막판 연정 타결'로 네타냐후 시대 종결 초읽기 · 국방 리베르만·외무 라피드 내각 발표!",
        "title": "[12/10 모닝·중동빅뱅] 이스라엘 오늘(12/10 17:30) 크네세트 정권교체 신임투표! 아이젠코트·UTJ 막판 연정 타결로 네타냐후 축출 초읽기 & 국방 리베르만 내각 확정",
        "subtitle": "네타냐후의 오랜 우군 UTJ당 이탈로 과반 확보… 가결 즉시 제38대 내각 취임! WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 안정 속 중동 안보지형 대격변!",
        "chartImage": "assets/charts/agenda_153.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/10 이스라엘 제38대 내각 신임투표 4대 핵심 구도 & 글로벌 안보 파장",
            "subtitle": "오늘 밤(한국 12/11 00:30) 표결 통과 시 장기 집권 네타냐후 총리 퇴진 및 이스라엘 중동·이란 전략 대재편 개막!",
            "center_label": "이스라엘 12/10 17:30\n정권교체 신임투표 D-DAY!",
            "badge_text": "ISRAEL VOTE TODAY",
            "nodes": [
                {"title": "초정통파 UTJ 막판 연정 돌파", "metric": "네타냐후 핵심 동맹 이탈!", "desc": "가디 아이젠코트 지명자가 네타냐후의 오랜 우군인 초정통파 유대교당(UTJ)과 막판 연정 합의를 성사시키며 과반 확보!", "color": "#059669"},
                {"title": "제38대 핵심 내각 라인업 공개", "metric": "국방 리베르만 · 외무 라피드", "desc": "아이젠코트(총리·내무) · 아비그도르 리베르만(국방) · 야이르 라피드(외무) · 야이르 골란(내부안보) 진용 확정!", "color": "#0284c7"},
                {"title": "오늘 17:30 표결 ➔ 즉시 취임", "metric": "한국시간 12/11 새벽 00:30", "desc": "크네세트 신임투표가 현지 오후 5시 30분으로 확정! 가결 즉시 아이젠코트 내각이 선서·취임하며 네타냐후 시대 종료!", "color": "#7c3aed"},
                {"title": "원유 안정 vs 방산·우크라 지속", "metric": "WTI {{LIVE:wti}} ({{LIVE:wti_chg}})", "desc": "미 대이란 원유 제재 압박과 우크라-프랑스 방공 협력·고강도 드론전은 계속 ➔ 유가 안정 속 K-방산 수주 모멘텀 지속!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "이스라엘 크네세트 신임투표", "value": "12/10 현지 17:30 (한국 12/11 00:30)", "change": "초정통파 UTJ당과의 11시간 막판 합의로 네타냐후 연정 해체 직전 — 통과 즉시 제38대 내각 선서 취임!"},
            {"label": "차기 이스라엘 핵심 안보 내각", "value": "총리 아이젠코트 · 국방 리베르만 · 외무 라피드", "change": "내부안보 야이르 골란 기용 — 강경파 리베르만 국방 배치로 대이란 안보 억제력은 유지하되 외교 협상 공간은 확대 전망!"},
            {"label": "국제유가 · 우크라 전선", "value": "WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 우크라-프랑스 방공 회담", "change": "미국의 대이란 원유 제재 집행과 우크라 고강도 UAV 교전 지속에도 WTI는 $82대 안정 유지!"}
        ],
        "facts": [
            "오늘(12월 10일) 중동 현대사의 대형 분수령이 찾아옵니다. 이스라엘 크네세트(의회)는 **현지 시각 오후 5시 30분(한국 12/11 새벽 00:30) 가디 아이젠코트(Gadi Eisenkot) 총리 지명자의 제38대 연립정부 신임투표**를 진행하며, 가결되는 즉시 새 내각이 취임해 베냐민 네타냐후 장기 집권이 막을 내립니다(The Times of Israel·Al-Monitor·AA).",
            "결정적 승부수는 **네타냐후의 오랜 핵심 동맹이었던 초정통파 정당 UTJ(United Torah Judaism)와 막판 연정 합의**를 이끌어낸 것입니다. 아이젠코트 지명자는 본인이 총리와 내무장관을 겸임하고, **국방장관 아비그도르 리베르만(Avigdor Liberman), 외무장관 야이르 라피드(Yair Lapid), 내부안보장관 야이르 골란(Yair Golan)**을 지명하는 핵심 내각 진용을 발표했습니다.",
            "한편 동유럽에서는 우크라이나군 총참모부가 연일 대규모 러시아 드론(UAV) 교전과 함께 **프랑스 등 유럽과의 방공망 협력**을 이어가고 있으며, 미국의 대이란 원유 고립 제재도 강경 기조를 유지 중입니다(우크라 국방부·조선일보). **WTI 원유는 {{LIVE:wti}}({{LIVE:wti_chg}})**로 $82대 안정세를 지켰습니다."
        ],
        "previousImplication": "이스라엘 크네세트 신임투표 통과 여부가 중동 확전 프리미엄의 핵심 분기점이 될 것임을 예고함 (12/09).",
        "newCatalyst": "12/10 현지 17:30 이스라엘 크네세트 신임투표 확정 + 아이젠코트·UTJ 막판 연정 타결 + 국방 리베르만·외무 라피드 제38대 내각 라인업 공식 발표.",
        "updatedImplication": "오늘 밤 이스라엘 제38대 내각이 출범하더라도 국방장관에 강경 실용파 리베르만이 포진하고 미 대이란 원유 제재·우크라 방공전도 계속되므로 **글로벌 국방·방공 지출 슈퍼사이클(K-방산·오늘 국방반도체법 시행!)은 훼손되지 않음!** 동시에 극단적 중동 전면전 공포는 누그러지며 **원유 $82대 안정(인플레 완충)**이라는 증시 우호적 환경이 강화됨!",
        "implicationHistory": [
            {"time": "12/10 08:00", "text": "🚨 오늘(12/10 17:30) 이스라엘 신임투표! 아이젠코트·UTJ 막판 타결로 네타냐후 축출 초읽기 & 국방 리베르만 내각 발표!"}
        ],
        "actionPoints": [
            "한국 12/11 새벽 00:30 이스라엘 크네세트 신임투표 가결 여부 확인 — 원유 투기 배제 유지",
            "유럽 방공망 확충 + 오늘(12/10) 한국 국방반도체법 시행 ➔ K-방산 핵심 코어 유지"
        ],
        "sources": ["Yahoo Finance 실시간 CL=F ({{LIVE:wti}})", "The Times of Israel / Al-Monitor / AA / The Hindu (Dec 10 Israel Knesset confidence vote set for 5:30 PM local time after Eisenkot clinches 11th-hour coalition deal with ultra-Orthodox UTJ party; Cabinet names Avigdor Liberman Defense Minister, Yair Lapid Foreign Minister, Yair Golan Internal Security Minister)", "Ukraine MoD / 조선일보 (Continued high-tempo UAV warfare & France air-defense cooperation; tight US enforcement on Iranian oil exports)"]
    },

    # ==========================================
    # 5. 금 ($/oz) · 구리 실물 돌파 (agenda_154)
    # ==========================================
    {
        "id": "agenda_154",
        "asOfDate": "2026-12-10",
        "category": "gold",
        "categoryLabel": "금 ($/oz) · 안전자산",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🔥 [매파 점도표 뚫고 실물 자산 대폭발!] 국제 금 선물 '{{LIVE:gold}}({{LIVE:gold_chg}})' $3,838 돌파(신고가 경신!) & 구리 '{{LIVE:copper}}({{LIVE:copper_chg}})' $5.67 급등! 미 10년물 4.94%(5% 하회)·DXY 약세가 랠리 점화!",
        "title": "[12/10 모닝·금/구리] 매파 점도표도 못 막았다! 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,838 돌파 · 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) $5.67 급등 — 실물 코어 대승리",
        "subtitle": "FOMC 직후 일시 흔들림을 즉시 집어삼키고 금·구리 동반 신고점 돌파… 비과세 KRX 금현물(10~15%) + 구리 광산주(COPX) 완승!",
        "chartImage": "assets/charts/agenda_154.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "gold",
            "title": "국제 금 선물(GC=F) 최근 10거래일 실시간 추이 ({{LIVE:gold}}/oz)",
            "subtitle": "실시간 API 연동 차트 · FOMC 직후 변동성 뚫고 {{LIVE:gold}}({{LIVE:gold_chg}}) 전일 고점($3,822) 돌파하며 $3,838 안착!",
            "labels": ["11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08", "12/09", "12/10AM"],
            "values": [3735.0, 3745.0, 3760.0, 3772.0, 3780.0, 3783.0, 3805.0, 3783.6, 3806.6, 3838.2],
            "unit": "$",
            "color": "#d97706",
            "benchmark_val": 3800.0,
            "benchmark_label": "돌파 지지선 $3,800/oz",
            "badge_text": "LIVE {{LIVE:gold}}"
        },
        "keyMetrics": [
            {"label": "국제 금 선물 $3,838 돌파", "value": "{{LIVE:gold}} ({{LIVE:gold_chg}})", "change": "FOMC 매파 점도표 발표 직후 일시 흔들림을 완전히 뚫고 직전 고점($3,822)마저 상향 돌파!"},
            {"label": "구리 선물 +3% 급등 동반 돌파", "value": "{{LIVE:copper}} ({{LIVE:copper_chg}})", "change": "AI 데이터센터 전력 인프라(브로드컴 +245%!) + 미 10년물 4.94%·달러 약세가 결합하며 $5.67 급등!"},
            {"label": "실물 포트폴리오 전략", "value": "KRX 금현물 10~15% + COPX + 우라늄(URA)", "change": "금리 인상(+25bp)과 매파 점도표(4.625%)를 정면 돌파한 금·구리 — 실물 인플레 방패의 압도적 강도 입증!"}
        ],
        "facts": [
            "12월 9~10일 FOMC 금리 인상(+25bp)과 2027 매파 점도표(4.625%) 발표 직후 잠깐 흔들렸던 실물 원자재 시장이 **미 10년물 국채금리 5% 하회({{LIVE:us10y}})와 달러인덱스({{LIVE:dxy}}) 약세 전환**에 힘입어 폭발적인 돌파 랠리를 연출했습니다(Canadian Mining Report·Mining.com).",
            "**국제 금 선물(GC=F)은 {{LIVE:gold_chg}} 급등한 {{LIVE:gold}}/oz**로 직전 장중 고점($3,822)을 가볍게 뛰어넘으며 $3,840선 턱밑까지 치솟았습니다. 연준이 2027년 근원 PCE 물가 전망치를 2.7%로 높여 잡은 사실 자체가 '끈적한 인플레이션 장기화 = 실물 금 보유 필수'라는 논리를 오히려 강화시켰기 때문입니다.",
            "동시에 **구리 선물(HG=F)도 {{LIVE:copper_chg}} 급등한 {{LIVE:copper}}/lb**로 $5.67선을 돌파했습니다. 브로드컴의 AI 칩 +245% 폭증과 리오틴토의 $29억 광산 투자, 그리고 연준의 2026~2027년 미국 GDP 성장률 상향(2.9% · 2.5%)이 구리 수요 강세에 날개를 달아줬습니다."
        ],
        "previousImplication": "FOMC 당일 $3,800 재돌파를 확인하며 비과세 KRX 금현물 10~15% 및 구리 광산주(COPX) 핵심 코어 유지를 권고함 (12/09 이브닝).",
        "newCatalyst": "FOMC 매파 점도표 통과 직후 미 10년물 4.94%(5% 하회)·DXY 약세에 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,838 신고점 돌파 & 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) $5.67 급등.",
        "updatedImplication": "어제 **'FOMC 금리 인상 당일에도 절대 금을 팔지 말라'**고 강조한 원칙이 하루 만에 **국제 금 $3,838(+1.08%) 돌파 & 구리 $5.67(+3.00%) 급등**으로 100% 보상받음! 2027년 끈적한 인플레(2.7%)와 AI 전력 인프라 폭증이 공존하는 2027년 장세에서 **비과세 KRX 금현물(10~15%) · 구리 광산주(COPX) · 우라늄(URA)**은 포트폴리오의 가장 확실한 수익·방어 엔진임!",
        "implicationHistory": [
            {"time": "12/10 08:00", "text": "🔥 FOMC 매파 점도표 정면 돌파! 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,838 돌파 · 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) $5.67 급등!"}
        ],
        "actionPoints": [
            "금 $3,838 돌파 확인 — 비과세 KRX 금현물 10~15% 핵심 코어 흔들림 없이 보유(단기 급등 추격보다 코어 유지)",
            "연준 미국 GDP 상향 + AI 전력망 증설 ➔ 구리 광산주/ETF(COPX) 및 우라늄(URA) 장기 보유 강화"
        ],
        "sources": ["Yahoo Finance 실시간 GC=F ({{LIVE:gold}}) / HG=F ({{LIVE:copper}}) / ^TNX ({{LIVE:us10y}})", "Canadian Mining Report / Mining.com (Dec 9-10 Gold overcomes initial post-FOMC hawkish dot-plot volatility to surge past $3,838/oz as 10Y yield drops below 5% & copper jumps +3.00% to $5.67/lb)"]
    },

    # ==========================================
    # 6. 비트코인 95%+ ($50,000 탈환!, agenda_155)
    # ==========================================
    {
        "id": "agenda_155",
        "asOfDate": "2026-12-10",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+ (만원)",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🚀 [비트코인 '$50,000' 전격 탈환!] '{{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}})' 폭등! 숏포지션 '$3.2억' 대량 청산 + 미 ETF 2일 연속 +$6.32억 유입 + 양자 FUD 진정 + FOMC 통과 4중 폭발!",
        "title": "[12/10 모닝·비트코인] 비트코인 '$50,000' 전격 돌파({{LIVE:btc}} · {{LIVE:btc_chg}})! 숏스퀴즈 '$3.2억' 청산 + ETF +$6.32억 복귀 + FOMC 통과 4중 폭발",
        "subtitle": "주말 저점($40,800) 대비 불과 나흘 만에 +22% V자 대역전… 오늘 급등(+5.7%) 추격 금지, $48K~$50K 안착 확인 후 무레버리지 현물 분할!",
        "chartImage": "assets/charts/agenda_155.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인 원화 시세(BTC-KRW) 최근 10거래일 실시간 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · 숏청산 $3.2억·FOMC 통과·ETF 유입에 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $50,000선 전격 탈환!",
            "labels": ["11/30", "12/01", "12/02", "12/03", "12/04", "12/06", "12/08", "12/09AM", "12/09PM", "12/10AM"],
            "values": [6800, 6750, 6600, 6450, 6100, 5600, 6274, 6265, 6423, 6590],
            "unit": "만원",
            "color": "#f97316",
            "benchmark_val": 6500,
            "benchmark_label": "$50K 돌파선 6,500만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "비트코인 $50,000 심리선 돌파!", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}}) / {{LIVE:btc_usd}}", "change": "주말 급락 저점($40,800)에서 나흘 만에 +22% 이상 수직 반등하며 마침내 $50,000 및 6,590만원 탈환!"},
            {"label": "4중 상승 촉매 폭발", "value": "숏청산 $3.2억 + ETF +$6.32억 + FOMC 통과", "change": "하락 베팅 숏포지션 약 3억 2,000만 달러 강제 청산(숏스퀴즈) + 피델리티/블랙록 ETF 연속 유입 + 양자 FUD 진정!"},
            {"label": "원칙: 추격 금지 · 현물 95%+", "value": "비트코인 95%+ 무레버리지 현물 분할", "change": "단기 +5.7% 급등 직후 추격 매수 시 차익 매물 노출 — $48,000~$50,000 지지 전환 확인하며 분할 매수!"}
        ],
        "facts": [
            "비트코인이 마침내 글로벌 투자자들의 핵심 심리 저항선이던 **5만 달러($50,000) 고지를 전격 탈환**했습니다(Motley Fool·Forbes·Pluang). **실시간 시세는 {{LIVE:btc_chg}} 급등한 {{LIVE:btc}}({{LIVE:btc_usd}})**로, 지난 주말 AI·양자 암호해독 공포('Cryptography FUD')로 $40,800선까지 추락했던 저점 대비 불과 나흘 만에 +22%를 넘는 강력한 V자 대역전을 완성했습니다.",
            "폭발적 숏커버링의 배경에는 4가지 호재가 맞물렸습니다: ① **하락에 베팅했던 약 3억 2,000만 달러 규모의 숏포지션 강제 청산(숏스퀴즈)**, ② **미국 현물 ETF의 2거래일 연속 +6억 3,200만 달러 순유입 복귀**, ③ **보안 전문가들의 '즉각적 양자 암호 위협 미미' 확인에 따른 FUD 해소**, ④ **FOMC 불확실성 해소 및 미 10년물 국채금리 5% 하회({{LIVE:us10y}})**입니다.",
            "어제 저녁 예고한 **'FOMC 통과 후 분할 매수 개시'** 조건이 충족됐으나, 이미 하루 만에 +5.7% 수직 급등한 직후이므로 **무레버리지 현물 95%+** 원칙을 지키며 $48,000~$50,000 지지선 안착 눌림을 노려 차분히 분할 진입하는 것이 안전합니다."
        ],
        "previousImplication": "미 현물 ETF 2일 연속 +$6.32억 복귀를 확인하며 오늘(12/10) FOMC 통과 후 무레버리지 현물 분할 개시를 예고함 (12/09 이브닝).",
        "newCatalyst": "12/09~10 FOMC 통과·10년물 4.94%·숏포지션 $3.2억 청산(숏스퀴즈)·양자 FUD 해소 ➔ 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $50,000 돌파!",
        "updatedImplication": "**ETF 연속 순유입(+$6.32억) + 숏청산 $3.2억 + FOMC 통과 + $50,000 탈환**으로 지난 주말 $40,800 저점이 강력한 중기 진바닥이었음이 확인됨! 단기 +5.7% 급등 직후 몰빵 추격만 피하고, **오늘~주말 $48,000~$50,000 숨고르기 구간에서 비트코인 95%+ 무레버리지 현물 분할 매수**를 차분히 실행할 것!",
        "implicationHistory": [
            {"time": "12/10 08:00", "text": "🚀 비트코인 $50,000 전격 돌파({{LIVE:btc}} · {{LIVE:btc_chg}})! 숏스퀴즈 $3.2억 + ETF +$6.32억 + FOMC 통과 4중 폭발!"}
        ],
        "actionPoints": [
            "$50,000 탈환 직후(+5.7%) 수직 추격·선물 레버리지 금지 — $48,000~$50,000 지지 안착 확인하며 무레버리지 현물 분할",
            "암호화폐 자산은 철저히 비트코인 95%+ 집중 원칙 유지(잡알트 변동성 배제)"
        ],
        "sources": ["Upbit/Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}}) / BTC-USD ({{LIVE:btc_usd}})", "Motley Fool / Forbes / Pluang (Dec 9-10 Bitcoin surges back above $50,000 on ~$320M short liquidations, $632M 2-day spot ETF inflows, easing quantum cryptography FUD & post-FOMC 10Y yield pullback)"]
    },

    # ==========================================
    # 7. 한국 부동산 · 매매 vs 전세 디커플링 & 토허제 법안 (agenda_156)
    # ==========================================
    {
        "id": "agenda_156",
        "asOfDate": "2026-12-10",
        "category": "realestate",
        "categoryLabel": "한국 부동산 · 정책",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 [서울 매매(-0.01%) vs 전세(+0.09% · 95주 연속 상승!) 완전 디커플링!] 매물 '8.3만 건' 누적 속 국회 '토지거래허가제 폐지 법안(고동진 의원)' 발의 vs 국토부·서울시 '35일 재급등 트라우마' 신중론 정면충돌!",
        "title": "[12/10 모닝·부동산] 서울 매매 95주 만에 하락(-0.01%) vs 전세 '95주 연속 상승(+0.09%)' 완전 갈라졌다! 매물 8.3만 건 누적 속 '토허제 폐지법' 발의 전면전",
        "subtitle": "강남3구·마용성 하락 vs 노원·성북 정책대출 강보합 양극화… 12/31 서울 25개구 토허제 만료 앞두고 '2년 실거주 ➔ 전세난 가중' 공방 격화!",
        "chartImage": "assets/charts/agenda_156.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/10 서울 부동산 4대 구조적 변곡점 (매매·전세 디커플링 · 매물 8.3만 · 토허제 폐지법 · 지역 양극화)",
            "subtitle": "고금리·세제개편·대출규제로 매매는 95주 만에 꺾인 반면, 토허제 2년 실거주 의무가 전세 매물을 말리며 전세는 95주째 고공행진!",
            "center_label": "서울 매매↓ vs 전세↑\n& 토허제 폐지법 격돌!",
            "badge_text": "SEOUL DECOUPLING",
            "nodes": [
                {"title": "매매(-0.01%) vs 전세(+0.09%)", "metric": "95주 만의 하락 vs 95주 연속 상승", "desc": "매매가격은 2년 8개월 만에 하락 전환한 반면, 서울 전셋값은 95주 연속 오르며 매매-전세 완전 디커플링 심화!", "color": "#e11d48"},
                {"title": "국회 '토허제 폐지법' 전격 발의", "metric": "고동진 의원 개정안 · 12/31 일몰", "desc": "토허제 법적 근거 폐지·기존 구역 자동해제 법안 발의! '2년 실거주 의무가 전세난을 악화시켰다'며 12/31 해제 압박!", "color": "#0284c7"},
                {"title": "정부·서울시 '35일 재급등' 신중론", "metric": "잠삼대청 해제 직후 급등 트라우마", "desc": "과거 잠실·삼성·대치·청담 해제 35일 만에 집값이 튀어 재지정했던 전례 탓에 국토부·서울시는 이달 결정 앞두고 초신중!", "color": "#d97706"},
                {"title": "매물 8.3만 건 & 지역 온도 차", "metric": "강남·마용성↓ vs 노원·성북 강보합", "desc": "아실 집계 서울 아파트 매물 8.3만 건 누적! 강남3구·마용성 고가지역 하락 vs 노원·성북은 디딤돌 등 정책대출에 방어!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "서울 매매 vs 전세 완전 탈동조화", "value": "매매 -0.01%(95주 만에 하락) / 전세 +0.09%(95주 연속↑)", "change": "한은 금리 3.25%·대출규제·8·3 세제개편(종부세·양도세)이 매수 심리를 꺾은 사이 전세 품귀는 오히려 심화!"},
            {"label": "12/31 서울 25개구 토허제 존폐 공방", "value": "국회 폐지 법안 발의 vs 서울시·국토부 신중론", "change": "서울 매물 약 8만 3,000건 누적(아실 기준) — 12월 중 발표될 정부·서울시 연장/해제 결정이 내년 상반기 최대 변수!"},
            {"label": "서울 내부 지역별 양극화", "value": "강남3구·마용성 하락 vs 노원·성북 강보합", "change": "고가 한강벨트 급매 조정 진행 중 vs 중저가 실수요·정책대출(디딤돌) 지역 하방 지지력 뚜렷!"}
        ],
        "facts": [
            "12월 둘째 주 서울 아파트 시장에서 **매매와 전세의 극명한 디커플링(탈동조화)**이 확인됐습니다(조선일보·뉴시스). 한국부동산원 기준 서울 아파트 매매가격은 2025년 2월 이후 94주 상승을 멈추고 **95주(2년 8개월) 만에 하락 전환(-0.01%)**한 반면, **서울 전셋값은 주간 +0.09% 오르며 95주 연속 상승** 행진을 이어갔습니다.",
            "서울 아파트 매물이 약 **8만 3,000건(아실 집계)**까지 쌓이고 강남 3구·마용성(마포·용산·성동) 고가 지역이 하락을 주도하는 가운데(노원·성북 등 강북 외곽은 정책대출 실수요로 강보합), 오는 **12월 31일 만료되는 서울 25개 자치구 전역 토지거래허가구역의 존폐**를 둘러싼 정면충돌이 벌어졌습니다.",
            "야당 고동진 국민의힘 의원 등이 **토지거래허가제의 법적 근거를 폐지하고 기존 구역을 자동 해제하는 '부동산 거래신고 등에 관한 법률' 개정안**을 발의하며 '2년 실거주 의무가 전세난을 가중시켰다'고 압박한 반면, 국토부와 서울시는 과거 **잠실·삼성·대치·청담 해제 35일 만에 집값이 급등해 재지정했던 트라우마** 때문에 12월 중 최종 결정을 앞두고 극도로 신중한 태도를 보이고 있습니다(머니투데이·매일경제)."
        ],
        "previousImplication": "반포124 자금봉쇄와 12/31 서울 토허제 결정을 내년 초 방향성 분기점으로 제시함 (12/09 이브닝).",
        "newCatalyst": "서울 매매 -0.01%(95주 만의 하락) vs 전세 +0.09%(95주 연속 상승) 완전 디커플링 확인 + 서울 매물 8.3만 건 누적 + 국회 토허제 폐지 법안 발의 vs 서울시 신중론 충돌.",
        "updatedImplication": "**전셋값 95주 연속 상승(+0.09%)과 매물 8.3만 건 누적**은 무주택 실수요자에게 매우 중요한 신호임! ① 전세 갱신·이사를 앞둔 실수요자는 토허제 연장 시 전세 매물 부족이 더 심화될 수 있으므로 선제적 계약 관리가 필요하며, ② 매수 대기자는 **이달 중 발표될 서울 토허제 연장/해제 결과와 강남·마용성 급매 조정폭**을 확인하고 2027년 1분기 선별 진입하는 것이 유리함!",
        "implicationHistory": [
            {"time": "12/10 08:00", "text": "🚨 서울 매매 95주 만에 하락(-0.01%) vs 전세 95주 연속 상승(+0.09%)! 매물 8.3만 건 속 토허제 폐지법 발의 전면전!"}
        ],
        "actionPoints": [
            "전세 만기 앞둔 실수요자: 서울 전세 95주 연속 상승·토허제 2년 실거주 변수 감안해 갱신권·보증보험·선제 물건 확보 점검",
            "매수 대기자: 이달 중 발표될 12/31 서울 전역 토허제 연장/해제 결정 직후 강남3구·마용성 8.3만 건 매물 중 급매 옥석 가리기"
        ],
        "sources": ["조선일보 / 뉴시스 / 매일경제 / 머니투데이 (12/10 서울 아파트 매매 95주 만에 -0.01% 하락 전환 vs 전세 +0.09% 95주 연속 상승 디커플링; 강남3구·마용성 하락 vs 노원·성북 강보합; 아실 매물 8.3만 건; 고동진 의원 토허제 폐지 개정안 발의 vs 국토부·서울시 35일 재급등 우려 신중론)"]
    },

    # ==========================================
    # 8. 미래기술 · AI 데이터센터 현장 자가발전 & 바이오/양자 (agenda_157)
    # ==========================================
    {
        "id": "agenda_157",
        "asOfDate": "2026-12-10",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "MAINTAINED",
        "deltaLabel": "⚡ [브로드컴 AI $260억 시대의 필연 병목 = 전력!] 미 주정부·전력사 '데이터센터 현장 자가발전(가스 터빈 + SMR 원전)' 인허가 격돌 & 미 국무부 AI 칩 수출 리스크 통제 · 바이오 자동화 로봇 가속!",
        "title": "[12/10 모닝·미래기술] AI 칩 폭주(브로드컴 +245%)가 키운 '전력 병목': 미국 현장 자가발전(가스+SMR) 인허가 격돌 & 바이오 자동화 로봇·PQC 보안 투자 가속",
        "subtitle": "전력망 증설 속도 한계에 데이터센터 부지 내 자체 발전(가스·SMR) 대안 부상… 변압기·가스터빈·우라늄·로봇 자동화 구조적 수혜 지속!",
        "chartImage": "assets/charts/agenda_157.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/10 미래기술 4대 구조적 수혜축 (AI 현장 자가발전 · 수출통제 · 바이오 로봇 · PQC)",
            "subtitle": "브로드컴의 분기 AI 칩 $260억 가이던스가 입증한 컴퓨팅 폭발은 결국 '현장 전력(가스+SMR)'과 '로봇·보안' 병목으로 직결!",
            "center_label": "AI 칩 폭주 ➔\n현장 전력·로봇·PQC 병목!",
            "badge_text": "POWER & ROBO-BIO",
            "nodes": [
                {"title": "데이터센터 '현장 자가발전' 붐", "metric": "로컬 가스발전 + SMR 원전", "desc": "미국 주정부·전력규제 당국이 전력망 병목을 뚫기 위해 데이터센터 부지 내 전용 가스발전·차세대 SMR 인허가 해법 격돌!", "color": "#059669"},
                {"title": "미 국무부 AI 칩 수출 통제 강화", "metric": "첨단 컴퓨팅 리스크 공시 압박", "desc": "미 국무부 등 외교·안보 라인이 첨단 AI 하드웨어 수출 리스크 관리와 동맹국 공급망 통제를 한층 촘촘히 강화!", "color": "#e11d48"},
                {"title": "바이오 × 로봇 자동화 랩 확산", "metric": "자율 실험실(Auto-Lab) 투자", "desc": "신약 발굴·분자 시뮬레이션 현장에서 휴머노이드·자동화 로봇 기반 'AI 자율 바이오 랩' 투자가 구조적 트렌드로 안착!", "color": "#7c3aed"},
                {"title": "양자내성암호(PQC) 인프라", "metric": "양자 위협 지평 단축 대응", "desc": "양자컴 오류보정 진전에 맞춰 정부·금융·클라우드의 PQC 암호 체계 전환 예산이 2027년 핵심 IT 지출로 굳어짐!", "color": "#0284c7"}
            ]
        },
        "keyMetrics": [
            {"label": "AI 인프라 차기 최대 병목", "value": "데이터센터 전용 현장 발전 (가스 터빈 + SMR)", "change": "브로드컴 AI 칩 $260억/분기 출하가 현실화되며 미 주정부 전력당국마다 '계통 외(Off-Grid) 현장 발전' 허용 논의 가속!"},
            {"label": "첨단 하드웨어 안보 통제", "value": "미 국무부 AI 칩 리스크 관리·수출 통제 지속", "change": "중국 우회 수출 차단 강화 ➔ 미국·한국·대만 동맹 공급망(TSMC·K-메모리·K-전력기기)의 전략적 프리미엄 심화!"},
            {"label": "미래기술 투자 포트폴리오 축", "value": "전력기기/가스터빈 · 우라늄(URA) · PQC 보안", "change": "변동성 큰 테마주보다 실적 가시성 높은 K-초고압 변압기·두산에너빌리티(가스터빈/SMR)·URA·글로벌 보안주(CIBR) 집중!"}
        ],
        "facts": [
            "간밤 브로드컴이 차기 분기 AI 칩 매출만 260억 달러를 예고하며 컴퓨팅 인프라 확장이 실물로 증명되자, 미국 각 주정부와 전력 규제 당국은 폭증하는 데이터센터 전력 수요를 감당하기 위해 **부지 내 전용 현장 발전(On-site localized gas generation)과 차세대 소형모듈원전(SMR)**을 결합하는 인허가 해법을 치열하게 논의 중입니다(GPB).",
            "동시에 **미 국무부 등 안보 당국은 첨단 AI 컴퓨팅·하드웨어 수출 리스크 공시 및 통제 기조**를 더욱 촘촘히 조이며 비동맹국 우회 접근을 차단하고 있습니다(Emergent).",
            "바이오·양자 영역에서는 신약 연구의 **자동화 로봇 실험실(Robotics in Biotech)** 도입과 함께 양자컴퓨팅 상용화 지평 단축에 대비한 **양자내성암호(PQC) 보안 프레임워크**로 글로벌 기관 자금이 꾸준히 유입되고 있습니다. AI 칩 다음의 확실한 병목인 **전력기기·가스터빈·우라늄 연료·글로벌 사이버보안**을 중장기 위성 코어로 가져가는 전략이 유효합니다."
        ],
        "previousImplication": "스타십 플로리다 확장과 GPU 실시간 양자 오류보정을 짚으며 우주·우라늄·PQC 보안 4대 축을 유지 권고함 (12/09 이브닝).",
        "newCatalyst": "브로드컴 AI +245% 확인과 맞물린 미국 주정부 데이터센터 현장 자가발전(가스+SMR) 논의 가속 + 미 국무부 AI 칩 수출 통제 강화 + 바이오 자동화 로봇·PQC 투자 확대.",
        "updatedImplication": "브로드컴의 분기 $260억 AI 칩은 그대로 **기가와트(GW)급 신규 전력 수요**로 직결됨! 당장 2027~2028년 가동 가능한 **가스터빈·초고압 변압기(K-전력기기·두산에너빌리티)**와 2030년형 **우라늄·SMR(URA·센트러스)**, 그리고 **PQC 사이버보안(CIBR)**을 AI 반도체 코어(TSMC·삼성·SK)의 완벽한 보완 축으로 유지할 것!",
        "implicationHistory": [
            {"time": "12/10 08:00", "text": "⚡ 브로드컴 AI $260억 시대의 전력 병목: 미 데이터센터 현장 자가발전(가스+SMR) 가속 & 바이오 로봇·PQC 보안 투자 확대!"}
        ],
        "actionPoints": [
            "AI 칩 증설 ➔ 전력 병목 직결: K-전력기기(초고압 변압기)·가스터빈/원전 주기기(두산에너빌리티)·우라늄(URA) 중장기 코어 유지",
            "미 국무부 AI 칩 수출 통제 강화: 탈중국 동맹 공급망(TSMC·삼성·SK) + 글로벌 PQC 보안(CIBR) 중심 정예화"
        ],
        "sources": ["GPB (US state utilities & regulators wrestling with dedicated on-site gas generation & SMRs for surging AI data-center power demand)", "Emergent / State Dept (Ongoing US diplomatic & export-control tightening on advanced AI computing hardware; automated robotic biotech labs & PQC scaling)"]
    }
]
