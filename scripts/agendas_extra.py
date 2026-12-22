# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 회차 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 미래기술 · 우주: 인류 최초의 쾌거! SpaceX Starship 16차 'Ship 43' 2단 우주선까지 메카질라 포획 대성공 — 세계 최초 '1·2단 완전 더블 캐치' (agenda_314)
    # ==========================================
    {
        "id": "agenda_314",
        "asOfDate": "2026-12-23",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 바이오",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🏆 [12/23 인류 우주사 새 역사·SpaceX Starship 16차 'Ship 43' 2단 우주선까지 메카질라 발사탑 포획 대성공!] 1단 V3 부스터(Booster 23) 포획 + 스타링크 V3 24기 전개 + 22.5시간 궤도 비행 후 2단 상단까지 발사탑 젓가락 팔 완벽 안착 — 세계 최초 '궤도 발사체 1·2단 완전 회수(더블 캐치)' 대기록 수립!",
        "title": "[12/23 모닝·인류 최초 '1·2단 완전 더블 캐치' 대성공!] SpaceX Starship 16차 'Ship 43' 2단 우주선까지 메카질라 발사탑 완벽 포획 — 완전 재사용 우주 시대 공식 개막!",
        "subtitle": "22.5시간 궤도 비행·스타링크 V3 24기 전개 뒤 대기권 재진입·젓가락 팔 포획까지 무결점 완수… 글로벌 우주 발사 단가·위성통신 산업 패러다임 영구 전환!",
        "chartImage": "assets/charts/agenda_314.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/23 인류 우주사 이정표: SpaceX Starship Flight 16 '완전 더블 캐치' 4대 대기록",
            "subtitle": "단일 궤도 비행에서 1단 부스터와 2단 우주선을 모두 발사탑 팔(Mechazilla)로 회수한 세계 최초의 100% 재사용 미션!",
            "center_label": "Starship 16차 대성공\n인류 최초 1·2단 더블 캐치!",
            "badge_text": "12/23 더블캐치 성공",
            "nodes": [
                {"title": "1단 V3 부스터 최초 포획 완료", "metric": "Booster 23 · 이륙 6.5분 만에 회수", "desc": "현지 12월 21일 이륙 직후 차세대 버전 3(V3) Super Heavy 1단 부스터가 스타베이스 메카질라 팔에 사상 최초로 완벽히 안착!", "color": "#059669"},
                {"title": "스타링크 V3 위성 24기 전원 전개", "metric": "상업 궤도 수송 임무 100% 완수", "desc": "2단 우주선(Ship 43)이 정상 궤도에 안착해 차세대 초고속·대용량 스타링크 V3 위성 24기를 모두 안정적으로 분리·전개 완료!", "color": "#0284c7"},
                {"title": "2단 'Ship 43' 메카질라 포획 성공!", "metric": "22.5시간 궤도 비행 후 발사탑 안착", "desc": "현지 12월 22일(한국 12월 23일 새벽) 극한 열차폐 대기권 재진입을 완벽히 돌파한 뒤 스타베이스 발사탑 젓가락 팔에 사상 최초 포획 성공!", "color": "#7c3aed"},
                {"title": "우주 발사 경제학 영구 재편", "metric": "궤도 발사체 100% 신속 재사용 현실화", "desc": "로켓을 항공기처럼 연료만 채워 반복 운항하는 시대가 열리며 저궤도 위성통신·우주 방산·우주 데이터센터·달/화성 물류 원가가 급락 전망!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "Starship Flight 16 최종 미션 판정", "value": "인류 역사상 최초 궤도 발사체 1·2단 완전 회수('더블 캐치') 대성공", "change": "Booster 23(V3 1단) + Ship 43(2단) 모두 텍사스 스타베이스 메카질라 발사탑 팔로 무결점 포획!"},
            {"label": "2단 Ship 43 비행 및 회수 성과 (Space.com)", "value": "약 22.5시간 궤도 비행 · 스타링크 V3 24기 전개 · 대기권 재진입 및 포획 완수", "change": "단순 시험비행을 넘어 차세대 상업 위성 전개와 2단 발사탑 회수를 한 번에 입증한 결정적 분수령!"},
            {"label": "우주·위성·방산 산업 중장기 시사점", "value": "kg당 궤도 발사 단가 혁명 ➔ LEO 위성통신·우주 부품·국방 감시망 투자 가속", "change": "반도체 급락장 속에서도 오늘 국내외 우주항공·위성·방산 결합주에 강력한 차별화 모멘텀 제공!"}
        ],
        "facts": [
            "한국시간 12월 23일 새벽(현지시간 12월 22일) **SpaceX의 Starship 16차 시험비행(Flight 16) 2단 우주선 'Ship 43'이 약 22.5시간의 궤도 비행을 마치고 대기권에 재진입한 뒤 텍사스 스타베이스(Starbase) 발사탑의 '메카질라(Mechazilla)' 젓가락 팔에 완벽하게 포획**됐습니다(Space.com·Teslarati·CEO Economy).",
            "앞서 현지시간 12월 21일 이륙 6분 30초 만에 차세대 버전 3(V3) 1단 Super Heavy 부스터(Booster 23)를 사상 최초로 발사탑에서 포획한 데 이어 2단 상단 우주선까지 완벽히 회수하면서, SpaceX는 **인류 역사상 최초로 단일 궤도 발사 미션에서 1단과 2단을 모두 회수하는 '완전 더블 캐치(Full Recovery)'** 대기록을 수립했습니다.",
            "특히 Ship 43은 이번 궤도 비행 중 차세대 대용량 **스타링크(Starlink) V3 위성 24기**까지 전원 정상 전개해 상업 수송 능력과 100% 신속 재사용 기술의 결합을 동시에 입증했습니다. 궤도 발사체를 항공기처럼 반복 운용하는 시대가 열리면서 글로벌 저궤도 위성통신, 국방 위성망, 우주 부품 생태계의 성장 속도가 한 차원 빨라질 전망입니다."
        ],
        "previousImplication": "이미 V3 1단 포획과 스타링크 V3 24기 전개로 상업 대성공을 확정지었으며, 오늘 새벽 2단 포획 성공 시 완전 재사용 우주 시대의 대관식이 될 것이라고 진단함 (12/22 이브닝).",
        "newCatalyst": "12/23 새벽 SpaceX Starship 16차 2단 'Ship 43' 대기권 재진입 및 메카질라 발사탑 포획 대성공 — 세계 최초 궤도 로켓 1·2단 완전 회수('더블 캐치') 달성.",
        "updatedImplication": "**'인류 최초 1·2단 더블 캐치 성공'**은 2026년 연말 기술·금융시장에서 가장 거대한 구조적 호재임! 간밤 반도체 급락(SOX -4.57%)으로 투자심리가 위축된 오늘 한국·미국 증시에서 **우주항공·저궤도 위성·방산 결합 우량주가 강력한 방어 및 순환매 주도 섹터**로 부각될 가능성이 높음! 다만 단기 테마성 적자 중소형주의 개장 초반 갭상승 추격은 피하고, **실제 위성통신·방산 수주와 우주 부품 실적이 검증된 핵심 기업 중심**으로 중장기 비중을 차분히 구축할 것!",
        "implicationHistory": [
            {"time": "12/23 08:00", "text": "🏆 SpaceX Starship 16차 'Ship 43' 2단까지 메카질라 포획 대성공! 인류 최초 궤도 발사체 '1·2단 완전 더블 캐치' 대기록 수립!"}
        ],
        "actionPoints": [
            "오늘(12/23) 국내 우주항공·위성 테마 개장 초반 갭상승 추격 금지 — 방산·위성 실적 검증 우량주 중심 선별 접근",
            "Starship V3 완전 재사용 상용화에 따른 2027년 글로벌 저궤도 위성통신·우주 인프라 수혜주 중장기 리스트 업데이트"
        ],
        "sources": ["Space.com / Teslarati / CEO Economy (Dec 22-23 SpaceX Starship Flight 16 upper stage Ship 43 successfully caught by Starbase Mechazilla tower arms ~22.5 hours after liftoff following deployment of 24 Starlink V3 satellites and Dec 21 V3 Super Heavy Booster 23 catch — world's first-ever double catch and first complete orbital-class rocket recovery in history)"]
    },

    # ==========================================
    # 2. 반도체 · AI 빅테크: S&P 글로벌 엔비디아 신용등급 'AA → AA-(부정적)' 강등 + S.6088(블랙웰 18개월 법정 금지 · 동맹 150일 기한)! SOX -4.57% · NVDA -4.60% 급락 (agenda_315)
    # ==========================================
    {
        "id": "agenda_315",
        "asOfDate": "2026-12-23",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "📉 [12/23 새벽 반도체 더블 악재·S&P 글로벌 엔비디아(NVDA) 신용등급 'AA → AA-(전망 부정적)' 전격 강등 + S.6088 블랙웰 18개월 법정 금지 & 동맹 150일 기한!] SOX {{LIVE:sox}}({{LIVE:sox_chg}}) 급락 · NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}}) · AMD {{LIVE:amd}}({{LIVE:amd_chg}}) · TSM {{LIVE:tsm}}({{LIVE:tsm_chg}}) · 앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) 일제 급락 vs 구글 {{LIVE:google}}({{LIVE:google_chg}}) 홀로 방어!",
        "title": "[12/23 모닝·S&P 글로벌 엔비디아 신용등급 'AA-' 강등(부정적) + S.6088 직격!] SOX {{LIVE:sox}}({{LIVE:sox_chg}})·NVDA {{LIVE:nvda_chg}}·AMD {{LIVE:amd_chg}}·앤트로픽 {{LIVE:anthropic_chg}} 동반 급락",
        "subtitle": "S&P '본업·재무는 견조하나 지배구조·수출통제 조사 리스크 확대'… 중국 상무부 보복 경고 속 엔비디아 1Q×4 PER {{LIVE:nvda_per1qx4}}까지 급락 압축!",
        "chartImage": "assets/charts/agenda_315.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "sox",
            "title": "필라델피아 반도체지수(^SOX) S&P 엔비디아 강등·S.6088 충격 추이 ({{LIVE:sox}})",
            "subtitle": "실시간 API 연동 차트 · 10,000선 붕괴하며 {{LIVE:sox}}({{LIVE:sox_chg}}) 급락 — NVDA {{LIVE:nvda_chg}} · AMD {{LIVE:amd_chg}} · TSM {{LIVE:tsm_chg}}!",
            "labels": ["12/13", "12/14", "12/15", "12/16", "12/17", "12/18", "12/19", "12/20", "12/21", "12/22"],
            "values": [9880, 9950, 10040, 10120, 10180, 10194, 10194, 10194, 10126, 9663],
            "unit": "pt",
            "color": "#e11d48",
            "benchmark_val": 10000.0,
            "benchmark_label": "붕괴된 10,000pt",
            "badge_text": "LIVE {{LIVE:sox}}"
        },
        "keyMetrics": [
            {"label": "S&P 글로벌 엔비디아 신용등급 강등 (12/22)", "value": "장기 신용등급 'AA' ➔ 'AA-' 하향 · 전망 '부정적(Negative)' (단기 A-1+ 유지)", "change": "본업·재무는 견조하나 경영·지배구조(M&G) 평가를 '중립→다소 부정적' 하향 — 수출통제 조사·핵심인물 리스크 반영!"},
            {"label": "S.6088 세부 강경 조항 & 중국 반발 (SCMP·VLSI)", "value": "블랙웰 대중 18개월 법정 금지 · 동맹(TSMC/ASML) 150일 공조 시한 · 벌금 거래액 4배", "change": "중국 상무부·반도체협회 즉각 보복 제재 경고 — 백악관 서명 시점 미확인이나 의회 만장일치 거부권 무력화 규모!"},
            {"label": "글로벌 반도체·AI 7종목 급락 후 실시간 PER", "value": "NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}} · 1Q×4 {{LIVE:nvda_per1qx4}}) · TSM {{LIVE:tsm}}({{LIVE:tsm_chg}}) · 구글 {{LIVE:google}}({{LIVE:google_chg}})", "change": "AMD {{LIVE:amd}}({{LIVE:amd_chg}} · {{LIVE:amd_per1qx4}}) · 앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) 낙폭 확대 vs 구글(4Q {{LIVE:google_per4q}}) 강인한 방어!"}
        ],
        "facts": [
            "국제 신용평가사 **S&P 글로벌 레이팅스(S&P Global Ratings)가 12월 22일 엔비디아(NVDA)의 장기 신용등급을 'AA'에서 'AA-'로 한 단계 강등하고 등급 전망을 '부정적(Negative)'으로 제시**했습니다(S&P Global·SBS·조선일보). S&P는 엔비디아의 핵심 사업 경쟁력과 재무 펀더멘털은 여전히 견고하며 단기 신용등급('A-1+')도 유지한다고 명시했으나, 이사회 독립성·내부통제·핵심인물(Key Man) 리스크와 연방·주 정부의 대중 수출통제 위반 조사 가능성을 이유로 경영·지배구조(M&G) 평가를 '중립'에서 '다소 부정적'으로 낮췄습니다.",
            "동시에 미 의회를 상·하원 만장일치(하원 331-0)로 통과해 백악관으로 넘어간 **'수출통제 현대화법(S.6088)'의 세부 강경 조항**이 시장을 짓눌렀습니다(XenoSpectrum·TheLec·SCMP). 법안은 **블랙웰(Blackwell)급 AI 칩의 대중국 수출을 최소 18개월간 법률로 금지**해 행정부의 임의 완화를 막고, H200급 역시 15일 전 의회 사전 통보를 의무화했습니다. 또한 MATCH Act를 통해 **TSMC·ASML·일본 장비사에 150일 내 미국 기준 동조**를 요구하고 위반 시 벌금을 건당 최대 120만 달러 또는 거래액의 4배로 높이자, **중국 상무부와 반도체협회가 즉각 보복 제재를 경고**했습니다.",
            "신용등급 강등과 법정 수출 봉쇄가 겹치며 간밤 뉴욕 정규장에서 **필라델피아 반도체지수({{LIVE:sox}})가 {{LIVE:sox_chg}} 폭락**하며 10,000선을 내주었습니다. **엔비디아({{LIVE:nvda}}, {{LIVE:nvda_chg}}), AMD({{LIVE:amd}}, {{LIVE:amd_chg}}), TSMC({{LIVE:tsm}}, {{LIVE:tsm_chg}}), 앤트로픽({{LIVE:anthropic}}, {{LIVE:anthropic_chg}})**이 일제히 급락한 반면, 자체 TPU·클라우드 생태계를 갖춘 **구글({{LIVE:google}}, {{LIVE:google_chg}})**만 보합권에서 탁월한 방어력을 보였습니다."
        ],
        "previousImplication": "미국 프리마켓 NVDA -4~5% · TSM -3.7% 급락 속 고PER AMD·적자 AI를 피하고 본장 저점과 PCE 확인 뒤 저PER 실적 코어 중심 대응을 권고함 (12/22 이브닝).",
        "newCatalyst": "12/22 S&P 글로벌 엔비디아 신용등급 'AA→AA-(부정적)' 전격 강등 + S.6088 블랙웰 18개월 법정 금지·동맹 150일 기한·중국 보복 경고 ➔ SOX {{LIVE:sox_chg}} · NVDA {{LIVE:nvda_chg}} · AMD {{LIVE:amd_chg}} · 앤트로픽 {{LIVE:anthropic_chg}} 급락.",
        "updatedImplication": "S&P 강등의 본질을 냉정히 구분할 것 — **'실적·현금흐름 악화'가 아니라 '지배구조·수출통제 조사 리스크'** 때문이며, 단기등급은 최고 등급(A-1+) 그대로임! 이번 급락으로 **엔비디아는 1Q×4 PER {{LIVE:nvda_per1qx4}}(4Q {{LIVE:nvda_per4q}}), TSMC는 1Q×4 {{LIVE:tsm_per1qx4}}, 삼성전자는 {{LIVE:samsung_per1qx4}}, SK하이닉스는 4Q {{LIVE:skhynix_per4q}}**까지 내려앉은 반면, 고PER AMD({{LIVE:amd_per1qx4}})와 적자 앤트로픽은 여전히 변동성 충격에 취약함이 드러남! **오늘 밤(12/23) 미 PCE 결과와 중국 보복 수위 발표를 확인하기 전까지 성급한 풀매수는 자제하되, 구글(4Q {{LIVE:google_per4q}})·NVDA·TSMC·삼성·SK 5대 저PER 코어의 공포 투매는 절대 금지**할 것!",
        "implicationHistory": [
            {"time": "12/23 08:00", "text": "📉 S&P 글로벌 엔비디아 신용등급 'AA→AA-(부정적)' 강등 + S.6088 블랙웰 18개월 법정 금지! SOX {{LIVE:sox_chg}}·NVDA {{LIVE:nvda_chg}}·앤트로픽 {{LIVE:anthropic_chg}} 급락 vs 구글 {{LIVE:google_chg}} 방어!"}
        ],
        "actionPoints": [
            "중국 상무부 대미 반도체·희토류 보복 조치 구체화 여부 및 트럼프 대통령 S.6088 서명 동향 주시",
            "고PER·적자 AI(AMD·앤트로픽) 추격 자제 — 구글(4Q {{LIVE:google_per4q}}) 방어력 활용 및 NVDA(1Q×4 {{LIVE:nvda_per1qx4}})·TSMC·삼성·SK 12/23 PCE 확인 후 분할 접근"
        ],
        "sources": ["S&P Global / SBS / 조선일보 / 파이낸셜뉴스 (Dec 22 S&P Global Ratings downgrades Nvidia long-term credit rating to 'AA-' from 'AA' with Negative outlook citing Management & Governance risks & export-control probes while affirming strong core business & A-1+ short-term rating)", "SCMP / VLSI.kr / XenoSpectrum / TheLec / BigGo (S.6088 codifies 18-month statutory ban on Blackwell exports to China, 150-day MATCH Act compliance deadline for allies incl. TSMC/ASML, penalties up to 4x transaction value; China's MOFCOM threatens retaliation)", "Yahoo Finance 실시간 ^SOX ({{LIVE:sox}}) / NVDA ({{LIVE:nvda}}) / TSM ({{LIVE:tsm}}) / GOOGL ({{LIVE:google}}) / AMD ({{LIVE:amd}}) / ANT ({{LIVE:anthropic}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}})"]
    },

    # ==========================================
    # 3. 거시경제 · 금리: 미 12월 소비자신뢰지수 '92.2' 쇼크 급락(직전 103.3) vs 10년물 5.01% 고착 · WTI $84.5 폭등! 오늘 밤(12/23) Q3 GDP·11월 PCE 심판대 (agenda_316)
    # ==========================================
    {
        "id": "agenda_316",
        "asOfDate": "2026-12-23",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "⚠️ [12/23 매크로 경고·미 12월 소비자신뢰지수 '92.2' 쇼크 급락(직전 103.3 대비 -11.1p 추락)!] 소비심리 급랭에도 미 10년물 {{LIVE:us10y}}(30년물 5.41%) 고착 + WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 급등 ➔ 스태그플레이션 경계음! 뉴욕 4연승 종료(나스닥 {{LIVE:nasdaq_chg}}·S&P {{LIVE:sp500_chg}} vs 다우 {{LIVE:dow_chg}} 방어주 피신) — 오늘 밤 22:30 Q3 GDP·11월 PCE 최종 심판!",
        "title": "[12/23 모닝·미 소비자신뢰지수 '92.2' 쇼크 추락 vs 10년물 {{LIVE:us10y}}·WTI {{LIVE:wti}} 급등!] 뉴욕 4연승 종료 · 다우 방어주 로테이션 — 오늘 밤 11월 PCE·Q3 GDP 최종 심판대",
        "subtitle": "가계 소비심리는 한 달 새 11p 넘게 꺾였는데 유가($84.5)와 국채금리(5.01%)는 오히려 뛰는 최악의 조합… 오늘 밤 22:30 KST PCE가 연말 장세 결정!",
        "chartImage": "assets/charts/agenda_316.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/23 미국 거시경제 스태그플레이션 경고등 & 오늘 밤(22:30 KST) PCE·GDP 관전 포인트",
            "subtitle": "12월 소비자신뢰지수 급락(103.3→92.2)과 5% 국채금리·$84 유가가 충돌하며 뉴욕증시가 4연승을 멈추고 방어주로 이동!",
            "center_label": "소비자신뢰 92.2 쇼크\n10Y 5.01% · 오늘 밤 11월 PCE",
            "badge_text": "12/23 22:30 PCE 대기",
            "nodes": [
                {"title": "미 12월 소비자신뢰지수 '92.2' 추락", "metric": "직전 103.3 ➔ 92.2 (-11.1p 쇼크)", "desc": "컨퍼런스보드 12월 소비자신뢰지수가 시장 예상치를 대폭 밑돌며 92.2로 급락 — 5% 고금리와 물가 압박이 가계 심리를 급속 냉각!", "color": "#e11d48"},
                {"title": "미 국채금리 5%대 고착 · 유가 급등", "metric": "10년물 {{LIVE:us10y}} · 2년 4.85% · 30년 5.41%", "desc": "경기 지표 부진에도 호르무즈발 WTI({{LIVE:wti}}, {{LIVE:wti_chg}}) 급등이 인플레 공포를 부채질하며 10년물 금리를 5% 위에 꽁꽁 묶어둠!", "color": "#ea580c"},
                {"title": "뉴욕 4연승 종료 & 방어주 로테이션", "metric": "나스닥 {{LIVE:nasdaq_chg}} · S&P {{LIVE:sp500_chg}} vs 다우 {{LIVE:dow_chg}}", "desc": "기술·반도체 투매로 나스닥({{LIVE:nasdaq}})이 25,000선을 하루 만에 반납한 반면, 전통 방어주 비중이 높은 다우({{LIVE:dow}})는 보합권 선방!", "color": "#7c3aed"},
                {"title": "오늘 밤 22:30 KST 'GDP · 11월 PCE'", "metric": "연준 최우선 물가 · 성탄절 직전 최종 분수령", "desc": "오늘 밤 발표될 3분기 GDP 최종치와 11월 근원 PCE 물가가 예상치를 밑돌아야 5% 금리가 꺾이고 연말 산타랠리가 재개 가능!", "color": "#0284c7"}
            ]
        },
        "keyMetrics": [
            {"label": "미 12월 소비자신뢰지수 & 채권 커브", "value": "소비자신뢰지수 92.2 (직전 103.3 대폭 하회) / 10Y {{LIVE:us10y}} · 2Y 4.85% · 30Y 5.41%", "change": "소비심리 급랭에도 유가 급등으로 금리가 내려오지 못하는 전형적 스태그플레이션 압박 신호!"},
            {"label": "12/22 뉴욕 3대 지수 마감 (4연승 종료)", "value": "S&P 500 {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) · 다우 {{LIVE:dow}}({{LIVE:dow_chg}})", "change": "나스닥 25,000선 하루 만에 반납 — 고금리·규제 악재 속 자금이 기술주에서 다우 방어주로 뚜렷하게 이동!"},
            {"label": "오늘 밤(12/23 22:30 KST) 최종 빅이벤트", "value": "미국 3분기 GDP 최종치 + 11월 근원 PCE 물가지수 동시 발표 (미 동부 08:30)", "change": "내일(12/24) 뉴욕장 조기 폐장 · 모레(12/25) 성탄 휴장 앞 사실상 올해 마지막 대형 거시 지표!"}
        ],
        "facts": [
            "현지시간 12월 22일 발표된 미국 컨퍼런스보드 **12월 소비자신뢰지수가 92.2로 곤두박질치며 직전월(103.3)과 시장 전망치를 크게 밑돌았습니다**(InvestingLive). 장기화한 5%대 고금리와 생활물가·유가 부담이 연말 소비 시즌 미국 가계의 체감 경기를 급격히 얼어붙게 만든 것으로 나타났습니다.",
            "문제는 경기 심리 악화에도 채권 금리가 전혀 떨어지지 않았다는 점입니다. 호르무즈 유조선 피격으로 **WTI 유가가 +3%대 급등({{LIVE:wti}})**하며 인플레이션 재점화 우려를 자극하자, **미국 10년물 국채금리는 {{LIVE:us10y}}(장중 5.02%), 2년물은 4.85%, 30년물은 5.41%**의 고점권에 단단히 묶여 있었습니다(CEO Economy).",
            "결국 뉴욕증시는 4거래일 연속 상승세를 마감했습니다. 반도체 폭락 직격탄을 맞은 **나스닥 종합지수가 {{LIVE:nasdaq_chg}} 하락한 {{LIVE:nasdaq}}**로 25,000선을 하루 만에 반납했고 **S&P 500은 {{LIVE:sp500}}({{LIVE:sp500_chg}})**에 마쳤습니다. 반면 자금이 헬스케어·필수소비재 등 방어 섹터로 대피하며 **다우존스 산업평균지수는 {{LIVE:dow}}({{LIVE:dow_chg}})**로 사실상 보합을 지켰습니다. 시장은 이제 **오늘 밤 22:30 KST(미 동부 08:30) 발표될 3분기 GDP 최종치와 11월 근원 PCE 물가지수**에 모든 시선을 집중하고 있습니다."
        ],
        "previousImplication": "미 10년물 5.01% 돌파 국면에서 오늘 밤(12/22) 소비자신뢰지수와 내일(12/23) 11월 PCE 결과에 따라 채권·고PER 성장주 비중을 정교하게 조절할 것을 권고함 (12/22 모닝).",
        "newCatalyst": "12/22 미 12월 소비자신뢰지수 92.2 쇼크 추락(직전 103.3) + 10년물 {{LIVE:us10y}}·30년물 5.41% 고착 + 뉴욕 4연승 종료(나스닥 {{LIVE:nasdaq_chg}} vs 다우 {{LIVE:dow_chg}}) ➔ 오늘 밤 22:30 Q3 GDP·11월 PCE 임박.",
        "updatedImplication": "**'소비심리 92.2 급랭 + 유가 $84.5 급등 + 국채 10년물 5.01% 고착'**은 시장이 가장 싫어하는 **미니 스태그플레이션 경계 구도**임! 만약 **오늘 밤(22:30 KST) 11월 근원 PCE 물가**가 예상치를 상회하면 미 10년물이 5.10%+로 치솟으며 성장주 2차 조정이 불가피하고, 반대로 PCE가 예상에 부합·하회하면 소비심리 부진이 연준의 조기 완화 명분으로 재해석되며 급반등이 나올 수 있음! **오늘 밤 22:30 PCE 숫자를 확인하기 전까지 공격적 베팅을 멈추고, 현금·방어주(다우·헬스케어·금)·초저PER 실적 코어의 균형 방어 태세를 유지**할 것!",
        "implicationHistory": [
            {"time": "12/23 08:00", "text": "⚠️ 미 12월 소비자신뢰지수 '92.2' 쇼크 추락(직전 103.3) vs 10년물 {{LIVE:us10y}}·WTI {{LIVE:wti}} 급등! 뉴욕 4연승 종료 — 오늘 밤 22:30 Q3 GDP·11월 PCE 최종 심판!"}
        ],
        "actionPoints": [
            "오늘(12/23) 밤 22:30 KST 미국 11월 근원 PCE 물가 및 Q3 GDP 최종치 결과 확인 후 연말 포지션 방향 확정",
            "스태그플레이션 경계 구간 — 고부채·적자 성장주 비중 축소 유지, 방어 섹터·현금 여력 확보"
        ],
        "sources": ["InvestingLive / CEO Economy / Economic Times / TheStreet (Dec 22 US market close: S&P 500 7,318.07 -0.42%, Nasdaq 24,745.98 -1.08%, Dow 49,781.23 -0.04%; Dec Conference Board Consumer Confidence tumbles to 92.2; 2Y ~4.85%, 10Y ~5.02%, 30Y ~5.41%; Q3 GDP final & Nov Core PCE due Dec 23 8:30 AM ET)", "Yahoo Finance 실시간 ^GSPC ({{LIVE:sp500}}) / ^IXIC ({{LIVE:nasdaq}}) / ^DJI ({{LIVE:dow}}) / ^TNX ({{LIVE:us10y}}) / CL=F ({{LIVE:wti}})"]
    },

    # ==========================================
    # 4. 전쟁 · 지정학 · 방산 · 원자재 & 금($/oz): 호르무즈 유조선 재피격에 WTI $84.52(+3.15%) 폭등! 트럼프–아이젠코트 마러라고 비공개 담판 진행 & 국제 금 $3,615 방어 (agenda_317)
    # ==========================================
    {
        "id": "agenda_317",
        "asOfDate": "2026-12-23",
        "category": "geopolitics",
        "categoryLabel": "전쟁 · 지정학 · 방산 · 원자재",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🛢️ [12/23 원자재·지정학 속보·호르무즈 유조선 재피격 충격에 WTI 유가 {{LIVE:wti}}({{LIVE:wti_chg}}) '$84.5' 급등 돌파!] 트럼프–이스라엘 아이젠코트 총리 마러라고 비공개 회담 진행(이란 정밀 봉쇄·연간 $38억 군사지원 2028년 유지 담판 · 48시간 방미 후 성명 예정) — 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,600 지지 방어 · 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) 반등!",
        "title": "[12/23 모닝·호르무즈 유조선 재피격에 WTI {{LIVE:wti}}({{LIVE:wti_chg}}) '$84.5' 급등 돌파!] 트럼프–아이젠코트 마러라고 비공개 담판($38억 방위지원·이란 전략) vs 국제 금 {{LIVE:gold}} $3,600 사수",
        "subtitle": "이란전 확전 차단 원하는 아이젠코트 vs 호르무즈 해상 타격 격화… 유가 3%대 급등이 미 10년물 5% 고착과 스태그플레이션 공포의 진원지로 부상!",
        "chartImage": "assets/charts/agenda_317.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "wti",
            "title": "WTI 원유 선물(CL=F, $/bbl) 호르무즈 유조선 피격 속 $84 돌파 급등 추이 ({{LIVE:wti}})",
            "subtitle": "실시간 API 연동 차트 · 중동 해운 공격 격화로 하루 만에 {{LIVE:wti_chg}} 급등하며 {{LIVE:wti}}(1개월 +5.43%) 기록!",
            "labels": ["12/13", "12/14", "12/15", "12/16", "12/17", "12/18", "12/19", "12/20", "12/21", "12/22"],
            "values": [79.8, 80.2, 80.9, 81.1, 80.7, 81.2, 81.2, 81.2, 81.8, 84.5],
            "unit": "$",
            "color": "#ea580c",
            "benchmark_val": 84.0,
            "benchmark_label": "돌파한 $84.0 저항선",
            "badge_text": "LIVE {{LIVE:wti}}"
        },
        "keyMetrics": [
            {"label": "국제 유가 급등 충격 (TheStreet·Yahoo)", "value": "WTI {{LIVE:wti}} ({{LIVE:wti_chg}} · 최근 1개월 +5.43% 급등)", "change": "호르무즈 해협 유조선 재피격 보도에 하루 만에 +3%대 급등 — 인플레 우려 직결되며 10년물 5%대 고정!"},
            {"label": "마러라고 미-이스라엘 비공개 정상회담 (Axios·CNN)", "value": "트럼프–아이젠코트 비공개 실무 담판 진행(48시간 방미 후 공식 성명 예상)", "change": "아이젠코트, 전면 지상전 회피·이란 핵/미사일 정밀 차단 및 '연간 $38억 미 군사지원 2028년 유지' 요청!"},
            {"label": "국제 금($/oz) · 구리 실시간 시세", "value": "국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) · 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) · DXY {{LIVE:dxy}}", "change": "국제 금은 5% 국채금리·강달러 압박에도 $3,600 핵심 방어선 위에서 안전자산 지위 유지!"}
        ],
        "facts": [
            "호르무즈 해협 일대에서 유조선을 겨냥한 공격이 재차 불거지면서 **WTI 원유 선물이 하루 만에 {{LIVE:wti_chg}} 급등한 배럴당 {{LIVE:wti}}**(최근 1개월 +5.43%)를 기록하며 84달러 저항선을 단숨에 뚫어냈습니다(TheStreet·Yahoo Finance). 유가의 가파른 재상승은 간밤 미국 10년물 국채금리({{LIVE:us10y}})가 부진한 소비지표에도 5%대 아래로 내려오지 못하게 막은 핵심 원인이 됐습니다.",
            "한편 플로리다 마러라고에서 열린 **도널드 트럼프 미국 대통령과 가디 아이젠코트 이스라엘 총리의 첫 정상회담은 즉각적 공동 기자회견 없이 비공개 실무 담판 형태로 진행**되고 있습니다(Al-Monitor·CNN·The Guardian). 보도에 따르면 아이젠코트 총리는 전임 네타냐후 정부보다 표적화된 전략을 내세워 **'끝없는 지역 지상전은 피하되 이란 핵·미사일·대리세력을 정밀 차단하는 방안'**과 **'트럼프의 가자 20개항 평화안·시리아 외교 트랙'**을 논의하며, 특히 **연간 38억 달러 규모의 미국 군사지원 체계를 2028년까지 유지**해 달라고 요청한 것으로 전해졌습니다. 구체적 공동 성명은 아이젠코트 총리의 48시간 방미 일정 종료 전후 공개될 전망입니다.",
            "귀금속 및 산업금속 시장에서는 **국제 금(Gold) 선물이 달러 강세({{LIVE:dxy}})와 5% 국채금리 부담에 {{LIVE:gold_chg}} 밀린 온스당 {{LIVE:gold}}**를 기록했으나 중동 전쟁 프리미엄 덕분에 **$3,600 지지선**은 지켜냈습니다. **구리 선물은 {{LIVE:copper_chg}} 반등한 파운드당 {{LIVE:copper}}**로 회복세를 보였습니다."
        ],
        "previousImplication": "마러라고 정상회담 공식 성명 전까지 유가·방산 방향성 베팅을 자제하고 국제 금 $3,600 지지선 테스트 구간에서 헤지 비중을 유지할 것을 권고함 (12/22 이브닝).",
        "newCatalyst": "12/22 호르무즈 유조선 재피격에 WTI {{LIVE:wti}}({{LIVE:wti_chg}}) $84.5 급등 돌파 + 마러라고 비공개 담판(이란 정밀 차단·연간 $38억 군사지원 2028년 유지 논의) + 국제 금 {{LIVE:gold}} $3,600 방어.",
        "updatedImplication": "**WTI {{LIVE:wti}}(+3.15%) 돌파**는 오늘 밤(12/23) PCE 물가와 맞물려 글로벌 증시의 가장 위협적인 복병으로 떠올랐음! 만약 **마러라고 회담 종료 후 공개될 백악관·이스라엘 공동 발표**에서 아이젠코트 총리가 원한 **'전면전 회피·외교적 출구 및 가자 20개항 진전'**이 확인되면 유가($84.5)가 빠르게 식으며 주식·채권 시장에 천군만마가 될 것이고, 반대로 회담 결렬·추가 공습이 나오면 WTI $88~90 돌파로 5% 고금리 충격이 장기화됨! **에너지·K-방산·금({{LIVE:gold}}) 3종 실물 헤지 비중을 절대 줄이지 말고 마러라고 공식 브리핑을 주시**할 것!",
        "implicationHistory": [
            {"time": "12/23 08:00", "text": "🛢️ 호르무즈 유조선 재피격에 WTI {{LIVE:wti}}({{LIVE:wti_chg}}) '$84.5' 급등 돌파! 마러라고 비공개 담판($38억 방위지원·이란 전략) 진행 속 국제 금 {{LIVE:gold}} $3,600 사수!"}
        ],
        "actionPoints": [
            "아이젠코트 총리 48시간 방미 종료 직후 백악관·이스라엘 마러라고 회담 공식 성명(이란 봉쇄·가자 평화안) 즉시 확인",
            "WTI {{LIVE:wti}} 추가 급등(배럴당 $85+ 돌파) 시 인플레 재자극 대비 — 금({{LIVE:gold}})·K-방산·에너지 헤지 유지"
        ],
        "sources": ["TheStreet / Yahoo Finance (Dec 22 WTI crude surges +3.15% past $84/bbl on renewed Strait of Hormuz tanker attacks; Gold slips ~0.55% holding above $3,600/oz; Copper rebounds +1.20%)", "Al-Monitor / CNN / The Guardian / Alhurra / Times of Israel (Dec 22-23 Trump and Israeli PM Gadi Eisenkot hold closed-door working talks at Mar-a-Lago without immediate joint presser; Eisenkot seeks targeted Iran containment without open-ended ground war, Gaza 20-point plan, Syria diplomacy & preserving $3.8B/yr US military aid through 2028)", "Yahoo Finance 실시간 CL=F ({{LIVE:wti}}) / GC=F ({{LIVE:gold}}) / HG=F ({{LIVE:copper}}) / DX-Y.NYB ({{LIVE:dxy}}) / ^TNX ({{LIVE:us10y}})"]
    },

    # ==========================================
    # 5. 비트코인 95%+: 성탄절 얇은 호가창 속 6,522만원(+8.80% · $48,693) '$48K' 숏스퀴즈 급등 돌파! 직전 ETF -$2.17억 유출 & 12/25 $96억 옵션 만기 극한 변동성 (agenda_318)
    # ==========================================
    {
        "id": "agenda_318",
        "asOfDate": "2026-12-23",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "⚡ [12/23 새벽 급변·비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 단숨에 6,500만원·$48K 숏스퀴즈 급등 돌파!] 직전 12/21 미 현물 ETF -$2.167억 순유출(12월 누적 -$19억)에 숏이 쏠린 틈을 타 코인글래스 경고 구간($48K~$50K 대규모 숏 청산 벽)으로 폭주 — 오늘 밤 PCE & 12/25 $96억(미결제 43%+) 데리빗 옵션 만기 앞 극단 변동성 경계!",
        "title": "[12/23 모닝·비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) '6,500만원·$48K' 숏스퀴즈 급등!] 직전 ETF -$2.17억 유출 딛고 대규모 숏 청산 구간 돌파 — 12/25 $96억 옵션 만기 극한 변동성",
        "subtitle": "어제 아침 5,999만원에서 하루 만에 +520만원 급등… 12월 ETF -$19억 이탈·5% 금리 속 연말 얇은 호가창 파생 청산 장세, 추격·레버리지 절대 금지!",
        "chartImage": "assets/charts/agenda_318.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인(BTC-KRW, 만원) 6,500만원($48K) 숏스퀴즈 급등 돌파 실시간 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · 성탄절 얇은 호가창과 $48K~$50K 숏 청산 구간 진입으로 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 급등!",
            "labels": ["12/14", "12/15", "12/16", "12/17", "12/18", "12/19", "12/20", "12/21", "12/22", "12/23"],
            "values": [6214, 6088, 5929, 6110, 6010, 6336, 6226, 6016, 6103, 6522],
            "unit": "만원",
            "color": "#059669",
            "benchmark_val": 6500.0,
            "benchmark_label": "돌파한 6,500만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "비트코인 12/23 아침 실시간 급등 시세", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) · 최근 1개월 {{LIVE:btc_1m}}", "change": "전일 아침 저점 5,999만원($45K 하회) 대비 단 24시간 만에 +520만원 급등하며 $48,000 저항선 돌파!"},
            {"label": "직전 미 현물 ETF 수급 현실 (Bitcoin.com·IG)", "value": "12/21 일간 -$2.167억 순유출(IBIT·FBTC 주도) · 12월 누적 약 -$19억 유출", "change": "현물 기관 자금은 아직 유출 우위 — 이번 급등이 펀더멘털 전환보다 연말 얇은 유동성 숏스퀴즈 성격이 짙음을 시사!"},
            {"label": "파생 청산 벽 & 12/25 초거대 옵션 만기", "value": "코인글래스 $48,000~$50,000 숏 청산 밀집 구간 / 12/25 데리빗 $96억 옵션 만기", "change": "성탄절 만기 옵션이 전체 미결제약정의 43% 초과 — 오늘 밤 PCE와 맞물려 양방향 수억 달러 청산 급등락 주의!"}
        ],
        "facts": [
            "어제 아침 5,999만 원까지 밀리며 6,000만 원 붕괴 위기에 처했던 **비트코인이 12월 23일 아침 실시간 시세 기준 {{LIVE:btc_chg}} 급등한 {{LIVE:btc}}({{LIVE:btc_usd}})**로 단숨에 6,500만 원과 48,000달러 저항선을 뚫어냈습니다(Yahoo Finance). 1개월 누적 낙폭도 {{LIVE:btc_1m}}로 빠르게 축소됐습니다.",
            "흥미로운 점은 직전 현물 기관 수급이 여전히 매도 우위였다는 사실입니다(Bitcoin.com·AltcoinBuzz). 12월 21일(월) 하루에만 미국 현물 비트코인 ETF에서 블랙록(IBIT)과 피델리티(FBTC) 주도로 약 **2억 1,670만 달러가 순유출**되며 12월 누적 순유출액이 약 **19억 달러**에 달했습니다.",
            "그럼에도 가격이 단숨에 48,000달러대로 치솟은 배경에는 **연말 성탄절 주간의 극도로 얇은 호가창과 파생 포지션 쏠림**이 자리하고 있습니다(Crypto.news·Pluang). 코인글래스(CoinGlass) 청산 히트맵상 **$48,000~$50,000 저항 구간에 막대한 숏(공매도) 포지션이 밀집**돼 있었고, 특히 **12월 25일 성탄절에 예정된 데리빗(Deribit) 96억 달러 규모 비트코인 옵션 만기(전체 미결제약정의 43% 이상)**를 앞두고 대규모 헤지·숏 청산 물량이 맞물리며 단기 변동성이 폭발했습니다."
        ],
        "previousImplication": "5,999만원 이탈 위기에서 공포 투매하지 말고 비트코인 95%+ 무레버리지 현물 코어를 유지하되, PCE와 성탄절 옵션 만기 전까지 레버리지·추격 매수를 금지할 것을 권고함 (12/22 이브닝).",
        "newCatalyst": "12/23 아침 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $48K·6,500만원 숏스퀴즈 급등 돌파 vs 직전 12/21 ETF -$2.17억 유출(12월 -$19억) & 12/25 $96억(미결제 43%+) 데리빗 옵션 만기 D-2.",
        "updatedImplication": "어제 **5,999만 원 바닥 공포에서 현물 코어를 팔지 않고 지켜낸 원칙이 단 하루 만에 +520만 원(+8.8%) 급등으로 완벽히 보답**받음! 그러나 지금 **6,500만 원($48.7K) 추격 매수는 금물**임! 직전 현물 ETF가 여전히 -$2.17억 유출 상태인 데다 **$48,000~$50,000 저항 벽** 위에서는 오늘 밤(22:30 KST) **미 11월 PCE 결과**와 **모레(12/25) $96억 옵션 만기(전체 미결제 43%+)** 전후로 격렬한 양방향 흔들기(휩소)가 나올 수 있음! **기존 비트코인 95%+ 무레버리지 현물만 차분히 보유하며 12/25 옵션 만기 통과 및 ETF 순유입 전환을 확인**할 것!",
        "implicationHistory": [
            {"time": "12/23 08:00", "text": "⚡ 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 6,500만원·$48K 숏스퀴즈 급등 돌파! 직전 ETF -$2.17억 유출 & 12/25 $96억 옵션 만기 앞 추격 금지!"}
        ],
        "actionPoints": [
            "6,500만원($48.7K) 급등 구간 추격 매수 및 선물·레버리지·알트코인 전면 금지 — 기존 비트코인 95%+ 현물 코어만 유지",
            "오늘 밤(12/23 22:30) 미 PCE 발표와 모레(12/25) $96억 데리빗 옵션 만기 이후 미 현물 ETF 순유입 전환 여부 확인"
        ],
        "sources": ["Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}}) / BTC-USD ({{LIVE:btc_usd}}) / DX-Y.NYB ({{LIVE:dxy}})", "Bitcoin.com / IG / AltcoinBuzz (Dec 21 US spot BTC ETFs post -$216.7M net outflow led by IBIT & FBTC; Dec cumulative outflows ~$1.9B)", "Crypto.news / Pluang / CryptoPotato (CoinGlass heatmaps highlight dense short liquidation cluster at $48,000-$50,000 resistance wall; $9.6B Deribit BTC options expiry on Dec 25 represents over 43% of total open interest)"]
    },

    # ==========================================
    # 6. 한·미 증시 · 산업 · 세테크 & 부동산 공시: 12/23 한국장 개장 프리뷰(SOX -4.57% 선반영 검증 vs Starship 더블 캐치) + 2027 코스피 전망(4,300~9,000) & 3기 신도시 부천대장 933가구 수주 (agenda_319)
    # ==========================================
    {
        "id": "agenda_319",
        "asOfDate": "2026-12-23",
        "category": "equities",
        "categoryLabel": "한·미 증시 · 산업 · 세테크",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🇰🇷 [12/23(수) 한국장 개장·전망 프리뷰] 간밤 SOX {{LIVE:sox_chg}}·NVDA {{LIVE:nvda_chg}}·S&P 신용강등 충격의 전일 선반영 여부 검증(삼성 1Q×4 {{LIVE:samsung_per1qx4}} · SK 4Q {{LIVE:skhynix_per4q}}) vs 'Starship 더블 캐치' 우주·방산 랠리 & 원/달러 {{LIVE:usdkrw}} 소폭 진정! + 증권사 2027년 코스피 전망(상단 7,500~9,000) & 3기 신도시 부천대장 933가구(1,311억) 착공!",
        "title": "[12/23 모닝·코스피 5,173 바닥 확인전!] 간밤 SOX {{LIVE:sox_chg}} 충격 선반영 검증 vs 'Starship 더블 캐치' 우주·방산 반격 — 증권가 2027 코스피 상단 7,500~9,000 전망 & 부천대장 933가구 착공",
        "subtitle": "어제 삼성 -4.3%·SK -6.1% 급락으로 S.6088 악재 상당 부분 선반영… 외국인 13일 순매도 진정 여부와 연말 배당·세테크 D-2 핵심 점검!",
        "chartImage": "assets/charts/agenda_319.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/23(수) 한국 증시 개장 4대 관전 포인트 & 2027년 코스피 전망·신도시 공급 공시",
            "subtitle": "간밤 미국 반도체 급락 여진과 SpaceX 더블 캐치·원/달러 진정이 교차하는 성탄 휴장 D-2 종목 장세!",
            "center_label": "12/23 코스피 5,173 방어\nSOX 여진 vs 우주·저PER",
            "badge_text": "12/23 수요일 개장",
            "nodes": [
                {"title": "반도체 '악재 선반영' 바닥 테스트", "metric": "삼성 {{LIVE:samsung_per1qx4}} · SK {{LIVE:skhynix_per4q}}", "desc": "어제 삼성전자({{LIVE:samsung}})·SK하이닉스({{LIVE:skhynix}})가 S.6088을 선반영해 급락한 만큼, 오늘 장 초반 미국장 여진 후 저가매수 유입 여부가 핵심!", "color": "#e11d48"},
                {"title": "우주항공 · 방산 · 바이오 대안 부각", "metric": "Starship 더블캐치 + WTI {{LIVE:wti}}", "desc": "반도체가 숨을 고르는 사이 SpaceX 1·2단 완전 포획 대성공, 유가 $84.5 급등, 다우 방어주 선방이 우주·방산·바이오 순환매 지지!", "color": "#059669"},
                {"title": "증권가 2027년 코스피 전망 밴드", "metric": "전망 하단 4,300~5,100 · 상단 7,500~9,000", "desc": "국내 대형 증권사들은 2027년 상반기 물가·금리 진정과 주주환원 강화를 전제로 코스피 상단 7,500~9,000 반등 시나리오를 제시!", "color": "#0284c7"},
                {"title": "3기 신도시 부천대장 933가구 착공", "metric": "남광토건 1,311억 수주(12/30 착공)", "desc": "조달청·LH 발주 부천대장 A-11·A-15BL 17개동 933가구 공사가 12월 30일 착공(2029/11 준공) 확정되며 수도권 공공분양 공급 가시화!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "12/23 개장 전 국내 증시 핵심 기준", "value": "코스피 직전 {{LIVE:kospi}} · 코스닥 {{LIVE:kosdaq}} · 원/달러 {{LIVE:usdkrw}}", "change": "전일 외국인 1.13조(13거래일 연속) 순매도 충격 속 야간 환율 소폭 진정 — 장 초반 5,100pt 지지선 점검!"},
            {"label": "국내 대형 증권사 2027년 코스피 전망 (연합뉴스)", "value": "전망 하단 4,300~5,100pt · 전망 상단 7,500~9,000pt 제시", "change": "2027년 상반기 물가·금리 안정과 기업 밸류업·주주환원 확대가 핵심 상승 동력으로 꼽힘!"},
            {"label": "수도권 3기 신도시 공급 공시 (서울파이낸스)", "value": "LH 부천대장 A-11·A-15BL 933가구(17개동 · 1,311억 원) 남광토건 수주", "change": "2026년 12월 30일 착공 ~ 2029년 11월 준공 예정 — 수도권 공공주택 실착공 스케줄 본격화!"}
        ],
        "facts": [
            "12월 23일(수) 한국 증시는 간밤 미국 필라델피아 반도체지수({{LIVE:sox}}, {{LIVE:sox_chg}}) 급락과 S&P의 엔비디아 신용등급 강등 여파를 소화하며 **코스피 직전 종가 {{LIVE:kospi}} 부근에서 바닥 확인전**에 돌입합니다(파이낸셜타임스·KB증권). 다만 어제 한국장이 이미 S.6088 악재를 선반영해 삼성전자와 SK하이닉스가 4~6%대 급락했고 원/달러 환율도 간밤 {{LIVE:usdkrw}}로 소폭 진정된 만큼, 개장 초반 매물 소화 이후 저가 매수 유입과 **외국인 13거래일 연속 순매도 행진의 둔화 여부**가 최대 관건입니다.",
            "업종별로는 반도체 대형주가 오늘 밤 미 11월 PCE 발표를 앞두고 숨을 고르는 가운데, 새벽 **SpaceX Starship 인류 최초 1·2단 더블 캐치 대성공** 소식과 유가 84.5달러 급등, 미국 다우 방어주 선방에 힘입어 **우주항공·방산·제약바이오** 중심의 차별화 순환매가 펼쳐질 전망입니다(조선일보). 아울러 금융투자업계 집계에 따르면 국내 주요 대형 증권사들은 **2027년 코스피 전망 밴드로 하단 4,300~5,100, 상단 7,500~9,000**을 제시하며 내년 상반기 금리 안정과 주주환원 강화에 따른 재도약 시나리오를 주목했습니다(연합뉴스).",
            "국내 부동산·건설 부문에서는 **남광토건이 조달청(LH 수요)으로부터 수도권 3기 신도시인 경기 부천시 오정구 대장동 '부천대장 A-11BL·A-15BL' 아파트 건설공사(17개동 933가구 · 약 1,311억 원 규모)**를 수주했다고 공시했습니다(서울파이낸스). 공사는 오는 12월 30일 착공해 2029년 11월 준공될 예정으로, 서울 매매 조정·전월세 불안 속 3기 신도시 실착공 공급이 가시화되고 있습니다."
        ],
        "previousImplication": "미 반도체 본장 낙폭 소화와 외국인 13일 연속 순매도 진정을 확인한 뒤 5,050~5,150pt 구간에서 단계적 분할 접근할 것을 권고함 (12/22 이브닝).",
        "newCatalyst": "12/23 SOX {{LIVE:sox_chg}}·엔비디아 신용강등 여진 vs 어제 급락 선반영·Starship 더블캐치 호재·원/달러 {{LIVE:usdkrw}} 진정 + 증권가 2027 코스피 전망(하단 4,300~5,100 · 상단 7,500~9,000) & 부천대장 933가구(1,311억) 착공 공시.",
        "updatedImplication": "어제 삼성전자(1Q×4 {{LIVE:samsung_per1qx4}})와 SK하이닉스(4Q {{LIVE:skhynix_per4q}})가 선제 급락한 데다 **코스피 {{LIVE:kospi}}가 이미 증권가 2027년 전망 하단 상부(5,100선)**에 바짝 근접했으므로, 오늘 장 초반 미국장 여진으로 **5,050~5,120pt가 일시 눌리더라도 공포 투매는 절대 금지**할 것! 단, **오늘 밤 22:30 KST 미 11월 PCE 물가**와 **내일(12/24)·모레(12/25 성탄 휴장)** 연휴를 앞두고 있으므로, 오늘은 공격적 레버리지보다 **① 연말 배당 기준일·ISA/연금저축 세액공제 납입 최종 완료, ② 우주·방산·바이오 바벨 점검, ③ 5,100선 이하 초저PER 반도체 소액 분할**에 집중하는 것이 가장 현명함!",
        "implicationHistory": [
            {"time": "12/23 08:00", "text": "🇰🇷 SOX {{LIVE:sox_chg}} 여진 속 코스피 {{LIVE:kospi}} 선반영 바닥 시험 vs 'Starship 더블캐치' 우주·방산 반격! 2027 코스피 전망 상단 7,500~9,000 & 부천대장 933가구 착공!"}
        ],
        "actionPoints": [
            "오늘(12/23) 장 초반 SOX 여진 속 코스피 5,100선 지지 및 외국인 13일 연속 순매도 둔화 여부 확인",
            "12/25 성탄 휴장·연말 폐장 앞 ISA·연금저축 세액공제 한도 납입 및 연말 배당 기준일(배당락) 최종 점검"
        ],
        "sources": ["연합뉴스 / 파이낸셜타임스 / KB증권 / 조선일보 (2026.12.23 국내 대형 증권사 2027년 코스피 전망 밴드 하단 4,300~5,100 · 상단 7,500~9,000 제시; 배당 기준일 변경·반도체 소부장·바이오 관심 분산)", "서울파이낸스 (2026.12.23 남광토건, 조달청/LH 부천대장 A-11·A-15BL 아파트 17개동 933가구 건설공사 1,311억 원 수주 공시 — 2026/12/30 착공 ~ 2029/11 준공)", "Yahoo Finance/Naver 실시간 ^KS11 ({{LIVE:kospi}}) / ^KQ11 ({{LIVE:kosdaq}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}}) / KRW=X ({{LIVE:usdkrw}}) / ^SOX ({{LIVE:sox}})"]
    }
]
