# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 회차 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 미래기술 · 우주: SpaceX Starship 16차 발사 성공 & V3 Super Heavy 부스터 최초 '메카질라' 포획 대성공! 오늘 2단 상단 포획 도전 (agenda_302)
    # ==========================================
    {
        "id": "agenda_302",
        "asOfDate": "2026-12-22",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 바이오",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🚀 [12/22 새벽 쾌거·SpaceX Starship 16차 발사 대성공 & '버전 3(V3) Super Heavy 부스터' 인류 최초 메카질라 포획 성공!] 24시간 전 지상 누출 중단 딛고 이륙 6분 30초 만에 발사탑 완벽 포획 + Ship 43 궤도 진입(Starlink V3 24기 전개) ➔ 오늘(12/22) 역사상 최초 '2단 상단 귀환·포획(더블 캐치)' 최종 도전!",
        "title": "[12/22 모닝·SpaceX Starship 16차 발사 성공 & 'V3 부스터' 최초 메카질라 포획 쾌거!] Ship 43 궤도 진입 완료 ➔ 오늘 사상 첫 '2단 상단 포획(더블 캐치)' 도전",
        "subtitle": "전일 지상 추진제 누출 스크럽을 단 하루 만에 완벽 해결… 인류 최초 1·2단 완전 재사용(더블 캐치) 완성까지 마지막 관문만 남았다!",
        "chartImage": "assets/charts/agenda_302.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/22 우주 산업 분수령: SpaceX Starship Flight 16 발사·V3 부스터 포획 & 2단 귀환 일정",
            "subtitle": "현지 12/21 재도전서 1단 V3 Super Heavy 부스터를 발사 6.5분 만에 완벽 포획 — 오늘 2단 Ship 43까지 잡으면 완전 재사용 시대 공식 개막!",
            "center_label": "Starship 16차 발사 성공\nV3 부스터 포획 · 오늘 2단 도전",
            "badge_text": "12/22 V3 포획 성공",
            "nodes": [
                {"title": "24시간 만의 완벽한 재도전 이륙", "metric": "현지 12/21 Starbase 성공 발사", "desc": "하루 전 지상 추진제 계통 누출로 중단됐던 발사를 24시간 만에 정비해 텍사스 스타베이스에서 완벽히 이륙시켰습니다!", "color": "#059669"},
                {"title": "V3 Super Heavy 부스터 최초 포획", "metric": "발사 약 6분 30초 만에 메카질라 성공", "desc": "차세대 대형 버전 3(V3) Super Heavy 1단 부스터가 발사탑 젓가락 팔(Mechazilla)에 사상 최초로 정확히 안착했습니다!", "color": "#0284c7"},
                {"title": "2단 Ship 43 궤도 진입 · 위성 전개", "metric": "Starlink V3 위성 24기 탑재·궤도 안착", "desc": "2단 우주선(Ship 43)도 정상 궤도에 진입해 차세대 대용량 스타링크 V3 위성 24기 전개 임무에 돌입했습니다!", "color": "#7c3aed"},
                {"title": "오늘(12/22) 역사상 첫 '2단 상단 포획'", "metric": "완전 재사용(더블 캐치) 최종 관문", "desc": "오늘 예정된 2단 Ship 43의 대기권 재진입 및 발사탑 포획까지 성공할 경우, 글로벌 우주 발사 단가 혁명이 현실로 확정됩니다!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "Starship 16차 1단 회수 결과 (Space.com)", "value": "버전 3(V3) Super Heavy 부스터 발사 6.5분 만에 메카질라 최초 포획 성공", "change": "전일 지상 충전 설비 누출 스크럽 우려를 24시간 만에 일축 — 차세대 V3 하드웨어 신뢰성 입증!"},
            {"label": "2단 Starship(Ship 43) 임무 진행 현황", "value": "궤도 진입 성공 · Starlink V3 위성 24기 전개 수행 중", "change": "오늘(12/22) 역사상 최초의 2단 상단 귀환·발사탑 포획(더블 캐치) 최종 시도 예정!"},
            {"label": "우주항공·위성 섹터 투자 파급력", "value": "전일 스크럽 실망 매물 되돌림 + 글로벌 우주 발사·위성통신 모멘텀 재점화", "change": "저궤도(LEO) 위성·우주 부품·국방 위성 밸류체인 전반의 구조적 성장 스토리 재확인!"}
        ],
        "facts": [
            "전일 지상 추진제 주입 계통 누출로 발사 20분 전 중단됐던 **SpaceX Starship 16차 시험비행(Flight 16)**이 불과 24시간 만인 현지시간 12월 21일(한국시간 12월 22일 새벽) 텍사스 스타베이스에서 **성공적으로 이륙**했습니다(Space.com·SpacePolicyOnline).",
            "특히 발사 약 6분 30초 만에 **차세대 버전 3(V3) Super Heavy 1단 부스터가 발사탑의 '메카질라(Mechazilla)' 회수 팔에 사상 최초로 완벽하게 포획**되는 쾌거를 이뤘습니다. V3 부스터의 첫 회수 성공은 향후 대량 양산과 초저비용 반복 발사의 핵심 이정표로 평가됩니다.",
            "2단 우주선(Ship 43) 역시 정상적으로 궤도에 진입해 차세대 대용량 **스타링크(Starlink) V3 위성 24기 전개 임무**를 수행 중이며, 오늘(12월 22일) 인류 역사상 최초의 **2단 상단 우주선 귀환 및 발사탑 포획('더블 캐치')** 최종 도전에 나섭니다."
        ],
        "previousImplication": "전일 Starship 16차 이륙 20분 전 스크럽은 기체 결함이 아닌 지상 설비 점검이므로 우주 테마주 패닉 매도를 금지하고 12/22 새벽 재도전 결과를 확인하라고 권고함 (12/21 모닝).",
        "newCatalyst": "12/22 새벽 Starship 16차 발사 성공 + V3 Super Heavy 부스터 최초 메카질라 포획 완료 + Ship 43 궤도 진입 및 오늘(12/22) 2단 상단 포획 최종 도전 확정.",
        "updatedImplication": "어제 **'지상 누출 스크럽에 과민 투매하지 말라'**던 판단이 불과 24시간 만에 V3 부스터 최초 포획 대성공으로 완벽히 적중함! 오늘 예정된 **2단 Ship 43의 대기권 재진입 및 발사탑 포획까지 성공하면 '1·2단 완전 재사용'이라는 우주 경제의 게임체인저**가 현실화됨! 오늘 국내외 우주항공·저궤도 위성 밸류체인 강세가 예상되나, **2단 귀환·포획 결과(성공 vs 열차폐·착륙 변수)에 따른 장중 급등락**이 클 수 있으므로 추격 매수보다는 실적 검증 위성·방산 결합주 중심의 대응을 권고함!",
        "implicationHistory": [
            {"time": "12/22 08:00", "text": "🚀 SpaceX Starship 16차 발사 성공 & 'V3 Super Heavy 부스터' 최초 메카질라 포획 대성공! 오늘(12/22) 사상 첫 2단 상단 포획(더블 캐치) 최종 도전!"}
        ],
        "actionPoints": [
            "오늘(12/22) 예정된 2단 Ship 43 대기권 재진입 및 발사탑 포획('더블 캐치') 최종 성공 여부 실시간 확인",
            "우주 테마 단기 갭상승 추격 자제 — 위성통신·방산 실적이 뒷받침되는 우량 부품·시스템주 중심 선별 접근"
        ],
        "sources": ["Space.com / SpacePolicyOnline / Teslarati (Dec 21-22 SpaceX Starship Flight 16 successfully launches after Dec 20 scrub; achieves first-ever Mechazilla tower catch of Version 3 Super Heavy booster ~6.5 minutes post-liftoff; Ship 43 reaches orbit to deploy 24 Starlink V3 satellites ahead of Dec 22 upper-stage return and catch attempt)"]
    },

    # ==========================================
    # 2. 반도체 · AI 빅테크: 미 하원 '수출통제 현대화법(S.6088)' 331-0 만장일치 통과 → 트럼프 서명 직행! 60일 내 원격 클라우드 규제 포함 (agenda_303)
    # ==========================================
    {
        "id": "agenda_303",
        "asOfDate": "2026-12-22",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "⚖️ [12/22 새벽 입법 완료·미 하원까지 대중 AI칩 '수출통제 현대화법(S.6088)' 331 대 0 만장일치 통과 → 트럼프 대통령 서명 직행!] 15일 전 의회 통보·60일 내 '원격 클라우드 AI칩 접속 규제'·1년 내 위치추적 의무 확정! SOX {{LIVE:sox}}({{LIVE:sox_chg}})·AMD {{LIVE:amd_chg}}·앤트로픽 {{LIVE:anthropic_chg}} 약세 vs 구글 {{LIVE:google}}({{LIVE:google_chg}})·TSMC {{LIVE:tsm_chg}}·NVDA {{LIVE:nvda_chg}} 차별화!",
        "title": "[12/22 모닝·미 하원 'AI칩 수출통제법(S.6088)' 331-0 만장일치 가결 → 대통령 서명 직행!] 60일 내 원격 클라우드 접속까지 봉쇄 — 구글 {{LIVE:google_chg}}·TSMC {{LIVE:tsm_chg}} vs AMD {{LIVE:amd_chg}}·앤트로픽 {{LIVE:anthropic_chg}} 극명한 차별화",
        "subtitle": "상원 만장일치 하루 만에 하원 331 대 0 초고속 통과… 칩 밀반입 차단 넘어 해외 원격 GPU 클라우드 임대까지 규제망 확대!",
        "chartImage": "assets/charts/agenda_303.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/22 미 의회 'S.6088' 331-0 통과 확정: 4대 봉쇄 타임라인 & 빅테크 7종목 주가 차별화",
            "subtitle": "의회 표결 완료로 트럼프 서명만 남은 상태 — 클라우드 원격 접속(60일)·칩 위치추적(1년)이 새 변수로 부상!",
            "center_label": "미 하원 S.6088 331-0 가결\n트럼프 서명 직행 · 클라우드 규제",
            "badge_text": "12/22 하원 331-0 통과",
            "nodes": [
                {"title": "AI OVERWATCH: 60일 내 클라우드 규제", "metric": "15일 전 의회 통보 · 포괄허가 폐지", "desc": "중국·홍콩·마카오 수출 허가 15일 전 의회 사전 통보를 의무화하고, 법 발효 60일 내 연방기관이 '원격 클라우드 AI 칩 접속'까지 규제!", "color": "#e11d48"},
                {"title": "Chip Security: 1년 내 위치추적 탑재", "metric": "신뢰 서버 Ping · 현장 감사 의무", "desc": "첨단 AI 칩 제조사는 1년 안에 위치 검증·신뢰 서버 기반 ping 추적 또는 현장 감사 체계를 구축해 밀반입·우회 전용을 차단해야 함!", "color": "#ea580c"},
                {"title": "구글 {{LIVE:google_chg}} · TSMC {{LIVE:tsm_chg}} 강세", "metric": "구글 4Q {{LIVE:google_per4q}} · TSM {{LIVE:tsm_per1qx4}}", "desc": "자체 TPU 생태계를 보유한 구글({{LIVE:google}})과 글로벌 파운드리 절대 강자 TSMC({{LIVE:tsm}})·NVDA({{LIVE:nvda}}, {{LIVE:nvda_chg}})는 탄탄한 방어력 입증!", "color": "#059669"},
                {"title": "SOX {{LIVE:sox_chg}} · AMD · 앤트로픽 조정", "metric": "AMD {{LIVE:amd_chg}} · 앤트로픽 {{LIVE:anthropic_chg}}", "desc": "필라델피아 반도체({{LIVE:sox}})가 소폭 눌린 가운데 고밸류 AMD({{LIVE:amd_per1qx4}})와 최근 급등한 앤트로픽({{LIVE:anthropic}})은 차익 매물 소화!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "미 의회 S.6088 입법 절차 완전 종결", "value": "상원 만장일치(12/20) ➔ 하원 331-0 만장일치(12/21) ➔ 대통령 서명 대기", "change": "단 한 표의 반대도 없는 초당적 합의! 60일 내 원격 클라우드 규제 · 1년 내 칩 위치추적 탑재 공식 법제화!"},
            {"label": "12/21 뉴욕장 AI·반도체 5대 빅테크 마감", "value": "구글 {{LIVE:google}}({{LIVE:google_chg}}) · TSM {{LIVE:tsm}}({{LIVE:tsm_chg}}) · NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}})", "change": "반면 AMD {{LIVE:amd}}({{LIVE:amd_chg}}) · 앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) · SOX {{LIVE:sox}}({{LIVE:sox_chg}}) 약세 차별화!"},
            {"label": "7대 반도체·AI 종목 최신 분기 PER 비교", "value": "NVDA {{LIVE:nvda_per1qx4}} · 구글 4Q {{LIVE:google_per4q}} · TSM {{LIVE:tsm_per1qx4}} · 삼성 {{LIVE:samsung_per1qx4}} · SK {{LIVE:skhynix_per4q}}", "change": "미 10년물 5% 돌파와 수출통제 법제화 국면에서는 AMD({{LIVE:amd_per1qx4}})·적자 AI 대비 저PER 실적주의 우위가 극대화!"}
        ],
        "facts": [
            "미국 하원이 현지시간 12월 21일 대중국 첨단 AI 칩·장비 수출통제를 대폭 강화하는 **'2026 수출통제 현대화법(S. 6088)'을 찬성 331표, 반대 0표의 압도적 만장일치로 통과**시켰습니다(KVUE·TechTarget·ShiftDelete). 전일 상원 만장일치 통과에 이어 의회 절차가 하루 만에 완전히 끝나면서 법안은 이제 도널드 트럼프 대통령의 서명만을 남겨두게 됐습니다.",
            "확정된 법안에는 기존에 알려진 **AI OVERWATCH · Chip Security · MATCH · BLADE 4대 패키지**의 구체적 시행 시한이 명시됐습니다(W.Media·Seeking Alpha). ① 중국·홍콩·마카오향 첨단 칩 허가 시 **15일 전 의회 사전 통보 및 포괄허가 금지**, ② 연방기관이 **60일 이내에 해외 원격 클라우드 컴퓨팅을 통한 AI 칩 접속 규제안 마련**, ③ 칩 제조사가 **1년 이내에 위치 검증·신뢰 서버 ping 추적 또는 현장 감사 시스템 도입** 등이 핵심입니다.",
            "법안의 초고속 통과와 미 10년물 금리 5% 돌파가 겹친 뉴욕 정규장에서 반도체·AI 주가는 밸류에이션과 사업 모델에 따라 극명하게 갈렸습니다. **필라델피아 반도체지수({{LIVE:sox}}, {{LIVE:sox_chg}})**가 소폭 하락하고 **AMD({{LIVE:amd}}, {{LIVE:amd_chg}})**와 **앤트로픽({{LIVE:anthropic}}, {{LIVE:anthropic_chg}})**이 조정을 받은 반면, **구글({{LIVE:google}}, {{LIVE:google_chg}})**과 **TSMC({{LIVE:tsm}}, {{LIVE:tsm_chg}})**, **엔비디아({{LIVE:nvda}}, {{LIVE:nvda_chg}})**는 상승 마감하며 탄탄한 시장 지배력을 입증했습니다."
        ],
        "previousImplication": "미 상원 S.6088 만장일치 통과에 따라 하원 표결 속도와 엔비디아·장비주의 장중 변동성을 주시할 것을 권고함 (12/21 이브닝).",
        "newCatalyst": "12/21 미 하원 S.6088 331-0 만장일치 최종 가결(60일 내 원격 클라우드 접속 규제 · 1년 내 칩 위치추적 의무 확정) ➔ 뉴욕장 구글({{LIVE:google_chg}})·TSMC({{LIVE:tsm_chg}})·NVDA({{LIVE:nvda_chg}}) 강세 vs AMD({{LIVE:amd_chg}})·앤트로픽({{LIVE:anthropic_chg}})·SOX({{LIVE:sox_chg}}) 약세.",
        "updatedImplication": "하원 **331 대 0**이라는 기록적 표결은 **'미·중 AI 반도체 분리'가 돌이킬 수 없는 법적 상수**가 됐음을 의미하며, 특히 **'60일 내 원격 클라우드 접속 규제'** 조항이 포함돼 동남아·중동 임대 클라우드를 통한 중국 우회 수요까지 완전 봉쇄됨! 그럼에도 뉴욕 시장이 **엔비디아({{LIVE:nvda}} · 1Q×4 {{LIVE:nvda_per1qx4}})·TSMC({{LIVE:tsm_per1qx4}})·구글(4Q {{LIVE:google_per4q}})**을 끌어올리고 고PER AMD({{LIVE:amd_per1qx4}})·적자 앤트로픽을 매도한 점에 주목할 것 — **5% 금리+수출통제 시대에는 철저히 현금흐름이 검증된 저PER 실적 5대 코어(NVDA·TSMC·구글·삼성·SK)에만 집중**해야 함!",
        "implicationHistory": [
            {"time": "12/22 08:00", "text": "⚖️ 미 하원까지 대중 AI칩 통제법(S.6088) 331-0 만장일치 통과(60일 내 원격 클라우드 규제 포함)! 구글 {{LIVE:google_chg}}·TSMC {{LIVE:tsm_chg}}·NVDA {{LIVE:nvda_chg}} 상승 vs AMD·앤트로픽 조정!"}
        ],
        "actionPoints": [
            "트럼프 대통령 S.6088 최종 서명 및 60일 내 상무부 원격 클라우드 GPU 규제 세부안 발표 일정 추적",
            "고PER·적자 AI 종목(AMD {{LIVE:amd_per1qx4}}·앤트로픽) 추격 자제 — 저PER 실적 코어(NVDA·구글·TSMC·삼성·SK) 비중 유지"
        ],
        "sources": ["KVUE / TechTarget / ShiftDelete / W.Media / Seeking Alpha / Engadget (Dec 21 U.S. House passes S.6088 Export Controls Modernization Act 331-0 unanimously after Senate passage; heads to President Trump's desk; mandates 15-day congressional notice, 60-day remote cloud access rulemaking, 1-year chip location verification/ping tracking, MATCH & BLADE Acts)", "Yahoo Finance 실시간 ^SOX ({{LIVE:sox}}) / NVDA ({{LIVE:nvda}}) / TSM ({{LIVE:tsm}}) / GOOGL ({{LIVE:google}}) / AMD ({{LIVE:amd}}) / ANT ({{LIVE:anthropic}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}})"]
    },

    # ==========================================
    # 3. 거시경제 · 금리 & 금($/oz): 미 10년물 국채금리 5.01%(+0.62%) '5% 마지노선' 돌파! vs 나스닥 25,017 사상 첫 돌파 · 국제 금 $3,634(-1.18%) 후퇴 (agenda_304)
    # ==========================================
    {
        "id": "agenda_304",
        "asOfDate": "2026-12-22",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 [12/22 매크로 분수령·미 10년물 국채금리 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 마침내 '5.00%' 공식 돌파!] 고금리 충격에 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,630대 후퇴 vs 뉴욕증시 4연승 질주(나스닥 {{LIVE:nasdaq}} 사상 첫 25,000 돌파 · S&P {{LIVE:sp500}} · 다우 {{LIVE:dow}} 50,000 턱밑)! 오늘 밤 미 소비자신뢰지수 · 내일 Q3 GDP·11월 PCE 대기!",
        "title": "[12/22 모닝·미 10년물 국채금리 {{LIVE:us10y}} '5% 마지노선' 공식 돌파!] 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}})·비트코인 동반 압박 vs 나스닥 25,000 사상 첫 돌파(뉴욕 4연승)",
        "subtitle": "5% 국채금리가 무이자 자산(금·크립토)과 고PER 종목을 직격하는 사이, 대형 AI 실적주는 4거래일 연속 랠리… 내일(12/23) 11월 PCE가 진짜 심판대!",
        "chartImage": "assets/charts/agenda_304.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "us10y",
            "title": "미국 10년물 국채금리(^TNX, %) 심리적 임계선 5.00% 돌파 실시간 추이 ({{LIVE:us10y}})",
            "subtitle": "실시간 API 연동 차트 · 연준 긴축 장기화 경계로 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 5%대 진입 — 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) 압박!",
            "labels": ["12/12", "12/13", "12/14", "12/15", "12/16", "12/17", "12/18", "12/19", "12/20", "12/21"],
            "values": [4.90, 4.91, 4.92, 4.94, 4.95, 4.96, 4.97, 4.98, 4.98, 5.01],
            "unit": "%",
            "color": "#e11d48",
            "benchmark_val": 5.0,
            "benchmark_label": "심리적 임계선 5.00%",
            "badge_text": "LIVE {{LIVE:us10y}}"
        },
        "keyMetrics": [
            {"label": "미 국채금리 5% 돌파 & 안전자산 금 반응", "value": "미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) / 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) / DXY {{LIVE:dxy}}", "change": "미 10년물이 장중 5.02%까지 치솟으며 무이자 자산인 국제 금({{LIVE:gold}})이 -1%대 조정 직격탄!"},
            {"label": "뉴욕 3대 지수 4연승 (12/21 마감)", "value": "S&P 500 {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) · 다우 {{LIVE:dow}}({{LIVE:dow_chg}})", "change": "나스닥 25,000선 사상 첫 종가 안착 & 다우 50,000선까지 불과 약 200pt 남겨둔 강력한 연말 산타랠리!"},
            {"label": "성탄 주간 미국 2대 핵심 경제지표 일정", "value": "오늘 밤(12/22 10:00 ET) 12월 소비자신뢰지수 / 내일(12/23 08:30 ET) Q3 GDP·11월 PCE", "change": "소비자신뢰지수(직전 103.3)와 연준 선호 물가 11월 근원 PCE가 5% 국채금리의 연말 안착 여부를 결정!"}
        ],
        "facts": [
            "현지시간 12월 21일 채권시장에서 **미국 10년물 국채금리가 장중 5.02%까지 치솟은 뒤 {{LIVE:us10y}}({{LIVE:us10y_chg}})**에 마감하며 마침내 글로벌 금융시장의 심리적 마지노선인 **'5.00%'를 공식 돌파**했습니다(Nasdaq·CEO Economy). 연준(Fed)의 고금리 장기화 경계감과 중동발 유가 반등(WTI {{LIVE:wti}})이 채권 매도세를 자극했습니다.",
            "5% 국채금리의 즉각적 직격탄은 이자가 붙지 않는 자산으로 향했습니다. **국제 금(Gold) 선물은 {{LIVE:gold_chg}} 하락한 온스당 {{LIVE:gold}}**($3,625~$3,639대)로 밀려나며 최근 1개월 수익률도 약세권으로 내려왔고(Mining.com), 비트코인({{LIVE:btc}}) 역시 6,000만 원 턱밑까지 동반 압박을 받았습니다.",
            "반면 뉴욕 주식시장은 5% 국채금리 충격마저 대형 AI 실적 모멘텀으로 정면 돌파하며 **4거래일 연속 상승(산타랠리)**을 기록했습니다(조선일보·CEO Economy). **나스닥 종합지수가 {{LIVE:nasdaq_chg}} 오른 {{LIVE:nasdaq}}으로 사상 첫 25,000선 종가 안착**에 성공했고, **S&P 500은 {{LIVE:sp500}}({{LIVE:sp500_chg}})**, **다우지수는 {{LIVE:dow}}({{LIVE:dow_chg}})**로 50,000선 턱밑까지 올라섰습니다. 시장은 이제 **오늘 밤(12/22) 12월 컨퍼런스보드 소비자신뢰지수(직전 103.3)·리치먼드 연은 제조업지수**와 **내일 밤(12/23) 3분기 GDP 최종치 및 11월 근원 PCE 물가지수**를 주시하고 있습니다(New York Fed·Investing.com)."
        ],
        "previousImplication": "뉴욕 정규장에서 다우 50,000선 안착 여부와 미 10년물 국채금리의 5.00% 돌파 여부를 핵심 매크로 분기점으로 지목함 (12/21 이브닝).",
        "newCatalyst": "12/21 미 10년물 국채금리 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 5% 마지노선 공식 돌파 ➔ 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) 후퇴 vs 나스닥 {{LIVE:nasdaq}} 25,000 돌파(뉴욕 4연승).",
        "updatedImplication": "**'미 10년물 5.01% 돌파 + 나스닥 25,000 돌파'**라는 극단적 디커플링은 **'압도적 이익 성장이 확실한 대형 기술주만 5% 금리를 이겨낼 수 있다'**는 냉혹한 양극화를 보여줌! 금리 5%대에서는 채권 장기물 레버리지·적자 성장주·무이자 자산의 밸류에이션 부담이 커지므로, **내일 밤(12/23) 11월 PCE 물가가 예상치를 웃돌며 10년물이 5.10%+로 튈 위험**에 대비해 현금 여력을 확보할 것! **국제 금({{LIVE:gold}})**은 5% 금리 충격에 단기 조정 중이나 지정학 리스크가 건재하므로 온스당 $3,550~$3,600 지지 구간에서 장기 헤지 관점으로 차분히 유지할 것!",
        "implicationHistory": [
            {"time": "12/22 08:00", "text": "🚨 미 10년물 국채금리 {{LIVE:us10y}}({{LIVE:us10y_chg}}) 마침내 '5.00%' 공식 돌파! 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) 후퇴 vs 나스닥 25,017 사상 첫 돌파(뉴욕 4연승)!"}
        ],
        "actionPoints": [
            "오늘 밤(12/22 자정 KST) 미 12월 소비자신뢰지수 및 내일 밤(12/23 22:30 KST) 11월 PCE 물가·Q3 GDP 발표 결과 최우선 점검",
            "미 10년물 5%대 정착 리스크 대비 — 고부채·적자 테마주 및 장기채 레버리지 축소, 국제 금({{LIVE:gold}})은 헤지 비중(5~10%)만 유지"
        ],
        "sources": ["CEO Economy / Nasdaq / 조선일보 / Mining.com (Dec 21 US market close: S&P 500 7,349.16 +0.66%, Nasdaq 25,017.28 +0.52% [4th straight gain], Dow 49,799.83 +0.45%; 10Y Treasury yield climbs above 5.00% to ~5.02%; Gold slips toward $3,625-$3,639/oz)", "New York Fed / Investing.com / TradingCharts (US economic calendar: Dec 22 Conference Board Consumer Confidence [prev 103.3] & Richmond Fed Mfg; Dec 23 Q3 GDP final & Nov Core PCE)", "Yahoo Finance 실시간 ^TNX ({{LIVE:us10y}}) / GC=F ({{LIVE:gold}}) / ^GSPC ({{LIVE:sp500}}) / ^IXIC ({{LIVE:nasdaq}}) / ^DJI ({{LIVE:dow}}) / DX-Y.NYB ({{LIVE:dxy}})"]
    },

    # ==========================================
    # 4. 전쟁 · 지정학 · 방산 · 원자재: 오늘 트럼프–이스라엘 총리 마러라고 정상회담(이란전 분수령) & 우크라 '케르치 대교' 철도 교각 타격! WTI $81.81 상승 (agenda_305)
    # ==========================================
    {
        "id": "agenda_305",
        "asOfDate": "2026-12-22",
        "category": "geopolitics",
        "categoryLabel": "전쟁 · 지정학 · 방산 · 원자재",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🔥 [12/22 지정학 빅데이·오늘 트럼프–이스라엘 아이젠코트 신임 총리 마러라고 정상회담(10개월 차 이란전 종전·확전 분수령)!] 사우디 자잔항 후티 피격 인명피해 + 우크라이나 '케르치 대교' 철도 교각 타격(러 크림 철도 전면 중단 · 젤렌스키 러 본토 심층타격 확대 승인)! WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) 상승!",
        "title": "[12/22 모닝·오늘 트럼프–이스라엘 총리 마러라고 회담(이란전 분수령) & 우크라 '케르치 대교' 철도 타격!] 사우디 자잔항 인명피해 · WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 재상승",
        "subtitle": "미 해군 봉쇄로 이란 원유 수출 사실상 제로 vs 호르무즈 보복·크림반도 철도 마비… 에너지·방산 리스크 프리미엄이 5% 국채금리마저 자극!",
        "chartImage": "assets/charts/agenda_305.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/22 양대 전쟁 전선 결정적 변곡점 & 국제 유가·구리 반응",
            "subtitle": "중동(마러라고 회담·사우디 인명피해)과 동유럽(케르치 대교 철도 마비·젤렌스키 심층타격 승인)이 동시에 요동치는 날!",
            "center_label": "트럼프-아이젠코트 회담\n케르치 대교 타격 · WTI {{LIVE:wti}}",
            "badge_text": "12/22 마러라고·케르치",
            "nodes": [
                {"title": "오늘 트럼프–아이젠코트 마러라고 회담", "metric": "10개월 차 이란전 출구·확전 분수령", "desc": "가디 아이젠코트 이스라엘 신임 총리가 오늘(12/22) 마러라고에서 트럼프 대통령과 회동해 이란 군사작전의 향후 경로와 종전 조건을 담판!", "color": "#0284c7"},
                {"title": "사우디 자잔항 피격 인명피해 발생", "metric": "근로자 사망 · 사우디 연합군 보복 천명", "desc": "사우디 연합군의 예멘 라스이사 항구 타격 직후 후티가 자잔·제다항을 보복 타격해 자잔항 부두 근로자가 숨지며 사우디-후티 전면 재충돌!", "color": "#e11d48"},
                {"title": "우크라, 크림 '케르치 대교' 철도 타격", "metric": "러 철도 운행 중단 · 심층타격 확대 승인", "desc": "우크라이나 드론·미사일이 케르치 대교 철도 교각을 타격해 러시아가 철도 운행을 전면 중단했으며, 젤렌스키는 러 정유·군수공장 심층타격 확대를 공식 승인!", "color": "#7c3aed"},
                {"title": "유가 {{LIVE:wti_chg}} 재상승 · 구리 강세", "metric": "WTI {{LIVE:wti}} · 구리 {{LIVE:copper}}({{LIVE:copper_chg}})", "desc": "미 해군 봉쇄로 이란 해상 원유 수출이 사실상 제로에 근접하고 우크라의 러 정유시설 타격이 겹치며 WTI가 $81.8대로 상승, 인플레 불씨를 재자극!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "오늘(12/22) 중동 최고 핵심 외교 이벤트", "value": "트럼프 미 대통령 – 가디 아이젠코트 이스라엘 총리 마러라고 정상회담", "change": "10개월 차 미·이란 전쟁(이란 원유 수출 사실상 제로 vs 호르무즈 상선 피격)의 향후 전략·출구 결정!"},
            {"label": "동유럽 · 홍해 전선 동시 격화 (Guardian·Kyiv Ind.)", "value": "케르치 대교 철도 교각 피격(철도 중단) + 사우디 자잔항 피격 인명피해", "change": "젤렌스키 12/21 러 군수공장·미사일 기지·정유시설 장거리 심층타격 확대 공식 승인!"},
            {"label": "에너지 · 산업금속 실시간 시세", "value": "WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) / 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}})", "change": "유가 $81.8대 재상승은 물가 우려를 키워 미 10년물 5.01% 돌파의 직접적 배경으로 작용!"}
        ],
        "facts": [
            "2026년 2월 말 개전 이후 10개월 차에 접어든 미·이란 전쟁의 중대 분수령이 될 **도널드 트럼프 미국 대통령과 가디 아이젠코트 이스라엘 신임 총리의 마러라고 정상회담이 오늘(12월 22일)** 열립니다(Solace Global·Forbes). 미국의 해상 봉쇄로 이란의 해상 원유 수출이 사실상 제로(0) 수준으로 급감한 반면 이란 혁명수비대(IRGC)의 호르무즈 상선 보복 타격이 격화되고, 미 상원 민주당이 중동 작전 제한 미비를 이유로 국방 법안을 저지하는 등 국내외 압박이 커진 시점에서의 담판입니다.",
            "홍해·아라비아반도 전선도 인명피해로 급격히 달아올랐습니다. 사우디 주도 연합군의 예멘 라스이사 항구 공습에 보복해 예멘 후티 반군이 제다·자잔항과 에너지 설비를 드론·미사일로 타격했으며, **사우디 당국은 자잔항 부두 피격으로 근로자 사망 및 부상자가 발생했다며 강력한 군사 대응을 예고**했습니다(Times of Israel·Anadolu Agency).",
            "동유럽에서는 **우크라이나가 주말 사이 드론·미사일 공격으로 크림반도와 러시아 본토를 잇는 전략 요충지 '케르치 대교'의 철도 교각을 타격**해 러시아가 철도 운행을 전면 중단하고 승객을 페리로 전환시켰습니다(The Guardian·Al Jazeera). 이어 젤렌스키 대통령은 12월 21일 국방회의에서 **러시아 군수공장·탄도미사일 발사기지·정유시설을 겨냥한 장거리 심층타격 확대 작전을 공식 승인**했습니다(Kyiv Independent). 이 여파로 **WTI 유가는 {{LIVE:wti_chg}} 상승한 {{LIVE:wti}}**, **구리는 {{LIVE:copper_chg}} 오른 {{LIVE:copper}}**를 기록하며 인플레 경계감을 재자극했습니다."
        ],
        "previousImplication": "호르무즈 상선 피격과 후티의 사우디 동서 송유관 타격 속 이스라엘 정상–트럼프 회동 결과 및 유가·방산 변동성을 주시할 것을 권고함 (12/21 이브닝).",
        "newCatalyst": "12/22 트럼프–아이젠코트 마러라고 정상회담 당일 도래 + 사우디 자잔항 피격 사망자 발생 + 우크라 케르치 대교 철도 교각 타격(러 철도 중단) 및 젤렌스키 러 본토 심층타격 확대 승인 ➔ WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 상승.",
        "updatedImplication": "**'마러라고 정상회담(이란전 출구 vs 확전) + 사우디 자잔항 인명피해 + 케르치 대교 철도 마비 및 러 정유시설 심층타격 확대'**로 오늘 밤~내일 사이 국제 유가({{LIVE:wti}})와 글로벌 방산주의 방향성이 크게 갈릴 수 있음! 만약 마러라고 회담에서 **휴전·외교적 출구 시그널**이 나오면 유가가 급락하며 5% 국채금리를 진정시키는 강력한 호재가 되고, 반대로 **강경 작전 연장**으로 결론 나면 유가 $85+ 돌파 및 K-방산·에너지·금 헤지 수요가 재폭발함 — **마러라고 회담 공식 성명 확인 전까지 에너지·방산 방향성 베팅은 기존 헤지 비중 유지로 중립 대응**할 것!",
        "implicationHistory": [
            {"time": "12/22 08:00", "text": "🔥 오늘 트럼프–아이젠코트 마러라고 회담(이란전 분수령) & 우크라 케르치 대교 철도 교각 타격(철도 중단)! 사우디 자잔항 인명피해 속 WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 상승!"}
        ],
        "actionPoints": [
            "오늘(12/22) 마러라고 트럼프–아이젠코트 정상회담 직후 이란전 지속/협상 여부 관련 공식 성명 최우선 확인",
            "유가({{LIVE:wti}}) $85 돌파 시 인플레·국채금리 5.1%+ 재자극 위험 경계 — K-방산·금·구리({{LIVE:copper}}) 기존 헤지 포지션 유지"
        ],
        "sources": ["Solace Global / Forbes / Times of Israel / Anadolu Agency (Dec 21-22 Israeli PM Gadi Eisenkot meets President Trump at Mar-a-Lago on Dec 22 over Iran war trajectory; US blockade cuts Iran oil exports near zero; Houthi strike on Saudi Jazan marine jetty kills worker)", "The Guardian / Al Jazeera / Kyiv Independent (Ukraine strikes Kerch Bridge railway pier forcing Russia to suspend Crimea rail traffic; Zelensky approves expanded deep strikes on Russian defense plants & oil refineries on Dec 21)", "Yahoo Finance 실시간 CL=F ({{LIVE:wti}}) / HG=F ({{LIVE:copper}}) / GC=F ({{LIVE:gold}})"]
    },

    # ==========================================
    # 5. 비트코인 95%+: 스트래티지 1,500 BTC($6,830만 · 평단 $45,551) 매입 3배 확대 → 855,000 BTC 돌파! vs 미 10Y 5% 충격에 6,007만원(-3.71%) 마지노선 위협 (agenda_306)
    # ==========================================
    {
        "id": "agenda_306",
        "asOfDate": "2026-12-22",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "₿ [12/22 모닝·스트래티지 '1,500 BTC($6,830만 · 평단 $45,551)' 주간 매입 3배 확대 → 총 855,000 BTC 돌파!] 세일러 $6.295억 조달·$2.329억 현금 확보에도 미 10년물 {{LIVE:us10y}} 5% 돌파 충격에 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) '6,000만원' 턱밑 아슬아슬한 사수전!",
        "title": "[12/22 모닝·스트래티지 '1,500 BTC' 매입 3배 확대(총 85.5만 BTC)!] vs 미 10년물 5% 충격에 비트코인 {{LIVE:btc}}({{LIVE:btc_usd}}) 6,000만원 턱밑 위태로운 방어전",
        "subtitle": "주간 매입 500→1,500 BTC 증액·현금 $2.33억 확충 및 세일러 양자보안 '자발적 업그레이드' 지지… 그러나 5% 국채금리·성탄절 $95억 옵션 만기가 하방 압박!",
        "chartImage": "assets/charts/agenda_306.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인(BTC-KRW, 만원) 6,000만원 마지노선 공방 실시간 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · 스트래티지 1,500 BTC 매집에도 미 10Y 5.01% 돌파에 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 압박!",
            "labels": ["12/13", "12/14", "12/15", "12/16", "12/17", "12/18", "12/19", "12/20", "12/21", "12/22"],
            "values": [6326, 6214, 6088, 5929, 6110, 6010, 6336, 6226, 6016, 6007],
            "unit": "만원",
            "color": "#e11d48",
            "benchmark_val": 6000.0,
            "benchmark_label": "마지노선 6,000만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "스트래티지(MSTR) 12/21 공식 공시", "value": "1,500 BTC 추가 매수($6,830만 · 평단 $45,551) ➔ 총 855,000 BTC", "change": "직전 주간 500 BTC에서 3배 확대! 총 취득원가 $644.2억(평균 매입원가 평단 ~$75,340) · MSTR 발행 $6.295억!"},
            {"label": "스트래티지 재무 방어 & 양자보안 입장", "value": "USD 현금 $2.329억 확충 · STRC 우선주 환매 · 양자보안 '자발적 선택'", "change": "단기 유동성 방패를 보강하며 강제 청산 우려 완화 — 마이클 세일러는 강제 하드포크 반대 입장 명확화!"},
            {"label": "비트코인 12/22 아침 실시간 시세", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) · 최근 1개월 {{LIVE:btc_1m}}", "change": "미 10년물 {{LIVE:us10y}} 5% 돌파 직격에 $45K·6,000만원 턱밑 시험 — 12/23 미 PCE · 12/25 $95억 옵션 만기 대기!"}
        ],
        "facts": [
            "글로벌 최대 기업 비트코인 보유사인 **스트래티지(Strategy, 구 마이크로스트래티지)**가 12월 21일 공식 공시를 통해 12월 14~20일 주간 동안 **1,500 BTC를 약 6,830만 달러(평균 매입원가 평단 약 $45,551)**에 추가 매수했다고 밝혔습니다(Bitcoin Magazine·The Block). 직전 주들의 500 BTC 매입에서 규모를 3배로 늘리며 **총 보유량은 855,000 BTC(총 취득비용 $644.2억 · 누적 평단 약 $75,340)**를 돌파했습니다.",
            "동시에 스트래티지는 해당 기간 보통주(MSTR) 발행으로 **6억 2,950만 달러**를 조달해 비트코인 매수뿐만 아니라 **우선주(STRC) 환매와 2억 3,290만 달러 규모의 USD 현금 확충**에 투입하며 재무 완충력을 높였습니다(Nasdaq). 마이클 세일러 회장은 최근 시장을 흔들었던 양자 컴퓨팅 보안 이슈에 대해 강제 업그레이드(하드포크)보다는 보유자의 **자발적 선택권**을 지지한다고 밝혔습니다.",
            "그러나 세일러의 매입 확대 소식도 **미국 10년물 국채금리 5.01%({{LIVE:us10y}}) 돌파**라는 거시 압박을 이겨내지 못했습니다. 12월 22일 아침 **비트코인은 {{LIVE:btc_chg}} 하락한 {{LIVE:btc}}({{LIVE:btc_usd}})**로 밀려나며(장중 $44,600~$44,850대 위협) 최근 1개월 낙폭 {{LIVE:btc_1m}} 속에서 **6,000만 원 지지선**을 아슬아슬하게 지키고 있습니다(FXNX·Coinglass)."
        ],
        "previousImplication": "주간 미 현물 ETF -$9.02억 유출과 12/25 $95억 옵션 만기를 앞두고 6,000만원 지지선 일시 이탈 가능성을 열어두고 레버리지 전면 금지를 권고함 (12/21 이브닝).",
        "newCatalyst": "12/21 스트래티지 주간 매입 3배 확대(1,500 BTC · 평단 $45,551 ➔ 총 855,000 BTC · 현금 $2.33억 확보) 공시 vs 미 10년물 {{LIVE:us10y}} 5% 돌파 충격에 비트코인 {{LIVE:btc}}({{LIVE:btc_usd}}) 6,000만원 턱밑 위협.",
        "updatedImplication": "**스트래티지가 $45K대에서 매입 속도를 3배(1,500 BTC)로 높이고 현금 $2.33억을 쌓아 단기 '기업 강제 청산 FUD'를 정면 진화한 점**은 중기 바닥 다지기에 긍정적 신호임! 하지만 **미 10년물 5.01% 돌파와 내일(12/23) PCE · 성탄절(12/25) $95억 옵션 만기**라는 거시·파생 장벽이 남아 있어 **6,000만 원($45,000)이 장중 하향 이탈하며 5,700만~5,900만 원대 변동성**이 나올 수 있음! 알트코인·선물 레버리지는 절대 금지하고, **비트코인 95%+ 무레버리지 현물 코어만 유지하며 PCE·옵션 만기 통과 후 추가 분할 시점을 저울질**할 것!",
        "implicationHistory": [
            {"time": "12/22 08:00", "text": "₿ 스트래티지 '1,500 BTC(평단 $45,551)' 매입 3배 확대(총 85.5만 BTC·현금 $2.33억 확보)! vs 미 10년물 5% 돌파 충격에 비트코인 {{LIVE:btc}}({{LIVE:btc_usd}}) 6,000만원 턱밑 방어전!"}
        ],
        "actionPoints": [
            "6,000만원($45,000) 장중 이탈 시 연쇄 청산 변동성 주의 — 레버리지·알트코인 전면 금지 유지",
            "12/23 미 PCE 물가와 12/25 $95억 비트코인 옵션 만기 통과 및 미 현물 ETF 순유입 전환 확인 뒤 분할 매수 검토"
        ],
        "sources": ["Bitcoin Magazine / The Block / Nasdaq (Dec 21 Strategy acquires 1,500 BTC for $68.3M at ~$45,551 avg during Dec 14-20, tripling prior 500 BTC weekly pace to 855,000 BTC total [$64.42B cost, ~$75,340 avg]; raises $629.5M via MSTR equity, adds $232.9M USD cash & buys back STRC; Saylor backs voluntary quantum upgrade choice)", "FXNX / Coinglass / Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}}) / BTC-USD ({{LIVE:btc_usd}}) / ^TNX ({{LIVE:us10y}})"]
    },

    # ==========================================
    # 6. 한·미 증시 · 산업 · 세테크 & 부동산 정책: 12/22 코스피 5,300 안착 재도전 & 국세청 35개사 2.8조 역외탈세 조사 · 국토부 '전월세 안심신탁–주택연금' 본격 접수 (agenda_307)
    # ==========================================
    {
        "id": "agenda_307",
        "asOfDate": "2026-12-22",
        "category": "equities",
        "categoryLabel": "한·미 증시 · 산업 · 세테크",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🇰🇷 [12/22(화) 한국장 개장·세테크 프리뷰] 뉴욕 4연승(나스닥 25,017 돌파)·구글 {{LIVE:google_chg}}·TSMC {{LIVE:tsm_chg}}·원/달러 {{LIVE:usdkrw}} 훈풍 속 코스피({{LIVE:kospi}}) 5,300 안착 재도전 vs 미 10년물 {{LIVE:us10y}} 5%·SOX {{LIVE:sox_chg}} 소화! + 국세청 35개사 2조 8,000억 해외 고가주택 역외탈세 조사 & 국토부 '안심신탁–주택연금 복합 수령' 본격 접수!",
        "title": "[12/22 모닝·코스피 5,300 안착 재도전!] 나스닥 25,000 돌파·원/달러 {{LIVE:usdkrw}} 안정 vs 미 10년물 5% 소화 — 국세청 2.8조 역외탈세 조사 & 국토부 '안심신탁–주택연금' 개시",
        "subtitle": "전일 +2.72% 급등(5,290.34) 이은 외국인 수급 전환 시험대… 우주(Starship V3 포획)·반도체(TSMC/NVDA 강세)·자동차(현대차) 업종별 순환매 주목!",
        "chartImage": "assets/charts/agenda_307.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/22(화) 한국 증시 개장 체크포인트 & 국내 세무·부동산 정책 핵심 속보",
            "subtitle": "뉴욕 4연승·원/달러 1,332원대 안정·SpaceX V3 포획 호재 vs 미 10년물 5.01% 돌파와 외국인 순매도 전환 여부가 오늘의 관전 포인트!",
            "center_label": "12/22 코스피 5,300 도전\n뉴욕 4연승 vs 미 10Y 5%",
            "badge_text": "12/22 화요일 개장",
            "nodes": [
                {"title": "코스피 5,290 ➔ 5,300 안착 시험", "metric": "원/달러 {{LIVE:usdkrw}} · 나스닥 {{LIVE:nasdaq}}", "desc": "어제 반도체 수출 +237.3%와 기관 매수로 5,290.34(+2.72%) 마감! 오늘은 뉴욕 4연승·환율 안정 속 외국인 순매수 복귀 여부가 관건!", "color": "#059669"},
                {"title": "삼성·SK + 우주항공·자동차 순환매", "metric": "삼성 {{LIVE:samsung_per1qx4}} · SK {{LIVE:skhynix_per4q}}", "desc": "TSMC({{LIVE:tsm_chg}})·구글({{LIVE:google_chg}}) 강세와 Starship V3 부스터 포획 성공, 현대차 그룹 강세가 어우러진 종목 장세 예고!", "color": "#0284c7"},
                {"title": "국세청, 35개사 '2조 8,000억' 역외탈세 조사", "metric": "뉴욕·하와이 고가주택 사주 사적 제공", "desc": "국세청이 회삿돈으로 미국 뉴욕·하와이 등 해외 고가 주택을 매입해 사주 일가에게 사적으로 제공·유출한 35개 기업을 전격 세무조사!", "color": "#e11d48"},
                {"title": "국토부 '전월세 안심신탁–주택연금' 개시", "metric": "주택연금 + 월 임대수익 동시(복합) 수령", "desc": "수도권 고령 1주택자가 집을 안심신탁에 맡겨 세 주고 비수도권 이주 시 주택연금과 임대수익을 함께 받는 제도 1호 계약·접수 본격화!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "12/22 개장 전 국내외 핵심 여건", "value": "코스피 {{LIVE:kospi}} · 원/달러 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})", "change": "호재(뉴욕 4연승·TSMC/NVDA 상승·SpaceX V3 포획) vs 부담(미 10년물 {{LIVE:us10y}} 5%·SOX {{LIVE:sox_chg}}) 혼재!"},
            {"label": "국내 반도체 투톱 밸류에이션 우위", "value": "삼성전자 {{LIVE:samsung}}(1Q×4 {{LIVE:samsung_per1qx4}}) · SK하이닉스 {{LIVE:skhynix}}(4Q {{LIVE:skhynix_per4q}})", "change": "미국 10년물 5% 돌파 국면에서도 4~5배대 초저PER 대형 실적주는 하방 경직성 최상위!"},
            {"label": "12/22 국내 세무·부동산 정책 핵심 뉴스", "value": "국세청 35개사 2.8조 역외탈세 조사 / 국토부 '전월세 안심신탁–주택연금' 본격 접수", "change": "성탄절 휴장(12/25)까지 단 3거래일 — 배당락·금융소득종합과세·ISA/연금저축 세액공제 마감 카운트다운!"}
        ],
        "facts": [
            "12월 22일(화) 한국 증시는 전일 역대 최대 12월 1~20일 수출(반도체 +237.3%)과 기관의 대규모 매수세에 힘입어 **코스피 5,290.34(+2.72%), 원/달러 환율 {{LIVE:usdkrw}}**로 급등 마감한 기세를 이어 **5,300선 종가 안착**에 재도전합니다(파이낸셜타임스·조선일보). 간밤 뉴욕 3대 지수 4연승(나스닥 25,000선 첫 돌파), TSMC({{LIVE:tsm_chg}})·구글({{LIVE:google_chg}})·엔비디아({{LIVE:nvda_chg}}) 강세, 그리고 SpaceX Starship V3 부스터 포획 성공이 투자심리를 떠받치고 있습니다.",
            "다만 **미국 10년물 국채금리 5.01%({{LIVE:us10y}}) 돌파와 필라델피아 반도체지수({{LIVE:sox}}, {{LIVE:sox_chg}}) 약보합**, 전일 한국장 급등 과정에서 나타난 외국인·개인 차익 매물은 장중 숨 고르기 요인입니다. 전일 현대차 그룹 등 자동차주와 반도체 대형주가 동반 강세를 보인 가운데, 오늘 외국인 수급의 순매수 전환 여부가 연말 5,300선 돌파 지속성의 핵심 척도가 됩니다.",
            "국내 정책·세무 분야에서는 **국세청이 회삿돈으로 미국 뉴욕·하와이 등지의 고가 주택을 매입해 사주 일가에게 사적으로 제공하고 자금을 유출한 35개 기업에 대해 2조 8,000억 원 규모의 역외탈세 세무조사에 착수**했습니다(동아일보). 아울러 국토교통부는 수도권 고령 1주택자가 집을 **'전월세 안심신탁'에 맡겨 임대한 뒤 비수도권으로 이주할 경우 기존 주택연금과 월 임대수익을 동시에 수령할 수 있는 연계 제도**의 1호 계약 체결 및 본격 접수에 돌입하며 임대 매물 확충에 나섰습니다(정책브리핑·매일경제)."
        ],
        "previousImplication": "코스피 5,290(+2.72%) 돌파가 기관 단독 수급이었던 만큼 추격 매수보다 5,200선 눌림목과 외국인 순매수 전환 여부를 확인할 것을 권고함 (12/21 이브닝).",
        "newCatalyst": "12/22 나스닥 25,000 돌파·TSMC/구글 강세·SpaceX V3 포획 호재 vs 미 10년물 5% 돌파·SOX 소폭 조정 속 코스피 5,300 재도전 + 국세청 2.8조 역외탈세 조사 & 국토부 전월세 안심신탁–주택연금 본격 접수.",
        "updatedImplication": "어제 **+2.72% 급등 직후 미 10년물 5% 돌파와 SOX 소폭 조정**을 맞은 만큼, 오늘 장 초반 5,300선 부근에서는 단기 차익 매물 출회와 **반도체(삼성 {{LIVE:samsung_per1qx4}}·SK {{LIVE:skhynix_per4q}})·우주항공(V3 포획)·자동차·방산 간 빠른 순환매**가 전개될 가능성이 큼! **성탄 휴장(12/25)까지 남은 3거래일은 연말 배당 기준일과 세테크(대주주 양도세·ISA/연금저축 한도 납입)의 최종 데드라인**이므로, 신규 추격 매수보다 계좌 내 절세 정비와 외국인 수급 전환 확인에 집중할 것!",
        "implicationHistory": [
            {"time": "12/22 08:00", "text": "🇰🇷 뉴욕 4연승(나스닥 25,000 돌파)·원/달러 {{LIVE:usdkrw}} 안정 속 코스피 5,300 안착 재도전! 국세청 2.8조 역외탈세 조사 & 국토부 '안심신탁–주택연금' 본격 접수!"}
        ],
        "actionPoints": [
            "오늘(12/22) 코스피 5,300선 부근 외국인 순매수 전환 여부 확인 — 삼성(1Q×4 {{LIVE:samsung_per1qx4}})·SK(4Q {{LIVE:skhynix_per4q}}) 기존 코어 유지",
            "12/25 성탄 휴장 및 연말 폐장 앞 ISA·연금저축(IRP) 세액공제 납입 및 배당락 일정 이번 주 내 최종 마무리"
        ],
        "sources": ["파이낸셜타임스 / 조선일보 / 동아일보 (2026.12.22 코스피 5,290.34 마감 후 뉴욕 4연승 훈풍 속 안정 개장 · 국세청 뉴욕·하와이 고가주택 사적 제공 등 35개사 2조 8,000억 원대 역외탈세 조사 착수)", "대한민국 정책브리핑 / 매일경제 (국토부 '전월세 안심신탁–주택연금' 복합 수령 제도 1호 계약 체결 및 신청·접수 본격화)", "Yahoo Finance/Naver 실시간 ^KS11 ({{LIVE:kospi}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}}) / KRW=X ({{LIVE:usdkrw}}) / ^IXIC ({{LIVE:nasdaq}}) / ^TNX ({{LIVE:us10y}}) / ^SOX ({{LIVE:sox}})"]
    }
]
