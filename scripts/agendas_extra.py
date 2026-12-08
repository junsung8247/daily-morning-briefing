# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 날짜 에디션 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 거시경제 · 금리 · 환율 (agenda_128 ~ 129)
    # ==========================================
    {
        "id": "agenda_128",
        "asOfDate": "2026-12-09",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 [뉴욕 3거래일 만의 일제 반등!] 나스닥 '{{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})' 24,000선 탈환 · S&P '{{LIVE:sp500}}({{LIVE:sp500_chg}})' · 다우 '{{LIVE:dow}}({{LIVE:dow_chg}})'! MS(+4%)·SW 저가매수 폭발 속 오늘 밤(한국 12/10 새벽) FOMC 케빈 워시 '+25bp & 2027 점도표' 최종 심판!",
        "title": "[12/09 모닝] 뉴욕 3대 지수 3거래일 만에 일제히 반등! 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) 24,000선 회복 · 오늘 밤 FOMC '+25bp & 2027 점도표' D-DAY",
        "subtitle": "마이크로소프트(+4%)·애플·팔란티어 SW 반등 vs 러셀2000(-0.32%)·SOX({{LIVE:sox_chg}}) 혼조… 미 10년물 {{LIVE:us10y}} 속 연준 2027 인상 횟수가 연말 판가름!",
        "chartImage": "assets/charts/agenda_128.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "nasdaq",
            "title": "나스닥 종합지수(^IXIC) 최근 10거래일 실시간 추이 ({{LIVE:nasdaq}})",
            "subtitle": "실시간 API 연동 차트 · 12/8 MS(+4%)·SW 저가매수 유입에 3거래일 만에 반등하며 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) 24,000선 탈환!",
            "labels": ["11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08"],
            "values": [23700.0, 23700.0, 24200.0, 24450.0, 24680.0, 24650.0, 24700.0, 24186.0, 23826.0, 24026.1],
            "unit": "pt",
            "color": "#059669",
            "benchmark_val": 24000.0,
            "benchmark_label": "심리적 회복선 24,000pt",
            "badge_text": "LIVE {{LIVE:nasdaq}}"
        },
        "keyMetrics": [
            {"label": "12/08 뉴욕 3대 지수 반등", "value": "나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) / S&P {{LIVE:sp500}}({{LIVE:sp500_chg}})", "change": "다우 {{LIVE:dow}}({{LIVE:dow_chg}}, +318p) 동반 상승! 단, 소형주 러셀2000(-0.32% · 2,716.49)과 SOX({{LIVE:sox_chg}})는 소폭 약세"},
            {"label": "오늘 밤 FOMC 결정 (한국 12/10 새벽)", "value": "+25bp 인상(4.00~4.25%) 유력 · 10년물 {{LIVE:us10y}}", "change": "케빈 워시 의장 체제 올해 2번째 인상(9월 이어) 기정사실 — 11월 NFP(-6천)보다 4.0% 저실업·끈적한 근원 PCE 억제 우선!"},
            {"label": "진짜 승부처: 2027 점도표(SEP)", "value": "2027년 추가 인상 '1회 vs 2회'", "change": "+25bp 자체는 선반영 완료! 워시 의장 기자회견과 점도표가 '1회 이하/속도조절' 시사 시 채권·기술주 동반 산타랠리 촉발!"}
        ],
        "facts": [
            "12월 8일(현지시간) 뉴욕 증시는 이틀 연속 투매를 딛고 **3거래일 만에 일제히 반등 마감**했습니다(Nasdaq·KARE11·연합뉴스). **나스닥 종합지수가 {{LIVE:nasdaq_chg}}(+200.07p) 오른 {{LIVE:nasdaq}}**로 24,000선을 단숨에 회복했고, **S&P 500은 {{LIVE:sp500_chg}}(+34.54p) 상승한 {{LIVE:sp500}}**, **다우존스는 {{LIVE:dow_chg}}(+318.19p) 뛴 {{LIVE:dow}}**에 마감했습니다. 반면 중소형주 러셀2000(-0.32%)과 필라델피아 반도체({{LIVE:sox_chg}})는 약보합에 머물렀습니다.",
            "이날 반등은 **마이크로소프트(MSFT 약 +4%)가 미 의회에 AI 안전 입법 프레임워크를 제안**하며 규제 불확실성을 걷어낸 데 힘입어 애플·팔란티어 등 소프트웨어·보안·산업재·통신미디어(차터·컴캐스트)로 저가 매수세가 확산된 결과입니다. 미 10년물 국채금리는 **{{LIVE:us10y}}** 선에서 차분히 대기했습니다.",
            "이제 오늘 밤(미국 12/9, 한국 12/10 새벽 04:00) **케빈 워시(Kevin Warsh) 연준 의장 체제의 2026년 마지막 FOMC** 결과가 발표됩니다(KPMG·Saxo·Morningstar). 시장은 11월 비농업고용(-6,000명) 부진에도 실업률 4.0%와 끈적한 근원 PCE 물가를 이유로 **+25bp 인상(4.00~4.25%, 올해 2번째 인상)**을 이미 반영했으며, 진짜 핵심은 **수정 경제전망(SEP) 2027년 점도표가 추가 인상을 1회로 제한할지, 2회 이상 매파 신호를 줄지**입니다."
        ],
        "previousImplication": "전일 FOMC Day 1 개막과 미국 선물 반등을 짚으며 오늘 밤 최종 발표 전 현금 20~25% 사수를 권고함 (12/08 이브닝).",
        "newCatalyst": "12/08 뉴욕 3대 지수 3거래일 만의 반등(나스닥 +0.84% 24,000 회복 · MS +4%) 및 오늘 밤 FOMC +25bp·2027 점도표 D-DAY 도래.",
        "updatedImplication": "시장 공포의 정점이 지나며 소프트웨어·대형주 중심 반등이 시작됐으나, **한국시간 내일(12/10) 새벽 04:00 FOMC 2027 점도표 + 브로드컴 실적 + 엔비디아 10-Q 마감**이라는 최종 3중 심판대가 정확히 20시간 남았음! 오늘 추격 풀베팅 대신 **현금 20~25%와 연 5% 미국채 바벨을 마지막 하루 더 유지**한 뒤 내일(12/10) 확인 매집으로 승부할 것!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "🟢 뉴욕 3대 지수 3거래일 만에 반등(나스닥 +0.84%)! 오늘 밤(한국 12/10 새벽) FOMC 2027 점도표 최종 결전 D-DAY!"}
        ],
        "actionPoints": [
            "오늘 밤(한국 12/10 새벽 04:00) FOMC +25bp 인상 자체보다 '2027년 점도표 추가 인상 횟수(1회 vs 2회)'와 워시 의장 톤에 집중",
            "레버리지 0%·현금 20~25% 마지막 20시간 유지 후 내일(12/10) FOMC·브로드컴 결과 확인 뒤 핵심 코어 분할 투입"
        ],
        "sources": ["Yahoo Finance 실시간 ^IXIC ({{LIVE:nasdaq}}) / ^GSPC ({{LIVE:sp500}}) / ^DJI ({{LIVE:dow}}) / ^TNX ({{LIVE:us10y}})", "Nasdaq / KARE11 / KPMG / Morningstar / 연합뉴스 (Dec 8 Wall Street rebounds: S&P +0.48% to 7,257.08, Nasdaq +0.84% to 24,026.10, Dow +0.63% to 50,738.80; Dec 9 FOMC expected +25bp to 4.00-4.25% under Chair Kevin Warsh, eyes on 2027 Dot Plot)"]
    },
    {
        "id": "agenda_129",
        "asOfDate": "2026-12-09",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "NEW",
        "deltaLabel": "🔥 [한국 10월 경상수지 '503.6억 달러' 역대 2위 흑자!] 9월(614.6억) 이어 2개월 연속 500억 달러 돌파 · 42개월 연속 흑자 ➔ 사상 첫 '연간 5,000억 달러 흑자' 청신호 & 원/달러 '{{LIVE:usdkrw}}' 1,310원대 지지!",
        "title": "[12/09 모닝·거시] 한국 10월 경상수지 '503.6억 달러' 역대 2위(42개월 연속 흑자!): 사상 첫 연간 5,000억 달러 돌파 청신호 & 원/달러 {{LIVE:usdkrw}} 구조적 방어",
        "subtitle": "1~10월 누적 3,910억 달러 돌파(AI 반도체·IT 수출 폭발) — 외인 증시 매도·FOMC 강달러 속에서도 원화 하방 탄탄히 받쳐주는 국가 펀더멘털!",
        "chartImage": "assets/charts/agenda_129.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "usdkrw",
            "title": "원/달러 환율(USD/KRW) 최근 10거래일 실시간 추이 ({{LIVE:usdkrw}})",
            "subtitle": "실시간 API 연동 차트 · 10월 경상수지 503.6억 달러 역대급 흑자 속 FOMC D-DAY 원/달러 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}}) 1,310원대 안정!",
            "labels": ["11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/08", "12/09AM"],
            "values": [1338.0, 1335.0, 1331.0, 1327.0, 1325.0, 1322.0, 1318.0, 1316.0, 1320.2, 1318.0],
            "unit": "원",
            "color": "#059669",
            "benchmark_val": 1330.0,
            "benchmark_label": "상단 경계선 1,330원",
            "badge_text": "LIVE {{LIVE:usdkrw}}"
        },
        "keyMetrics": [
            {"label": "10월 한국 경상수지 (한은 발표)", "value": "503억 6,000만 달러 흑자 (역대 2위!)", "change": "9월 사상 최대(614.6억 달러)에 이어 두 달 연속 500억 달러 돌파 · 42개월 연속 흑자 행진!"},
            {"label": "연간 5,000억 달러 신기록 가시화", "value": "1~10월 누적 3,910억 달러 돌파", "change": "AI 반도체·컴퓨터 주변기기 IT 수출 폭발 — 한국은행, 사상 첫 연간 경상수지 흑자 5,000억 달러 돌파 전망!"},
            {"label": "원/달러 · 달러인덱스 실시간", "value": "원/달러 {{LIVE:usdkrw}} / DXY {{LIVE:dxy}}", "change": "외국인 증시 1조 순매도·FOMC 경계에도 수출 네고 물량이 1,310~1,330원 박스 하단을 구조적으로 지지!"}
        ],
        "facts": [
            "한국은행이 12월 8일 발표한 **2026년 10월 국제수지(잠정)**에 따르면 한국 경상수지는 **503억 6,000만 달러 흑자**를 기록했습니다(서울경제·동아일보·한국일보). 사상 최대치를 쓴 9월(614억 6,000만 달러)에 이어 **역대 2위 규모이자 2개월 연속 500억 달러 돌파, 42개월 연속 흑자 행진**입니다.",
            "폭발적 흑자의 일등공신은 단연 **글로벌 AI 인프라 투자 붐에 따른 K-반도체(HBM·DDR5) 및 컴퓨터 주변기기 등 IT 품목 수출 급증**입니다. 1~10월 누적 흑자가 이미 **3,910억 달러**를 돌파함에 따라 한국은행은 연말 수출 집중 효과를 감안할 때 **대한민국 역사상 최초의 연간 경상수지 흑자 5,000억 달러 달성**이 무난할 것으로 전망했습니다.",
            "이처럼 압도적인 달러 유입(수출 기업 네고 물량) 덕분에 외국인의 3거래일 연속 국내 증시 순매도와 FOMC 경계감(DXY {{LIVE:dxy}}) 속에서도 **실시간 원/달러 환율은 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})**로 1,310원대 후반에서 견조하게 제어되고 있습니다. 1,310~1,320원대는 여전히 **미국 초우량주(TSMC·구글) 및 연 5% 미국채** 분할 환전에 매우 유리한 구간입니다."
        ],
        "previousImplication": "외국인 매도와 FOMC 경계로 1,320원대로 소폭 반등한 환율을 1,320원대 분할 환전 구간으로 평가함 (12/08 이브닝).",
        "newCatalyst": "12/08 한국은행 10월 경상수지 503.6억 달러(역대 2위 · 1~10월 누적 3,910억) 발표 및 사상 첫 연간 5,000억 달러 흑자 전망.",
        "updatedImplication": "한국의 **연간 5,000억 달러 경상수지 흑자(월 500~600억 달러 달러 유입)**는 일시적 환율 급등을 눌러주는 막강한 구조적 방파제이자, 동시에 **삼성(1Q×4 {{LIVE:samsung_per1qx4}})·SK하이닉스(4Q {{LIVE:skhynix_per4q}})의 AI 반도체 실물 현금창출력**을 국가 통계로 확증한 근거임! FOMC로 환율이 일시 1,325~1,330원 튈 때보다 **지금 1,310원대 후반**에서 미국 우량 자산 분할 환전을 병행할 것!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "🔥 한국 10월 경상수지 503.6억 달러 역대 2위 · 연간 5,000억 달러 흑자 청신호! 원/달러 {{LIVE:usdkrw}} 구조적 안정!"}
        ],
        "actionPoints": [
            "1,310원대 후반({{LIVE:usdkrw}}) 유리한 환율 구간 활용 — 내일(12/10) FOMC 통과 후 미국 우량주(TSMC·구글)·연 5% 미국채 분할 환전 준비",
            "국가 경상수지 5,000억 달러 흑자의 본체인 K-반도체(삼성·SK하이닉스) 실물 현금흐름 펀더멘털 신뢰 유지"
        ],
        "sources": ["Yahoo Finance 실시간 KRW=X ({{LIVE:usdkrw}}) / DX-Y.NYB ({{LIVE:dxy}})", "한국은행 / 서울경제 / 동아일보 / 한국일보 (12/08 발표 2026년 10월 경상수지 503.6억 달러 흑자·역대 2위·42개월 연속 흑자, 1~10월 누적 3,910억 달러 돌파로 사상 첫 연간 5,000억 달러 흑자 전망)"]
    },

    # ==========================================
    # 2. 반도체 · AI 빅테크 (agenda_130 ~ 132)
    # ==========================================
    {
        "id": "agenda_130",
        "asOfDate": "2026-12-09",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "NEW",
        "deltaLabel": "🟢 [MS 주가 +4% 급등 촉매!] 브래드 스미스 MS 사장 'AI 안전 백서(AI Safety Can't Wait)' 공개 & 2027 상반기 프런티어 AI 사전정부심사 입법 촉구 ➔ SW·보안·앤트로픽({{LIVE:anthropic_chg}}) 동반 반등!",
        "title": "[12/09 모닝·AI] 마이크로소프트(+4%) 의회에 'AI 안전 입법 프레임워크' 전격 제안! 2027 상반기 프런티어 AI 사전정부심사 추진 ➔ SW·보안주 반등 폭발",
        "subtitle": "암호 해독 AI 법적 금지·사고 보고 의무화·클라우드 KYC 강화(오픈웨이트는 면제)… 규제 불확실성 해소 기대에 MS·팔란티어·앤트로픽({{LIVE:anthropic_chg}}) 반등!",
        "chartImage": "assets/charts/agenda_130.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/08 MS 'AI Safety Can't Wait' 백서 4대 핵심 조항 & 빅테크 수혜 지형",
            "subtitle": "무규제 공포 대신 '예측 가능한 연방 AI 안전법' 제정을 선제 제안하자 월가가 규제 리스크 해소로 환호(MSFT +4%)!",
            "center_label": "MS 'AI 안전 입법' 제안\nMSFT +4% · 나스닥 반등!",
            "badge_text": "AI SAFETY BILL 2027",
            "nodes": [
                {"title": "프런티어 AI 사전 정부심사", "metric": "2027 상반기 초당적 입법 촉구", "desc": "초거대 프런티어 모델 출시 전 정부 안전 평가를 의무화하고 위험 시 배포 지연·중단 권한 부여(오픈웨이트·비프런티어는 면제)!", "color": "#0284c7"},
                {"title": "암호 해독 AI 금지 & 클라우드 KYC", "metric": "보안·사고 보고 법적 의무화", "desc": "암호 체계 파괴 등 고위험 기능 법적 차단, 중대 AI 사고 의무 보고, 대형 클라우드 고객확인(KYC) 강화로 사이버 공포 진화!", "color": "#059669"},
                {"title": "빅테크 SW·보안주 동반 랠리", "metric": "MSFT +4% · 애플 · 팔란티어↑", "desc": "반도체(SOX -0.65%)가 주춤한 사이 MS·팔란티어·보안주에 강한 저가 매수 유입 — AI 안전 표준 선점 기업의 해자 강화!", "color": "#7c3aed"},
                {"title": "앤트로픽 즉각 반등(+0.97%)", "metric": "ANT {{LIVE:anthropic}} ({{LIVE:anthropic_chg}})", "desc": "전일 -8.2% 급락했던 '안전 AI 대표주' 앤트로픽도 +0.97% 반등 — 단 적자 밸류(4Q {{LIVE:anthropic_per4q}}) 추격 금지 원칙은 불변!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "MS 백서 핵심 제안 (12/08)", "value": "'AI Safety Can't Wait' (2027 상반기 입법)", "change": "브래드 스미스 MS 사장·부의장 발표 — 프런티어 AI 출시 전 정부 평가·암호해독 기능 금지·클라우드 KYC 의무화"},
            {"label": "뉴욕 빅테크 SW 즉각 반응", "value": "MS 약 +4% 급등 · 팔란티어·애플 반등", "change": "예측 불가능한 주(州)별 규제 난립 대신 연방 차원 명확한 규칙 제정 기대감에 소프트웨어·보안 섹터 강력 반등!"},
            {"label": "앤트로픽 & 구글 실시간 대비", "value": "ANT {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) / 구글 {{LIVE:google}}({{LIVE:google_chg}})", "change": "앤트로픽은 전일 -8.2% 뒤 반등했으나 여전히 적자(4Q {{LIVE:anthropic_per4q}}) — 흑자 초저평가 구글(4Q {{LIVE:google_per4q}}) 우위 불변!"}
        ],
        "facts": [
            "12월 8일(현지시간) **브래드 스미스(Brad Smith) 마이크로소프트 사장 겸 부의장**이 **'AI 안전은 기다릴 수 없다(AI Safety Can't Wait)'** 백서를 공개하며, 미국 의회에 **2027년 상반기 중 초당적 포괄 AI 안전법 통과**를 공식 촉구했습니다(Microsoft·Unite.AI·CNN).",
            "MS가 제안한 프레임워크의 핵심은 ① **암호 체계 파괴 등 고위험 AI 역량의 법적 제한**, ② **중대 AI 보안 사고 보고 의무화**, ③ **초거대 '프런티어급' 모델의 출시 전 정부 사전 평가 및 위험 시 배포 보류 권한**, ④ **대형 클라우드 컴퓨팅 고객확인(KYC) 강화**이며, 혁신 위축을 막기 위해 **오픈웨이트(Open-weight)·비프런티어 모델은 규제 대상에서 면제**하도록 설계했습니다.",
            "월가는 이 제안을 '무규제·사이버 보안 공포'에서 '대형 플랫폼에 유리한 예측 가능한 연방 규제 장벽(해자)'으로 해석하며 열광했습니다. **마이크로소프트 주가가 약 4% 급등**하며 나스닥 24,000선 탈환을 이끌었고, **팔란티어·애플 및 전일 -8.2% 급락했던 앤트로픽({{LIVE:anthropic}}, {{LIVE:anthropic_chg}})**도 동반 반등했습니다. 규제 준수 비용을 감당할 수 있는 **초대형 빅테크 클라우드(MS·구글)와 사이버보안 1등주**의 진입장벽이 오히려 더 높아지는 국면입니다."
        ],
        "previousImplication": "클로드 장애 및 AI 속도조절 논란으로 앤트로픽 -8.2% 급락 시 흑자 빅테크(구글·MS) 중심 방어를 권고함 (12/08 모닝).",
        "newCatalyst": "12/08 MS 브래드 스미스 'AI Safety Can't Wait' 백서 공개(2027 상반기 프런티어 AI 사전정부심사 입법 촉구) ➔ MS +4% · SW·보안주 반등.",
        "updatedImplication": "프런티어 AI 사전정부심사·클라우드 KYC 법제화는 중소 AI 스타트업의 진입장벽을 높이는 반면 **자체 클라우드·보안·자본력을 갖춘 빅테크(MS·구글 4Q {{LIVE:google_per4q}})와 보안 대장주(팔란티어·팔로알토·크라우드스트라이크)**의 독과점 해자를 강화함! 반도체(SOX) 변동성이 큰 날 포트폴리오 균형을 잡아줄 **빅테크 SW·보안 축**의 가치를 재확인함.",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "🟢 MS 'AI Safety Can't Wait' 백서·2027 AI 안전입법 촉구에 MS +4% 급등 · 팔란티어·앤트로픽({{LIVE:anthropic_chg}}) 동반 반등!"}
        ],
        "actionPoints": [
            "AI 안전·암호해독 규제 논의 확산은 '대형 흑자 플랫폼(MS · 구글 4Q {{LIVE:google_per4q}}) + 사이버보안 1등주'에 구조적 해자 강화 호재",
            "앤트로픽({{LIVE:anthropic}}, {{LIVE:anthropic_chg}}) 반등에도 여전히 적자(4Q {{LIVE:anthropic_per4q}}) 상태 — 추격 매수 배제 원칙 유지"
        ],
        "sources": ["Yahoo Finance 실시간 ANT ({{LIVE:anthropic}}) / GOOGL ({{LIVE:google}})", "Microsoft / Unite.AI / CNN / PrimeXBT (Dec 8 Brad Smith publishes 'AI Safety Can't Wait' calling on Congress for H1 2027 bipartisan AI safety law with pre-release frontier evaluations, encryption-breaking bans, cloud KYC & open-weight exemptions; MSFT jumps ~4%)"]
    },
    {
        "id": "agenda_131",
        "asOfDate": "2026-12-09",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 [오늘 밤 AI 반도체 운명의 날!] 나스닥 +0.84% 반등에도 SOX '{{LIVE:sox}}({{LIVE:sox_chg}})' 나홀로 하락! 오늘(12/9) 엔비디아 10-Q 5일 연장 최종 마감 & 장마감 후 브로드컴(AVGO) Q4 실적 동시 격돌!",
        "title": "[12/09 모닝·D-DAY] 오늘 밤 '엔비디아 10-Q 최종 마감 + 브로드컴(AVGO) 실적' 동시 심판! SOX {{LIVE:sox}}({{LIVE:sox_chg}}) 나홀로 약세 · NVDA 1Q×4 {{LIVE:nvda_per1qx4}}배(12배 붕괴!)",
        "subtitle": "NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}})·AMD({{LIVE:amd_chg}})·TSM({{LIVE:tsm_chg}})·구글({{LIVE:google_chg}}) 경계 하락… 브로드컴 AI 가이던스·10-Q 통과 시 반도체 대반격!",
        "chartImage": "assets/charts/agenda_131.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "nvda",
            "title": "엔비디아(NVDA) 최근 10거래일 실시간 추이 ({{LIVE:nvda}})",
            "subtitle": "실시간 API 연동 차트 · 12/9 10-Q 최종 마감 앞두고 {{LIVE:nvda}}({{LIVE:nvda_chg}}) 1Q×4 PER {{LIVE:nvda_per1qx4}}배(12배 하회) 진입!",
            "labels": ["11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08"],
            "values": [149.0, 149.0, 152.5, 154.0, 156.0, 153.5, 150.2, 138.8, 130.9, 129.9],
            "unit": "$",
            "color": "#e11d48",
            "benchmark_val": 130.0,
            "benchmark_label": "핵심 분기선 $130",
            "badge_text": "LIVE {{LIVE:nvda}}"
        },
        "keyMetrics": [
            {"label": "SOX 나홀로 약세 & 빅칩 밸류", "value": "SOX {{LIVE:sox}}({{LIVE:sox_chg}}) / NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}})", "change": "NVDA 4Q {{LIVE:nvda_per4q}}배 · 1Q×4 {{LIVE:nvda_per1qx4}}배(12배 붕괴!) / AMD {{LIVE:amd}}({{LIVE:amd_chg}} · 4Q {{LIVE:amd_per4q}}배)"},
            {"label": "오늘(12/9) 엔비디아 10-Q 최종 마감", "value": "5일 연장 유예기간 만료(12/4 ➔ 12/9)", "change": "이사회 독립조사·내부통제 중대 취약점·직원 이탈방지 긴급 주식보상 파장 속 정상 제출·재무제표 이상 없음 확인 여부가 관건!"},
            {"label": "오늘(12/9) 장마감 후 브로드컴 실적", "value": "브로드컴(AVGO) FY26 Q4 실적 발표", "change": "구글·메타·오픈AI·앤트로픽 맞춤 AI 칩(XPU) 수요 & 2027 AI 매출 가이던스가 'AI 피크론'을 종식할 최종 심판대!"}
        ],
        "facts": [
            "12월 8일(현지시간) 나스닥(+0.84%)과 S&P 500(+0.48%)이 반등한 와중에도 **필라델피아 반도체(SOX) 지수는 {{LIVE:sox_chg}} 내린 {{LIVE:sox}}**로 나홀로 약세를 보였습니다. **엔비디아({{LIVE:nvda}}, {{LIVE:nvda_chg}})**가 $130선을 내주며 **최근 1분기×4 PER {{LIVE:nvda_per1qx4}}배(12배 하회!)**까지 밀렸고, **AMD({{LIVE:amd}}, {{LIVE:amd_chg}})**·**TSMC({{LIVE:tsm}}, {{LIVE:tsm_chg}})**·**구글({{LIVE:google}}, {{LIVE:google_chg}})**도 동반 숨고르기를 보였습니다.",
            "반도체 투심을 짓누른 두 개의 핵심 시한폭탄이 **바로 오늘 밤(미국 12월 9일)** 동시에 터집니다. 첫째, **엔비디아의 회계연도 2027년 3분기 Form 10-Q 제출 5일 연장 최종 마감일(12월 9일)**입니다(Nasdaq·Moomoo·TIKR). 이사회 독립 조사(임원 행위·대만향 출하 수출통제 준수 여부)와 내부 재무보고 통제 취약점 공시, 핵심 인력 이탈 방지를 위한 긴급 주식보상 이슈가 겹친 상태에서 오늘 기한 내 제출과 '실제 재무제표 수치 왜곡 없음' 확정이 분수령입니다.",
            "둘째, 같은 날 장 마감 후(한국 12/10 아침) **브로드컴(AVGO)이 회계연도 2026년 4분기 및 연간 실적**을 발표합니다(Broadcom·FinanceFeeds). 구글·앤트로픽·메타 등의 맞춤형 AI 가속기(XPU) 주문과 2027년 AI 매출 가이던스가 시장 기대를 충족하면 지난 2주간 반도체를 짓누른 'AI 피크론'이 일시에 해소될 수 있습니다."
        ],
        "previousImplication": "엔비디아 10-Q 마감(12/9)과 브로드컴 실적 확인 전까지 개별 추격을 자제하고 TSMC·구글·K-메모리 분할 대기를 권고함 (12/08).",
        "newCatalyst": "12/08 SOX 나홀로 -0.65% 약세(NVDA $129.86 · 1Q×4 11.99배) + 오늘 밤(12/9) 엔비디아 10-Q 연장 최종 마감 & 브로드컴 Q4 실적 동시 도래.",
        "updatedImplication": "엔비디아 **1Q×4 PER {{LIVE:nvda_per1qx4}}배(12배 붕괴)**·구글 **4Q {{LIVE:google_per4q}}배**·TSMC **1Q×4 {{LIVE:tsm_per1qx4}}배**는 역사적 헐값 구간에 진입했으나, 오늘 밤 **엔비디아 10-Q 정상 제출 여부(미제출 시 나스닥 규정 위반 추가 충격!)와 브로드컴 AI 가이던스**라는 이진 이벤트가 코앞임! 발표 전 도박성 매수를 참고 **내일(12/10) 확인 직후 불확실성 해소 랠리(또는 최종 투매)에서 3회 분할 매집**하는 것이 정석!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "🚨 SOX {{LIVE:sox}}({{LIVE:sox_chg}}) 나홀로 약세(NVDA 1Q×4 {{LIVE:nvda_per1qx4}}배)! 오늘 밤 NVDA 10-Q 마감 & 브로드컴 실적 최종 심판!"}
        ],
        "actionPoints": [
            "오늘 밤(12/9 미 장마감 후 / 한국 12/10 아침) ①엔비디아 10-Q 기한 내 정상 제출 여부 ②브로드컴 2027 AI 매출 가이던스 두 가지 즉각 체크",
            "확인 전 도박성 풀베팅 금지 — 10-Q 이상 없음 & 브로드컴 호실적 확인 시 내일(12/10) TSMC(1Q×4 {{LIVE:tsm_per1qx4}})·구글(4Q {{LIVE:google_per4q}})·K-메모리 분할 집행"
        ],
        "sources": ["Yahoo Finance 실시간 ^SOX ({{LIVE:sox}}) / NVDA ({{LIVE:nvda}}) / AMD ({{LIVE:amd}}) / GOOGL ({{LIVE:google}})", "Nasdaq / Moomoo / TIKR / Broadcom / FinanceFeeds (Dec 9 Nvidia Form 10-Q 5-day grace period deadline amid internal control review & retention grants; Broadcom FY26 Q4 earnings after close on Dec 9)"]
    },
    {
        "id": "agenda_132",
        "asOfDate": "2026-12-09",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 [TSMC 독점력의 결정적 증거!] 애리조나 5공장 착공서 웨이저자 회장 '더 이상 줄 웨이퍼가 없다!' 직격 — AMD 리사 수·브로드컴 혹 탄 공개 읍소 & TSMC 1Q×4 PER '{{LIVE:tsm_per1qx4}}배' 초저평가!",
        "title": "[12/09 모닝·파운드리] TSMC 애리조나 5공장서 웨이저자 회장 '줄 웨이퍼 없다!' 폭탄 발언: 리사 수·혹 탄 공개 읍소 속 TSMC 1Q×4 PER {{LIVE:tsm_per1qx4}}배 황금 타점",
        "subtitle": "엔비디아 ➔ 브로드컴·AMD·구글로 AI 칩 주도권이 분산('탈엔비디아')되어도 결국 전량 TSMC 웨이퍼 쟁탈전… 유일무이 통행세 독점자!",
        "chartImage": "assets/charts/agenda_132.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "tsm",
            "title": "TSMC(TSM) 최근 10거래일 실시간 추이 ({{LIVE:tsm}})",
            "subtitle": "실시간 API 연동 차트 · 고객사들의 웨이퍼 쟁탈전 폭발 속 TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}) 1Q×4 PER {{LIVE:tsm_per1qx4}}배(18배대) 진입!",
            "labels": ["11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08"],
            "values": [356.0, 356.0, 365.0, 370.0, 376.0, 378.0, 374.0, 358.4, 340.8, 337.6],
            "unit": "$",
            "color": "#0284c7",
            "benchmark_val": 340.0,
            "benchmark_label": "1Q×4 19배 매집선 $340",
            "badge_text": "LIVE {{LIVE:tsm}}"
        },
        "keyMetrics": [
            {"label": "TSMC 애리조나 5공장 착공 발언", "value": "웨이저자 회장 '더 줄 웨이퍼 없다!'", "change": "피닉스 5공장 착공식 현장에서 AMD 리사 수 CEO·브로드컴 혹 탄 CEO가 첨단 웨이퍼 추가 배정을 공개 읍소!"},
            {"label": "탈엔비디아 수혜 = 전부 TSMC!", "value": "브로드컴 TSMC 톱3 고객 도약", "change": "구글·메타·오픈AI·앤트로픽의 맞춤형 AI 칩(ASIC)이 늘수록 TSMC 선단공정 가동률·단가 협상력 극대화!"},
            {"label": "TSMC 실시간 초저평가 PER", "value": "{{LIVE:tsm}}({{LIVE:tsm_chg}}) · 1Q×4 {{LIVE:tsm_per1qx4}}배", "change": "최근 4분기 PER {{LIVE:tsm_per4q}}배 / 최근 1분기×4 PER {{LIVE:tsm_per1qx4}}배 — 웨이퍼 매진 독점 기업이 18배대!"}
        ],
        "facts": [
            "미국 애리조나 피닉스에서 열린 **TSMC 제5공장 착공식**에서 AI 반도체 시장의 '진짜 공급 병목'이 적나라하게 드러났습니다(조선일보·24/7 Wall St). **웨이저자(C.C. Wei) TSMC 회장은 고객사들을 향해 '더 이상 내어줄 웨이퍼가 없다(There are no more wafers to give out)'고 직격**했습니다.",
            "현장에 참석한 **AMD 리사 수(Lisa Su) CEO와 브로드컴 혹 탄(Hock Tan) CEO는 공개적으로 TSMC에 첨단 웨이퍼 추가 배정을 읍소**하는 진풍경을 연출했습니다. 특히 **브로드컴**은 구글·메타·오픈AI·앤트로픽용 맞춤형 AI 가속기(XPU) 주문이 폭주하면서 이미 **TSMC의 톱3 고객사**로 뛰어올랐습니다.",
            "엔비디아의 거버넌스 논란으로 빅테크들의 **'탈(脫)엔비디아' 자체 칩·ASIC 다변화**가 가속되고 있지만, 그 모든 대안 칩 역시 결국 **TSMC 첨단 파운드리와 K-메모리(HBM)** 없이는 단 1개도 만들 수 없습니다. 주가가 FOMC·SOX 동반 조정으로 **{{LIVE:tsm}}({{LIVE:tsm_chg}} · 1Q×4 PER {{LIVE:tsm_per1qx4}}배)**까지 내려온 지금은 'AI 피크론'이 아니라 '공급 부족 독점자'를 18배대에 줍는 황금 구간입니다."
        ],
        "previousImplication": "TSMC 1Q×4 PER 20배 하회 구간을 최우선 분할 매집 타점으로 제시함 (12/08 모닝).",
        "newCatalyst": "TSMC 애리조나 5공장 착공식서 웨이저자 회장 '줄 웨이퍼 없다' 발언 + 리사 수·혹 탄 공개 웨이퍼 읍소 확인 & 주가 $337.64(1Q×4 18.91배) 추가 할인.",
        "updatedImplication": "월가 일각의 'AI 수요 피크' 우려와 정반대로, 현장의 TSMC 웨이퍼는 **AMD·브로드컴 CEO가 공개 읍소할 정도로 완전 매진 상태**임! 엔비디아 10-Q 거버넌스 리스크나 GPU vs ASIC 점유율 싸움에서 완전히 자유로운 **TSMC(1Q×4 {{LIVE:tsm_per1qx4}}배)**를 내일(12/10) FOMC·브로드컴 통과 직후 최우선 매집 1순위로 고정할 것!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "🟢 TSMC 웨이저자 '줄 웨이퍼 없다!' + 리사 수·혹 탄 공개 읍소 확인 ➔ TSMC 1Q×4 {{LIVE:tsm_per1qx4}}배 최우선 매집 확신 강화!"}
        ],
        "actionPoints": [
            "GPU(엔비디아·AMD) vs ASIC(브로드컴·구글) 승패에 무관하게 독점 통행세를 걷는 TSMC({{LIVE:tsm}}, 1Q×4 {{LIVE:tsm_per1qx4}}배) 1순위 매집",
            "원/달러 {{LIVE:usdkrw}} 환율 우위 결합 — 내일(12/10) FOMC·브로드컴 확인 직후 3회 분할 매집 실행"
        ],
        "sources": ["Yahoo Finance 실시간 TSM ({{LIVE:tsm}}, 4Q {{LIVE:tsm_per4q}}, 1Q×4 {{LIVE:tsm_per1qx4}})", "조선일보 / 24/7 Wall St / BigGo (TSMC Phoenix 5th fab groundbreaking: CEO C.C. Wei tells customers 'no more wafers to give out' as AMD's Lisa Su & Broadcom's Hock Tan publicly lobby for wafer allocations; Broadcom rises into TSMC top-3 customers)"]
    },

    # ==========================================
    # 3. 미래기술 · 우주 · 로봇 · 원전 · 양자 (agenda_133 ~ 134)
    # ==========================================
    {
        "id": "agenda_133",
        "asOfDate": "2026-12-09",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "NEW",
        "deltaLabel": "🚀 [합병 결렬 뒤 독자 질주!] 스페이스X '스타십 Ship 43' 6엔진 정적연소 성공(16차 비행 초읽기) & 미 우주군 SDN 연내 가동 vs 테슬라 'FSD v15 · $29,990 로보택시 · 옵티머스' 독자 수익화 반격!",
        "title": "[12/09 모닝·우주/로봇] 스페이스X '스타십 16차 비행' 정적연소 완료 & 미 우주군 SDN 연내 가동 vs 테슬라 'FSD v15 · $29,990 로보택시 · 옵티머스' 독자 반격",
        "subtitle": "합병 무산 충격 털어낸 양사의 각자도생 전략 본격화… 우주 국방·통신 인프라 실전 가동 & 자율주행·휴머노이드 상용화 타임라인 공개!",
        "chartImage": "assets/charts/agenda_133.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/09 합병 결렬 이후 스페이스X & 테슬라 독자 실행 4대 마일스톤",
            "subtitle": "스페이스X는 스타십 16차 비행·미 우주군 SDN으로 국방우주 독점, 테슬라는 FSD v15·로보택시·옵티머스로 독자 수익화 승부!",
            "center_label": "스페이스X × 테슬라\n결렬 뒤 '독자 질주'!",
            "badge_text": "STARSHIP 16 & FSD v15",
            "nodes": [
                {"title": "스타십 Ship 43 정적연소 완료", "metric": "6엔진 풀듀레이션 ➔ 16차 비행", "desc": "스페이스X가 텍사스 매시 시험장서 상단 Ship 43의 6개 랩터 엔진 정적연소를 완수하며 스타십 16차 시험비행 카운트다운 돌입!", "color": "#0284c7"},
                {"title": "미 우주군 'SDN' 연내 실전 가동", "metric": "그윈 샷웰 COO 공식 발표", "desc": "그윈 샷웰 스페이스X 사장이 미 우주군 '우주데이터네트워크(SDN)' 군집위성이 2026년 말 완전 실전 가동 궤도에 오른다고 발표!", "color": "#059669"},
                {"title": "테슬라 FSD v15 & $29,990 로보택시", "metric": "월 $299 구독 · 구형차 Grok 확장", "desc": "테슬라는 안전 성능 대폭 강화된 FSD v15·인텔 칩 구형 모델3/Y Grok 탑재를 공개하고 $29,990 로보택시 독자 수익화에 올인!", "color": "#7c3aed"},
                {"title": "옵티머스 휴머노이드 2027 상용화", "metric": "프리몬트 증설 · 텍사스 라인 구축", "desc": "프리몬트 공장 옵티머스 생산라인 가속 및 텍사스 신설 추진 — 2027년 말 산업·위험작업용 외부 상용 인도 목표 재확인!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "스페이스X 스타십 & 국방위성", "value": "Ship 43 정적연소 완료 · 우주군 SDN 연내 가동", "change": "15차 비행 성과 직후 16차 비행 초읽기 + 미 국방·우주군 데이터망(SDN) 연내 실전 가동으로 독자 밸류 입증!"},
            {"label": "테슬라 연말 SW & 로보택시 전략", "value": "FSD v15 배포 · $29,990 로보택시(월 $299)", "change": "스페이스X 합병 프리미엄 상실 후 자율주행 소프트웨어 구독과 저가 로보택시·구형 모델 Grok 통합으로 독자 승부!"},
            {"label": "휴머노이드(옵티머스) 로드맵", "value": "프리몬트 증산 · 2027년 말 외부 인도 목표", "change": "산업·고위험 노동 현장 우선 투입 ➔ 로봇 액추에이터·감속기·센서·AI 칩 생태계 구조적 성장 확인!"}
        ],
        "facts": [
            "테슬라와의 합병 협상 종료 이후 **스페이스X(SpaceX)**가 거침없는 독자 우주 패권 행보를 이어가고 있습니다(Space.com·Aviation Week). 스페이스X는 텍사스 매시(Massey's) 시험장에서 **스타십 상단 'Ship 43'의 6개 엔진 풀듀레이션 정적연소 시험을 성공적으로 마쳐 16차 시험비행(Flight 16)**을 눈앞에 뒀으며, **그윈 샷웰(Gwynne Shotwell) COO는 미 우주군 '우주 데이터 네트워크(SDN)' 군집위성이 올해 말 실전 가동 수준에 도달한다**고 공식 발표했습니다.",
            "합병 결렬로 사상 최대 단일일 시총 증발을 겪은 **테슬라(Tesla)** 역시 즉각 독자 수익화 반격에 나섰습니다(MLQ.ai·BigGo·Gasgoo). 테슬라는 안전 임계 상황 대응력을 대폭 개선한 **'FSD v15'**와 구형 인텔 칩 탑재 모델3·Y까지 **xAI '그록(Grok)' 어시스턴트를 확장하는 연말 소프트웨어 업데이트**를 공개했습니다.",
            "아울러 테슬라는 **$29,990 가격의 로보택시와 월 $299 FSD 구독 모델** 마케팅을 공격적으로 전개하는 한편, 프리몬트·텍사스 공장에서 **옵티머스(Optimus) 휴머노이드 로봇** 생산라인 구축을 가속하며 **2027년 말 산업·위험작업 현장 외부 상용 인도** 목표를 재확인했습니다. 투자 관점에서는 변동성이 큰 완성차 개별 추격보다 **우주통신·방산·로봇 부품 및 핵심 AI 반도체 공급망**으로 접근하는 전략이 안전합니다."
        ],
        "previousImplication": "테슬라-스페이스X 합병 결렬(-10.36%) 직후 2차전지·테슬라 성급한 추격 금지 및 우주 AI 공급망 집중을 권고함 (12/08 모닝).",
        "newCatalyst": "스페이스X 스타십 Ship 43 6엔진 정적연소 완료(16차 비행 임박)·미 우주군 SDN 연내 가동 + 테슬라 FSD v15·$29,990 로보택시·옵티머스 2027 상용화 발표.",
        "updatedImplication": "합병 무산으로 테슬라에서 '스페이스X 프리미엄'이 빠진 대신, **스페이스X의 국방우주(SDN)·스타십 재사용 발사 독점**과 **테슬라의 피지컬 AI(FSD v15·옵티머스)**가 각자의 펀더멘털로 재평가되는 국면 진입! 테슬라는 $29,990 로보택시 실제 수익성 검증이 필요하므로 추격보다 관망하고, 확실한 수혜축인 **우주항공 부품·국방위성·휴머노이드 핵심부품·TSMC**에 집중할 것!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "🚀 스페이스X 스타십 Ship 43 정적연소 완료·우주군 SDN 연내 가동 vs 테슬라 FSD v15·로보택시·옵티머스 독자 반격!"}
        ],
        "actionPoints": [
            "스페이스X 스타십 16차 비행 및 미 우주군 SDN 가동 — 글로벌 우주통신·방산위성·국내 우주항공 밸류체인 중장기 수혜 주목",
            "테슬라는 합병 결렬 후 변동성 구간 — 로보택시·옵티머스 실제 마진 검증 전 추격 매수 자제, 로봇 부품·AI 파운드리(TSMC) 선별"
        ],
        "sources": ["Space.com / Aviation Week (Dec 6-8 SpaceX completes 6-engine static fire of Starship Ship 43 ahead of Flight 16; COO Gwynne Shotwell says US Space Force Space Data Network operational by end-2026)", "MLQ.ai / BigGo / Gasgoo (Tesla rolls out holiday FSD v15 & Grok update for Intel-chip cars, markets $29,990 robotaxi + $299/mo FSD, ramps Optimus lines targeting late-2027 external deliveries)"]
    },
    {
        "id": "agenda_134",
        "asOfDate": "2026-12-09",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "NEW",
        "deltaLabel": "⚡ [원전 옥석 가리기 & 양자컴 도약!] 센트러스(LEU) AI 전력 폭증에 '우라늄 농축 조기 증설' vs 뉴스케일(SMR) 주주 집단소송 피소! + EeroQ 1.6만 전자 제어 양자칩 '메이플 레이크' 테이프아웃!",
        "title": "[12/09 모닝·원전/양자] 센트러스 '우라늄 농축 조기 증설' vs 뉴스케일(SMR) 집단소송 명암! + 양자컴 EeroQ 1.6만 전자 제어 '메이플 레이크' 칩 테이프아웃",
        "subtitle": "같은 AI 원전 테마라도 '핵연료·우라늄(센트러스·URA)'은 공급부족 호황 vs '일정 지연 SMR 스타트업(뉴스케일)'은 소송 리스크 노출!",
        "chartImage": "assets/charts/agenda_134.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/09 차세대 원전(우라늄 vs SMR) 극명한 명암 & 양자컴퓨팅 신기술 돌파",
            "subtitle": "AI 데이터센터 원전 투자는 '확실한 병목(우라늄 농축·주기기)'과 '일정 지연 리스크(SMR 스타트업)'를 철저히 분리해야!",
            "center_label": "우라늄 농축 증설 vs\nSMR 소송 · 1.6만 전자 양자칩",
            "badge_text": "NUCLEAR & QUANTUM",
            "nodes": [
                {"title": "센트러스(LEU) 농축 조기 증설", "metric": "12/7 인베스터데이 전격 발표", "desc": "미국 유일 고순도 저농축우라늄(HALEU) 선두 센트러스가 AI 데이터센터 전력 폭증에 맞춰 상업 농축 증설 일정을 대폭 앞당김!", "color": "#059669"},
                {"title": "뉴스케일(SMR) 주주 집단소송", "metric": "오리건 연방법원 소송 제기", "desc": "법무법인 포메란츠가 뉴스케일파워(NYSE: SMR)를 상대로 SMR 상용 배치 일정 공시 위반 혐의 주주 집단소송 제기!", "color": "#e11d48"},
                {"title": "EeroQ '메이플 레이크' 테이프아웃", "metric": "16,000+ 개별 전자 CMOS 제어", "desc": "샌디아 국립연구소 설계 CMOS 양자칩 '메이플 레이크' 12월 테이프아웃 — 1만 큐비트 이상 실용 프로세서 향한 대형 이정표!", "color": "#7c3aed"},
                {"title": "NSA 양자내성암호(PQC) 재경고", "metric": "연방·방산기관 즉각 전환 촉구", "desc": "양자칩 스케일업 속도가 빨라지자 미 NSA가 연방·방산계약사의 양자내성암호(PQC) 조기 전환을 거듭 촉구 ➔ 보안주 장기 수혜!", "color": "#0284c7"}
            ]
        },
        "keyMetrics": [
            {"label": "원전 섹터 극명한 양극화", "value": "센트러스 농축 조기 증설 vs 뉴스케일 소송", "change": "연료 병목 기업(센트러스·카메코·URA ETF) 승승장구 vs 상용화 지연 SMR 개별 스타트업 공시 소송 타격!"},
            {"label": "양자컴퓨팅 하드웨어 돌파", "value": "EeroQ 'Maple Lake' 16,000+ 전자 제어", "change": "기존 CMOS 반도체 공정 호환 + 샌디아 국립연구소 설계 — 10,000+ 큐비트 상용화 속도 단축 신호!"},
            {"label": "실전 포트폴리오 시사점", "value": "우라늄(URA)·한국 원전 주기기 + PQC 보안", "change": "개별 SMR 스타트업 몰빵 금지 — 검증된 우라늄 ETF·한국 원전 주기기(두산에너빌리티·삼성물산) + 글로벌 보안주 집중!"}
        ],
        "facts": [
            "AI 데이터센터 전력난 수혜로 주목받는 원자력 섹터 내부에서 **'핵연료 병목 기업'과 '개별 SMR 스타트업' 간의 냉혹한 옥석 가리기**가 벌어졌습니다(Securities.io·GlobeNewswire). 미국 핵심 우라늄 농축 기업 **센트러스 에너지(Centrus Energy)**는 12월 7일 인베스터데이에서 빅테크·데이터센터발 핵연료 수요 폭증에 대응해 **아메리칸 원심분리기 공장(American Centrifuge Plant) 상업 증설 일정을 대폭 앞당긴다**고 발표했습니다.",
            "반면 미국 대표 SMR 상장사인 **뉴스케일 파워(NuScale Power · NYSE: SMR)**는 법무법인 포메란츠(Pomerantz LLP)로부터 **SMR 상용 배치 일정 공시 및 증권법 준수 위반 혐의로 미 오리건 연방법원에 주주 집단소송**을 당하며 상용화 지연 리스크를 노출했습니다.",
            "한편 양자컴퓨팅 분야에서는 미국 양자칩 개발사 **EeroQ가 미 샌디아 국립연구소에서 설계한 CMOS 기반 양자 프로세서 '메이플 레이크(Maple Lake)'의 12월 테이프아웃**을 발표했습니다(Morningstar·NSA.gov). 기존 반도체 CMOS 공정으로 **16,000개 이상의 개별 전자를 제어**해 향후 10,000+ 큐비트 프로세서로 확장할 수 있는 중대 돌파구이며, 이에 발맞춰 **미 NSA는 연방기관·방산업체의 양자내성암호(PQC) 전환 가속**을 재차 촉구했습니다."
        ],
        "previousImplication": "원전·SMR과 양자보안(PQC)을 AI 시대의 핵심 인프라 투자 축으로 제시함 (12/03~04).",
        "newCatalyst": "12/07~08 센트러스 우라늄 농축 조기 증설 발표 vs 뉴스케일(SMR) 주주 집단소송 피소 + EeroQ 16,000+ 전자 제어 CMOS 양자칩 테이프아웃.",
        "updatedImplication": "원전 투자는 뉴스케일 같은 단일 SMR 스타트업의 인허가·일정 지연 리스크를 피하고, **어떤 원전이 지어지든 반드시 필요한 우라늄·농축 연료(URA·카메코·센트러스)와 한국 원전 주기기·시공(삼성물산·두산에너빌리티)** 중심으로 압축해야 함! 또한 CMOS 기반 1.6만 전자 양자칩 등장은 **글로벌 사이버보안·PQC(팔로알토·CIBR ETF)**의 필수 투자 논리를 더욱 공고히 함!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "⚡ 센트러스 우라늄 농축 조기 증설 vs 뉴스케일(SMR) 집단소송 피소 + EeroQ 1.6만 전자 양자칩 테이프아웃!"}
        ],
        "actionPoints": [
            "원전 섹터 옥석 가리기: 소송·지연 리스크 있는 단일 SMR 스타트업 추격 금지 ➔ 우라늄(URA·카메코·센트러스)·한국 원전 주기기 집중",
            "양자컴퓨팅 가속(EeroQ 1.6만 전자 CMOS 칩) + NSA PQC 경고 ➔ 글로벌 사이버보안 1등주·CIBR ETF 중장기 코어 유지"
        ],
        "sources": ["Securities.io (Dec 7-8 Centrus Energy Investor Day announces accelerated American Centrifuge uranium-enrichment capacity buildout)", "GlobeNewswire (Pomerantz LLP files shareholder class action lawsuit against NuScale Power Corp. in Oregon federal court)", "Morningstar / NSA.gov (Dec 2026 EeroQ announces tapeout of Sandia-designed CMOS quantum chip 'Maple Lake' scaling to 16,000+ electrons; NSA urges accelerated PQC transition)"]
    },

    # ==========================================
    # 4. 전쟁 · 지정학 · 방산 · 원자재 (agenda_135)
    # ==========================================
    {
        "id": "agenda_135",
        "asOfDate": "2026-12-09",
        "category": "geopolitics",
        "categoryLabel": "전쟁 · 지정학 · 방산 · 원자재",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 [중동 지정학·제재 초긴장!] 미 베센트 재무장관 '대이란 신규 원유 수출망 제재 & 보복 시 궤멸적 대응' 경고(이란 토만 30만 붕괴!) + 이스라엘 '12/14 데드라인' 신임투표 정면충돌 — WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 구리 {{LIVE:copper}}({{LIVE:copper_chg}})",
        "title": "[12/09 모닝·지정학] 미 베센트 '대이란 원유망 강력 제재' & 이스라엘 '12/14 마감' 신임투표 격돌: WTI {{LIVE:wti}}({{LIVE:wti_chg}}) vs 우회 파이프라인 80%+ 가동",
        "subtitle": "네타냐후 '파괴의 정부' 대규모 시위 선동·카츠 국방 '이란 공습 저지용 내각' 폭로 공방… 우크라 드론전은 러 원유 수출 확대·흑해 밀 수출 최저 압박!",
        "chartImage": "assets/charts/agenda_135.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/09 글로벌 4대 지정학·원자재 변수 (미 대이란 제재 · 이스라엘 12/14 · 우회 송유관 · 구리)",
            "subtitle": "미 대이란 제재·이스라엘 정권교체 격돌에도 중동 우회 파이프라인 80%+ 가동이 유가 폭등을 억제 — 구리는 +2%대 강세!",
            "center_label": "베센트 대이란 제재 &\n이스라엘 12/14 신임투표!",
            "badge_text": "WTI {{LIVE:wti}} / HG {{LIVE:copper}}",
            "nodes": [
                {"title": "미 베센트 대이란 원유망 신규 제재", "metric": "이란 토만 30만/달러 사상 최저", "desc": "스콧 베센트 미 재무장관이 러시아·해외 연계 이란 원유 유령회사 수출망을 대거 제재하고 보복 시 '궤멸적 대응' 경고!", "color": "#e11d48"},
                {"title": "이스라엘 '12/14 마감' 정권교체 격돌", "metric": "아이젠코트(UTJ 합의) vs 네타냐후 시위", "desc": "카하나 의장 7일 카운트다운(12/14 마감) 개시! 네타냐후는 대규모 시위 선동, 카츠 국방은 '대이란 공동공습 저지용' 주장 공방!", "color": "#d97706"},
                {"title": "중동 우회 파이프라인 80%+ 가동", "metric": "WTI {{LIVE:wti}} ({{LIVE:wti_chg}})", "desc": "호르무즈 기뢰·봉쇄 위협에도 오만만·홍해 우회 송유관으로 걸프 원유 수출이 전쟁 전 80% 이상 유지돼 유가 폭등 차단!", "color": "#0284c7"},
                {"title": "구리 +2%대 강세 · 러-우 에너지전", "metric": "구리 {{LIVE:copper}} ({{LIVE:copper_chg}})", "desc": "우크라 드론의 러 정유시설 타격으로 원유 수출은 늘고 러 밀 수출 전망은 수년래 최저 — 구리는 {{LIVE:copper_chg}} 탄력 반등!", "color": "#059669"}
            ]
        },
        "keyMetrics": [
            {"label": "미 대이란 초강경 제재 & 환율 붕괴", "value": "베센트 '보복 시 궤멸적 대응' · 토만 30만↑", "change": "이란 원유 우회 수출 프론트기업·러시아 연계망 동시 제재 — 이란 내 화폐가치 30만 토만/달러 사상 최저 붕괴!"},
            {"label": "이스라엘 제38대 내각 신임투표 시한", "value": "최종 시한 12월 14일(월) (이번 주 중반 표결)", "change": "아이젠코트·초정통파(UTJ) 연정 초안 합의 vs 네타냐후 대규모 시위 선동·카츠 '이란 공습 저지' 의혹 전면전!"},
            {"label": "국제유가 · 구리 실시간 시세", "value": "WTI {{LIVE:wti}}({{LIVE:wti_chg}}) / 구리 {{LIVE:copper}}({{LIVE:copper_chg}})", "change": "오만만·홍해 우회 송유관(전쟁 전 80%+ 수송)이 유가 상단 억제 vs 구리는 {{LIVE:copper_chg}} 실물 강세!"}
        ],
        "facts": [
            "미국 **스콧 베센트(Scott Bessent) 재무장관**이 12월 8일 **이란산 원유를 프론트기업·해외 중개망(러시아 연계 세력 포함)으로 밀수출하는 네트워크에 대규모 신규 제재**를 부과하며, 이란이 미군·동맹군에 보복할 경우 **'궤멸적 대응(devastating response)'**에 직면할 것이라고 경고했습니다(The Times of Israel). 해상 봉쇄와 제재가 겹치며 이란 토만 환율은 달러당 **30만 토만**을 돌파하며 사상 최악의 경제 위기에 빠졌습니다(Kpler).",
            "그럼에도 국제유가 **WTI는 {{LIVE:wti}}({{LIVE:wti_chg}})**의 $82대에 머무르고 있습니다. 호르무즈 해협 위협에도 **홍해·오만만 우회 송유관과 대체 수출 터미널 덕분에 페르시아만 원유 수송량이 전쟁 전 수준의 80% 이상을 유지**하고 있으며, 글로벌 공급과잉 펀더멘털이 '전면전 프리미엄'을 억제하고 있기 때문입니다(Modern Diplomacy·Kpler).",
            "한편 이스라엘에서는 마탄 카하나 크네세트 의장이 공식 7일 카운트다운을 발동해 **가디 아이젠코트 제38대 내각 신임투표가 늦어도 12월 14일(월)까지(이번 주 중반 유력)** 치러지게 됐습니다(AA·Times of Israel·Al Jazeera). 아이젠코트는 초정통파 UTJ당과 연정 초안을 조율 중인 반면, 퇴임 위기의 네타냐후 총리는 '파괴의 정부'라며 크네세트 앞 대규모 시위를 선동하고, 카츠 국방장관은 '아이젠코트가 미-이스라엘 대이란 공동 공습을 막으려 서둘러 정부 구성을 선언했다'고 폭로(아이젠코트·헤르초그 대통령 전면 부인)하며 극심한 정국 충돌을 빚고 있습니다. **구리({{LIVE:copper}}, {{LIVE:copper_chg}})**는 실물 강세를 이어갔습니다."
        ],
        "previousImplication": "이란 IRGC 호르무즈 강경 발언 속 유가 단타 배제 및 KRX 금·K-방산·구리 코어 유지를 권고함 (12/08 이브닝).",
        "newCatalyst": "12/08 미 베센트 대이란 원유망 강력 제재(이란 토만 30만 붕괴) + 이스라엘 아이젠코트 신임투표 12/14 마감 카운트다운·카츠 '이란 공습' 폭로 공방 + 중동 우회 송유관 80%+ 가동 확인.",
        "updatedImplication": "미 대이란 제재 강화와 이스라엘 정권교체 격돌이 맞물렸으나, **우회 송유관 80%+ 가동이라는 실물 공급 탄력성**이 확인된 이상 원유 선물 추격 매수는 여전히 승률이 낮음! 지정학 변동성의 진짜 수혜는 **비과세 KRX 금현물({{LIVE:gold}} · 10~15%), K-방산, 구리 광산주(COPX · {{LIVE:copper}})**에 집중하고, **이번 주 이스라엘 크네세트 신임투표 통과 여부**가 중동 확전 리스크 완화 분기점이 될지 주시할 것!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "🚨 미 베센트 대이란 원유망 제재(토만 30만 붕괴) & 이스라엘 12/14 시한 신임투표 충돌! 우회 송유관 80% 가동에 WTI {{LIVE:wti}} 제어!"}
        ],
        "actionPoints": [
            "오만만·홍해 우회 송유관 80%+ 가동 확인 — 중동 헤드라인에 원유 추격 금지, KRX 금({{LIVE:gold}})·K-방산·구리(COPX) 코어 유지",
            "이번 주~12/14 이스라엘 크네세트 신임투표 통과 여부 추적(아이젠코트 내각 출범 시 중동 전면전 프리미엄 일부 완화 가능)"
        ],
        "sources": ["Yahoo Finance 실시간 CL=F ({{LIVE:wti}}) / HG=F ({{LIVE:copper}})", "The Times of Israel / AA / Al Jazeera / The Guardian (Dec 8 US Treasury Sec Scott Bessent sanctions Iran-Russia linked oil network warning 'devastating response'; Israel Knesset 7-day countdown sets Dec 14 deadline for Eisenkot vote amid Netanyahu protests & Katz Iran-strike claim)", "Modern Diplomacy / Kpler / Morningstar (Alternative Red Sea/Gulf of Oman pipelines keep Persian Gulf exports >80% of pre-war levels; Iran toman passes 300,000/USD; Russian wheat exports forecast lowered)"]
    },

    # ==========================================
    # 5. 한·미 증시 · 산업 · 세테크 (agenda_136)
    # ==========================================
    {
        "id": "agenda_136",
        "asOfDate": "2026-12-09",
        "category": "equities",
        "categoryLabel": "한·미 증시 · 산업 · 세테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "📊 [12/09 09:00 한국장 개장 전략!] 어제 코스피 '5,328.41(+2.00%)' V자 대반전 뒤, 간밤 나스닥(+0.84%) 반등 vs SOX(-0.65%) 혼조 소화 — 내일(12/10) 'FOMC·브로드컴·네 마녀의 날·국방반도체법' D-1 최종 대비!",
        "title": "[12/09 모닝·개장] 오늘 09:00 코스피 5,328({{LIVE:kospi}}) 출발선: 나스닥 +0.84% vs SOX -0.65% 혼조 속 내일(12/10) FOMC·네 마녀의 날 최종 D-1 작전",
        "subtitle": "어제 자사주('기타법인')·기관 매수로 외인 1조 투매를 압도한 삼성(1Q×4 {{LIVE:samsung_per1qx4}})·SK(4Q {{LIVE:skhynix_per4q}}) — 오늘 수요일 관망 변동성은 추격 금지, 내일 12/10 승부!",
        "chartImage": "assets/charts/agenda_136.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "kospi",
            "title": "코스피(KOSPI) 최근 10거래일 실시간 추이 ({{LIVE:kospi}})",
            "subtitle": "실시간 API 연동 차트 · 12/8 역대급 V자 반등으로 5,328.41 안착 뒤 12/9 09:00 개장 · 내일(12/10) FOMC·만기일 D-1 대기!",
            "labels": ["11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08"],
            "values": [4697.51, 4711.21, 4915.68, 5221.17, 5284.58, 5348.86, 5518.27, 5241.55, 5223.94, 5328.41],
            "unit": "pt",
            "color": "#059669",
            "benchmark_val": 5200.0,
            "benchmark_label": "핵심 방어선 5,200pt",
            "badge_text": "LIVE {{LIVE:kospi}}"
        },
        "keyMetrics": [
            {"label": "오늘(12/9) 09:00 개장 기준점", "value": "코스피 {{LIVE:kospi}} / 코스닥 {{LIVE:kosdaq}}", "change": "전일 -2%대 출발을 뒤집고 코스피 +2.00%(5,328.41)·코스닥 +3.15%(729.53) V자 마감 — 오늘 개장은 미 지수 반등·SOX 혼조 반영!"},
            {"label": "K-반도체 투톱 초저평가 밸류", "value": "삼성 1Q×4 {{LIVE:samsung_per1qx4}}배 / SK 4Q {{LIVE:skhynix_per4q}}배", "change": "전일 SK하이닉스 127만 원(+2.92%, 자사주 한도 2배 확대 효과)·삼성전자 18.7만 원(+0.81%) — 10월 경상수지 503.6억 달러가 실적 뒷받침!"},
            {"label": "내일(12/10 목) '슈퍼 목요일' 경보", "value": "FOMC + 브로드컴 + NVDA 10-Q + 한국 만기일", "change": "한국 선물·옵션 동시 만기일('네 마녀의 날') + 국방반도체법 시행이 FOMC·브로드컴 발표와 정확히 겹쳐 극대 변동성 예고!"}
        ],
        "facts": [
            "오늘(12월 9일 수) 오전 9시 한국 증시는 어제 **코스피 5,328.41(+2.00%) · 코스닥 729.53(+3.15%)**라는 극적인 장중 V자 대반전에 이어, 간밤 뉴욕 **나스닥(+0.84%)·S&P 500(+0.48%) 반등 vs 필라델피아 반도체(SOX -0.65%) 약보합**이라는 혼조 신호를 안고 출발합니다(연합뉴스·뉴시스).",
            "어제 장에서 확인된 **'기관 + 기업 자사주(기타법인) 매수 방패'**와 **한국 10월 경상수지 503.6억 달러(역대 2위)**라는 압도적 수출 펀더멘털이 **삼성전자(KRX 전일 종가 187,000원 · 1Q×4 {{LIVE:samsung_per1qx4}}배)**와 **SK하이닉스(KRX 전일 종가 1,270,000원 · 4Q {{LIVE:skhynix_per4q}}배)**의 강력한 하방을 받치고 있습니다.",
            "다만 내일(12/10 목) 하루에 **① 한국시간 새벽 04:00 FOMC 2027 점도표, ② 아침 브로드컴(AVGO) 실적 & 엔비디아 10-Q 마감 결과, ③ 한국 12월 선물·옵션 동시 만기일('네 마녀의 날') 수급 변동, ④ 국방반도체법 공식 시행**이 한꺼번에 쏟아집니다. 오늘 수요일 장중 등락은 전형적인 '폭풍 전야 눈치보기'이므로 추격 매수·공포 손절 모두 피하고 **내일(12/10) 장중 만기일 변동성을 핵심 우량주 분할 매집 기회**로 삼는 전략이 최적입니다."
        ],
        "previousImplication": "어제 +2% V자 반등 추격 자제 및 현금 20~25%의 12/10~11 분할 투입을 권고함 (12/08 이브닝).",
        "newCatalyst": "12/09 09:00 개장 앞 뉴욕 나스닥 +0.84% 반등 vs SOX -0.65% 혼조 + 한국 10월 경상수지 503.6억 달러 + 내일(12/10) FOMC·브로드컴·네 마녀의 날·국방반도체법 D-1.",
        "updatedImplication": "오늘 수요일(12/9) 한국장은 어제 +2% 급반등 소화와 내일 새벽 FOMC·브로드컴 대기 심리가 맞물린 **전형적인 박스권 눈치 장세**가 유력함! **구글·MS 강세에 힘입은 국내 SW·보안주 선별 강세 vs 반도체 장중 눈치보기** 속에서 현금 20~25%를 꾹 참았다가 **내일(12/10) 아침 FOMC·브로드컴 확인 + 네 마녀의 날 장중 변동성**에서 삼성(1Q×4 {{LIVE:samsung_per1qx4}})·SK(4Q {{LIVE:skhynix_per4q}})·K-방산(국방반도체법 시행!)을 집중 분할 매집할 것!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "📊 12/09 09:00 개장: 나스닥 +0.84% vs SOX -0.65% 혼조 — 오늘 눈치보기 관망 후 내일(12/10) FOMC·네 마녀의 날 승부!"}
        ],
        "actionPoints": [
            "오늘(12/9) 장중 변동성서 무리한 추격 매수·신용 매매 금지 — 내일 새벽(12/10) FOMC·브로드컴·NVDA 10-Q 결과까지 현금 20~25% 보존",
            "내일(12/10 목) 선물·옵션 동시 만기일('네 마녀의 날') 수급 출렁임 & 국방반도체법 발효를 삼성·SK하이닉스·K-방산 분할 매집 타점으로 활용"
        ],
        "sources": ["Naver Finance 공식 KRX KOSPI ({{LIVE:kospi}}) / KOSDAQ ({{LIVE:kosdaq}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}})", "연합뉴스 / 뉴시스 / 금융타임스 (12/08 코스피 5,328.41 +2.00%·코스닥 729.53 +3.15% V자 반등, 삼성전자 18.7만 +0.81%·SK하이닉스 127만 +2.92%, 12/10 선물·옵션 동시 만기일 및 국방반도체법 시행 대기)"]
    },

    # ==========================================
    # 6. 금 ($/oz) · 안전자산 (agenda_137)
    # ==========================================
    {
        "id": "agenda_137",
        "asOfDate": "2026-12-09",
        "category": "gold",
        "categoryLabel": "금 ($/oz) · 안전자산",
        "importance": "HIGH",
        "deltaStatus": "MAINTAINED",
        "deltaLabel": "🟡 [국제 금 FOMC 직전 숨고르기!] 전일 장중 고점 '$3,822' 터치 뒤 '{{LIVE:gold}}({{LIVE:gold_chg}})' $3,780대 차분한 다지기 — '+25bp 인상' 선반영 통과 후 2027 점도표·CPI가 $3,850 재돌파 분수령!",
        "title": "[12/09 모닝·금] 국제 금 선물 {{LIVE:gold}}({{LIVE:gold_chg}}) 전일 고점 $3,822 찍고 FOMC 직전 숨고르기: '+25bp 선반영' 속 KRX 금현물(10~15%) 철벽 유지",
        "subtitle": "미 10년물 {{LIVE:us10y}}·+25bp 인상 경계에도 $3,770~3,790 박스 견고 방어… 점도표가 비둘기파로 기울면 $3,850 즉각 재도전!",
        "chartImage": "assets/charts/agenda_137.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "gold",
            "title": "국제 금 선물(GC=F) 최근 10거래일 실시간 추이 ({{LIVE:gold}}/oz)",
            "subtitle": "실시간 API 연동 차트 · 전일 장중 $3,822 고점 터치 뒤 FOMC D-DAY {{LIVE:gold}}({{LIVE:gold_chg}}) $3,780대 견조한 다지기!",
            "labels": ["11/25", "11/26", "11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08"],
            "values": [3710.0, 3718.0, 3735.0, 3745.0, 3760.0, 3772.0, 3780.0, 3783.0, 3805.0, 3783.6],
            "unit": "$",
            "color": "#d97706",
            "benchmark_val": 3800.0,
            "benchmark_label": "핵심 돌파선 $3,800/oz",
            "badge_text": "LIVE {{LIVE:gold}}"
        },
        "keyMetrics": [
            {"label": "국제 금 선물 FOMC D-DAY 시세", "value": "{{LIVE:gold}} ({{LIVE:gold_chg}})", "change": "전일 장중 수주 최고 $3,822/oz 터치 후 오늘 밤 FOMC(+25bp) 앞두고 $3,780대 건강하게 숨고르기!"},
            {"label": "금리·지정학 이중 지지력", "value": "미 10년물 {{LIVE:us10y}} · 대이란 제재 격화", "change": "연준 25bp 인상이 이미 가격에 반영된 가운데 미 대이란 제재·이스라엘 정국 혼란이 금 하단을 탄탄히 방어!"},
            {"label": "한국 투자자 비과세 코어", "value": "KRX 금현물 10~15% 유지 (원/달러 {{LIVE:usdkrw}})", "change": "매매차익 비과세·원화 강세(1,310원대) 구간 활용 — FOMC 직후 일시 눌림 시 10~15% 비중 보강 최적!"}
        ],
        "facts": [
            "12월 8일(현지시간) 뉴욕 상품시장에서 **국제 금 선물(GC=F)은 {{LIVE:gold}}({{LIVE:gold_chg}})**로 전일 장중 수주 최고치인 **$3,822/oz**을 터치한 뒤 오늘 밤 FOMC 금리 결정을 앞두고 숨고르기에 들어갔습니다(CNBC·Fortune·Canadian Mining Report).",
            "시장이 케빈 워시 연준 의장의 **+25bp 금리 인상(4.00~4.25%)**을 사실상 선반영한 상태임에도 금 가격이 $3,770~$3,790 선을 견고하게 지키는 것은 **미 재무부의 대이란 원유망 추가 제재, 이스라엘 12/14 신임투표 갈등, 끈적한 글로벌 인플레이션(다가오는 미국 CPI 경계)**이라는 안전자산 수요가 탄탄하기 때문입니다.",
            "오늘 밤 FOMC 2027 점도표가 매파적으로 나와 금이 일시적으로 $3,730~$3,750 구간으로 출렁이더라도, 중앙은행 구조적 매입과 지정학 리스크가 살아 있는 한 **비과세 KRX 금현물(포트폴리오 10~15%)**은 흔들림 없이 가져가야 할 핵심 방패입니다."
        ],
        "previousImplication": "금 $3,800 돌파를 확인하며 비과세 KRX 금현물 10~15% 포트폴리오 방패 유지를 권고함 (12/08 모닝).",
        "newCatalyst": "전일 장중 $3,822 고점 터치 후 FOMC(+25bp) D-DAY {{LIVE:gold}}({{LIVE:gold_chg}}) $3,780대 숨고르기.",
        "updatedImplication": "금리 인상(+25bp)을 코앞에 두고도 국제 금이 **{{LIVE:gold}}** 선에서 전혀 무너지지 않고 $3,780대를 단단히 다지고 있음! 오늘 밤 FOMC 발표 직후 알고리즘 매도로 일시 눌림이 나온다면 **원/달러 {{LIVE:usdkrw}} 구간과 맞물린 비과세 KRX 금현물 비중(10~15%) 채우기 찬스**로 활용할 것!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "🟡 국제 금 전일 고점 $3,822 뒤 FOMC D-DAY {{LIVE:gold}}({{LIVE:gold_chg}}) 숨고르기 — 비과세 KRX 금현물 10~15% 유지!"}
        ],
        "actionPoints": [
            "포트폴리오 안전자산 핵심 축인 비과세 KRX 금현물 10~15% 비중 확고히 유지",
            "오늘 밤(한국 12/10 새벽) FOMC 매파 반응으로 일시 눌림 시 1,310원대 환율 활용해 미달 비중 분할 보강"
        ],
        "sources": ["Yahoo Finance 실시간 GC=F ({{LIVE:gold}})", "CNBC / Fortune / Canadian Mining Report / Mining.com (Dec 8 Gold consolidates near $3,770-$3,790/oz after touching multi-week peak near $3,822 ahead of expected +25bp Fed hike & upcoming US CPI)"]
    },

    # ==========================================
    # 7. 비트코인 95%+ (만원 단위, agenda_138)
    # ==========================================
    {
        "id": "agenda_138",
        "asOfDate": "2026-12-09",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+ (만원)",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 [미 비트코인 현물 ETF '+2.14억 달러' 순유입 반전!] 대규모 유출 멈추고 기관 매수세 복귀 ➔ 비트코인 '{{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}})' 주말 저점($40.8K) 대비 +16% 반등 안착!",
        "title": "[12/09 모닝·비트코인] 미 현물 ETF '+2.14억 달러' 순유입 전격 전환! {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 주말 $40.8K 저점 대비 +16% 회복",
        "subtitle": "AI 암호해독 공포 진정 + 미 ETF 자금 순유입 복귀 + 스트래티지 853,000 BTC 매집… 단 오늘 밤 FOMC 변동성·김프 경계하며 무레버리지 현물 분할!",
        "chartImage": "assets/charts/agenda_138.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인 원화 시세(BTC-KRW) 최근 10거래일 실시간 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · 미 현물 ETF +$2.14억 순유입 전환에 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $47.5K 안착!",
            "labels": ["11/28", "11/29", "11/30", "12/01", "12/02", "12/03", "12/04", "12/06", "12/08", "12/09AM"],
            "values": [7100, 6950, 6800, 6750, 6600, 6450, 6100, 5600, 6274, 6265],
            "unit": "만원",
            "color": "#f97316",
            "benchmark_val": 6200,
            "benchmark_label": "단기 회복선 6,200만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "미 비트코인 현물 ETF 순유입 반전", "value": "+2억 1,400만 달러 순유입 전환!", "change": "12월 초 대규모 환매(-$18억/주) 공포를 깨고 미국 기관 현물 ETF에 드디어 순매수 심장박동 복귀!"},
            {"label": "비트코인 실시간 시세 (만원·달러)", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}}) / {{LIVE:btc_usd}}", "change": "주말 급락 저점($40,800) 대비 약 +16~17% 반등 안착 — AI·양자 암호해독 즉각 공포 진정 효과!"},
            {"label": "기업 재무 매집 & 주의점", "value": "스트래티지 853,000 BTC (평균 매입원가 $75,409)", "change": "최근 $48,270 평단 500 BTC 추가 매집(총 원가 $643.2억 · 평가손실 구간) — 오늘 밤 FOMC·국내 김프 주의!"}
        ],
        "facts": [
            "12월 초 기록적인 환매 폭풍에 시달렸던 **미국 비트코인 현물 ETF가 2억 1,400만 달러(+214M) 순유입으로 전격 전환**됐습니다(TMGM·Nasdaq·Fortune). 주말 한때 **$40,800 저점**까지 추락했던 비트코인 시세는 저점 대비 **약 16~17% 반등하며 실시간 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}})** 선에 안착했습니다.",
            "반등의 핵심 촉매는 ① **AI·양자컴퓨팅발 암호체계 즉각 해독 공포가 진정**(MS도 12/8 백서서 암호해독 AI 법적 금지 제안!)되면서 패닉 투매가 잦아든 점, ② **미국 현물 ETF 기관 자금이 다시 유입 전환**한 점, ③ **스트래티지(Strategy)가 최근 평균 $48,270에 500 BTC($2,410만)를 추가 매집해 총 853,000 BTC(총 매입원가 $643.2억 · 평단 $75,409)**를 쌓아 올린 점입니다(Investing.com).",
            "다만 스트래티지가 MSCI 지수 편출 역풍과 대규모 평가손실 구간에 놓여 있고, 오늘 밤(한국 12/10 새벽) **FOMC 2027 점도표 발표**에 따른 고위험자산 변동성이 대기 중입니다. **알트코인 배제 · 비트코인 95%+ 현물 무레버리지** 원칙을 지키되, FOMC 직후 김프가 진정되는 구간에서 분할 접근하는 전략이 안전합니다."
        ],
        "previousImplication": "스트래티지 853,000 BTC 돌파에도 미 ETF 유출과 한국 김프 3~5% 과열을 경계하며 추격 금지를 권고함 (12/08 이브닝).",
        "newCatalyst": "12/08 미국 비트코인 현물 ETF +$2.14억 순유입 전격 전환 + AI 암호해독 공포 진정 ➔ {{LIVE:btc}}({{LIVE:btc_usd}}) 주말 $40.8K 저점 대비 +16% 회복.",
        "updatedImplication": "마침내 **미국 비트코인 현물 ETF가 +$2.14억 순유입 전환**하며 주말 $40.8K 투매의 단기 바닥 신호를 켜기 시작함! 그러나 **오늘 밤 FOMC 점도표 매파 충격 가능성과 국내 김치프리미엄**을 감안해 지금 당장 추격하기보다, **내일(12/10) FOMC 통과 후 순유입 연속성(2~3일 연속)을 확인하며 비트코인 95%+ 현물 무레버리지 분할 매수**로 대응할 것!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "🟢 미 비트코인 현물 ETF '+$2.14억' 순유입 전격 전환! {{LIVE:btc}}({{LIVE:btc_usd}}) 주말 저점 대비 +16% 반등 안착!"}
        ],
        "actionPoints": [
            "미 현물 ETF +$2.14억 순유입 전환의 '연속성(2~3거래일)' 확인 필수 — 오늘 밤 FOMC 전 레버리지·김프 추격 절대 금지",
            "암호화폐 자산은 철저히 비트코인 95%+ 무레버리지 현물 중심 유지(알트코인 변동성 배제)"
        ],
        "sources": ["Upbit/Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}}) / BTC-USD ({{LIVE:btc_usd}})", "TMGM / Fortune / Nasdaq / Investing.com / Bitkub (Dec 8 US spot Bitcoin ETFs swing to +$214M net inflows; BTC rebounds ~16-17% from weekend $40,800 low to ~$47,500 as AI cryptographic fears ease; Strategy holds 853,000 BTC at $75,409 avg cost)"]
    },

    # ==========================================
    # 8. 한국 부동산 · 정책 · 개발 (agenda_139)
    # ==========================================
    {
        "id": "agenda_139",
        "asOfDate": "2026-12-09",
        "category": "realestate",
        "categoryLabel": "한국 부동산 · 정책",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 [서울 아파트값 '95주 만에 하락 전환(-0.01%)'!] 강남3구(송파 -0.57%·강남 -0.35%·서초 -0.28%) 하락 주도 & 12월 분양전망지수 '72.9(-8.4p)' 급락 vs '디에이치 반포124' 현금 청약 · 압구정3구역 '5.5조 본계약' 초양극화!",
        "title": "[12/09 모닝·부동산] 서울 아파트값 '95주 만에 하락 전환(-0.01%)' & 12월 분양전망 72.9 급락 vs '반포124' 청약·압구정3구역 '5.5조 계약' 초양극화",
        "subtitle": "주담대 연 5%·대출규제에 강남3구 하락 전환 + 12월 31일 서울 전역 토지거래허가구역 만료 '연장 vs 해제' 연말 정책 최대 격돌!",
        "chartImage": "assets/charts/agenda_139.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/09 한국 부동산 4대 핵심 격변 (95주 만의 하락 · 분양전망 72.9 · 토허제 만료 · 압구정/반포)",
            "subtitle": "고금리·대출규제에 전체 시장은 95주 만에 하락 전환한 반면, 초고가 한강변(압구정3·반포124)은 현금 리그 독주!",
            "center_label": "서울 95주 만에 하락!\n& 12/31 토허제 기로",
            "badge_text": "SEOUL -0.01% / 95W",
            "nodes": [
                {"title": "서울 아파트 '95주 만에 하락'", "metric": "서울 -0.01% (송파 -0.57%)", "desc": "한국부동산원 통계서 서울 매매가 95주 만에 하락 전환! 송파(-0.57%)·강남(-0.35%)·서초(-0.28%) 등 강남3구 하락 주도!", "color": "#e11d48"},
                {"title": "12월 분양전망지수 4개월 급락", "metric": "전국 72.9(-8.4p) · 수도권 68.1", "desc": "주택산업연구원 12월 수도권 분양전망지수 18.9p 급락(서울 86.1 · 경기 60.0 · 인천 58.1) — 주담대 5%·자금난 직격탄!", "color": "#d97706"},
                {"title": "12/31 '토지거래허가구역' 만료", "metric": "서울 25개구 전역 연장 vs 해제", "desc": "작년 10·15 대책으로 묶인 서울 전역 토허제가 12/31 만료 임박! 95주 만의 하락 전환 속 해제론 vs 투기방지 유지론 격돌!", "color": "#0284c7"},
                {"title": "반포124 청약 · 압구정3 '5.5조'", "metric": "평당 9,768만 · 65층 5,175가구", "desc": "디에이치 반포124(1,801가구·12/16 발표) 현금 청약 돌입 & 압구정3구역 현대건설 5.54조 본계약 체결로 '초양극화' 극대화!", "color": "#059669"}
            ]
        },
        "keyMetrics": [
            {"label": "서울 아파트값 95주 만에 하락", "value": "서울 -0.01% (송파 -0.57% · 강남 -0.35% · 서초 -0.28%)", "change": "한은 기준금리 인상·주담대 연 5% 육박·강화된 대출규제가 겹치며 강남3구 급매 중심 95주 만에 하락 반전!"},
            {"label": "12월 분양전망지수 급랭 (주산연)", "value": "전국 72.9(-8.4p) / 수도권 68.1(-18.9p)", "change": "서울 86.1 · 경기 60.0 · 인천 58.1로 4개월 연속 하락 — 외곽·고분양가 단지 미분양 경계 심화!"},
            {"label": "연말 정책 & 강남 랜드마크", "value": "12/31 토허제 만료 + 압구정3 5.5조 · 반포124", "change": "서울 전역 토허제 연장/해제 기로 속 압구정3구역(5.54조·5,175가구) 본계약 & 반포124(평당 9,768만·12/16 당첨자 발표)!"}
        ],
        "facts": [
            "한국부동산원 주간 통계에 따르면 **서울 아파트 매매가격이 전주 대비 -0.01% 내리며 무려 95주 만에 하락 전환**했습니다(조선일보·시사저널e). 특히 그동안 상승을 이끌던 **송파구(-0.57%) · 강남구(-0.35%) · 서초구(-0.28%)** 등 강남 3구의 낙폭이 두드러졌으며, 기준금리 인상(3.25%)·주담대 금리 연 5% 육박·전방위 대출 규제가 복합 작용한 결과로 분석됩니다.",
            "주택사업자들의 체감경기도 급랭했습니다. 주택산업연구원이 발표한 **12월 전국 아파트 분양전망지수는 전월 대비 8.4p 떨어진 72.9**로 4개월 연속 하락했고, 특히 **수도권 지수는 68.1(-18.9p)**로 급락했습니다(더팩트·머니투데이·서울 86.1, 경기 60.0, 인천 58.1). 이에 따라 **12월 31일 지정 기한이 만료되는 서울 25개 자치구 전역 토지거래허가구역의 '해제 vs 연장'** 여부가 연말 부동산 정책 최대 뇌관으로 떠올랐습니다(매일경제).",
            "반면 초고가 한강변 랜드마크는 완전히 다른 리그로 움직이고 있습니다. 서초구 **'디에이치 반포124'(분상제 역대 최고 평당 9,768만 원 · 일반분양 1,801가구)**는 12/7 특공·12/8 1순위 청약을 거쳐 **12월 16일 당첨자 발표**를 앞두고 있으며(대출 제한·1년 내 입주로 '현금 부자 리그'), 국내 단일 정비사업 사상 최대인 **압구정3구역은 현대건설과 5조 5,462억 원 규모 공사도급 본계약(최고 65층 · 5,175가구)**을 체결하며 압구정 2·3·5구역 10조 원대 '압구정 현대' 브랜드타운 실행 궤도에 올랐습니다(칸·하우징헤럴드)."
        ],
        "previousImplication": "디에이치 반포124 청약과 2027 보유세 양극화를 점검하며 현금 여력 없는 무리한 영끌 금지를 권고함 (12/07~08).",
        "newCatalyst": "서울 아파트값 95주 만에 하락 전환(-0.01% · 송파 -0.57%) + 12월 분양전망 72.9(-8.4p) 급락 + 12/31 서울 토허제 만료 기로 + 압구정3구역 5.54조 본계약.",
        "updatedImplication": "서울 아파트값 **95주 만의 하락 전환과 12월 수도권 분양전망지수 68.1 급락**은 고금리(주담대 5%)·대출규제 앞에서 무리한 레버리지 추격 매수가 얼마나 위험한지 명확히 경고함! 실수요자는 **12월 말 서울 토지거래허가구역 연장/해제 결정**과 내년 상반기 강남3구·핵심지 급매 조정을 차분히 지켜보며 자금 여력(DSR·현금) 내에서 선별 진입할 것!",
        "implicationHistory": [
            {"time": "12/09 08:00", "text": "🚨 서울 아파트값 95주 만에 하락 전환(-0.01%) & 12월 분양전망 72.9 급락 vs 반포124 청약·압구정3 5.5조 본계약!"}
        ],
        "actionPoints": [
            "서울 95주 만의 하락 전환 & 주담대 5% 구간 — 수도권 외곽·고분양가 추격 금지, 12/31 서울 토지거래허가구역 연장/해제 발표 주목",
            "강남3구·핵심지 실수요자는 디에이치 반포124(12/16 발표)·압구정3구역 등 초고가 현금 리그와 별개로 내년 상반기 급매 조정 구간 선별 대기"
        ],
        "sources": ["조선일보 / 시사저널e / 머니투데이 (한국부동산원 서울 아파트값 95주 만에 -0.01% 하락 전환: 송파 -0.57%·강남 -0.35%·서초 -0.28%; 12/31 서울 전역 토지거래허가구역 만료 앞두고 해제·연장 대립)", "더팩트 / 주택산업연구원 (12월 전국 아파트 분양전망지수 72.9 -8.4p 4개월 연속 하락, 수도권 68.1 -18.9p)", "매일경제 / 조선일보 / 칸 / 하우징헤럴드 (디에이치 반포124 평당 9,768만·일반 1,801가구 12/7~8 청약·12/16 발표; 압구정3구역-현대건설 5조 5,462억 공사도급계약 체결·65층 5,175가구)"]
    }
]
