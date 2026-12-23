# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 회차 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 거시경제 · 금리 & 금($/oz): 다우존스 사상 첫 '50,000' 돌파 마감(50,106) · 나스닥 25,028 탈환! 11월 근원 PCE +0.2%(YoY 3.4% 3년 최고) · 1월 인상 확률 85% vs WTI 급락 · 금 반등 (agenda_326)
    # ==========================================
    {
        "id": "agenda_326",
        "asOfDate": "2026-12-24",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🏆 [12/24 성탄 이브 역사적 돌파·다우존스 사상 최초 '50,000' 돌파 마감({{LIVE:dow}}, {{LIVE:dow_chg}}) · 나스닥 {{LIVE:nasdaq}} 25,000 탈환 · S&P {{LIVE:sp500}}!] 11월 근원 PCE 전월비 +0.2%(연율 3.4% 3년 최고)·Q3 GDP +4.3% 확정으로 1월 연준 25bp 인상 확률 85% · 미 10년물 {{LIVE:us10y}} 고착에도 유가 {{LIVE:wti_chg}} 급락 & 미·중 휴전 연장이 산타랠리 점화!",
        "title": "[12/24 모닝·다우 사상 첫 '50,000' 공식 돌파({{LIVE:dow}}) · 나스닥 25,000 탈환!] 11월 근원 PCE +0.2%(연율 3.4% · 1월 인상 확률 85%) 뚫고 성탄 산타랠리 · 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) 반등",
        "subtitle": "미 10년물 {{LIVE:us10y}} 고금리에도 에너지발 헤드라인 PCE 둔화(+0.1%)와 Q3 GDP +4.3% 고성장, 유가 급락이 맞물리며 뉴욕 3대 지수 일제 랠리!",
        "chartImage": "assets/charts/agenda_326.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "dow",
            "title": "다우존스 산업평균지수(^DJI) 사상 최초 50,000선 돌파 마감 실시간 추이 ({{LIVE:dow}})",
            "subtitle": "실시간 API 연동 차트 · 11월 PCE 소화·유가 급락·미중 무역휴전 6개월 연장에 힘입어 {{LIVE:dow}}({{LIVE:dow_chg}}) 안착!",
            "labels": ["12/14", "12/15", "12/16", "12/17", "12/18", "12/19", "12/20", "12/21", "12/22", "12/23"],
            "values": [49120, 49280, 49390, 49450, 49575, 49575, 49575, 49800, 49781, 50106],
            "unit": "pt",
            "color": "#059669",
            "benchmark_val": 50000.0,
            "benchmark_label": "역사적 50,000pt 돌파",
            "badge_text": "LIVE {{LIVE:dow}}"
        },
        "keyMetrics": [
            {"label": "12/23 미국 3대 핵심 거시지표 최종 결과", "value": "11월 근원 PCE MoM +0.2% · YoY +3.4%(3년 최고) / 헤드라인 +0.1% · YoY +3.8% / Q3 GDP +4.3%", "change": "GDP 물가지수 +2.0% · 휘발유/에너지 하락으로 헤드라인 둔화(10월 3.9%→3.8%)했으나 근원은 3.3%→3.4% 반등!"},
            {"label": "뉴욕 3대 지수 역사적 마감 (12/23)", "value": "다우 {{LIVE:dow}}({{LIVE:dow_chg}} · 사상 첫 50,000 돌파) · S&P {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})", "change": "오늘 밤(12/24) 뉴욕증시 미 동부 오후 1시 조기 폐장 · 내일(12/25) 성탄절 전면 휴장!"},
            {"label": "미 10년물 · 1월 FOMC 인상 확률 & 금·구리", "value": "미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}} · 1월 25bp 인상 확률 ~85%) / 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) · 구리 {{LIVE:copper}}({{LIVE:copper_chg}})", "change": "국제 금은 5% 금리 부담 속에서도 저가매수 유입으로 $3,640대 반등, 구리는 미·중 휴전 연장에 +2%대 급등!"}
        ],
        "facts": [
            "성탄절 연휴를 앞두고 간밤 공개된 2026년 마지막 미국 대형 거시지표들이 **'끈적한 근원 물가 + 탄탄한 고성장'**을 동시에 확인시켰습니다(Newsquawk·TradingView·ABA). **3분기 GDP 최종치는 연율 +4.3%**(GDP 물가지수 +2.0%)로 견조함이 재확인됐고, 연준이 가장 중시하는 **11월 근원 PCE 물가지수는 전월비 +0.2%**로 시장 예상에 부합했으나 **전년비 +3.4%(10월 3.3%에서 상승 · 3년 만의 최고치)**로 끈적한 물가 압력을 드러냈습니다. 반면 에너지 가격 하락에 힘입어 **헤드라인 PCE는 전월비 +0.1%, 전년비 +3.8%(10월 3.9%에서 둔화)**로 숨을 돌렸습니다.",
            "끈적한 근원 물가(3.4%)와 4.3% 고성장 탓에 **미국 10년물 국채금리는 {{LIVE:us10y}}({{LIVE:us10y_chg}})**의 고점권을 지켰고, 채권시장은 **2027년 1월 FOMC에서 연준이 기준금리를 25bp 추가 인상할 확률을 약 85%**까지 반영했습니다(Motley Fool). 그럼에도 월가는 근원 PCE 전월비(+0.2%)가 쇼크를 피한 데다 **WTI 유가 급락({{LIVE:wti}}, {{LIVE:wti_chg}})**과 **미·중 무역휴전 6개월 연장** 소식까지 겹치자 강력한 성탄 산타랠리로 화답했습니다.",
            "결국 **다우존스 산업평균지수가 {{LIVE:dow}}({{LIVE:dow_chg}})에 마감하며 사상 최초로 '50,000선' 고지를 공식 정복**했고, **S&P 500은 {{LIVE:sp500}}({{LIVE:sp500_chg}})**, **나스닥은 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})**으로 하루 만에 25,000선을 되찾았습니다. 안전자산인 **국제 금(Gold)도 저가 매수세가 유입되며 {{LIVE:gold_chg}} 반등한 온스당 {{LIVE:gold}}**, 경기 선행 지표인 **구리 선물은 {{LIVE:copper_chg}} 급등한 {{LIVE:copper}}**를 기록했습니다."
        ],
        "previousImplication": "근원 PCE가 전월비 +0.2% 이하로만 안착해도 유가 급락과 맞물려 저PER 반도체·구글·국제 금의 동반 안도 반등이 가능하다고 진단함 (12/23 이브닝).",
        "newCatalyst": "12/23 미 11월 근원 PCE MoM +0.2%(예상 부합 · YoY +3.4%) · Q3 GDP +4.3% 확정 + 유가 급락(-3.75%) ➔ 다우 사상 첫 50,000 돌파({{LIVE:dow}}) · 나스닥 25,000 탈환 · 국제 금 {{LIVE:gold}} 반등.",
        "updatedImplication": "어제 저녁 예측한 **'근원 PCE MoM +0.2% 안도 + 유가 급락 ➔ 주식·금 동반 반등'** 시나리오가 다우 50,000 사상 첫 돌파로 화려하게 적중함! 다만 **기쁨에 취해 간과해선 안 될 핵심 경고등은 '11월 근원 PCE 연율 3.4%(3년 최고) · 미 10년물 {{LIVE:us10y}} · 2027년 1월 FOMC 25bp 추가 인상 확률 85%'**임! 2027년 초 금리 인상 사이클이 실제 현실화될 경우 **고부채·적자 테마주와 장기 국채**는 직격탄을 맞을 수 있으므로, 연말 랠리 구간에서도 **현금흐름이 확실한 저PER 대형 실적주 + 국제 금({{LIVE:gold}})·구리({{LIVE:copper}}) 실물 헤지** 원칙을 절대 흐트러뜨리지 말 것!",
        "implicationHistory": [
            {"time": "12/24 08:00", "text": "🏆 다우존스 사상 첫 '50,000' 공식 돌파({{LIVE:dow}}) · 나스닥 25,000 탈환! 11월 근원 PCE +0.2%(연율 3.4% · 1월 인상 확률 85%) 뚫고 성탄 산타랠리 · 국제 금 {{LIVE:gold}} 반등!"}
        ],
        "actionPoints": [
            "2027년 1월 FOMC 25bp 금리 인상 가능성(시장 85% 반영) 및 미 10년물 {{LIVE:us10y}} 고금리 장기화 전제로 새해 포트폴리오 점검",
            "오늘 밤(12/24) 뉴욕장 미 동부 13:00 조기 폐장 · 내일(12/25) 성탄 휴장 유동성 축소 구간 무리한 단타 자제"
        ],
        "sources": ["Motley Fool / Newsquawk / TradingView / ABA / TheStreet (Dec 23 US Final Q3 GDP +4.3%, Nov Core PCE +0.2% MoM / +3.4% YoY [3-yr high], Headline PCE +0.1% MoM / +3.8% YoY; Dow closes above historic 50,000 milestone at 50,106, S&P 500 7,378, Nasdaq 25,029; US 10Y holds ~5.03% with ~85% odds priced for Jan 2027 25bp Fed hike; Gold rebounds ~0.95%, WTI drops >3%)", "Yahoo Finance 실시간 ^DJI ({{LIVE:dow}}) / ^GSPC ({{LIVE:sp500}}) / ^IXIC ({{LIVE:nasdaq}}) / ^TNX ({{LIVE:us10y}}) / GC=F ({{LIVE:gold}}) / HG=F ({{LIVE:copper}}) / CL=F ({{LIVE:wti}})"]
    },

    # ==========================================
    # 2. 반도체 · AI 빅테크: 미·중 '부산 합의' 무역휴전 6개월 전격 연장(2027/7/10 · 중국 희토류 통제 완화)! NVDA +4.36% · 앤트로픽 +10.92% · AMD +2.52% 급반등 (agenda_327)
    # ==========================================
    {
        "id": "agenda_327",
        "asOfDate": "2026-12-24",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🤝 [12/24 특급 호재·미·중 무역휴전('부산 합의') 6개월 전격 연장 확정(2027/1/10 → 2027/7/10)!] 베선트 재무·그리어 USTR 공동성명 — 저율 관세 유지 & 중국 희토류 수출통제 완화 합의! 트럼프의 S.6088 회의론과 맞물리며 엔비디아 {{LIVE:nvda}}({{LIVE:nvda_chg}})·앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}})·AMD {{LIVE:amd}}({{LIVE:amd_chg}})·TSMC {{LIVE:tsm}}({{LIVE:tsm_chg}}) 일제 급반등!",
        "title": "[12/24 모닝·미·중 무역휴전 '6개월 전격 연장(2027/7/10)' & 희토류 통제 완화!] 엔비디아 {{LIVE:nvda_chg}} · 앤트로픽 {{LIVE:anthropic_chg}} · AMD {{LIVE:amd_chg}} · TSMC {{LIVE:tsm_chg}} 일제 급반등",
        "subtitle": "G20 정상회담 후속 '부산 합의' 연장 발표로 미-중 관세·희토류 전면전 공포 진화… S.6088 입법 압박 속에서도 빅테크 저가 매수세 폭발!",
        "chartImage": "assets/charts/agenda_327.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/24 미·중 '부산 합의' 6개월 연장(2027/7/10) 핵심 내용 & 미국 AI·반도체 급반등",
            "subtitle": "전일 중국 희토류 보복 경고를 단 하루 만에 뒤집은 백악관-베이징 전격 합의 — 글로벌 AI·반도체 공급망 안도 랠리!",
            "center_label": "미·중 무역휴전 6개월 연장\nNVDA +4.36% · ANT +10.92%",
            "badge_text": "12/24 무역휴전 연장",
            "nodes": [
                {"title": "'부산 합의' 2027/7/10까지 6개월 연장", "metric": "베선트 재무 · 그리어 USTR 공동성명", "desc": "내년 1월 10일 만료 예정이던 미·중 무역휴전을 2027년 7월 10일까지 전격 연장하며 '불필요한 경제 충격 회피'를 공식 선언!", "color": "#059669"},
                {"title": "저율 관세 유지 & 중국 희토류 통제 완화", "metric": "어제 희토류 보복 공포 즉각 해소", "desc": "기존 저율 관세 기조를 이어가는 동시에 중국의 핵심 희토류 수출 제한 등 일부 수출통제를 완화하기로 합의해 공급망 안도감 확산!", "color": "#0284c7"},
                {"title": "NVDA {{LIVE:nvda_chg}} · 앤트로픽 {{LIVE:anthropic_chg}}", "metric": "NVDA 1Q×4 {{LIVE:nvda_per1qx4}} · ANT {{LIVE:anthropic}}", "desc": "트럼프 대통령의 S.6088 강경 규제 회의론과 휴전 연장이 맞물리며 전일 급락했던 엔비디아({{LIVE:nvda}})와 앤트로픽이 강하게 반등!", "color": "#7c3aed"},
                {"title": "TSMC {{LIVE:tsm_chg}} · AMD {{LIVE:amd_chg}} 동반 회복", "metric": "TSM {{LIVE:tsm_per1qx4}} · 구글 4Q {{LIVE:google_per4q}}", "desc": "TSMC({{LIVE:tsm}})가 오픈AI·앤트로픽 지분 투자로 장기 AI 수요를 묶어둔 가운데 AMD({{LIVE:amd}})까지 반등(구글 {{LIVE:google}} 숨고르기)!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "미·중 무역휴전 6개월 연장 공식 발표 (12/23)", "value": "만료일 2027/1/10 ➔ 2027/7/10 연장 ('부산 합의' · 베선트·그리어 공동성명)", "change": "현행 저율 관세 유지 및 중국 희토류 수출통제 완화 포함 — 2027년 상반기 관세 절벽 리스크 제거!"},
            {"label": "12/23 뉴욕장 반도체·AI 5대 빅테크 반등 성적", "value": "앤트로픽 {{LIVE:anthropic}}({{LIVE:anthropic_chg}}) · NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}}) · AMD {{LIVE:amd}}({{LIVE:amd_chg}}) · TSM {{LIVE:tsm}}({{LIVE:tsm_chg}})", "change": "구글 {{LIVE:google}}({{LIVE:google_chg}} · 4Q {{LIVE:google_per4q}}) 숨고르기 · 필라델피아 반도체지수 {{LIVE:sox}} 회복세!"},
            {"label": "글로벌 7대 반도체·AI 최신 분기 PER 현황", "value": "NVDA 1Q×4 {{LIVE:nvda_per1qx4}} · TSM {{LIVE:tsm_per1qx4}} · 구글 4Q {{LIVE:google_per4q}} · 삼성 {{LIVE:samsung_per1qx4}} · SK {{LIVE:skhynix_per4q}}", "change": "S.6088(의회 331-0 통과 · 백악관 서명 대기) 불확실성 속에서도 미·중 타협 의지가 확인되며 실적주 매력 재부각!"}
        ],
        "facts": [
            "트럼프 행정부가 12월 23일 **미국과 중국이 '부산 합의(Busan Agreement)'로 알려진 무역휴전을 6개월 전격 연장해 만료 시한을 기존 2027년 1월 10일에서 2027년 7월 10일로 늦추기로 공식 합의했다**고 발표했습니다(조선일보·Farm Progress·WCNC). 스콧 베선트 재무장관과 제이미슨 그리어 무역대표부(USTR) 대표는 공동성명을 통해 불필요한 경제 혼란을 막기 위해 현행 저율 관세를 유지하고 **중국의 희토류 품목 등 일부 수출통제를 완화**한다고 밝혔습니다.",
            "불과 하루 전 중국의 희토류 보복 경고가 불거졌던 상황에서 나온 이번 전격 연장은 G20 정상회의 계기 트럼프–시진핑 회담의 후속 조치로, 의회가 331-0으로 통과시킨 반도체 수출통제법(S.6088)에 대해 트럼프 대통령이 공개적 회의론을 표한 직후 나와 시장에 강한 안도감을 안겼습니다(SBS).",
            "이 훈풍에 간밤 뉴욕 정규장에서 전일 급락했던 AI·반도체 빅테크에 대규모 저가 매수세가 쏟아졌습니다. **엔비디아({{LIVE:nvda}})가 {{LIVE:nvda_chg}} 급반등**하며 S&P 신용등급 강등 낙폭을 하루 만에 거의 만회했고, **앤트로픽({{LIVE:anthropic}})이 {{LIVE:anthropic_chg}} 급등**, **AMD({{LIVE:amd}}) {{LIVE:amd_chg}}**, **TSMC({{LIVE:tsm}}) {{LIVE:tsm_chg}}**로 일제히 반등했습니다(Motley Fool·TokenPost). 한편 TSMC는 오픈AI·앤트로픽 등 프런티어 AI 기업에 직접 투자를 확대하며 장기 첨단 파운드리 수요 기반을 한층 공고히 하고 있습니다(AI타임스)."
        ],
        "previousImplication": "트럼프 대통령의 S.6088 서명 주저와 중국 희토류 보복 경고로 향후 열흘간 극심한 뉴스 변동성이 예고되므로 미국 빅테크향 5대 저PER 코어 중심 원칙을 유지할 것을 권고함 (12/23 이브닝).",
        "newCatalyst": "12/23 미·중 '부산 합의' 무역휴전 6개월 전격 연장(2027/7/10 · 저율 관세 유지 및 중국 희토류 수출통제 완화) 발표 ➔ NVDA {{LIVE:nvda_chg}} · 앤트로픽 {{LIVE:anthropic_chg}} · AMD {{LIVE:amd_chg}} · TSMC {{LIVE:tsm_chg}} 급반등.",
        "updatedImplication": "어제 **'S&P 엔비디아 강등 + S.6088 + 중국 희토류 보복' 공포에서 공포 투매를 막았던 전략이 단 24시간 만에 NVDA +4.36% · 앤트로픽 +10.92% 대반격으로 100% 승리**함! 특히 **2027년 7월 10일까지 관세 휴전 및 중국 희토류 통제 완화**가 확정돼 내년 상반기 한국 수출과 글로벌 반도체 공급망의 최대 꼬리 위험이 제거됨! 다만 **의회 331-0 S.6088 서명 시한(10일)**은 여전히 남아 있으므로, 고PER·적자주(앤트로픽·AMD {{LIVE:amd_per1qx4}}) 급등 추격은 삼가고 **NVDA(1Q×4 {{LIVE:nvda_per1qx4}})·TSMC({{LIVE:tsm_per1qx4}})·구글(4Q {{LIVE:google_per4q}})·삼성({{LIVE:samsung_per1qx4}})·SK({{LIVE:skhynix_per4q}}) 5대 실적 코어**를 확고히 보유할 것!",
        "implicationHistory": [
            {"time": "12/24 08:00", "text": "🤝 미·중 '부산 합의' 무역휴전 6개월 전격 연장(2027/7/10 · 희토류 통제 완화)! NVDA {{LIVE:nvda_chg}} · 앤트로픽 {{LIVE:anthropic_chg}} · AMD {{LIVE:amd_chg}} · TSMC {{LIVE:tsm_chg}} 일제 급반등!"}
        ],
        "actionPoints": [
            "중국 희토류 통제 완화에 따라 어제 급등했던 단기 희토류 테마주 차익 매물 출회 주의 — 실물 반도체 실적 코어로 중심 복귀",
            "트럼프 대통령의 S.6088 최종 서명·거부권 결정(10일 기한) 및 한국 반도체(삼성·SK) 오늘 장중 외국인 연속 매수 확인"
        ],
        "sources": ["조선일보 / SBS / Farm Progress / WCNC / Motley Fool / TokenPost (Dec 23 US Treasury Sec. Bessent & USTR Greer announce 6-month extension of US-China 'Busan Agreement' trade truce from Jan 10 to July 10, 2027 keeping low tariffs and easing rare-earth curbs; NVDA rebounds +4.36%, Anthropic surges +10.92%, AMD +2.52%, TSM +0.80%)", "AI타임스 (TSMC deepens direct investments into frontier AI labs Anthropic & OpenAI to secure long-term foundry demand)", "Yahoo Finance 실시간 NVDA ({{LIVE:nvda}}) / ANT ({{LIVE:anthropic}}) / AMD ({{LIVE:amd}}) / TSM ({{LIVE:tsm}}) / GOOGL ({{LIVE:google}}) / ^SOX ({{LIVE:sox}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}})"]
    },

    # ==========================================
    # 3. 전쟁 · 지정학 · 방산 · 원자재: 러시아, 미 중재 '48시간 성탄 휴전' 발효 직전 우크라 전역 대규모 폭격(17~20명 사망) 후 휴전 돌입 + 트럼프 대이란 재경고 · WTI $81.18(-3.75%) 급락 (agenda_328)
    # ==========================================
    {
        "id": "agenda_328",
        "asOfDate": "2026-12-24",
        "category": "geopolitics",
        "categoryLabel": "전쟁 · 지정학 · 방산 · 원자재",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "⚔️ [12/24 안보 긴급·러시아, 미 중재 '48시간 성탄 휴전' 발효 불과 수 시간 전 키이우 등 우크라 전역 대규모 미사일·드론 폭격(17~20명 사망 · 수력발전소 댐 위협)!] 현재 48시간 성탄 휴전 공식 돌입 + 트럼프 '이란이 얌전히 있길, 아니면 끝장낼 것' 재경고 · 호르무즈 기뢰/선박 나포 지속 속 WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 급락 · 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) 반등!",
        "title": "[12/24 모닝·러, '48시간 성탄 휴전' 발효 직전 우크라 대규모 폭격(17~20명 사망) 후 휴전 돌입!] 트럼프 대이란 재경고 속 WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 급락 · 국제 금 {{LIVE:gold}} 반등",
        "subtitle": "휴전 직전까지 민간·전력망 초토화한 러시아와 호르무즈 기뢰·봉쇄 지속되는 중동… 단기 유가는 식었지만 2027년 K-방산·금 안전자산 명분은 더 공고!",
        "chartImage": "assets/charts/agenda_328.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/24 성탄절 양대 전선(우크라 48시간 휴전 · 이란/호르무즈) & 원자재(유가·금·구리) 현황",
            "subtitle": "러시아의 휴전 직전 막판 공습과 호르무즈 기뢰 긴장이 이어지는 가운데, 즉각 대이란 공습 보류로 WTI 유가는 $81대로 급락 진정!",
            "center_label": "48h 성탄 휴전 · 이란 경고\nWTI {{LIVE:wti}} · 금 {{LIVE:gold}}",
            "badge_text": "12/24 성탄 휴전·유가",
            "nodes": [
                {"title": "러시아, 휴전 직전 우크라 대규모 폭격", "metric": "사망 17~20명 · 키이우 수력댐 위협", "desc": "미국이 중재한 48시간 성탄 휴전 발효 직전 러시아가 수십 발의 미사일과 수백 대 드론으로 키이우·하르키우·자포리자 전력·민간시설을 강타!", "color": "#e11d48"},
                {"title": "48시간 성탄 휴전 공식 돌입 · 살얼음판", "metric": "크렘린 '위반 시 대규모 보복' 경고", "desc": "현재 임시 휴전이 발효됐으나 젤렌스키 대통령이 막판 민간 폭격을 강력 규탄하고 러시아도 대규모 보복을 경고해 휴전 유지가 불투명!", "color": "#ea580c"},
                {"title": "트럼프 대이란 재경고 · 미 의회 청문회", "metric": "'안 따르면 끝장낼 것' · 헤그세스 소환", "desc": "트럼프가 즉각 타격 보류 하루 만에 '끝장내겠다'고 경고했고 호르무즈 기뢰·봉쇄 충돌도 계속! 차기 미 상원 군사위는 1월 헤그세스 국방 소환 예고!", "color": "#7c3aed"},
                {"title": "원자재: 유가 급락 · 금/구리 동반 반등", "metric": "WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 금 {{LIVE:gold}} · 구리 {{LIVE:copper}}", "desc": "대이란 즉각 공습 보류 여파로 WTI 유가가 이틀째 하락해 $81.1대로 안정된 반면, 국제 금({{LIVE:gold_chg}})과 구리({{LIVE:copper_chg}})는 동반 강세!", "color": "#059669"}
            ]
        },
        "keyMetrics": [
            {"label": "우크라이나 48시간 성탄 휴전 & 직전 폭격 (Guardian)", "value": "발효 직전 러 대규모 미사일·드론 폭격(17~20명 사망) ➔ 현재 48시간 임시 휴전 돌입", "change": "키이우 외교·인도주의 공관 인근 및 수력발전소 댐 위협 — 휴전 연장보다 성탄 이후 재격화 우려 우세!"},
            {"label": "중동 · 미국 국내 정치 변수 (Anadolu Agency)", "value": "트럼프 '이란 안 따르면 끝장낼 것' 재경고 · 호르무즈 기뢰/봉쇄 위반 선박 무력화 지속", "change": "차기 미 상원 군사위원장, 내년 1월 피트 헤그세스 국방장관 소환해 이란전 전략 집중 추궁 예고!"},
            {"label": "에너지 · 귀금속 · 산업금속 실시간 마감", "value": "WTI {{LIVE:wti}}({{LIVE:wti_chg}}) · 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) · 구리 {{LIVE:copper}}({{LIVE:copper_chg}})", "change": "유가 급락은 글로벌 증시·물가에 청신호, 금($3,641)과 구리($5.51) 동반 반등은 안전자산·경기회복 동시 반영!"}
        ],
        "facts": [
            "미국이 중재한 **우크라이나–러시아 48시간 성탄절 임시 휴전**이 발효되기 불과 수 시간 전, 러시아군이 수십 발의 탄도·순항미사일과 수백 대의 자폭 드론을 동원해 키이우·자포리자·하르키우 전역에 대규모 공습을 퍼부었습니다(The Guardian·Times of Israel·ANI). 이 공격으로 **약 17~20명이 숨지고 수십 명이 다쳤으며 키이우 수력발전소 댐과 외교·인도주의 공관 인근까지 위협**받았습니다. 현재 48시간 휴전이 공식 발효됐으나 크렘린궁은 우크라이나 위반 시 대규모 보복을 경고했고, 젤렌스키 대통령은 막판 민간 표적 공격을 강력히 규탄했습니다.",
            "중동에서도 아슬아슬한 대치가 이어지고 있습니다(Anadolu Agency). 전날 '이란에 대한 즉각적 신규 타격 계획은 없다'고 밝혔던 트럼프 대통령은 12월 24일(현지) 다시 테헤란을 향해 **'얌전히 처신하길 바란다. 그렇지 않으면 끝장내 버릴 것(finish it off)'**이라고 강경 경고했고, 호르무즈 해협 인근에서는 기뢰·유조선 화재와 미군의 봉쇄 위반 선박 무력화 작전이 계속됐습니다. 미국 의회에서는 차기 상원 군사위원장이 내년 1월 **피트 헤그세스 국방장관을 소환해 이란전 전략 청문회**를 열겠다고 예고했습니다.",
            "다만 단기 전면 공습이 보류된 안도감이 유지되며 **WTI 원유 선물은 {{LIVE:wti_chg}} 급락한 배럴당 {{LIVE:wti}}**로 내려앉아 인플레이션 압력을 크게 덜어냈습니다(TheStreet). 반대로 **국제 금(Gold)은 {{LIVE:gold_chg}} 반등한 온스당 {{LIVE:gold}}**, **구리는 미·중 휴전 연장 호재까지 겹쳐 {{LIVE:copper_chg}} 급등한 {{LIVE:copper}}**를 기록했습니다."
        ],
        "previousImplication": "트럼프의 즉각 타격 보류 선언에 따른 WTI 유가 급락이 인플레 우려를 덜어주는 호재이나 중동·동유럽 화약고가 건재하므로 금·방산 중장기 헤지를 유지할 것을 권고함 (12/23 이브닝).",
        "newCatalyst": "12/24 러 48시간 성탄 휴전 직전 우크라 대규모 공습(17~20명 사망) 후 휴전 돌입 + 트럼프 대이란 재경고 · 호르무즈 기뢰 지속 + WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 급락 · 국제 금 {{LIVE:gold}} 반등.",
        "updatedImplication": "**'48시간 성탄 휴전 직전 막판 초토화 폭격 + 호르무즈 기뢰·트럼프 재경고'**는 2027년에도 동유럽과 중동의 근본적 종전이 쉽지 않음을 보여줌! 단기적으로는 **WTI {{LIVE:wti}}(-3.75%) 하락이 주식시장에 훈풍**을 주고 있으나, **국제 금({{LIVE:gold}}, +0.95%)이 $3,600 지지선에서 즉각 반등하고 구리({{LIVE:copper}}, +2.23%)까지 뛴 점**에 주목해 **금(5~10%)·K-방산·전력/구리 3대 실물 헤지**를 새해 핵심 방패로 변함없이 유지할 것!",
        "implicationHistory": [
            {"time": "12/24 08:00", "text": "⚔️ 러 '48시간 성탄 휴전' 직전 우크라 대규모 폭격(17~20명 사망) 후 휴전 돌입! 트럼프 대이란 재경고 속 WTI {{LIVE:wti}}({{LIVE:wti_chg}}) 급락 · 국제 금 {{LIVE:gold}} 반등!"}
        ],
        "actionPoints": [
            "48시간 성탄 휴전 종료(12/26 전후) 이후 우크라·중동 전선 재격화 여부 및 유가({{LIVE:wti}}) $80 지지력 주시",
            "국제 금({{LIVE:gold}} · $3,600 지지 후 반등) 및 K-방산·구리({{LIVE:copper}}) 실물 헤지 비중 유지"
        ],
        "sources": ["The Guardian / Times of Israel / ANI / Anadolu Agency (Dec 23-24 Russia unleashes massive missile & drone barrage across Ukraine killing 17-20 and threatening Kyiv hydroelectric dam hours before US-brokered 48-hour Christmas ceasefire takes effect; Trump warns Iran 'we'll just finish it off' if it fails to behave; Hormuz sea mine/tanker incidents continue; Senate Armed Services to summon DefSec Hegseth in Jan)", "Yahoo Finance 실시간 CL=F ({{LIVE:wti}}) / GC=F ({{LIVE:gold}}) / HG=F ({{LIVE:copper}})"]
    },

    # ==========================================
    # 4. 비트코인 95%+: 오늘 CME 옵션 만기 ➔ 내일(12/25) 데리빗 '$96억~$100억' 초대형 분기 옵션 만기! 6,286만원(-2.03% · $46,946) 숨고르기 (agenda_329)
    # ==========================================
    {
        "id": "agenda_329",
        "asOfDate": "2026-12-24",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "⏳ [12/24~25 비트코인 초거대 파생 결제 2연타!] 오늘(12/24) CME 월간 선물·옵션 만기 ➔ 내일(12/25 성탄절) 데리빗 '$96억~$100억' 초대형 분기 옵션 만기 D-1! 미 1월 금리 인상 확률 85%·12월 ETF 수십억 달러 유출 압박에 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $47K 공방 숨고르기!",
        "title": "[12/24 모닝·오늘 CME · 내일 데리빗 '$100억' 옵션 만기 2연타 카운트다운!] 1월 금리 인상 85% 압박에 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $47K 공방 숨고르기",
        "subtitle": "앤트로픽·코인베이스 양자보안 해명 발 $49.5K 숏청산($2억+) 이후 성탄절 얇은 호가창 속 옵션 '맥스 페인' 변동성 경계 최고조!",
        "chartImage": "assets/charts/agenda_329.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인(BTC-KRW, 만원) 12/24 CME · 12/25 $100억 데리빗 옵션 만기 앞 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · 미 10년물 5.03% 및 대형 옵션 결제 대기 속 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 숨고르기!",
            "labels": ["12/15", "12/16", "12/17", "12/18", "12/19", "12/20", "12/21", "12/22", "12/23", "12/24"],
            "values": [6088, 5929, 6110, 6010, 6336, 6226, 6016, 6103, 6312, 6286],
            "unit": "만원",
            "color": "#ea580c",
            "benchmark_val": 6300.0,
            "benchmark_label": "옵션 만기 공방선 6,300만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "비트코인 성탄 이브 아침 실시간 시세", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) · 최근 1개월 {{LIVE:btc_1m}}", "change": "직전 장중 고점 $49,500(6,522만원) 숏스퀴즈 이후 6,300만원($47K) 부근에서 숨 고르며 옵션 만기 대기!"},
            {"label": "12/24~25 초대형 파생상품 2연속 결제 (TradingView)", "value": "오늘(12/24) CME 월간 선물·옵션 만기 ➔ 내일(12/25) 데리빗 $96억~$100억 분기 옵션 만기", "change": "성탄절 얇은 호가창에서 미결제약정 대량 청산·롤오버가 겹쳐 현물 가격과 무관한 단기 급등락(휩소) 위험 극대화!"},
            {"label": "거시 · 현물 ETF 수급 현실", "value": "미 1월 25bp 금리 인상 확률 85% · 미 10년물 {{LIVE:us10y}} · 12월 현물 ETF 수십억 달러 유출", "change": "다우 50,000 돌파 산타랠리에도 크립토는 '금리 5%+ETF 이탈+옵션 만기' 3중 벽에 갇혀 디커플링 지속!"}
        ],
        "facts": [
            "뉴욕증시가 다우 50,000선을 뚫으며 성탄 산타랠리를 즐긴 반면, **비트코인은 12월 24일 아침 {{LIVE:btc_chg}} 내린 {{LIVE:btc}}({{LIVE:btc_usd}})**로 6,300만 원($47,000선) 부근에서 숨을 고르고 있습니다(Yahoo Finance·TipRanks). 간밤 11월 근원 PCE 전년비 3.4% 발표로 **2027년 1월 연준 금리 인상 확률이 약 85%로 치솟고 미 10년물 국채금리가 {{LIVE:us10y}}에 고착**된 점이 무이자 위험자산인 크립토의 발목을 잡았습니다.",
            "단기적으로 시장의 모든 눈은 **48시간 연속으로 도래하는 역대급 파생상품 만기**에 쏠려 있습니다(TradingView·CryptoSlate·CoinGabbar). **오늘(12월 24일) 시카고상품거래소(CME) 월간 비트코인 선물·옵션 만기**에 이어 **내일(12월 25일 성탄절) 데리빗(Deribit)에서 약 96억~100억 달러 규모의 초대형 분기 비트코인 옵션**이 일괄 만기 결제됩니다.",
            "앞서 앤트로픽과 코인베이스의 양자컴퓨터 보안 위협 해명 노트에 힘입어 2억 달러 이상의 숏 청산이 터지며 장중 고점 $49,500까지 급반등했던 여운은 남았으나(FXLeaders), **12월 누적 수십억 달러에 달하는 미국 현물 비트코인 ETF 자금 이탈**이 지속되는 한 본격적인 추세 반전은 성탄절 옵션 만기와 연초 기관 자금 복귀 이후에나 가늠할 수 있을 전망입니다."
        ],
        "previousImplication": "앤트로픽 양자보안 연구 노트로 양자 FUD는 진화됐으나 미 PCE와 12/25 옵션 만기 통과 전까지 레버리지·알트코인을 금지하고 비트코인 95%+ 현물 코어만 유지할 것을 권고함 (12/23 이브닝).",
        "newCatalyst": "12/24 CME 월간 만기 당일 & 12/25 데리빗 $96억~$100억 초대형 분기 옵션 만기 D-1 + 미 1월 금리 인상 확률 85% 반영 ➔ 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $47K 공방.",
        "updatedImplication": "어제 **6,522만 원($49K대) 숏스퀴즈 추격을 차단한 판단이 연속 적중**함! 이제 **오늘(CME)과 내일(데리빗 $100억) 48시간**은 성탄절 초박막 유동성 속에서 파생 마켓메이커의 헤지 물량 때문에 이유 없는 급등락이 가장 빈번한 위험 구간임! **선물·레버리지·알트코인은 100% 금지**하고, **12/25 옵션 만기 결제가 완전히 종료되는 12/26(토) 이후 방향성과 1월 초 ETF 자금 유입 전환을 확인한 뒤** 비트코인 95%+ 현물 비중의 추가 대응을 결정할 것!",
        "implicationHistory": [
            {"time": "12/24 08:00", "text": "⏳ 오늘 CME · 내일(12/25) 데리빗 '$100억' 옵션 만기 2연타 D-1! 1월 금리 인상 85% 압박에 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $47K 숨고르기!"}
        ],
        "actionPoints": [
            "오늘(12/24 CME)과 내일(12/25 데리빗 $100억) 48시간 옵션 결제 변동성 구간 — 레버리지·알트코인 전면 금지",
            "12/26(토) 성탄절 옵션 만기 해소 이후 $47K(6,300만원) 안착 여부 및 연초 미 현물 ETF 순유입 전환 확인"
        ],
        "sources": ["TradingView / CryptoSlate / CoinGabbar / CryptoTimes / TipRanks / FXLeaders (Dec 24 CME monthly futures/options expiry followed by Dec 25 Deribit $9.6B-$10B quarterly BTC options expiry; BTC consolidates near $46K-$47.5K after $200M+ short squeeze to ~$49.5K sparked by Anthropic/Coinbase quantum security relief notes amid persistent Dec spot ETF outflows)", "Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}}) / BTC-USD ({{LIVE:btc_usd}}) / ^TNX ({{LIVE:us10y}})"]
    },

    # ==========================================
    # 5. 한·미 증시 · 산업 · 세테크 & 한은 CCSI · 부동산 정책: 성탄 이브 코스피 5,250~5,300 재도전(다우 50,000·미중 휴전·NVDA +4.36% 훈풍) vs 한은 12월 소비자심리지수 102.0(3개월 연속 하락) & 전세대출 보증비율 80→70% 축소 D-8 (agenda_330)
    # ==========================================
    {
        "id": "agenda_330",
        "asOfDate": "2026-12-24",
        "category": "equities",
        "categoryLabel": "한·미 증시 · 산업 · 세테크",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🎄 [12/24(목) 성탄 이브 한국장 개장·정책 프리뷰] 다우 50,000 돌파·미·중 무역휴전 6개월 연장·엔비디아 {{LIVE:nvda_chg}} 급반등 훈풍 속 코스피({{LIVE:kospi}}) 5,250~5,300 재도전 & 외국인 2거래일 연속 순매수 시험! + 한은 12월 소비자심리지수(CCSI) 102.0(3개월 연속 하락) & 새해 비거주 1주택자 전세대출 보증비율 80%→70% 축소 논란!",
        "title": "[12/24 모닝·성탄 이브 코스피 5,250~5,300 재도전!] 다우 50,000·미중 휴전 6개월 연장·NVDA {{LIVE:nvda_chg}} 훈풍 vs 한은 소비자심리 102.0 '3개월 연속 하락' & 전세대출 보증 70% 축소 임박",
        "subtitle": "내일(12/25) 한·미 동시 성탄 휴장 앞 외국인 연속 순매수 안착 시험대… 배당·ISA/연금저축 절세 마무리 & 새해 전세대출 규제 체크 필수!",
        "chartImage": "assets/charts/agenda_330.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/24(목) 성탄 이브 한국장 개장 호재 & 국내 소비심리(CCSI)·전세대출 정책 체크포인트",
            "subtitle": "대외 대형 호재(다우 50,000 · 미중 6개월 휴전 · NVDA +4.36%)와 국내 체감경기 냉각(CCSI 3개월 연속 하락)이 교차하는 성탄 이브 장세!",
            "center_label": "12/24 코스피 5,250+ 도전\n미중 휴전 · 한은 CCSI 102.0",
            "badge_text": "12/24 성탄 이브 개장",
            "nodes": [
                {"title": "대외 3대 산타 선물 ➔ 코스피 5,250+ 도전", "metric": "다우 50,106 · NVDA +4.36% · 미중 휴전", "desc": "어제 14거래일 만에 순매수로 돌아선 외국인이 오늘 미·중 휴전 6개월 연장·엔비디아 급반등에 힘입어 2거래일 연속 매수에 나설지가 관건!", "color": "#059669"},
                {"title": "삼성·SK 초저PER 반등 탄력 검증", "metric": "삼성 {{LIVE:samsung_per1qx4}} · SK {{LIVE:skhynix_per4q}}", "desc": "삼성전자({{LIVE:samsung}})·SK하이닉스({{LIVE:skhynix}})가 NVDA({{LIVE:nvda_chg}})·TSMC({{LIVE:tsm_chg}}) 반등과 관세 불확실성 해소의 최대 수혜 기대!", "color": "#0284c7"},
                {"title": "한은 12월 소비자심리지수 '102.0'", "metric": "전월비 -1.1p · 3개월 연속 하락", "desc": "한국은행 소비자동향조사서 CCSI가 3개월째 하락 — 증시 변동성과 반도체 업황 불확실성이 국내 가계 체감경기를 짓누른 결과!", "color": "#d97706"},
                {"title": "전세대출 보증비율 80% ➔ 70% 축소", "metric": "다주택·비거주 1주택자 새해 시행 임박", "desc": "수도권·규제지역 전세대출 보증 축소와 토허제 연장이 맞물리며 당정 '통계상 물량 증가' 인식과 현장 세입자 고통 간 온도 차 심화!", "color": "#e11d48"}
            ]
        },
        "keyMetrics": [
            {"label": "12/24 성탄 이브 국내 증시 개장 여건", "value": "코스피 직전 {{LIVE:kospi}} · 코스닥 {{LIVE:kosdaq}} · 원/달러 {{LIVE:usdkrw}}", "change": "다우 50,000 돌파·미중 6개월 무역휴전 연장·NVDA +4.36%·유가 -3.75% 급락 등 4대 대외 호재 동시 유입!"},
            {"label": "한국은행 12월 소비자동향조사 (12/24 발표)", "value": "소비자심리지수(CCSI) 102.0 (전월 대비 -1.1p · 3개월 연속 하락세)", "change": "국내외 증시 조정과 반도체 불확실성이 소비심리 위축 요인 — 내수 소비주보다 수출 대형주 우위 재확인!"},
            {"label": "부동산 전세대출 규제 & 연말 휴장·세테크 일정", "value": "수도권 비거주 1주택·다주택 전세대출 보증 80%→70% 축소(D-8) / 내일(12/25) 한·미 성탄 휴장", "change": "오늘 밤 뉴욕장 13:00 ET 조기 폐장 — 국내 연말 폐장 전 ISA·연금저축(IRP) 절세 납입 및 배당락 일정 점검!"}
        ],
        "facts": [
            "내일(12월 25일) 한·미 증시 동시 성탄 휴장을 앞둔 **12월 24일(목) 한국 증시**는 간밤 **다우존스 사상 첫 50,000 돌파, 미·중 무역휴전 6개월 연장(2027년 7월 10일), 엔비디아(+4.36%)·앤트로픽(+10.92%) 급반등, WTI 유가 급락(-3.75%)**이라는 4대 대외 호재를 안고 **코스피({{LIVE:kospi}}) 5,250~5,300선 재도전**에 나섭니다(파이낸셜타임스·EBN). 어제 14거래일 만에 순매수로 돌아선 외국인이 오늘 반도체 대형주(삼성전자 {{LIVE:samsung}}·SK하이닉스 {{LIVE:skhynix}}) 중심으로 2거래일 연속 매수세를 이어갈지가 핵심 관전 포인트입니다.",
            "다만 국내 실물 체감경기는 여전히 무겁습니다. **한국은행이 발표한 '12월 소비자동향조사'에서 12월 소비자심리지수(CCSI)는 102.0으로 전월 대비 1.1포인트 떨어지며 3개월 연속 하락세**를 기록했습니다(뉴데일리). 한국은행은 국내외 증시 변동성과 반도체 업황 불확실성이 가계의 경제 심리를 위축시켰다고 분석했습니다.",
            "부동산 정책 측면에서는 새해 시행을 불과 8일 앞둔 **다주택자 및 비거주 1주택자 전세대출 보증비율 축소(수도권·규제지역 80%→70%)** 등 대출 조이기가 토허제 연장과 맞물려 전·월세 가격 상승 압력을 키운다는 '정책 엇박자' 논란이 이어지고 있습니다(파이낸셜뉴스·연합인포맥스). 통계상 물량 증가를 강조하는 정부 인식과 갱신 만기·월세 부담을 겪는 현장 세입자 간 온도 차가 뚜렷해 연초 임대차 시장의 변동성이 불가피할 전망입니다."
        ],
        "previousImplication": "어제 외국인 14거래일 만의 순매수 전환이 오늘(12/24) 연속 매수로 안착하는지 확인하고 성탄 휴장 전 배당·절세 일정을 마무리할 것을 권고함 (12/23 이브닝).",
        "newCatalyst": "12/24 다우 50,000 돌파·미중 휴전 6개월 연장·NVDA +4.36%·유가 -3.75% 4대 대외 호재 동시 유입 + 한은 12월 CCSI 102.0(3개월 연속 하락) + 새해 전세대출 보증비율 80→70% 축소 D-8.",
        "updatedImplication": "**'대외 4대 산타 선물(다우 50,000·미중 휴전·NVDA 급반등·유가 급락) vs 국내 CCSI 3개월 연속 하락'**의 대비는 2027년에도 **국내 내수·유통주보다 글로벌 수출·반도체 코어(삼성 1Q×4 {{LIVE:samsung_per1qx4}}·SK 4Q {{LIVE:skhynix_per4q}})가 압도적으로 유리**함을 다시 입증함! 단, 어제 급등했던 **희토류 테마주는 미·중 희토류 통제 완화 합의로 단기 급락 위험**이 크므로 즉시 경계하고, 내일(12/25) 성탄 휴장을 앞둔 오늘 **외국인 2일 연속 순매수 확인과 ISA·연금저축 세액공제 한도 납입 완료**에 집중할 것!",
        "implicationHistory": [
            {"time": "12/24 08:00", "text": "🎄 성탄 이브 코스피 5,250~5,300 재도전! 다우 50,000·미중 6개월 휴전·NVDA +4.36% 훈풍 vs 한은 CCSI 102.0(3개월 연속 하락) & 전세대출 보증 70% 축소 D-8!"}
        ],
        "actionPoints": [
            "오늘(12/24) 외국인 2거래일 연속 순매수 안착 여부 확인 — 미·중 희토류 통제 완화에 따른 단기 희토류 테마 급락 주의",
            "내일(12/25) 한·미 성탄 휴장 — 연말 배당 기준일 및 ISA·연금저축/IRP 세액공제 납입 오늘 중 최종 마무리"
        ],
        "sources": ["파이낸셜타임스 / 뉴데일리 / EBN (2026.12.24 코스피 5,223.44 반등 후 성탄 이브 개장 · 미중 관세유예 6개월 연장 훈풍 · 한국은행 12월 소비자심리지수 CCSI 102.0 전월비 -1.1p 3개월 연속 하락)", "파이낸셜뉴스 / 연합인포맥스 / 뉴데일리 (수도권·규제지역 다주택·비거주 1주택자 전세대출 보증비율 80%→70% 축소 임박 및 임대차 정책 엇박자 논란)", "Yahoo Finance/Naver 실시간 ^KS11 ({{LIVE:kospi}}) / ^KQ11 ({{LIVE:kosdaq}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}}) / KRW=X ({{LIVE:usdkrw}}) / NVDA ({{LIVE:nvda}})"]
    }
]
