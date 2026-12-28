# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 회차 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 전쟁 · 지정학 · 방산 · 원자재: 미국 F-35 전투기, 쿠바 아바나항 군사시설·조선소 전격 정밀 공습! 트럼프 "공격용 드론·미사일 시설 완전 파괴" — 러 규탄 · WTI 상승 (agenda_370)
    # ==========================================
    {
        "id": "agenda_370",
        "asOfDate": "2026-12-28",
        "category": "geopolitics",
        "categoryLabel": "전쟁 · 지정학 · 방산 · 원자재",
        "importance": "CRITICAL",
        "deltaStatus": "NEW",
        "deltaLabel": "🚨 [12/28 이브닝 초긴급 속보·미국 F-35 스텔스 전투기, 쿠바 아바나항 군사시설·해군 조선소 전격 정밀 공습!] ① 트럼프·헤그세스 국방장관 '공격용 드론·미사일 제조·시험 시설 완전 파괴 · 보복 시 훨씬 가혹한 대응' 경고(쿠바·러시아 격렬 규탄)! ② 동시다발 충돌: 러, 우크라에 드론 약 200대 공습(오데사 적십자 창고 파손) & 사우디 제다(Jeddah) 변전소 후티 드론 피격 — WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 상승!",
        "title": "[12/28 이브닝 초긴급·미국 F-35 전투기, 쿠바 아바나항 군사시설·조선소 전격 정밀 공습!] 트럼프 \"공격용 드론·미사일 시설 완전 파괴\" — 러 규탄 · WTI {{LIVE:wti}} 강세",
        "subtitle": "미·쿠바 갈등 사상 유례없는 직접 군사 타격 발발… 우크라 200대 드론 공습·사우디 제다 변전소 피격까지 겹친 연말 전방위 지정학 쇼크!",
        "chartImage": "assets/charts/agenda_370.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/28(월) 글로벌 초긴급 안보 쇼크: 미국 쿠바 아바나 F-35 공습 & 우크라·사우디 동시 타격",
            "subtitle": "미 남부사령부(SOUTHCOM)의 쿠바 아바나항 전격 공습으로 카리브해까지 군사 충돌 전선이 확대되며 연말 위험자산 투심 급랭!",
            "center_label": "12/28 미 F-35 쿠바 공습\n아바나항 정밀 타격 충격",
            "badge_text": "12/28 초긴급 공습",
            "nodes": [
                {"title": "미 F-35, 쿠바 아바나항 정밀 공습", "metric": "남부사령부 작전 · 수십 발 폭탄 투하", "desc": "헤그세스 국방장관 'F-35 전투기로 아바나항 군사시설·조선소 내 공격 드론·미사일 조립/시험 시설 정밀 타격' 확인!", "color": "#dc2626"},
                {"title": "트럼프 '완전 파괴 · 보복 시 추가 타격'", "metric": "쿠바·러시아 규탄 · 일단 단발 작전 시사", "desc": "트럼프 '공격용 무기 완전 제거 · 보복 시 장전 완료(locked and loaded)' 경고! 다만 쿠바 미보복 시 즉각 후속 타격은 없다는 전언!", "color": "#ea580c"},
                {"title": "러, 우크라 드론 약 200대 추가 공습", "metric": "4~10명 사망 · 오데사 적십자 창고 파손", "desc": "성탄 휴전 이후 러시아의 대공습이 키이우·오데사 등으로 확산(12/30 밤 차기 단기 휴전 앞두고 막판 화력 집중)!", "color": "#b91c1c"},
                {"title": "사우디 제다 변전소 피격 · 텔아비브 충돌", "metric": "WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 방산 프리미엄", "desc": "후티 드론이 사우디 제다 송전 변전소를 타격하고 텔아비브 반정부 시위서 100명+ 부상 — WTI $81선 방어!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "미군 쿠바 아바나항 전격 공습 (12/28 새벽)", "value": "미 남부사령부(SOUTHCOM) F-35 전투기 투입 ➔ 아바나항 군사시설·해군 조선소 정밀 타격", "change": "트럼프 '드론·미사일 시설 완전 파괴 · 보복 시 더 큰 타격' 경고 / 쿠바·러시아 강력 규탄 · 미 의회 내부서도 충격!"},
            {"label": "유럽·중동 동시다발 추가 충돌 (12/28)", "value": "러 우크라 드론 ~200대·탄도미사일 공습(4~10명 사망 · 오데사 적십자 창고) + 사우디 제다 변전소 후티 피격", "change": "이스라엘 텔아비브 대규모 반정부 시위·충돌(100명+ 부상)까지 겹치며 중동 불안 지속!"},
            {"label": "원자재·달러 즉각 시장 반응", "value": "WTI {{LIVE:wti}} ({{LIVE:wti_chg}}) 상승 · 달러인덱스 {{LIVE:dxy}} ({{LIVE:dxy_chg}}) 강세 · 국제 금 {{LIVE:gold}} ({{LIVE:gold_chg}})", "change": "쿠바 공습 직후 단기 달러 쏠림(현금화) 속 유가는 $81선 상향 방어 — 12/28 밤 뉴욕 본장 방산·에너지 반응 주목!"}
        ],
        "facts": [
            "**도널드 트럼프 미국 대통령이 12월 28일(월) 미군 및 미 남부사령부(SOUTHCOM)가 쿠바를 겨냥한 '정밀 군사 타격(precision strike)'을 단행했다고 전격 발표**했습니다(CNN·Times of Israel·The Guardian). 피트 헤그세스(Pete Hegseth) 미 국방장관에 따르면 이번 작전에는 **F-35 스텔스 전투기**가 투입돼 수십 발의 폭탄을 투하했으며, 표적은 공중·수륙양용 공격 드론과 미사일 조립·시험 프로그램과 연계된 **쿠바 아바나항(Port of Havana) 군사시설과 해군 조선소**였습니다.",
            "트럼프 대통령은 트루스소셜에 **\"공격은 완벽히 성공했고 모든 공격용 무기가 제거·파괴됐다\"**며 쿠바가 보복할 경우 훨씬 가혹한 대응에 나설 것(\"locked and loaded\")이라고 경고했습니다(NDTV·WUSF). 다만 초기 보도에 따르면 미 당국은 쿠바가 보복하지 않는 한 즉각적인 후속 공습 계획은 없다는 입장입니다. 쿠바 미겔 디아스카넬 대통령과 브루노 로드리게스 외무장관은 \"정당성 없는 침략\"이라며 강력 규탄했고, 러시아 역시 미국의 군사 행동을 맹비난했습니다.",
            "같은 날 유럽과 중동 전선에서도 대형 충돌이 이어졌습니다(Washington Post·Kyiv Independent·Gulf News). 러시아는 우크라이나에 **약 200대의 공격 드론과 탄도미사일**을 퍼부어 최소 4~10명이 숨지고 키이우 등지 정전과 오데사 적십자 창고 파손을 초래했으며, 중동에서는 **사우디아라비아 제다(Jeddah)의 전력 송전 변전소가 후티 반군 연계 드론 공격**을 받아 사우디가 단호한 응징을 경고했습니다. 전방위 지정학 충격 속에 원유(**WTI {{LIVE:wti}}, {{LIVE:wti_chg}}**)는 $81선을 회복하며 상승세를 보였습니다."
        ],
        "previousImplication": "우크라이나의 순수 국산 미사일 4종 러시아 본토 타격과 중동·대만 동시 긴장에 따라 에너지·방산·금 헤지 포지션 유지를 권고함 (12/28 모닝).",
        "newCatalyst": "12/28 미 F-35 전투기 쿠바 아바나항 군사시설·조선소 전격 정밀 공습(트럼프 발표) + 러 우크라 200대 드론 공습 + 사우디 제다 변전소 후티 피격.",
        "updatedImplication": "트럼프 행정부의 '최대 압박'이 중동·대중 제재를 넘어 **카리브해 쿠바 본토에 대한 직접 F-35 공습**으로 현실화되면서 글로벌 지정학 리스크 프리미엄이 한 단계 더 뛰어올랐음! 쿠바가 즉각 군사 보복에 나서지 않는 한 전면전 확전보다는 **'단발성 외과수술 타격'으로 소화될 가능성**이 높으나, **오늘 밤(12/28) 뉴욕 증시 재개장 시 방산주·에너지주(WTI {{LIVE:wti}})·달러({{LIVE:dxy}}) 강세 및 성장주 변동성**에 대비해 추격 매수를 자제하고 방산·에너지 헤지를 유지할 것!",
        "implicationHistory": [
            {"time": "12/28 20:00", "text": "🚨 미 F-35 전투기, 쿠바 아바나항 군사시설·조선소 전격 정밀 공습! 러 우크라 200대 드론 공습·사우디 제다 변전소 피격까지 겹쳐 WTI {{LIVE:wti}} 상승!"}
        ],
        "actionPoints": [
            "쿠바 정부의 공식 보복 여부 및 오늘 밤(12/28 23:30) 뉴욕 증시 개장 시 미 방산·에너지주 및 WTI({{LIVE:wti}}) 반응 확인",
            "12/30 밤 예정된 러-우 신정 단기 휴전 성사 여부와 사우디의 제다 변전소 피격 보복 수위 추적"
        ],
        "sources": ["CNN / Times of Israel / The Guardian / NDTV / WUSF (2026.12.28 President Trump & Defense Sec. Pete Hegseth announce US SOUTHCOM F-35 precision strike on Havana naval shipyard/military drone & missile facility; Cuba & Russia condemn strike; US signals no immediate follow-up unless Cuba retaliates)", "Washington Post / Kyiv Independent / Gulf News (2026.12.28 Russia fires ~200 drones & ballistic missiles killing 4–10 & hitting Odesa Red Cross warehouse; Houthi drone targets Jeddah power station in Saudi Arabia; 100+ injured in Tel Aviv protests)", "Yahoo Finance 실시간 (WTI {{LIVE:wti}} {{LIVE:wti_chg}}, DXY {{LIVE:dxy}}, 국제 금 {{LIVE:gold}})"]
    },

    # ==========================================
    # 2. 반도체 · AI · 빅테크: 트럼프, 대중 AI칩 통제법 '서명 거부·자동 발효 허용' 전격 선회 & "대만은 중국의 일부" 폭탄 발언! 대만 외교부 "대만은 대만" 반박 · 미 선물 약세 (agenda_371)
    # ==========================================
    {
        "id": "agenda_371",
        "asOfDate": "2026-12-28",
        "category": "tech",
        "categoryLabel": "반도체 · AI · 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "⚡ [12/28 이브닝·트럼프, 대중 AI칩 수출통제법 '서명 거부(단, 거부권 미행사 ➔ 자동 발효)' 전격 선회 & '거의 모든 칩은 중국(대만!)산 · 대만 침공 불가피' 폭탄 발언!] 12/28 대만 외교부 '대만은 대만(Taiwan is Taiwan)' 공개 반박 + 중국 보복 경고 겹치며 아시아 반도체 급락 & 미 나스닥100 선물 -0.5~0.6% 하락!",
        "title": "[12/28 이브닝·트럼프, 대중 AI칩 통제법 '서명 거부·자동 발효 허용' 전격 선회 & \"대만은 중국의 일부\" 폭탄 발언!] 대만 외교부 \"대만은 대만\" 격렬 반박 · 미 나스닥 선물 약세",
        "subtitle": "상원 만장일치·하원 331-0 통과 법안이 대통령 서명 없이 자동 발효되는 초유의 혼선… 엔비디아·TSMC·삼성·SK하이닉스 공급망 리스크 재점화!",
        "chartImage": "assets/charts/agenda_371.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/28(월) 트럼프 대중 AI칩 통제법 '서명 거부·자동 발효' & 대만 주권 발언 파장 4대 핵심",
            "subtitle": "트럼프가 의회 대중 반도체법을 맹비난하면서도 거부권은 쓰지 않아 자동 발효 수순에 돌입하자 미·중·대만 3각 갈등 격화!",
            "center_label": "트럼프 대중 칩법 선회\n자동 발효 · 대만 파장",
            "badge_text": "12/28 반도체·지정학",
            "nodes": [
                {"title": "트럼프 '서명 거부 · 거부권 미행사'", "metric": "2026 수출통제 현대화법 자동 발효 수순", "desc": "상원 만장일치·하원 331-0 통과 법안에 트럼프가 '미·중 무역전쟁 촉발' 비판하며 서명 거부 — 단 거부권도 미행사로 자동 법제화!", "color": "#dc2626"},
                {"title": "'대만은 중국의 일부' 문자·SNS 파장", "metric": "대만 외교부 '대만은 대만' 정면 반박", "desc": "트럼프가 공화당 의원 문자·SNS서 '거의 모든 칩은 중국(대만!)산 · 칩 통제가 대만 침공 불가피하게 만든다' 발언 ➔ 대만 격렬 반발!", "color": "#ea580c"},
                {"title": "중국 보복 위협 & 아시아 반도체 직격탄", "metric": "삼성 -2.72% · 하이닉스 -3.74% · 닛케이 약세", "desc": "법안 자동 발효 유력에 중국이 보복을 경고하자 12/28 아시아 반도체주가 일제히 하락하고 미 나스닥100 선물도 -0.5~0.6% 약세!", "color": "#7c3aed"},
                {"title": "미국 AI 반도체 4대장 실시간 밸류", "metric": "NVDA 1Q×4 {{LIVE:nvda_per1qx4}} · TSM 1Q×4 {{LIVE:tsm_per1qx4}}", "desc": "오늘 밤 뉴욕 본장 개장 시 NVDA({{LIVE:nvda}})·TSM({{LIVE:tsm}})·AMD({{LIVE:amd}})의 정책 불확실성 소화 강도가 최대 관건!", "color": "#0284c7"}
            ]
        },
        "keyMetrics": [
            {"label": "트럼프 대중 AI칩 통제법 입장 재선회 (12/27~28)", "value": "2026 수출통제 현대화법(상원 만장일치·하원 331-0) '서명 거부 · 거부권 미행사 ➔ 자동 발효' 허용", "change": "트럼프 '불필요한 법안 · 미중 관계 타격' 비난에도 거부권 포기(의회 재의결 압도 우려) ➔ 규제 발효 + 정치 혼선 동시 발생!"},
            {"label": "트럼프 대만 발언 & 대만 외교부 반박 (12/28)", "value": "트럼프 '칩은 중국(대만!)산 · 대만은 중국 일부' 발언 ➔ 대만 외교부 '대만은 대만 · Made in Taiwan'", "change": "미국의 전통적 전략적 모호성 이탈 논란 ➔ TSMC({{LIVE:tsm}}) 및 대만 지정학 리스크 프리미엄 재부각!"},
            {"label": "미 선물 & AI 반도체 4대장 실시간 PER", "value": "나스닥100 선물 -0.5~0.6% · S&P500 선물 -0.3% / NVDA {{LIVE:nvda}} (1Q×4 {{LIVE:nvda_per1qx4}}) · TSM {{LIVE:tsm}} (1Q×4 {{LIVE:tsm_per1qx4}})", "change": "구글 {{LIVE:google}} (4Q {{LIVE:google_per4q}}) · AMD {{LIVE:amd}} (1Q×4 {{LIVE:amd_per1qx4}}) — 오늘 밤 23:30 뉴욕장 첫 반응 주목!"}
        ],
        "facts": [
            "**도널드 트럼프 미국 대통령이 12월 27~28일 의회를 압도적 표차(상원 만장일치 · 하원 331-0)로 통과한 '2026 수출통제 현대화법(Export Controls Modernization Act / S.6088)'에 서명하지 않겠다고 전격 선회하면서도 거부권은 행사하지 않아 법안이 대통령 서명 없이 자동 발효(become law without signature)**되도록 허용했습니다(The Guardian·조선일보·Straits Times). 트럼프 대통령은 트루스소셜에서 해당 법안이 미·중 관계에 심각한 타격을 주고 무역전쟁을 촉발할 불필요한 규제라고 맹비난했습니다.",
            "더 큰 외교·시장 충격은 트럼프 대통령의 **대만 주권 관련 폭탄 발언**에서 터졌습니다(Fortune·Focus Taiwan·Al Jazeera). 악시오스(Axios)와 월스트리트저널(WSJ) 등이 보도한 공화당 의원 대상 문자 및 SNS에서 트럼프 대통령은 대중 AI 칩 수출 통제가 중국의 대만 침공과 3차 대전을 불가피하게 만든다고 경고하며 **\"거의 모든 칩은 중국(대만!)에서 만들어진다(made in China (Taiwan!))\"**고 언급했습니다. 이에 **대만 외교부(MOFA)는 12월 28일 즉각 성명을 내고 \"대만은 대만(Taiwan is Taiwan)이며 'Made in Taiwan'은 문자 그대로 대만산\"**이라고 정면 반박했습니다.",
            "대중 반도체 규제 자동 발효와 중국의 보복 경고, 대만 지정학 논란이 한꺼번에 겹치며 **12월 28일 아시아 기술주(삼성전자 {{LIVE:samsung_chg}} · SK하이닉스 {{LIVE:skhynix_chg}} · 닛케이 -0.5~0.7%)가 일제히 흔들렸고, 미국 나스닥100 선물(-0.5~0.6%)과 S&P500 선물(-0.3%)도 약세**로 돌아섰습니다(XTB·Investing.com). 오늘 밤 23시 30분 성탄 연휴 이후 첫 개장하는 뉴욕 본장에서 엔비디아(**{{LIVE:nvda}} · 1Q×4 {{LIVE:nvda_per1qx4}}**)와 TSMC(**{{LIVE:tsm}} · 1Q×4 {{LIVE:tsm_per1qx4}}**)가 이 정치적 노이즈를 어떻게 소화할지가 관건입니다."
        ],
        "previousImplication": "트럼프 S.6088 서명 선언과 12/31 삼성·SK하이닉스 중국 공장 장비 반입 허가 만료에 대비해 단기 노이즈와 펀더멘털(TSMC·HBM4E)을 구분할 것을 권고함 (12/28 모닝).",
        "newCatalyst": "12/28 트럼프 '2026 수출통제 현대화법' 서명 거부·거부권 미행사(자동 발효 허용) 선회 + '대만은 중국 일부' 발언에 대만 외교부 공개 반박 · 미 나스닥 선물 -0.5~0.6% 약세.",
        "updatedImplication": "법안은 결국 자동 발효되지만, 트럼프가 **서명을 거부하며 '나는 이 법에 반대한다'는 정치적 시그널을 베이징에 보낸 점**은 향후 행정부 시행령·예외 적용(특히 **12/31 만료 앞둔 삼성·SK하이닉스 중국 팹 장비 허가 갱신**)에서 유연성을 남겨둔 양면성이 있음! 다만 대만 주권 발언으로 **TSMC({{LIVE:tsm}})·반도체주에 단기 지정학 할인(노이즈)**이 재유입될 수 있으므로, **오늘 밤 뉴욕장 하락 출발 시 추격 매도보다 NVDA(1Q×4 {{LIVE:nvda_per1qx4}})·TSM(1Q×4 {{LIVE:tsm_per1qx4}})·한국 HBM 투톱의 지지선 확인 후 분할 대응**할 것!",
        "implicationHistory": [
            {"time": "12/28 20:00", "text": "⚡ 트럼프, 대중 AI칩 통제법 '서명 거부·자동 발효 허용' 전격 선회 & '대만은 중국 일부' 폭탄 발언! 대만 외교부 정면 반박 · 미 나스닥100 선물 -0.5~0.6% 약세!"}
        ],
        "actionPoints": [
            "오늘 밤(12/28 23:30) 뉴욕 정규장 재개장 시 엔비디아(NVDA)·TSMC(TSM)·SOX 지수의 법안 자동 발효·대만 발언 소화 강도 점검",
            "중국 상무부의 실질적 보복 조치 수위 및 12/31 삼성·SK하이닉스 중국 공장 장비 허가 갱신 여부 집중 추적"
        ],
        "sources": ["The Guardian / Fortune / Focus Taiwan / 조선일보 / Straits Times (2026.12.27-28 Trump announces he will not sign bipartisan Export Controls Modernization Act—passed unanimously in Senate & 331–0 in House—allowing it to become law without signature; sparks fury after messages saying 'almost all Chips are made in China (Taiwan!)' & Taiwan invasion 'inevitable'; Taiwan MOFA rebukes 'Taiwan is Taiwan' Dec 28)", "XTB / Investing.com (2026.12.28 Nasdaq 100 futures -0.5% to -0.6%, S&P 500 futures -0.3%, Nikkei -0.5% to -0.7% on chip curb & China retaliation jitters)", "CNBC / Yahoo Finance 실시간 PER (NVDA {{LIVE:nvda}} 1Q×4 {{LIVE:nvda_per1qx4}}, TSM {{LIVE:tsm}} 1Q×4 {{LIVE:tsm_per1qx4}}, AMD {{LIVE:amd}} 1Q×4 {{LIVE:amd_per1qx4}}, GOOGL {{LIVE:google}} 4Q {{LIVE:google_per4q}})"]
    },

    # ==========================================
    # 3. 한·미 증시 · 산업 · 세테크: 코스피 5,139.09(-2.05%) 5,200 붕괴 급락 마감! 개인 '2.16조' 대주주 양도세 회피 투매 vs 기관 1.7조·외국인 5,000억(막판 순매수 전환) 방어 (agenda_372)
    # ==========================================
    {
        "id": "agenda_372",
        "asOfDate": "2026-12-28",
        "category": "equities",
        "categoryLabel": "한·미 증시 · 산업 · 세테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "📉 [12/28 한국 증시 마감·코스피 {{LIVE:kospi}}({{LIVE:kospi_chg}}) 5,200선 하회 급락 마감 vs 코스닥 {{LIVE:kosdaq}}({{LIVE:kosdaq_chg}}) 강보합 방어!] 개인 대주주 양도세 회피 매물 '2조 1,600억' 집중 투매로 삼성전자 {{LIVE:samsung}}({{LIVE:samsung_chg}} · 18만 원선 하회)·SK하이닉스 {{LIVE:skhynix}}({{LIVE:skhynix_chg}}) 급락 — 반면 기관 '1.7조' & 외국인 '막판 5,000억 순매수 전환'으로 전량 받아내!",
        "title": "[12/28 이브닝·코스피 {{LIVE:kospi}}({{LIVE:kospi_chg}}) 5,200 붕괴 급락 마감!] 개인 '2.16조' 대주주 양도세 회피 투매 vs 기관 1.7조·외국인 5,000억(막판 순매수 전환) 방어",
        "subtitle": "삼성전자 178,700원(-2.72%)·SK하이닉스 1,134,000원(-3.74%) 세금·미중 악재 동반 충격… 내일(12/29) 배당락 통과 후 개인 매도 소멸 주목!",
        "chartImage": "assets/charts/agenda_372.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "kospi",
            "title": "코스피(KOSPI) 12/28 개인 2.16조 대주주 매도 충격 속 5,139 마감 실시간 추이 ({{LIVE:kospi}})",
            "subtitle": "실시간 API 연동 차트 · 개인 2.16조 투매로 5,200선 내주며 {{LIVE:kospi}}({{LIVE:kospi_chg}}) 마감, 기관 1.7조·외국인 5,000억 받아내!",
            "labels": ["12/14", "12/15", "12/16", "12/17", "12/18", "12/21", "12/22", "12/23", "12/24", "12/28"],
            "values": [5120, 5095, 5145, 5190, 5210, 5230, 5173, 5223, 5246, 5139],
            "unit": "pt",
            "color": "#dc2626",
            "benchmark_val": 5200.0,
            "benchmark_label": "5,200 지지선",
            "badge_text": "LIVE {{LIVE:kospi}}"
        },
        "keyMetrics": [
            {"label": "12/28 한국 증시 최종 마감 (KRX)", "value": "코스피 {{LIVE:kospi}} ({{LIVE:kospi_chg}} · -107.34p) · 코스닥 {{LIVE:kosdaq}} ({{LIVE:kosdaq_chg}} · +0.47p)", "change": "코스피 5,200선 하회 마감 — 반면 대주주 매물 우려가 컸던 코스닥은 +0.06% 강보합 선방!"},
            {"label": "12/28 투자자별 수급 대전환 (코스피)", "value": "개인 -2조 1,600억 원대 순매도 vs 기관 +1조 7,000억 원대 & 외국인 +5,000억 원대 순매수", "change": "외국인이 장중 매도에서 막판 순매수로 전격 전환하며 개인 대주주 회피 물량을 기관과 공동 흡수!"},
            {"label": "반도체 투톱 마감가 · 실시간 PER · 환율", "value": "삼성전자 {{LIVE:samsung}} ({{LIVE:samsung_chg}} · 1Q×4 {{LIVE:samsung_per1qx4}}) · SK하이닉스 {{LIVE:skhynix}} ({{LIVE:skhynix_chg}} · 4Q {{LIVE:skhynix_per4q}})", "change": "원/달러 정규장 1,335.8원(+1.7원) 마감 후 야간 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}}) — 내일(12/29) 배당락일!"}
        ],
        "facts": [
            "**12월 28일(월) 코스피 지수가 전 거래일 대비 107.34포인트(-2.05%) 급락한 {{LIVE:kospi}}**로 5,200선을 내주고 마감했습니다(포이코노미·조선일보·연합뉴스). 반면 코스닥 지수는 개인 매물 소화 속에서도 전일 대비 0.47포인트(+0.06%) 오른 **{{LIVE:kosdaq}}**으로 강보합 마감하며 차별화 흐름을 보였습니다.",
            "지수를 끌어내린 핵심 원인은 **대주주 양도소득세 회피 마감일에 쏟아진 개인의 기록적 매도세(2조 1,600억 원대 순매도)**와 미국 대중 반도체 수출통제법 자동 발효 악재였습니다(에너지경제·데일리25뉴스). 개인 매도가 삼성전자·SK하이닉스 대형 반도체에 집중되면서 **삼성전자는 {{LIVE:samsung}}({{LIVE:samsung_chg}})으로 18만 원선을 하회**했고, 전일 세계 최초 HBM4E 8단 양산을 발표한 **SK하이닉스도 {{LIVE:skhynix}}({{LIVE:skhynix_chg}})으로 동반 급락**했습니다.",
            "하지만 수급의 이면에서는 **강력한 손바뀜(기관·외국인 동반 매집)**이 포착됐습니다(에너지경제·연합인포맥스). 개인이 던진 2조 1,600억 원대 물량을 **기관이 1조 7,000억 원대 순매수**로 받아낸 데 이어, **외국인마저 장중 매도세에서 장 막판 5,000억 원대 순매수로 전격 전환**했습니다. 한편 서울 외환시장 원/달러 환율은 1,335.8원(+1.7원)에 정규장을 마친 뒤 야간장에서 글로벌 달러 강세 속에 **{{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})**로 올라섰습니다."
        ],
        "previousImplication": "12/28 개인 대주주 양도세 회피 매물과 중국 팹 12/31 허가 만료 경계로 장중 변동성이 커질 수 있으나, 세금 매물 종료·배당락 구간을 분할 매수 창구로 활용할 것을 제안함 (12/28 모닝).",
        "newCatalyst": "12/28 코스피 {{LIVE:kospi}}(-2.05%) 급락 마감 — 개인 2.16조 대주주 회피 투매로 삼성 178,700원·하이닉스 1,134,000원 급락 vs 기관 1.7조·외국인 막판 5,000억 순매수 전격 전환.",
        "updatedImplication": "지수(-2.05%)와 삼성전자 18만 원선 이탈만 보면 공포스럽지만, **수급표는 정반대('개인 세금 투매 2.16조 ➔ 기관 1.7조 + 외국인 5,000억 막판 매집')**를 가리키고 있음! 오늘로 대주주 양도세 회피 매물 시한이 완전히 끝났고, **삼성전자(1Q×4 {{LIVE:samsung_per1qx4}})·SK하이닉스(4Q {{LIVE:skhynix_per4q}})**의 가격 메리트는 더욱 깊어졌음! **내일(12/29 화) 삼성전자 배당락으로 코스피에 이론적 착시 하락이 겹치는 구간**이 세금 회피 개인 자금의 재유입과 1/1 '생산적금융 ISA(2억 비과세)' 출격을 앞둔 절호의 분할 매수 자리임!",
        "implicationHistory": [
            {"time": "12/28 20:00", "text": "📉 코스피 {{LIVE:kospi}}({{LIVE:kospi_chg}}) 5,200 붕괴 마감! 개인 2.16조 대주주 투매로 삼성 178,700원·하이닉스 -3.74% 급락 vs 기관 1.7조·외국인 막판 5,000억 순매수 전환!"}
        ],
        "actionPoints": [
            "내일(12/29 화) 12월 결산 배당락 착시 하락 시 개인 대주주 매도 자금 재유입 및 외국인 2거래일 연속 순매수 여부 확인",
            "12/30(수) 2026년 한국 증시 폐장일 및 12/31 삼성·SK하이닉스 중국 공장 미 장비 반입 허가 갱신 속보 점검"
        ],
        "sources": ["포이코노미 / 에너지경제 / 조선일보 / 머니투데이 / 연합인포맥스 (2026.12.28 코스피 5,139.09[-2.05%, -107.34p] · 코스닥 737.70[+0.06%] 마감; 삼성전자 178,700원[-2.72%] · SK하이닉스 1,134,000원[-3.74%]; 코스피 개인 -2.16조 순매도 vs 기관 +1.7조 · 외국인 막판 +5,000억 순매수 전환; 서울 환율 1,335.8원 마감)", "네이버 금융 / Yahoo Finance 실시간 PER (삼성전자 {{LIVE:samsung}} 1Q×4 {{LIVE:samsung_per1qx4}}, SK하이닉스 {{LIVE:skhynix}} 4Q {{LIVE:skhynix_per4q}}, 원/달러 {{LIVE:usdkrw}})"]
    },

    # ==========================================
    # 4. 비트코인 95%+: 마운트곡스 '7개월 만에' 34,358 BTC($16.6억) 전량급 대량 이동 & 미 쿠바 공습 쇼크! 비트코인 6,451만원($48,163) 장중 $47,650 급락 후 $48K 공방 (agenda_373)
    # ==========================================
    {
        "id": "agenda_373",
        "asOfDate": "2026-12-28",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "₿ [12/28 이브닝 이중 악재·마운트곡스 7개월 만에 '34,358 BTC($16.6억)' 전량급 대량 이동(기존 지갑 잔고 29 BTC 미만) & 미 쿠바 아바나 공습 쇼크!] 비트코인 장중 저점 $47,650 급락 후 저녁 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $48K 초반 사수 공방 — 잠시 후(23:30 KST) 미국 현물 BTC ETF 재개장 수급이 운명 결정!",
        "title": "[12/28 이브닝·마운트곡스 '7개월 만에' 34,358 BTC($16.6억) 전량급 대량 이동 & 미 쿠바 공습 쇼크!] 비트코인 {{LIVE:btc}}({{LIVE:btc_usd}}) 장중 $47,650 급락 후 $48K 공방",
        "subtitle": "아캄 추적 마운트곡스 지갑 잔고 29 BTC 미만으로 비워져 매물 경계감 확산… 잠시 후(23:30) 미 현물 ETF 기관 저가 매수 유입 여부 주목!",
        "chartImage": "assets/charts/agenda_373.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인(BTC-KRW, 만원) 마운트곡스 34,358 BTC 이동·쿠바 공습 충격 실시간 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · 장중 저점 $47,650 터치 후 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}})로 6,400만원대($48K) 방어전!",
            "labels": ["12/19", "12/20", "12/21", "12/22", "12/23", "12/24", "12/25", "12/26", "12/27", "12/28"],
            "values": [6336, 6226, 6016, 6103, 6312, 6432, 6722, 6584, 6637, 6451],
            "unit": "만원",
            "color": "#dc2626",
            "benchmark_val": 6650.0,
            "benchmark_label": "$50K 저항선 6,650만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "비트코인 월요일 저녁 실시간 시세", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) · 최근 1개월 {{LIVE:btc_1m}}", "change": "오늘 아침 6,617만원($49,601)에서 장중 저점 $47,650~$47,700까지 급락 후 $48K 초반 일부 회복!"},
            {"label": "마운트곡스(Mt. Gox) 7개월 만의 대량 이체 (12/28)", "value": "10분 간격 2건 총 '34,358 BTC'(약 $16.6억 · 24,052 BTC + 10,306 BTC) 미확인 신규 지갑 이동", "change": "아캄(Arkham) 추적 기존 지갑 잔고 '29 BTC 미만'으로 축소 — 내부 재할당 vs 상환 준비(기한 2027/10/31) 미확인!"},
            {"label": "잠시 후(23:30 KST) 미국 현물 ETF 재개장 결전", "value": "쿠바 공습 + 대중 반도체법 + 마운트곡스 3중 악재 직후 첫 미국 기관장 오픈", "change": "온체인 분석상 오늘 하락의 약 70%는 쿠바 공습 전 이미 진행 ➔ 미 ETF 기관의 $48K 방어 여부가 핵심!"}
        ],
        "facts": [
            "가상자산 시장에 7개월 만에 **마운트곡스(Mt. Gox) 발 대형 오버행(잠재 매도 물량) 공포**가 재점화됐습니다(ForkLog·FinanceFeeds·TradingView). 온체인 추적 플랫폼 아캄(Arkham Intelligence)에 따르면 **12월 28일 파산 거래소 마운트곡스 연계 지갑에서 불과 10분 간격으로 24,052 BTC(약 11.6억 달러)와 10,306 BTC(약 4.98억 달러) 등 총 34,358 BTC(약 16.6억 달러)가 미확인 신규 주소로 전격 이체**됐습니다. 지난 6월 이후 7개월 만의 대규모 이동으로, 기존 추적 지갑 잔고는 **29 BTC 미만**으로 사실상 비워졌습니다.",
            "설상가상으로 미국 F-35 전투기의 쿠바 아바나항 정밀 공습과 미 대중 반도체법 자동 발효에 따른 글로벌 위험자산 회피까지 겹치며, 비트코인은 오늘 오후 **장중 저점 $47,650~$47,700 구간까지 급락**했습니다(Crypto.news·BitcoinKE). 다만 온체인 분석상 오늘 일간 하락 폭의 약 70%는 쿠바 공습 발표 수 시간 전부터 마운트곡스 이체·기술주 약세에 선반응해 이미 진행됐던 것으로 파악됐으며, 저녁 현재 **{{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}})**로 $48,000 초반 지지선을 사수 중입니다.",
            "법원 선임 마운트곡스 수탁인의 채권자 상환 최종 기한이 2027년 10월 31일로 연장되어 있는 만큼, 이번 34,358 BTC 이체가 실제 거래소 매도 준비인지 단순 내부 콜드월렛 재편성인지는 아직 확인되지 않았습니다(KuCoin·ForkLog). 결국 **잠시 후(한국시간 23시 30분) 성탄 연휴 이후 처음 문을 여는 미국 현물 비트코인 ETF 기관 자금이 $48,000 부근에서 저가 매수로 받아줄지**가 연말 바닥을 가를 최종 관문입니다."
        ],
        "previousImplication": "오늘 밤 미국 현물 BTC ETF 재개장과 12/30 FOMC 의사록까지 변동성 경계 및 레버리지·알트코인 전면 금지, 비트코인 95%+ 현물 코어 유지를 주문함 (12/28 모닝).",
        "newCatalyst": "12/28 마운트곡스 7개월 만에 34,358 BTC($16.6억) 전량급 대량 이동(기존 지갑 잔고 29 BTC 미만) + 미 쿠바 아바나 공습 쇼크 ➔ 비트코인 장중 $47,650 급락 후 {{LIVE:btc}}($48K 초반) 공방.",
        "updatedImplication": "아침 브리핑에서 경고한 대로 **$50K 문턱 추격을 참은 투자자만 오늘 장중 $47,650(-4%대) 급락 쇼크를 무사히 피했음**! 마운트곡스 34,358 BTC 이동은 과거에도 내부 콜드월렛 이동이었던 전례가 많아 즉각 투매할 악재는 아니지만, **거래소 입금 지갑(크라켄·비트스탬프 등)으로 실제 흘러가는지 여부**와 **오늘 밤 23:30 미국 현물 ETF 순유입/유출 데이터**를 확인하기 전까지는 절대 레버리지·물타기에 나서지 말고 비트코인 95%+ 현물 코어만 냉정히 지킬 것!",
        "implicationHistory": [
            {"time": "12/28 20:00", "text": "₿ 마운트곡스 7개월 만에 34,358 BTC($16.6억) 대량 이동 & 미 쿠바 공습 쇼크! 비트코인 장중 $47,650 급락 후 {{LIVE:btc}}({{LIVE:btc_usd}}) $48K 방어전 · 잠시 후 미 ETF 재개장!"}
        ],
        "actionPoints": [
            "아캄(Arkham) 등 온체인 추적상 마운트곡스 이동 물량(34,358 BTC)의 중앙거래소(CEX) 유입 여부 실시간 모니터링",
            "오늘 밤(12/28 23:30) 미국 현물 BTC ETF 재개장 수급 및 $48,000(6,400만원) 종가 방어 여부 확인 — 레버리지·알트코인 금지"
        ],
        "sources": ["ForkLog / FinanceFeeds / TradingView / KuCoin (2026.12.28 Arkham tracks two Mt. Gox transfers 10 mins apart totaling 34,358 BTC [$1.66B]—24,052 BTC & 10,306 BTC—leaving <29 BTC in tracked estate wallets; first major move in ~7 months; repayment deadline Oct 31, 2027)", "Crypto.news / BitcoinKE / UkrMedia (2026.12.28 BTC dips to intraday low ~$47,650–$47,700 amid Mt. Gox transfer, tech export curbs & Trump's Havana strike before trimming losses near $48K ahead of US ETF reopening)", "Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}} {{LIVE:btc_chg}}) / BTC-USD ({{LIVE:btc_usd}})"]
    },

    # ==========================================
    # 5. 거시 · 금리 · 금 · 환율: BoJ 의견요약 공개 직후 엔/달러 '162엔 돌파(5개월 최저 · 개입 경계)' & 국제 금 $3,610.30(-1.00%) 급락! 달러 반등 속 연말 현금화 압박 (agenda_374)
    # ==========================================
    {
        "id": "agenda_374",
        "asOfDate": "2026-12-28",
        "category": "gold",
        "categoryLabel": "국제 금 · 거시 · 환율",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🥇 [12/28 이브닝·BoJ 12월 의견요약 직후 엔/달러 '162엔 돌파(5개월 최저 · 외환개입 경계 최고조)' & 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,610선 급락!] 쿠바 공습·미중 반도체 갈등이 금 매수보다 연말 초저유동성 '달러 현금화(DXY {{LIVE:dxy}} 반등)'로 쏠리며 금값 $3,600 지지선 시험!",
        "title": "[12/28 이브닝·BoJ 의견요약 공개 직후 엔/달러 '162엔 돌파(5개월 최저 · 개입 경계)' & 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) 급락!] 달러 반등 속 연말 현금화 압박",
        "subtitle": "미·일 금리차 고착에 엔화 162엔대 추락 & 원/달러 {{LIVE:usdkrw}} 상승… 금값 $3,600 지지력 테스트 & 12/30 미 FOMC 의사록 대기!",
        "chartImage": "assets/charts/agenda_374.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "gold",
            "title": "국제 금 시세($/oz) 12/28 달러 반등·연말 현금화 압박 속 $3,600 지지선 시험 추이 ({{LIVE:gold}})",
            "subtitle": "실시간 API 연동 차트 · 전일 $3,651.50 회복분 반납하며 {{LIVE:gold}}({{LIVE:gold_chg}})로 하락 조정 — 달러인덱스 {{LIVE:dxy}} 반등!",
            "labels": ["12/12", "12/15", "12/16", "12/17", "12/18", "12/21", "12/22", "12/23", "12/24", "12/28"],
            "values": [3690, 3665, 3640, 3628, 3635, 3620, 3618, 3647, 3652, 3610],
            "unit": "$/oz",
            "color": "#d97706",
            "benchmark_val": 3600.0,
            "benchmark_label": "$3,600 심리적 지지선",
            "badge_text": "LIVE {{LIVE:gold}}"
        },
        "keyMetrics": [
            {"label": "국제 금($/oz) 12/28 저녁 실시간 시세", "value": "{{LIVE:gold}} ({{LIVE:gold_chg}}) · 최근 1개월 {{LIVE:gold_1m}}", "change": "주말 $3,651.50 돌파분을 반납하고 장중 $3,607~$3,616 구간으로 후퇴 — $3,600 바닥 지지력 재시험!"},
            {"label": "BoJ 의견요약 직후 엔화·달러·원화 동향", "value": "엔/달러 '162.00엔 돌파'(5개월 최저 · 개입 경계) · DXY {{LIVE:dxy}} ({{LIVE:dxy_chg}}) · 원/달러 {{LIVE:usdkrw}} ({{LIVE:usdkrw_chg}})", "change": "BoJ 위원 내 비둘기파(소비 취약성·변동성 경고) 병기 ➔ 미·일 금리차 부각되며 달러 강세·엔화 약세 자극!"},
            {"label": "원자재 엇갈린 반응 & 12/30 FOMC 경계", "value": "WTI {{LIVE:wti}} ({{LIVE:wti_chg}}) · 구리 {{LIVE:copper}} ({{LIVE:copper_chg}}) · 미 10년물 {{LIVE:us10y}}", "change": "영국 은행 휴일(12/28) 얇은 유동성 속 달러 현금화(Risk-Off)가 금값을 눌렀으나 WTI·구리는 플러스 방어!"}
        ],
        "facts": [
            "**오늘(12월 28일) 오전 8시 50분 공개된 일본은행(BoJ) 12월 회의 주요 의견 요약**에서 위원들이 엔저에 따른 물가 압력과 추가 긴축 필요성을 논의한 동시에 비둘기파 위원들이 소비 취약성과 시장 변동성을 경고하자, 외환시장은 연준(4.25% · 1월 추가 인상 85%)과의 금리차 고착에 반응했습니다(Investing.com·FXStreet). 그 결과 **엔/달러 환율이 162.00엔을 돌파하며 5개월 만의 최저치**로 미끄러졌고, 일본 재무성의 실개입('Yentervention') 경계감이 최고조에 달했습니다.",
            "달러 강세(**DXY {{LIVE:dxy}}, {{LIVE:dxy_chg}}**)와 영국 은행 휴일(UK Bank Holiday)로 얇아진 연말 유동성 속에서 **국제 금 시세는 오히려 {{LIVE:gold}}({{LIVE:gold_chg}})로 하락**했습니다(FXNX·FXStreet). 미국의 쿠바 아바나항 공습과 대중 반도체법 자동 발효 등 지정학 악재가 터졌음에도, 연말 포트폴리오 결산을 앞둔 기관들이 안전자산 금 매수 대신 **달러 현금화 및 증거금 확보(Risk-Off liquidation)**에 나서면서 장중 $3,607~$3,616 구간까지 밀려난 것입니다.",
            "이로써 국제 금은 심리적 마지노선인 **$3,600/oz 지지선**을 다시 시험하게 됐으며, 국내 외환시장에서도 야간 **원/달러 환율이 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})**로 올라서며 달러 강세 압력을 반영했습니다. 다만 중국 인민은행(PBoC)의 25개월 연속 금 매입과 WTI(**{{LIVE:wti}}**) 강세·지정학 불확실성이 하단을 받치고 있어, **수요일(12/30) 미 FOMC 의사록** 통과 여부가 금값 연초 반등의 분수령이 될 전망입니다."
        ],
        "previousImplication": "중국 인민은행 25개월 연속 금 매입과 3면 지정학 긴장을 근거로 $3,650선 안착을 주시하며 금 헤지 코어 유지를 권고함 (12/27 이브닝).",
        "newCatalyst": "12/28 BoJ 의견요약 직후 엔/달러 162엔 돌파(5개월 최저 · 개입 경계) + 달러인덱스 {{LIVE:dxy}} 반등 & 연말 저유동성 현금화 속 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,610선 하락.",
        "updatedImplication": "쿠바 공습 같은 대형 지정학 뉴스가 떴는데도 금값이 **{{LIVE:gold}}({{LIVE:gold_chg}})**로 밀린 이유는 **펀더멘털 훼손이 아니라 '영국 휴장·연말 북클로징 초저유동성 달러 현금화'** 때문임! 특히 **엔/달러 162엔 돌파로 일본 당국의 실개입 가능성**이 커져 달러 상단이 제한될 공산이 크므로, **국제 금 $3,600/oz 부근 지지 테스트 구간**은 오히려 금 헤지 비중을 점검하거나 12/30 FOMC 의사록 직후 분할 모아갈 유효한 가격대임!",
        "implicationHistory": [
            {"time": "12/28 20:00", "text": "🥇 BoJ 의견요약 직후 엔/달러 162엔 돌파(5개월 최저 · 개입 경계)! 달러 반등({{LIVE:dxy}})·연말 현금화 속 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,600 지지선 테스트!"}
        ],
        "actionPoints": [
            "엔/달러 162엔대 돌파에 따른 일본 외환당국 구두·실개입 여부 및 원/달러({{LIVE:usdkrw}}) 동조 상승 압력 모니터링",
            "국제 금 $3,600/oz 심리적 지지선 방어 여부와 12/30(수) 미 FOMC 의사록 직후 달러({{LIVE:dxy}})·금({{LIVE:gold}}) 방향 확인"
        ],
        "sources": ["Investing.com / FXStreet / FXNX / XTB (2026.12.28 BOJ Dec Summary of Opinions shows split between weak-yen inflation hawks & consumption/volatility doves; USD/JPY breaches 162.00 to 5-month yen low putting 'Yentervention' in focus; spot gold slips ~0.5–1.0% to $3,607–$3,616 amid rebounding USD & thin post-holiday risk-off liquidation)", "Yahoo Finance 실시간 (국제 금 {{LIVE:gold}} {{LIVE:gold_chg}}, DXY {{LIVE:dxy}} {{LIVE:dxy_chg}}, 원/달러 {{LIVE:usdkrw}}, WTI {{LIVE:wti}}, 구리 {{LIVE:copper}}, 미 10년물 {{LIVE:us10y}})"]
    }
]
