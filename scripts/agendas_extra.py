# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 회차 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 거시경제 · 미 11월 근원 PPI 4.9% 끈적함에 뉴욕 2연속 급락 vs 미 10년물 4.84% 하락·금/구리 강세 (agenda_232)
    # ==========================================
    {
        "id": "agenda_232",
        "asOfDate": "2026-12-16",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "📉 [미 11월 근원 PPI 4.9% 끈적함에 뉴욕 2거래일 연속 급락!] 헤드라인 -0.1%(YoY 5.7% 하회)에도 근원 PPI 4.9% 경계감에 S&P {{LIVE:sp500}}({{LIVE:sp500_chg}}) · 다우 {{LIVE:dow}}({{LIVE:dow_chg}}) · 나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})! 단 미 10년물 {{LIVE:us10y}} 4.84% 추가 하락 · 금 {{LIVE:gold}}({{LIVE:gold_chg}}) · 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) 반등!",
        "title": "[12/16 모닝·미 근원 PPI 4.9% 충격] 뉴욕 2거래일 연속 급락: S&P {{LIVE:sp500}}({{LIVE:sp500_chg}}) 6,893 · 다우 -1.62%! 단 미 10년물 {{LIVE:us10y}} 4.84% 하락 · WTI {{LIVE:wti}} $76.1 · 금 {{LIVE:gold}} 강세",
        "subtitle": "에너지 급락(-1.4%) 덕에 헤드라인 PPI는 마이너스(-0.1%)였으나 근원 물가(4.9%)가 고금리 공포 자극… 내일(12/17) BoE·ECB · 금요일 BoJ 슈퍼위크 돌입!",
        "chartImage": "assets/charts/agenda_232.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "sp500",
            "title": "미국 S&P 500 지수 최근 10거래일 실시간 추이 ({{LIVE:sp500}})",
            "subtitle": "실시간 API 연동 차트 · 미 11월 근원 PPI 4.9% 경계감에 2거래일 연속 밀리며 {{LIVE:sp500}}({{LIVE:sp500_chg}}) 6,900선마저 이탈!",
            "labels": ["12/02", "12/03", "12/04", "12/07", "12/08", "12/09", "12/10", "12/11", "12/14", "12/15"],
            "values": [7248.0, 7230.0, 7180.0, 7110.0, 7142.0, 7195.0, 7046.8, 7066.2, 6984.6, 6893.5],
            "unit": "pt",
            "color": "#e11d48",
            "benchmark_val": 7000.0,
            "benchmark_label": "이탈된 7,000pt 저항선",
            "badge_text": "LIVE {{LIVE:sp500}}"
        },
        "keyMetrics": [
            {"label": "미 11월 PPI 확정치 (BLS 발표)", "value": "헤드라인 MoM -0.1% (YoY 5.7%) / 근원 YoY 4.9%", "change": "상품(-1.4%, 에너지 하락)이 헤드라인(예상 5.9% 하회)을 끌어내렸으나 근원(식품·에너지·무역 제외) 4.9% 끈적!"},
            {"label": "12/15(화) 뉴욕 4대 지수 마감", "value": "S&P {{LIVE:sp500}}({{LIVE:sp500_chg}}) / 다우 {{LIVE:dow}}({{LIVE:dow_chg}})", "change": "나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) · SOX {{LIVE:sox}}({{LIVE:sox_chg}}) — 오라클 +9.86% 폭등 덕에 기술주 낙폭은 상대 방어!"},
            {"label": "채권·원자재·환율 뚜렷한 호재 신호", "value": "미 10년물 {{LIVE:us10y}}({{LIVE:us10y_chg}}) / WTI {{LIVE:wti}}({{LIVE:wti_chg}}) / 금 {{LIVE:gold}}({{LIVE:gold_chg}})", "change": "DXY {{LIVE:dxy}}({{LIVE:dxy_chg}}) 106 벽에 막혀 숨고르기 + 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) 반등 · 원/달러 {{LIVE:usdkrw}}!"}
        ],
        "facts": [
            "12월 15일(현지시간) 미국 노동통계국(BLS)이 발표한 **11월 생산자물가지수(PPI)**는 헤드라인과 근원 지표가 엇갈린 신호를 보냈습니다(BLS·TradingEconomics). 에너지 가격 하락으로 최종수요 상품 가격이 -1.4% 떨어지면서 **헤드라인 PPI는 전월 대비 -0.1%, 전년 대비 5.7%(컨센서스 5.9% 하회)**로 둔화했으나, 식품·에너지·무역서비스를 제외한 **근원 PPI가 전년 대비 4.9%**로 여전히 높게 나타나 연준 고금리 장기화 경계감을 자극했습니다.",
            "이에 뉴욕 증시는 2거래일 연속 하락세를 이어갔습니다(Motley Fool). **S&P 500은 {{LIVE:sp500_chg}} 내린 {{LIVE:sp500}}**로 6,900선마저 내줬고, **다우는 {{LIVE:dow_chg}} 급락한 {{LIVE:dow}}**를 기록했습니다. 반면 오라클(+9.86%)의 폭발적 반등 덕분에 **나스닥({{LIVE:nasdaq}}, {{LIVE:nasdaq_chg}})과 필라델피아 반도체지수({{LIVE:sox}}, {{LIVE:sox_chg}})**는 상대적으로 낙폭을 줄였습니다.",
            "고무적인 거시 신호도 동시에 나타났습니다. 헤드라인 PPI 마이너스 전환과 **WTI 원유({{LIVE:wti}}, {{LIVE:wti_chg}})의 $76.1 하락**에 힘입어 **미 10년물 국채금리가 {{LIVE:us10y_chg}} 내린 {{LIVE:us10y}}(4.84%)**로 3거래일 연속 안정됐고, **달러인덱스(DXY {{LIVE:dxy}})**가 106 문턱에서 숨을 고르자 **국제 금({{LIVE:gold}}, {{LIVE:gold_chg}})과 구리({{LIVE:copper}}, {{LIVE:copper_chg}})**가 강하게 반등했습니다."
        ],
        "previousImplication": "중국 11월 실물 쇼크 속 오늘 밤 미 11월 PPI 둔화(-0.2% 전망)와 DXY 106 저지 여부가 반전 신호탄이 될 것임을 제시함 (12/15 이브닝).",
        "newCatalyst": "12/15 미 11월 헤드라인 PPI -0.1%(YoY 5.7% 하회) vs 근원 4.9% 끈적함 ➔ 뉴욕 2연속 하락(S&P 6,893) vs 미 10년물 4.84% 하락·DXY 105.8 숨고르기·금/구리 강세.",
        "updatedImplication": "증시 표면(S&P -1.3%)은 무서워 보이지만 속살은 훨씬 건강해짐 — **미 10년물 국채금리가 4.84%까지 내려왔고, WTI가 $76.1(-1.81%)로 꺾였으며, DXY 106 돌파가 막히면서 금({{LIVE:gold}})·구리({{LIVE:copper}})가 먼저 반등**함! 오늘 한국장(코스피 {{LIVE:kospi}})은 SOX 낙폭 축소(-0.52%)와 오라클 +9.86%·트럼프 무역휴전 연장 예고에 힘입어 5,000선 부근 바닥 다지기에 들어설 전망이며, **내일(12/17) ECB·BoE·마이크론 실적**까지 통과하면 연말 반등 판이 열릴 것!",
        "implicationHistory": [
            {"time": "12/16 08:00", "text": "📉 미 11월 근원 PPI 4.9% 경계에 S&P 6,893(-1.3%) 2연속 하락! 단 10년물 4.84%·WTI $76.1·DXY 105.8 안정 & 금·구리 반등!"}
        ],
        "actionPoints": [
            "1배수 미국채(10년물 4.84% 추가 수익)·KRX 금현물({{LIVE:gold}} +0.96%)·구리 방어 포트폴리오 그대로 유지",
            "내일(12/17) BoE·ECB 금리 결정과 밤 마이크론 실적 전까지 레버리지 금지, 5,000선 부근 코스피 코어 보유 사수"
        ],
        "sources": ["Yahoo Finance 실시간 ^GSPC ({{LIVE:sp500}}) / ^IXIC ({{LIVE:nasdaq}}) / ^DJI ({{LIVE:dow}}) / ^SOX ({{LIVE:sox}}) / ^TNX ({{LIVE:us10y}}) / DX-Y.NYB ({{LIVE:dxy}}) / GC=F ({{LIVE:gold}}) / CL=F ({{LIVE:wti}}) / HG=F ({{LIVE:copper}})", "US BLS / TradingEconomics / Advisor Perspectives / Motley Fool (Dec 15 US Nov PPI: headline -0.1% MoM / 5.7% YoY beating 5.9% est as goods fell -1.4%, while core ex-food/energy/trade held sticky at 4.9% YoY; S&P 6,893 -1.30%, Dow -1.62%, Nasdaq -0.87%)"]
    },

    # ==========================================
    # 2. 반도체 · AI: 오라클 +9.86% 폭등 vs 엔비디아 -3.56%('아마존 364일 외상 GPU' 보도 · 1Q×4 PER 10.96배 진입!) (agenda_233)
    # ==========================================
    {
        "id": "agenda_233",
        "asOfDate": "2026-12-16",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "⚡ [AI 반도체 극단 차별화!] 오라클 +9.86%($108.32) 폭등 · 앤트로픽 {{LIVE:anthropic_chg}} · AMD {{LIVE:amd_chg}} 반격 vs 엔비디아 {{LIVE:nvda}}({{LIVE:nvda_chg}} · 1Q×4 {{LIVE:nvda_per1qx4}}배 — 10배대 진입!) '아마존 364일·메타 90일 외상 GPU 공급' 보도에 급락!",
        "title": "[12/16 모닝·오라클 +9.86% vs 엔비디아 -3.56%] 오라클 AI 부채 공포 일축하며 폭등! 반면 엔비디아 '아마존 364일 외상 공급' 보도에 {{LIVE:nvda}}({{LIVE:nvda_chg}}) — 1Q×4 PER {{LIVE:nvda_per1qx4}}배 '10배대' 진입!",
        "subtitle": "구글 {{LIVE:google}}(4Q {{LIVE:google_per4q}}배)·TSMC {{LIVE:tsm}}(1Q×4 {{LIVE:tsm_per1qx4}}배) 동반 눌림 vs AMD +1.78%·앤트로픽 +4.88% 반등… 내일(12/17 장후) 마이크론 실적 D-1!",
        "chartImage": "assets/charts/agenda_233.svg",
        "chartConfig": {
            "type": "bar",
            "title": "12/15(화) 뉴욕 AI·반도체 주요 종목 극단적 수익률 차별화 (%)",
            "subtitle": "오라클(+9.86%)·앤트로픽(+4.88%)·AMD(+1.78%) 반격 vs 외상 결제 논란에 휩싸인 엔비디아(-3.56%)·TSMC(-1.79%)·구글(-1.51%) 조정!",
            "categories": ["오라클", "앤트로픽", "AMD", "구글", "TSMC", "엔비디아"],
            "series_name_1": "12/15 정규장 등락률 (%)",
            "values_1": [9.86, 4.88, 1.78, -1.51, -1.79, -3.56],
            "color_1": "#0284c7",
            "unit": "%"
        },
        "keyMetrics": [
            {"label": "12/15 뉴욕 AI 승자 (부채 공포 돌파)", "value": "오라클 +9.86%($108.32) · 앤트로픽 {{LIVE:anthropic_chg}} · AMD {{LIVE:amd_chg}}", "change": "오라클 거래량 평균 대비 +169% 폭증! FY27 매출 $900억+ 재확인·EPS 가이던스 상향으로 AI 거품론 정면 반박!"},
            {"label": "엔비디아 -3.56% 급락 핵심 배경", "value": "NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}}) — '아마존 364일·메타 90일 외상' 보도", "change": "구글 TPU·AWS Trainium 견제 속 초장기 결제 조건(BNPL) 제공 보도로 단기 투심 위축 — 1Q×4 PER 10.96배 진입!"},
            {"label": "7대 반도체·AI 실시간 분기 PER", "value": "NVDA 1Q×4 {{LIVE:nvda_per1qx4}} · 구글 4Q {{LIVE:google_per4q}} · TSM 1Q×4 {{LIVE:tsm_per1qx4}}", "change": "삼성 1Q×4 {{LIVE:samsung_per1qx4}} · SK 4Q {{LIVE:skhynix_per4q}} · AMD 1Q×4 {{LIVE:amd_per1qx4}} · ANT 4Q {{LIVE:anthropic_per4q}}!"}
        ],
        "facts": [
            "12월 15일(현지시간) 뉴욕 기술주 시장은 종목별 극단적 명암이 엇갈렸습니다(Nasdaq·Motley Fool). 전날 장 마감 후 클라우드 인프라(OCI) +146% 서프라이즈를 발표한 **오라클(ORCL)**은 3개월 평균 대비 169% 폭증한 거래량 속에 **+9.86% 폭등한 108.32달러**에 마감했습니다. 경영진이 FY27 연간 매출 900억 달러 이상 전망을 재확인하고 EPS 가이던스를 상향하면서 월가의 AI 데이터센터 부채 공포를 상당 부분 진화했습니다.",
            "반면 AI 대장주 **엔비디아({{LIVE:nvda}}, {{LIVE:nvda_chg}})**는 하루 만에 -3.56% 급락하며 **120달러 선이 깨지고 최근 1분기×4 PER {{LIVE:nvda_per1qx4}}배(10배대!)**까지 내려앉았습니다. 엔비디아가 구글 TPU·아마존 Trainium 등 자체 칩 공세에 맞서 초대형 GPU 수주를 방어하기 위해 **아마존에 최대 364일(1년), 메타에 90일의 장기 외상 결제 조건('Buy Now, Pay Later')**을 제공했다는 보도가 투자자들의 현금회수 우려를 자극했기 때문입니다(Dealroom).",
            "이 여파로 **TSMC({{LIVE:tsm}}, {{LIVE:tsm_chg}} · 1Q×4 {{LIVE:tsm_per1qx4}}배)**와 **구글({{LIVE:google}}, {{LIVE:google_chg}} · 4Q {{LIVE:google_per4q}}배)**도 동반 약세를 보였으나, **앤트로픽({{LIVE:anthropic}}, {{LIVE:anthropic_chg}})**과 **AMD({{LIVE:amd}}, {{LIVE:amd_chg}})**는 강하게 반등했습니다. 특히 구글이 제미나이 수요 대응을 위해 오라클 GPU 클라우드 임차까지 병행 중임이 확인되며(SemiDoped), 내일(12/17 장후) **마이크론 실적**을 앞둔 AI 메모리·클라우드 실수요 자체는 흔들림이 없습니다."
        ],
        "previousImplication": "오라클 장후 +4% 서프라이즈로 AI 수요 건재를 확인하며 1군 빅칩 코어 사수를 권고함 (12/15 모닝).",
        "newCatalyst": "12/15 정규장 오라클 +9.86%($108.32) 폭등·앤트로픽 +4.88%·AMD +1.78% vs 엔비디아 '아마존 364일·메타 90일 외상' 보도에 -3.56%(1Q×4 PER 10.96배) 하락.",
        "updatedImplication": "엔비디아의 외상 결제(364일) 논란은 분명 **'독점 가격 결정력이 예전만 못하다'**는 경쟁 심화 신호이지만, 동시에 **엔비디아의 최근 1분기×4 PER이 {{LIVE:nvda_per1qx4}}배(10.9배!), 구글 4Q {{LIVE:google_per4q}}배(13.3배!), TSMC 1Q×4 {{LIVE:tsm_per1qx4}}배(17.8배!), 삼성 3.73배·SK 4.30배**까지 내려온 것은 명백한 공포 할인 영역임! 특히 오라클 +9.86%가 증명했듯 AI 인프라 투자 자체는 꺾이지 않았으므로, **내일 밤(12/17 장후) 마이크론 실적**을 기점으로 극저평가 1군 코어(삼성·SK·구글·TSMC·NVDA)의 되돌림을 노릴 것!",
        "implicationHistory": [
            {"time": "12/16 08:00", "text": "⚡ 오라클 +9.86% 폭등 vs 엔비디아 '아마존 364일 외상' 보도에 -3.56%(1Q×4 {{LIVE:nvda_per1qx4}}배 10배대 진입)! 구글 13.3배·TSM 17.8배 초저평가!"}
        ],
        "actionPoints": [
            "엔비디아({{LIVE:nvda}}, 1Q×4 {{LIVE:nvda_per1qx4}}배)·구글({{LIVE:google}}, 4Q {{LIVE:google_per4q}}배)·TSMC({{LIVE:tsm}}, 1Q×4 {{LIVE:tsm_per1qx4}}배) 10~17배대 초저평가 구간 패닉 매도 금지",
            "내일 밤(12/17 장후, 한국 18일 새벽) 마이크론 HBM 2027 가이던스 및 $351.6억 자사주 매입 발표 최종 확인"
        ],
        "sources": ["Yahoo Finance/CNBC 실시간 NVDA ({{LIVE:nvda}}) / TSM ({{LIVE:tsm}}) / GOOGL ({{LIVE:google}}) / AMD ({{LIVE:amd}}) / ANT ({{LIVE:anthropic}})", "Nasdaq / Motley Fool / Oracle / TNFX (Dec 15 Oracle surges +9.86% to $108.32 on +169% volume reaffirming FY27 rev >$90B & raising EPS guide, easing AI debt panic)", "Dealroom / SemiDoped / BigGo (Dec 15-16 reports Nvidia offered 364-day payment terms to Amazon & 90-day terms to Meta amid TPU/Trainium competition; Google rents Oracle GPU clusters alongside TPU expansion)"]
    },

    # ==========================================
    # 3. 지정학 · 마이애미 트럼프-시진핑 만찬 '1/10 무역휴전 연장' 공식 예고 & 미 하원 $1.14조 국방예산 대치 (agenda_234)
    # ==========================================
    {
        "id": "agenda_234",
        "asOfDate": "2026-12-16",
        "category": "geopolitics",
        "categoryLabel": "전쟁 · 지정학 · 방산 · 원자재",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🤝 [미·중 무역휴전(1/10 만료) 연장 공식 예고!] 트럼프, 시진핑과 마이애미 만찬 앞 '무역휴전 연장·중국 대두 구매 확대' 직접 시사(USTR 그리어 동조) + 미 하원 공화당 '$1.14조 초대형 국방예산안' 재추진 vs 이란 전쟁 제한조항 격돌!",
        "title": "[12/16 모닝·미·중 무역휴전 연장 예고] 트럼프·USTR '1/10 만료 미·중 무역휴전 연장' 시사(희토류·대두 조율) + 미 하원 '$1.14조 국방예산안' vs 이란 제동조항 정면 대치!",
        "subtitle": "관세 파국 피하며 WTI {{LIVE:wti}} $76.1 안정·구리 {{LIVE:copper}} +1.48% 반등… 트럼프 '아이젠코트 이스라엘 총리 조기 회동' 예고 속 중동 경계 지속!",
        "chartImage": "assets/charts/agenda_234.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/16 마이애미 G20 폐막 & 워싱턴 국방예산 4대 핵심 지정학 변수",
            "subtitle": "트럼프-시진핑 무역휴전 연장 신호가 글로벌 무역 최악 시나리오를 막아내는 한편, 워싱턴 $1.14조 국방예산이 방산 모멘텀을 재확인!",
            "center_label": "미·중 1/10 무역휴전 연장\n& 미 $1.14조 국방예산",
            "badge_text": "관세 파국 회피!",
            "nodes": [
                {"title": "트럼프 '1/10 미·중 무역휴전 연장'", "metric": "대두 구매 확대 · USTR 그리어 동조", "desc": "트럼프가 시진핑 만찬을 앞두고 1월 10일 만료되는 무역휴전을 연장할 것이라 직접 밝혔고, 제이미슨 그리어 USTR 대표도 단기 연장을 뒷받침!", "color": "#059669"},
                {"title": "희토류 병목 완화 vs AI칩 마찰", "metric": "현황 점검(Stock-taking) 성격", "desc": "백악관은 대형 공식 합의보다 관계 안정 관리에 무게 — 중국발 핵심광물·희토류 공급 병목 해소와 AI 반도체 수출통제 조율이 핵심!", "color": "#0284c7"},
                {"title": "미 하원 '$1.14조' 초대형 국방예산", "metric": "이란 전쟁 제한조항 두고 격돌", "desc": "미 하원 공화당이 1조 1,400억 달러 규모 초대형 국방예산안 부활에 나선 가운데 민주당의 대이란 군사제한 조항 연계 시도로 대치!", "color": "#7c3aed"},
                {"title": "트럼프-아이젠코트 조기 회동 예고", "metric": "WTI {{LIVE:wti}} · 금 {{LIVE:gold}}", "desc": "트럼프가 이스라엘 신임 아이젠코트 총리의 비핵 이란 입장을 치하하며 조기 회동을 예고 — 호르무즈 경계 속 유가는 $76대 안정!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "마이애미 트럼프-시진핑 핵심 결과", "value": "2027/1/10 미·중 무역휴전 연장 예고 (중국 대두 구매 확대)", "change": "관세 전면전 재개라는 최악의 연말 테일리스크 회피 + 희토류 공급 병목 완화 협상 지속!"},
            {"label": "미국 2027 국방예산 규모", "value": "미 하원 '$1조 1,400억($1.14T)' 국방예산안 재추진", "change": "대이란 군사제한 조항을 둘러싼 여야 대치에도 사상 최대권 미 국방비 기조 확인 — 글로벌 방산 호황 지속!"},
            {"label": "원자재 실시간 반응", "value": "구리 {{LIVE:copper}}({{LIVE:copper_chg}}) / 금 {{LIVE:gold}}({{LIVE:gold_chg}}) / WTI {{LIVE:wti}}({{LIVE:wti_chg}})", "change": "미·중 무역휴전 연장 신호가 구리 +1.48% 반등을 견인하고, 유가 $76.1 하락은 한국 수출·무역수지에 특급 우군!"}
        ],
        "facts": [
            "마이애미 G20 정상회의 폐막과 함께 열린 **트럼프 미국 대통령과 시진핑 중국 국가주석의 올해 4번째 대면 회동(비공개 만찬)**에서 금융시장이 가장 우려했던 관세 파국은 비켜갔습니다(1240KSMA·Straits Times·CBS). 트럼프 대통령은 만찬을 앞두고 **내년 1월 10일 만료되는 미·중 무역휴전을 연장할 것**이라며 중국이 대두 등 미국산 농산물 구매 확대에 합의했다고 밝혔고, 제이미슨 그리어(Jamieson Greer) USTR 대표도 관세 상한 합의의 단기 연장이 가능하다고 확인했습니다.",
            "백악관은 이번 만찬이 거창한 구조적 빅딜보다는 양국 관계 안정을 위한 '현황 점검(Stock-taking)' 성격임을 강조하면서도, **중국발 희토류·핵심광물 공급 병목 완화**와 첨단 AI 칩 수출통제 사이의 균형점을 모색했습니다(ANI·CNA). 이 유화 기류에 산업금속 **구리 선물({{LIVE:copper}}, {{LIVE:copper_chg}})**이 즉각 +1.48% 반등했습니다.",
            "한편 워싱턴에서는 **미 하원 공화당이 무려 1조 1,400억 달러($1.14T) 규모의 초대형 국방예산안 재추진**에 나서며, 대이란 군사행동 제한 조항을 끼워 넣으려는 민주당과 정면 대치 중입니다(The Guardian). 트럼프 대통령은 이스라엘 신임 가디 아이젠코트 총리와의 조기 회동을 예고하며 이란 핵 저지 공조를 강조했습니다(Times of Israel)."
        ],
        "previousImplication": "G20 2일차 마러라고 빅테크 집결·베트남 합의 속 오늘 아침 확인될 트럼프-시진핑 1/10 무역휴전 연장 여부를 최대 변수로 지목함 (12/15 이브닝).",
        "newCatalyst": "트럼프·USTR '1/10 미·중 무역휴전 연장' 공식 예고(대두 구매 확대·희토류 협상) + 미 하원 $1.14조 초대형 국방예산 재추진.",
        "updatedImplication": "연말·연초 최대 대외 리스크였던 **'1월 10일 미·중 관세폭탄 재개' 공포가 공식 연장 예고로 해제**됨! 어제 코스피에서 2.8조 원을 던진 외국인 투매를 진정시킬 가장 강력한 외교적 우군이 도착했으며, 동시에 **$1.14조 미국 국방예산**과 중동·유럽 긴장은 **K-방산·조선 MRO**의 중장기 성장 사이클이 전혀 꺾이지 않았음을 재확인해 줌!",
        "implicationHistory": [
            {"time": "12/16 08:00", "text": "🤝 트럼프·USTR '1/10 미·중 무역휴전 연장' 예고(구리 +1.48% 반등)! 미 하원 $1.14조 국방예산 재추진!"}
        ],
        "actionPoints": [
            "1/10 미·중 무역휴전 연장 신호 ➔ 오늘(12/16) 한국장 원/달러({{LIVE:usdkrw}}) 1,340원대 진정 및 외국인 8일 연속 매도 완화 여부 확인",
            "미 $1.14조 초대형 국방예산 기조 확인 ➔ 글로벌 방산·조선 MRO·구리/희토류 공급망 우량주 중기 보유 유지"
        ],
        "sources": ["Yahoo Finance 실시간 HG=F ({{LIVE:copper}}) / GC=F ({{LIVE:gold}}) / CL=F ({{LIVE:wti}}) / KRW=X ({{LIVE:usdkrw}})", "1240KSMA / Straits Times / CBS News / ANI / CNA (Dec 15-16 Trump & USTR Jamieson Greer signal extension of US-China trade truce past Jan 10 alongside Chinese soybean purchase pledges & rare-earth supply talks at Miami G20)", "The Guardian / Times of Israel (Dec 15-16 US House Republicans push $1.14T defense bill amid Iran war-limit clash; Trump expects early meeting with Israeli PM Eisenkot)"]
    },

    # ==========================================
    # 4. 미래기술 · 우주 · SMR: 스페이스X '12/20 Starship 16차 더블 캐치' 확정 & Centrus 우라늄 농축 확장 (agenda_235)
    # ==========================================
    {
        "id": "agenda_235",
        "asOfDate": "2026-12-16",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "NEW",
        "deltaLabel": "🚀 [인류 최초 '더블 캐치' D-4!] 스페이스X(SPCX), 12월 20일 'Starship 16차 비행' 확정 — 1단 부스터·2단 우주선 동시 젓가락 회수 도전 & 플로리다 케네디센터 첫 부스터 도착! + 미 Centrus 에너지, 우라늄 원심분리기 공급사 50곳+ 대확장!",
        "title": "[12/16 모닝·우주 & 원전 마일스톤] 스페이스X '12/20 Starship 16차' 사상 첫 동시 회수(더블 캐치) 확정! + Centrus 에너지 우라늄 농축 50개 공급사 확장 & 2026 SMR '옥석 가리기' 결산",
        "subtitle": "플로리다 동부 해안 Starlink V3 발사 기지화 완료… SMR은 NRC 상업 건설허가 진전 vs 뉴스케일 탈락 등 '실전 재무 규율' 시대로!",
        "chartImage": "assets/charts/agenda_235.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "2026년 12월 하순 프론티어 테크 4대 실전 이정표 (Starship 16 · 동부 발사장 · 우라늄 농축 · SMR 규율)",
            "subtitle": "스페이스X의 완전 재사용 우주 수송 완성 단계 진입과 미국 독자 우라늄 농축망·SMR 재무 규율 재편이 동시 가속!",
            "center_label": "12/20 Starship 더블 캐치\n& 미국 원전 연료망 확장",
            "badge_text": "12/20 D-4 사상 첫 도전!",
            "nodes": [
                {"title": "12/20 'Starship 16차 더블 캐치'", "metric": "부스터 + 우주선 동시 타워 회수", "desc": "15차 비행서 2단 우주선 젓가락 회수 성공에 이어, 12월 20일 텍사스 Starbase에서 1단 Super Heavy와 2단 우주선 동시 회수 사상 첫 도전!", "color": "#0284c7"},
                {"title": "플로리다 케네디센터 첫 부스터 도착", "metric": "동부 해안 발사장 · Starlink V3", "desc": "플로리다 발사용 첫 Starship 부스터가 NASA 케네디우주센터에 도착 — 차세대 Starlink V3 대량 배치용 동부 발사 주기 구축 완료!", "color": "#7c3aed"},
                {"title": "Centrus 우라늄 농축 공급망 확장", "metric": "오크리지 시설 · 미 공급사 50곳+", "desc": "미국 우라늄 농축 핵심 기업 Centrus Energy가 오크리지 첨단 원심분리기 시설 확장을 위해 50곳 이상 미국 공급사와 대규모 협력 착수!", "color": "#059669"},
                {"title": "2026 SMR '양극화 결산'", "metric": "NRC 상업허가 vs 비용 초과 탈락", "desc": "미 NRC 상업 건설허가·DOE 파일럿 진전과 달리 뉴스케일 루마니아 탈락처럼 자금·원가 검증을 못 넘은 노형은 냉정히 퇴출되는 시대!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "스페이스X 12/20(일) 역사적 발사", "value": "Starship Flight 16 '더블 캐치(부스터+우주선 동시 회수)'", "change": "15차 상단 회수 성공 직후 완전 재사용 우주 수송 완성 도전 + 플로리다 케네디센터 첫 부스터 도착 완료!"},
            {"label": "미국 차세대 원전·연료 공급망", "value": "Centrus Energy 오크리지 확장(미 공급사 50곳+) & SMR 연료 시험", "change": "네덜란드·북미 국제 시험장서 SMR 전용 핵연료·흑연 소재 검증 가속 — 연료·농축 병목 수혜 집중!"},
            {"label": "우주·AI·원전 융합 투자 시사점", "value": "스페이스X(SPCX) 상장 이후 궤도 인프라·AI 슈퍼컴 독주", "change": "SMR 단일 설계사 투기 대신 핵연료 농축(Centrus)·검증된 BWRX-300 주기기/시공 밸류체인 선별!"}
        ],
        "facts": [
            "스페이스X(티커 SPCX)가 오는 **12월 20일(일)** 텍사스 Starbase 발사장에서 차세대 초대형 로켓 **Starship 16차 통합 시험비행**을 공식 목표로 확정했습니다(Aerospace Global News). 직전 15차 비행에서 상단 우주선을 발사탑 '젓가락' 팔로 포획하는 데 성공한 데 이어, 이번 16차 비행에서는 **1단 Super Heavy 부스터와 2단 우주선을 모두 발사장으로 회수하는 인류 최초의 '더블 캐치(Double Catch)'**에 도전합니다.",
            "인프라 확장도 본궤도에 올랐습니다. 플로리다 발사용 첫 Starship 부스터가 **NASA 케네디우주센터(KSC)**에 도착해(Mitrade), 차세대 대용량 위성망 **Starlink V3** 대량 투입을 위한 미국 동부 해안 제2 발사 거점 구축이 가시화됐습니다.",
            "원자력·SMR 분야에서는 2026년 연말 뚜렷한 **'옥석 가리기 결산'**이 내려졌습니다(SMRs.com.au·World Nuclear News·Securities.io). 미 원자력규제위원회(NRC)의 상업 건설허가 발급과 에너지부(DOE) 파일럿이 진전된 반면 루마니아 뉴스케일 취소처럼 원가 규율을 못 맞춘 프로젝트는 외면받았고, 대신 원전 핵심 병목인 핵연료 농축 분야에서 **Centrus Energy가 50곳 이상 미국 공급사와 오크리지 원심분리기 시설 대확장**에 나섰습니다."
        ],
        "previousImplication": "스페이스X USSF-321 발사 및 영국·폴란드 38기 BWRX-300 SMR 협약 속 검증된 인프라 압축을 제시함 (12/12~12/13).",
        "newCatalyst": "스페이스X 12/20 Starship 16차 인류 최초 '더블 캐치' 목표 확정 + 케네디우주센터 첫 부스터 도착 + Centrus Energy 50개+ 미국 공급사 우라늄 농축 확장.",
        "updatedImplication": "우주·원전 프론티어 투자에서 **'누가 발사 단가와 연료 병목을 독점하는가'**가 승패를 가름함! **12/20 Starship 16차 '더블 캐치'가 성공하면** 우주 발사 비용이 항공기 수준으로 한 단계 더 내려앉으며 궤도 AI·위성 통신 시장이 폭발할 것이고, 원전 쪽은 개별 SMR 설계사 변동성보다 **핵연료 농축(Centrus 등)·검증된 BWRX-300 주기기·시공 연합**을 쥐는 전략이 훨씬 안전함!",
        "implicationHistory": [
            {"time": "12/16 08:00", "text": "🚀 스페이스X 12/20 'Starship 16차 더블 캐치' 확정 & 케네디센터 첫 부스터 도착! Centrus 우라늄 농축 50개 공급사 확장!"}
        ],
        "actionPoints": [
            "12월 20일(일) 스페이스X Starship 16차 인류 최초 동시 회수(더블 캐치) 성공 여부 및 우주·위성 공급망 반응 체크",
            "원전·SMR 테마: 적자 중소 설계사 배제, 우라늄 농축·핵연료 및 BWRX-300 검증 주기기·시공 밸류체인 집중"
        ],
        "sources": ["Aerospace Global News / Mitrade / Motley Fool (Dec 15-16 SpaceX targets Dec 20 for Starship Flight 16 unprecedented booster+ship double catch from Starbase; first Florida Starship booster arrives at NASA Kennedy Space Center for Starlink V3)", "SMRs.com.au / World Nuclear News / Securities.io (Dec 15-16 2026 SMR split verdict between NRC commercial permits & fiscal discipline; Centrus Energy expands Oak Ridge centrifuge facility with 50+ US suppliers)"]
    },

    # ==========================================
    # 5. 비트코인 95%+: 장중 $43.6K 추락 후 6,036만원($44.9K) 공방 & 블랙록 IBIT·피델리티 FBTC -$2.93억 유출 (agenda_236)
    # ==========================================
    {
        "id": "agenda_236",
        "asOfDate": "2026-12-16",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "⚠️ [블랙록 IBIT·피델리티 FBTC 동반 이탈 — 하루 -$2.93억 유출!] 밤사이 비트코인 달러 장중 저점 $43,600~$44,000 추락 후 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $45K 턱밑 공방! 연말 절세 손실확정·기관 환매 직격!",
        "title": "[12/16 모닝·비트코인 장중 $43.6K 추락 후 공방] 블랙록 IBIT·피델리티 FBTC 주도 하루 -$2.93억 연속 유출! 달러 $45K 턱밑 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 아슬아슬한 방어",
        "subtitle": "원/달러 환율 {{LIVE:usdkrw}} 강세가 국내 6,000만원선을 간신히 방어 중… 연말 절세 매도·DXY·기술주 동반 약세 통과까지 보수 대응 필수!",
        "chartImage": "assets/charts/agenda_236.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인(BTC-KRW, 만원) 6,000만원선 아슬아슬한 방어 실시간 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · 밤사이 달러 장중 저점 $43.6K 추락 후 환율 방어에 힘입어 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 6,000만원선 공방!",
            "labels": ["12/07", "12/08", "12/09", "12/10", "12/11", "12/12", "12/13", "12/14", "12/15", "12/16"],
            "values": [6480, 6410, 6390, 6220, 6259, 6315, 6326, 6214, 6088, 6036],
            "unit": "만원",
            "color": "#ea580c",
            "benchmark_val": 6000.0,
            "benchmark_label": "국내 심리 방어선 6,000만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "비트코인 실시간 시세 (달러 $45K 턱밑)", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}} · {{LIVE:btc_usd}})", "change": "밤사이 달러 기준 장중 저점 $43,600~$44,000(1주일 최저)까지 추락 후 $45K 문턱 복귀 시도!"},
            {"label": "미 현물 BTC ETF 기관 유출 가속", "value": "하루 약 -$2.93억 순유출 (블랙록 IBIT · 피델리티 FBTC 주도!)", "change": "최대 기관 펀드인 IBIT·FBTC까지 연말 절세 손실확정(Tax-Loss Harvesting)과 디리스킹 매도에 합류!"},
            {"label": "원화 투자자 환율 쿠션 효과", "value": "원/달러 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}}) 급등 ➔ 국내 6,000만원대 방어", "change": "달러 가격은 $45K 아래로 밀렸으나 1,340원대 환율이 원화 가격 하단을 완충 중 — 레버리지 절대 금지!"}
        ],
        "facts": [
            "비트코인이 밤사이 달러 기준 **장중 저점 4만 3,600~4만 4,000달러**(1주일여 만의 최저치)까지 밀려나며 4만 5,000달러선이 뚫린 뒤, 현재 **{{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}})** 구간에서 힘겨운 공방을 이어가고 있습니다(Forbes·MLQ.ai). 원화 기준 6,000만 원선이 간신히 유지되는 배경에는 1,340원대까지 치솟은 원/달러 환율({{LIVE:usdkrw}})의 방어 효과가 작용했습니다.",
            "이번 추가 하락의 핵심 배경은 **기관 ETF의 연속 환매 전환**입니다(Bitcoin.com·TradingView). 미국 현물 비트코인 ETF에서 하루 약 **2억 9,300만 달러 규모의 순유출**이 연속 발생했는데, 특히 시장의 든든한 버팀목 역할을 해온 **블랙록(IBIT)과 피델리티(FBTC)가 순유출을 주도**하면서 12월 초 반등분의 상당 부분이 되돌려졌습니다.",
            "월가 분석가들은 ① **연말 세금 절감용 손실 확정 매도(Tax-Loss Harvesting)** ② 뉴욕 기술주 2거래일 연속 하락 ③ 고금리·강달러(DXY {{LIVE:dxy}}) 압박이 겹친 연말 계절성 수급 악화로 진단하고 있습니다. 이달 하순 데리빗 120억 달러 성탄 옵션 만기까지 기관 매수 공백이 이어질 수 있어 철저한 현물 인내 대응이 필요합니다."
        ],
        "previousImplication": "24시간 $7억 롱 연쇄청산과 이더리움 $1,370 붕괴 속 알트코인 배제·현물 보수 분할 원칙을 강조함 (12/15 이브닝).",
        "newCatalyst": "밤사이 BTC 장중 저점 $43,600~$44,000 추락 + 블랙록 IBIT·피델리티 FBTC 주도의 하루 -$2.93억 연속 순유출 및 연말 절세 손실확정 매도 가속.",
        "updatedImplication": "가장 큰 기관 매수 창구인 **블랙록(IBIT)·피델리티(FBTC)마저 연말 절세 손실확정 매도**에 나서면서 12월 하순까지는 추세 상승보다 **바닥 다지기(장중 $43.6K~12월 초 저점 $40.8K 테스트) 국면**이 불가피함! 역으로 생각하면 **연말 절세 매도 물량은 12월 31일이면 종료**되는 일회성 수급이므로, **지금은 알트·레버리지를 완벽히 끊고 비트코인 현물(95%+)만 5,500만~6,000만 원 구간에서 아주 천천히 시간 분산**하는 것이 정석임!",
        "implicationHistory": [
            {"time": "12/16 08:00", "text": "⚠️ 블랙록 IBIT·피델리티 FBTC 주도 -$2.93억 유출! BTC 장중 $43.6K 추락 후 {{LIVE:btc}}({{LIVE:btc_usd}}) 공방 — 연말 절세 매도 통과 인내!"}
        ],
        "actionPoints": [
            "블랙록 IBIT·피델리티 FBTC 일간 순유출이 진정될 때까지 추격 매수 금지, 12/31 연말 절세 매도 종료 시점까지 시간 분산",
            "달러 $45K 이탈·알트 폭락 장세에서 레버리지·선물 전면 금지 및 비트코인 현물(95%+) 원칙 고수"
        ],
        "sources": ["Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}}) / BTC-USD ({{LIVE:btc_usd}}) / KRW=X ({{LIVE:usdkrw}}) / DX-Y.NYB ({{LIVE:dxy}})", "Forbes / MLQ.ai / Bitcoin.com / TradingView (Dec 15-16 BTC hits $43.6K-$44K intraday low; US spot BTC ETFs log ~$293M single-day outflow led by BlackRock IBIT & Fidelity FBTC amid year-end tax-loss harvesting & tech selloff)"]
    },

    # ==========================================
    # 6. 한국 부동산 · 세금·청약: 오늘(12/16) 2027 공시가격 열람 개시(서울 +5.45%!) & 서초 롯데캐슬 1순위 24.53대 1 마감 (agenda_237)
    # ==========================================
    {
        "id": "agenda_237",
        "asOfDate": "2026-12-16",
        "category": "realestate",
        "categoryLabel": "한국 부동산 · 정책",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🏛️ [오늘(12/16) 2027 공시가격안 열람 개시 — 서울 +5.45% 급등!] 전국 평균(+2.83%)의 약 2배! 공정시장가액비율 인상 겹쳐 내년 보유세 급증 예고 + '서초 롯데캐슬' 1순위 24.53대 1 전 주택형 완판 · 1월 매매 증빙 의무화!",
        "title": "[12/16 모닝·서울 공시가격 +5.45% 급등!] 오늘(12/16) 2027 표준주택 공시가격 열람 개시 — 전국(+2.83%)의 2배 ➔ 내년 보유세 증가 예고! & '서초 롯데캐슬' 1순위 24.53대 1 완판",
        "subtitle": "공정시장가액비율 인상 + 내년 1월 매매 증빙·토허구역 자금조달계획서 확대까지 세금·규제 이중 압박! 내일(12/17) '디에이치 반포124' 공고 D-1!",
        "chartImage": "assets/charts/agenda_237.svg",
        "chartConfig": {
            "type": "bar",
            "title": "2027년 표준단독주택 공시가격(안) 상승률 비교 (오늘 12/16 열람 개시)",
            "subtitle": "서울 표준단독주택 공시가격이 +5.45% 올라 전국 평균(+2.83%)의 2배에 육박 — 내년 보유세 부담 가중의 신호탄!",
            "categories": ["서울 표준단독주택", "전국 평균 표준단독주택"],
            "series_name_1": "2027년 공시가격(안) 상승률 (%)",
            "values_1": [5.45, 2.83],
            "color_1": "#e11d48",
            "unit": "%"
        },
        "keyMetrics": [
            {"label": "오늘(12/16) 2027 공시가격안 공개", "value": "서울 표준단독 +5.45% vs 전국 평균 +2.83% (약 2배!)", "change": "국토부 오늘부터 표준주택·표준지 공시가격 열람 및 의견 청취 개시 — 내년 공정시장가액비율 인상과 겹쳐 보유세 증가!"},
            {"label": "'서초 롯데캐슬' 1순위 최종 성적표", "value": "1순위 평균 24.53대 1 전 주택형 완판 마감! (전용 46㎡ 집중)", "change": "특공 38대 1에 이어 1순위도 흥행 성공! 단 임대주택 용적률 상향 후 일반분양 전환 특혜 논란 지속!"},
            {"label": "내년 1월 시행 거래 투명성 규제", "value": "매매 신고 시 증빙자료 의무화 + 토허구역 자금계획서 확대", "change": "내일(12/17 목) 올해 최대어 '디에이치 반포124'(84㎡ 33억) 모집공고 D-1 · 오늘 교대역·용인반도체 청약 접수!"}
        ],
        "facts": [
            "국토교통부가 **오늘(12월 16일)부터 2027년 1월 1일 기준 표준단독주택 및 표준지 공시가격(안) 열람과 소유자 의견 청취**에 돌입했습니다(조선일보·머니투데이). **서울 표준단독주택 공시가격 상승률은 +5.45%로 전국 평균(+2.83%)의 약 2배**에 달했으며, 내년 공정시장가액비율 인상까지 맞물리면서 **2027년 1주택자와 다주택자 모두 보유세(재산세·종부세) 부담이 뚜렷하게 늘어날 전망**입니다.",
            "한편 어제 진행된 서울 서초구 **'서초 롯데캐슬 아트팰리스' 1순위 청약은 평균 24.53대 1**의 높은 경쟁률로 전 주택형 마감에 성공했습니다(이데일리·매일경제). 특별공급(평균 38대 1)에 이어 전용 46㎡ 등 소형 평형에 실수요가 대거 몰리며 도심 안전마진 청약 열기를 입증했습니다(과거 청년안심주택 조건 용적률 상향 뒤 일반분양 전환 특혜 논란 병존).",
            "규제 시계도 빨라지고 있습니다(경남뉴스·대구신문). **내년 1월부터 주택 매매계약 신고 시 거래 증빙자료 제출이 의무화되고 토지거래허가구역 내 자금조달계획서 제출 대상이 확대**돼, 1월 1일 비거주 1주택 전세대출 금지·부동산감독원 출범과 함께 2027년 주택시장은 '세금 증가 + 초강력 자금 검증' 환경에 직면합니다."
        ],
        "previousImplication": "서초 롯데캐슬 특공 38.07대 1·생애최초 210대 1 대성황 속 내 현금+전세 가용 한도 내 안전마진 입지 선별을 권고함 (12/15 이브닝).",
        "newCatalyst": "12/16 2027 표준단독 공시가격 열람 개시(서울 +5.45% vs 전국 +2.83% ➔ 내년 보유세 급증 예고) + 서초 롯데캐슬 1순위 24.53대 1 완판 + 1월 매매 증빙 의무화.",
        "updatedImplication": "서울 표준단독 공시가격 **+5.45% 급등**은 곧 이어질 **내년 3월 공동주택(아파트) 공시가격 상승과 보유세 부담 가중의 예고편**임! 여기에 2027년 실거주/비거주 1주택 종부세 차등화 + 1월 매매 증빙 의무화 + 토허구역 1년 연장까지 겹치면, **내년 상반기 보유세·대출 부담을 못 버틴 다주택·비거주 매물이 강남·한강벨트에서 추가 출회**될 가능성이 매우 높음! 실수요자는 **내일(12/17) 반포124 공고를 점검하되, 일반 매매는 내년 상반기 보유세 과세기준일(6/1) 전 급매 타이밍**을 노리는 것이 유리함!",
        "implicationHistory": [
            {"time": "12/16 08:00", "text": "🏛️ 오늘 2027 표준주택 공시가격 열람 개시(서울 +5.45% · 전국의 2배!) ➔ 내년 보유세 증가 예고 & 서초 롯데캐슬 1순위 24.53대 1 완판!"}
        ],
        "actionPoints": [
            "보유 주택자: 오늘(12/16)부터 2027 공시가격안 열람 및 내년 보유세(재산세·종부세) 증가분·현금흐름 사전 시뮬레이션",
            "내일(12/17 목) '디에이치 반포124' 모집공고 확정 조건 확인 · 내년 1월 매매 증빙자료 의무화 대비 자금 증빙 철저 정리"
        ],
        "sources": ["조선일보 / 머니투데이 (2026.12.16 국토부 2027 표준단독주택·표준지 공시가격안 열람 개시: 서울 +5.45% vs 전국 +2.83%, 공정시장가액비율 인상 겹쳐 내년 보유세 부담 증가 예고)", "이데일리 / 매일경제 / 스트레이트뉴스 / 부동산R114 (2026.12.16 '서초 롯데캐슬 아트팰리스' 1순위 평균 24.53대 1 전 주택형 마감; 2027년 1월 매매 증빙자료 제출 의무화 및 토허구역 자금조달계획서 확대)"]
    }
]
