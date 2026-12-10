# -*- coding: utf-8 -*-
"""
데일리 모닝 & 이브닝 브리핑 당일 신규 안건 카탈로그 (agendas_extra.py)
- 고정 개수 제한 폐지 · 당일(asOfDate == 당일 YYYY-MM-DD) 새로 조사·작성한 안건만 편성합니다.
- 과거 회차 원본과 중요 안건은 data/editions/*.json 및 7·30·120일 롤업 보관함에 자동 보존됩니다.
"""

AGENDAS_EXTRA = [
    # ==========================================
    # 1. 거시경제 · 뉴욕 '검은 목요일' & 미 11월 CPI (agenda_165)
    # ==========================================
    {
        "id": "agenda_165",
        "asOfDate": "2026-12-11",
        "category": "macro",
        "categoryLabel": "거시경제 · 금리",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 [뉴욕 '검은 목요일' 대폭락!] 다우 '-1,587p({{LIVE:dow_chg}})' 5만 붕괴 · S&P '{{LIVE:sp500}}({{LIVE:sp500_chg}})' · 나스닥 '{{LIVE:nasdaq}}({{LIVE:nasdaq_chg}})' · SOX '{{LIVE:sox}}({{LIVE:sox_chg}})'! 11월 CPI 3.7%·계속실업 166만 최저·달러 '{{LIVE:dxy}}({{LIVE:dxy_chg}})' 폭등 vs 미 10년물 '{{LIVE:us10y}}' 채권 안전판 완벽 작동!",
        "title": "[12/11 모닝·충격] 뉴욕 '검은 목요일' 대폭락! 다우 -1,587p({{LIVE:dow_chg}}) 5만 붕괴 · 나스닥 {{LIVE:nasdaq_chg}} · SOX {{LIVE:sox_chg}} — CPI 3.7%·Nscale 중단·강달러 3중 쇼크",
        "subtitle": "미 11월 CPI 전월비 -0.1%·연 3.7%(근원 +2.9%) & 계속실업 166.1만 수년래 최저 ➔ 매파 연준 정당화… 그런데 미 10년물 {{LIVE:us10y}}는 하락하며 미국채 바벨 완승!",
        "chartImage": "assets/charts/agenda_165.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "sp500",
            "title": "S&P 500 지수 최근 10거래일 실시간 추이 ({{LIVE:sp500}})",
            "subtitle": "실시간 API 연동 차트 · 12/10 CPI 3.7%·Nscale 자금난·매파 연준 3중 충격에 -211p({{LIVE:sp500_chg}}) 급락하며 7,046선 후퇴!",
            "labels": ["11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08", "12/09", "12/10"],
            "values": [7297.5, 7344.7, 7404.2, 7401.3, 7406.0, 7297.1, 7222.5, 7257.1, 7258.1, 7046.6],
            "unit": "pt",
            "color": "#e11d48",
            "benchmark_val": 7000.0,
            "benchmark_label": "핵심 방어선 7,000pt",
            "badge_text": "LIVE {{LIVE:sp500}}"
        },
        "keyMetrics": [
            {"label": "12/10 뉴욕 3대 지수 · SOX 급락", "value": "다우 {{LIVE:dow}}({{LIVE:dow_chg}}) / S&P {{LIVE:sp500}}({{LIVE:sp500_chg}})", "change": "나스닥 {{LIVE:nasdaq}}({{LIVE:nasdaq_chg}}) · 필라델피아 반도체(SOX) {{LIVE:sox}}({{LIVE:sox_chg}}) — 다우 50,000선 붕괴(-1,587p)!"},
            {"label": "미 11월 CPI & 고용 지표", "value": "헤드라인 -0.1% MoM(+3.7% YoY) / 근원 +0.2%(+2.9%)", "change": "예상 부합에도 연 3.7% 끈적한 물가 + 계속실업수당 166.1만(수년래 최저 · 신규 19.3만)이 연준 매파 점도표(4.625%) 정당화!"},
            {"label": "강달러 폭등 vs 10년물 국채 방패", "value": "DXY {{LIVE:dxy}}({{LIVE:dxy_chg}}) · 원/달러 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}}) vs 10Y {{LIVE:us10y}}", "change": "달러 폭등으로 주식·금·비트코인 동시 투매가 쏟아진 날, 우리가 지켜온 1배수 미국채(10년물 4.93%)만 유일하게 완벽 방어!"}
        ],
        "facts": [
            "12월 10일(현지시간) 뉴욕 증시가 2026년 연말 최악의 **'검은 목요일'** 투매를 맞았습니다(CBS·Morningstar·한국경제TV). **다우존스가 하루 만에 -1,587p({{LIVE:dow_chg}}) 추락한 {{LIVE:dow}}**로 50,000선을 내줬고, **S&P 500은 -211p({{LIVE:sp500_chg}}) 급락한 {{LIVE:sp500}}**, **나스닥은 {{LIVE:nasdaq_chg}} 떨어진 {{LIVE:nasdaq}}**, **필라델피아 반도체(SOX)는 {{LIVE:sox_chg}} 폭락한 {{LIVE:sox}}**에 마감했습니다.",
            "개장 전 발표된 **미국 11월 소비자물가지수(CPI)**는 에너지 하락 덕분에 전월비 **-0.1%(6월 이후 첫 마이너스)**, 근원 전월비 **+0.2%**로 시장 예상에 부합했으나 **전년 대비 헤드라인 +3.7% · 근원 +2.9%**의 끈적한 고물가가 확인됐습니다(Nasdaq·CNN·Zacks). 동시에 주간 신규 실업수당 청구(19.3만 건)와 **계속 실업수당 청구건수의 5.1만 명 급감(166.1만 명 · 수년래 최저!)**이 연준의 2027년 2회 추가 인상(4.625%) 명분을 굳히자 투심이 얼어붙었습니다.",
            "여기에 Nscale의 $450억 AI 데이터센터 자금난 중단 충격까지 겹치며 **달러인덱스({{LIVE:dxy}}, {{LIVE:dxy_chg}})**와 **원/달러 환율({{LIVE:usdkrw}}, {{LIVE:usdkrw_chg}})**이 급등했습니다. 반면 **미 10년물 국채금리는 {{LIVE:us10y}}({{LIVE:us10y_chg}})**로 내려앉으며 안전자산 채권 강세를 연출해, 그동안 강조한 **'현금 20~25% + 연 5% 1배수 미국채 바벨 + 신용 0%'** 전략이 폭락장 방어막으로 완벽 작동했습니다."
        ],
        "previousImplication": "오늘 밤 22:30 미국 11월 CPI 확인 전 야간 추격 매수 금지 및 1배수 미국채·무레버리지 유지를 권고함 (12/10 이브닝).",
        "newCatalyst": "12/10 미 11월 CPI 연 3.7%(근원 2.9%)·계속실업 166.1만 최저 + Nscale 자금난 겹악재에 다우 -3.13%(-1,587p)·S&P -2.91%·나스닥 -3.03%·SOX -4.69% 급락 & DXY 105.67 급등.",
        "updatedImplication": "어제 저녁 **'CPI 확인 전 추격 금지·무레버리지 유지'** 경고가 하루 만에 다우 -1,587p·SOX -4.69% 폭락 회피로 완벽 적중함! 주목할 점은 주식·금·비트코인이 강달러(105.67)에 동반 투매되는 와중에도 **미 10년물 금리가 {{LIVE:us10y}}(5% 하회!)**로 안정적이라는 사실임 — 즉 채권시장 발작이 아닌 **'차입형 AI 거품 청산 + 강달러 디레버리징'**이므로, 공포 손절은 절대 금지하며 아껴둔 현금으로 **TSMC(18.2배)·구글(13.8배)·K-메모리**의 역대급 바겐세일을 분할 포획할 기회로 삼을 것!",
        "implicationHistory": [
            {"time": "12/11 08:00", "text": "🚨 뉴욕 '검은 목요일'! 다우 -3.13%(5만 붕괴)·S&P -2.91%·나스닥 -3.03%·SOX -4.69% 폭락 vs 10년물 {{LIVE:us10y}} 채권 방패 완벽 작동!"}
        ],
        "actionPoints": [
            "뉴욕 -3% 폭락장서 공포 투매·신용 물타기 절대 금지 — 연 5% 1배수 미국채(10년물 {{LIVE:us10y}})·현금 바벨 방어력 유지",
            "DXY 105.67 급등 진정 여부 확인하며 오늘(12/11)~다음 주 초 초저평가 1등주(구글 13.8배·TSMC 18.2배·삼성·SK) 2차 분할 매집"
        ],
        "sources": ["Yahoo Finance 실시간 ^DJI ({{LIVE:dow}}) / ^GSPC ({{LIVE:sp500}}) / ^IXIC ({{LIVE:nasdaq}}) / ^SOX ({{LIVE:sox}}) / ^TNX ({{LIVE:us10y}}) / DX-Y.NYB ({{LIVE:dxy}})", "CBS News / Morningstar / Nasdaq / CNN / Zacks (Dec 10 Wall Street sell-off: Dow -1,587p -3.13% to 49,149, S&P -2.91% to 7,047, Nasdaq -3.03% to 23,334; Nov CPI -0.1% MoM / +3.7% YoY, Core +0.2% / +2.9%; Initial jobless claims 193K, Continuing claims drop -51K to multi-year low 1.661M)"]
    },

    # ==========================================
    # 2. 반도체 · AI 빅테크 대양극화 (agenda_166 ~ 167)
    # ==========================================
    {
        "id": "agenda_166",
        "asOfDate": "2026-12-11",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "⚡ [AI 반도체 극단 양극화!] 브로드컴 'FY27 AI 매출 $1,250억' 상향·배당 +11%·$200억 자사주로 폭락장서 나홀로 상승 vs NVDA '{{LIVE:nvda}}({{LIVE:nvda_chg}})'(10-Q 벌금·SEC/DOJ 조사에 복귀 랠리 $1조 전액 증발!) · AMD '{{LIVE:amd}}({{LIVE:amd_chg}})' · 구글 4Q '{{LIVE:google_per4q}}배'!",
        "title": "[12/11 모닝·AI격변] 브로드컴 'FY27 AI $1,250억' 폭락장 유일 생존 vs NVDA {{LIVE:nvda_chg}}(10-Q 수출벌금·SEC/DOJ 조사) · AMD {{LIVE:amd_chg}} · 구글 4Q {{LIVE:google_per4q}}배 초저평가!",
        "subtitle": "AMD CFO '2027 매출 +80%↑·데이터센터 2배+ 성장(단 HBM·패키징 병목)' 발언에도 투매 동반… 구글 13.8배·NVDA 11.6배 밸류 극한 할인!",
        "chartImage": "assets/charts/agenda_166.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/10 검은 목요일 AI 빅칩 4대 극명한 명암 (브로드컴 vs NVDA · AMD · 구글)",
            "subtitle": "시장이 '자체 현금·클린 거버넌스(브로드컴·구글)'와 '규제·자금난 노출(NVDA·네오클라우드)'을 잔혹하게 갈라치기 시작!",
            "center_label": "브로드컴 FY27 AI $1,250억\nvs NVDA -5.5% · AMD -6.9%",
            "badge_text": "AVGO UP / SOX -4.7%",
            "nodes": [
                {"title": "브로드컴(AVGO) 폭락장 유일 영웅", "metric": "FY27 AI $1,250억 · 배당 +11%", "desc": "FY27 AI 매출 전망 $1,250억 상향 + 분기배당 +11%($0.72) + $200억 자사주로 나스닥 -3% 폭락 속 장중 +2~7% 독주!", "color": "#059669"},
                {"title": "엔비디아 10-Q 세부 악재 직격탄", "metric": "NVDA {{LIVE:nvda}} ({{LIVE:nvda_chg}})", "desc": "10-Q서 대만 고객사 수출통제 위반 '합리적 가능성 벌금'·재작성 위험·SEC/DOJ/상무부 동시 조사 확인 ➔ 복귀 랠리 $1조 반납!", "color": "#e11d48"},
                {"title": "AMD 2027 '+80%↑' 가이던스 불구 급락", "metric": "AMD {{LIVE:amd}} ({{LIVE:amd_chg}})", "desc": "바클레이즈 콘퍼런스서 CFO가 2027 매출 +80%↑(데이터센터 2배+)를 예고했으나 웨이퍼·패키징·HBM 공급 병목 경고에 -6.94%!", "color": "#d97706"},
                {"title": "구글 4Q PER '13.84배' 역대급 바겐", "metric": "구글 {{LIVE:google}} ({{LIVE:google_chg}})", "desc": "개별 악재 전혀 없이 지수 투매에 휩쓸려 4Q PER {{LIVE:google_per4q}}배(13배대!) 진입 — 브로드컴 XPU 핵심 파트너·현금 최강자!", "color": "#0284c7"}
            ]
        },
        "keyMetrics": [
            {"label": "브로드컴(AVGO) 초격차 가이던스", "value": "FY27 AI 매출 $1,250억 / 배당 +11%($0.72) / 자사주 $200억", "change": "SOX -4.69% 폭락장 속에서도 상승(+2~7% 장중 강세)하며 AI 빅칩 대장주 세대교체 입증!"},
            {"label": "엔비디아 · AMD · 앤트로픽 투매", "value": "NVDA {{LIVE:nvda}}({{LIVE:nvda_chg}}) / AMD {{LIVE:amd}}({{LIVE:amd_chg}}) / ANT {{LIVE:anthropic}}({{LIVE:anthropic_chg}})", "change": "NVDA 1Q×4 {{LIVE:nvda_per1qx4}}배(SEC·DOJ·상무부 3중 조사·수출벌금 공시) · AMD는 2027 +80% 성장 예고 속 HBM 병목 경고!"},
            {"label": "구글(Alphabet 통합) 초저평가 타점", "value": "{{LIVE:google}}({{LIVE:google_chg}}) · 4Q PER {{LIVE:google_per4q}}배!", "change": "자체 악재 0건 · 브로드컴 커스텀 XPU 최대 파트너 · MIT 양자컴 계약 확보 기업이 드디어 4Q PER 13배대 진입!"}
        ],
        "facts": [
            "12월 10일 SOX -4.69% 폭락장 속에서도 **브로드컴(AVGO)**은 유일하게 빛났습니다(Kalkine·Motley Fool). 브로드컴 경영진이 **2027 회계연도 AI 매출 전망치를 무려 1,250억 달러로 상향**하고, **분기 배당금 +11% 인상($0.72) 및 200억 달러 자사주 매입**을 발표하면서 나스닥 -3% 폭락 속에서도 상승세($322~$341 구간)를 지켜냈습니다.",
            "반면 **엔비디아({{LIVE:nvda}}, {{LIVE:nvda_chg}} · 1Q×4 PER {{LIVE:nvda_per1qx4}}배)**는 Form 10-Q 세부 내용이 소화되면서 **젠슨 황 복귀 이후 쌓아 올렸던 약 1조 달러 시총 상승분을 전액 반납**했습니다(PRNewswire·Morningstar). 공시에 ① 대만 무명 고객사 수출통제 위반 관련 **'합리적 가능성이 있는 벌금(reasonably possible fines)'**, ② 재무제표 재작성 잠재 리스크, ③ 싱가포르 메가스피드와 관련한 **SEC·법무부(DOJ)·상무부 3개 부처 동시 조사 및 대배심 소환장**이 적시된 탓입니다.",
            "바클레이즈 글로벌 테크 콘퍼런스에 나선 **AMD 진 후(Jean Hu) CFO는 2027년 전체 매출 80% 이상 성장(데이터센터 2배 이상 폭증!)**을 자신했으나 웨이퍼·첨단패키징·HBM 공급 병목이 수요를 제약하고 있다고 밝혔고, 주가는 투매에 휩쓸려 **{{LIVE:amd}}({{LIVE:amd_chg}})**로 밀렸습니다(JKN). 개별 악재가 전무한 **구글({{LIVE:google}}, {{LIVE:google_chg}})** 역시 동반 하락하며 **최근 4분기 PER {{LIVE:google_per4q}}배(13배대!)**라는 비현실적 헐값 구간에 진입했습니다."
        ],
        "previousImplication": "엔비디아 규제 오버행 회피와 브로드컴·구글·TSMC·K-메모리 클린 코어 집중을 권고함 (12/10).",
        "newCatalyst": "12/10 브로드컴 FY27 AI $1,250억·배당 +11% 나홀로 강세 vs NVDA -5.46%(SEC/DOJ/상무부 조사·수출벌금 공시) · AMD CFO 2027 +80%↑·HBM 병목 발언 속 -6.94% · 구글 4Q 13.84배 진입.",
        "updatedImplication": "브로드컴의 **FY27 AI $1,250억 상향**과 AMD CFO의 **'2027년 데이터센터 2배+ 성장, 문제는 수요가 아니라 웨이퍼·HBM 공급 부족!'** 발언은 Nscale 한 곳의 자금난으로 촉발된 오늘 투매가 **'AI 수요 붕괴'가 아닌 '레버리지 네오클라우드 정리 + 과잉 공포'**임을 완벽히 증명함! 자체 현금 최강자 **구글(4Q {{LIVE:google_per4q}}배 — 13배대!)**과 **브로드컴**을 이번 투매의 최우선 매집 대상으로 격상할 것!",
        "implicationHistory": [
            {"time": "12/11 08:00", "text": "⚡ 브로드컴 FY27 AI $1,250억 폭락장 나홀로 상승 vs NVDA -5.5%(SEC/DOJ 조사)·AMD 'HBM 병목' 경고·구글 4Q 13.84배 진입!"}
        ],
        "actionPoints": [
            "개별 악재 없이 4Q PER 13.84배까지 내려온 구글({{LIVE:google}}) 및 FY27 AI $1,250억 확정한 브로드컴 핵심 분할 매집",
            "SEC·DOJ·상무부 3중 조사·수출벌금 리스크가 공시된 엔비디아 단독 몰빵 회피 유지"
        ],
        "sources": ["Yahoo Finance 실시간 NVDA ({{LIVE:nvda}}) / AMD ({{LIVE:amd}}) / GOOGL ({{LIVE:google}}) / ANT ({{LIVE:anthropic}})", "Kalkine / Motley Fool / PRNewswire / Morningstar / JKN (Dec 10 Broadcom boosts FY27 AI outlook to $125B, hikes dividend +11% to $0.72 & $20B buyback; Nvidia drops -5.46% erasing ~$1T comeback rally on 10-Q export-fine & SEC/DOJ/Commerce probe disclosures; AMD CFO projects >80% 2027 revenue growth at Barclays Conf while flagging wafer/packaging/HBM bottlenecks)"]
    },
    {
        "id": "agenda_167",
        "asOfDate": "2026-12-11",
        "category": "tech",
        "categoryLabel": "반도체 · AI 빅테크",
        "importance": "HIGH",
        "deltaStatus": "REINFORCED",
        "deltaLabel": "🟢 [실적은 사상 초유 폭증인데 주가는 -4.7% 급락!] TSMC 11월 매출 '5,619억 대만달러(+63.5% YoY!)' · 1~11월 누적 '5.05조 대만달러(+45.3%)' 신기록 달성 ➔ 주가 '{{LIVE:tsm}}({{LIVE:tsm_chg}})' 1Q×4 PER '{{LIVE:tsm_per1qx4}}배(18배 초입!)' 역대급 괴리!",
        "title": "[12/11 모닝·TSMC] TSMC 11월 매출 '+63.5% 폭증'(1~11월 5.05조 대만달러 신기록!) — 그런데 주가는 {{LIVE:tsm_chg}}({{LIVE:tsm}}) 1Q×4 PER {{LIVE:tsm_per1qx4}}배 역대급 할인!",
        "subtitle": "10월 사상최고치 대비 전월비 -4.3% 계절 숨고르기 & 지수 투매에 휩쓸린 황금 바겐세일… AMD·브로드컴 모두 '웨이퍼 매진' 확인!",
        "chartImage": "assets/charts/agenda_167.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "tsm",
            "title": "TSMC(TSM) 최근 10거래일 실시간 추이 ({{LIVE:tsm}})",
            "subtitle": "실시간 API 연동 차트 · 11월 매출 +63.5% 폭증 공시에도 지수 투매로 {{LIVE:tsm}}({{LIVE:tsm_chg}}) 1Q×4 PER {{LIVE:tsm_per1qx4}}배 진입!",
            "labels": ["11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08", "12/09", "12/10"],
            "values": [365.0, 370.0, 376.0, 378.0, 374.0, 358.4, 340.8, 337.6, 340.4, 324.3],
            "unit": "$",
            "color": "#0284c7",
            "benchmark_val": 330.0,
            "benchmark_label": "초저평가 매집선 $330",
            "badge_text": "LIVE {{LIVE:tsm}}"
        },
        "keyMetrics": [
            {"label": "TSMC 11월 공식 매출 (12/10 공시)", "value": "NT$5,619.1억 (+63.5% YoY! / -4.3% MoM)", "change": "10월 사상 최고치 기저로 전월비 -4.3% 숨고르기였을 뿐 전년 대비로는 무려 +63.5% 초고속 폭증 지속!"},
            {"label": "2026년 1~11월 누적 매출 신기록", "value": "NT$5조 500억 (+45.3% YoY!)", "change": "연간 5.5조 대만달러 돌파가 기정사실 — 브로드컴($1,250억)·AMD(+80%)·구글 XPU 전량 수주 독식!"},
            {"label": "실시간 초저평가 밸류에이션", "value": "{{LIVE:tsm}}({{LIVE:tsm_chg}}) · 1Q×4 {{LIVE:tsm_per1qx4}}배!", "change": "최근 4분기 PER {{LIVE:tsm_per4q}}배 / 최근 1분기×4 PER {{LIVE:tsm_per1qx4}}배 — 연매출 +45% 성장 독점 기업이 18.2배!"}
        ],
        "facts": [
            "12월 10일 **TSMC**가 발표한 **2026년 11월 월간 순매출은 5,619억 1,000만 대만달러로 전년 동기 대비 무려 +63.5% 폭증**했습니다(TSMC IR·TradingView·KuCoin). 역대 최고 기록을 세웠던 10월 대비 전월비 -4.3% 소폭 숨고르기를 보였으나, **1~11월 누적 매출이 이미 5조 500억 대만달러(전년비 +45.3%!)**를 돌파하며 사상 최대 실적 경신을 확정지었습니다.",
            "그런데도 뉴욕 증시 '검은 목요일' 투매와 전월비 -4.3% 트집 잡기가 겹치며 **TSMC ADR 주가는 하루 만에 {{LIVE:tsm_chg}} 떨어진 {{LIVE:tsm}}**로 주저앉았습니다(GuruFocus·TipRanks).",
            "그 결과 연매출이 +45% 이상 폭증하고, **브로드컴(FY27 AI $1,250억)과 AMD(2027 매출 +80%↑)가 웨이퍼를 달라고 줄을 선 전 세계 유일무이 AI 파운드리 독점 기업의 최근 1분기×4 PER이 {{LIVE:tsm_per1qx4}}배(18배 초입!)**까지 내려왔습니다. 실물 실적과 주가 사이의 교과서적 비이성적 괴리입니다."
        ],
        "previousImplication": "TSMC 애리조나 '줄 웨이퍼 없다' 발언을 근거로 1Q×4 19배대 최우선 분할 매집을 권고함 (12/09~10).",
        "newCatalyst": "12/10 TSMC 11월 매출 NT$5,619억(+63.5% YoY · 1~11월 NT$5.05조 +45.3%) 신기록 공시에도 지수 투매로 $324.26(-4.73% · 1Q×4 18.21배) 급락.",
        "updatedImplication": "월간 매출 **+63.5% YoY · 11개월 누적 +45.3%**를 찍은 독점 파운드리가 지수 공포만으로 **1Q×4 PER {{LIVE:tsm_per1qx4}}배**까지 할인된 것은 흔치 않은 선물임! 엔비디아 10-Q 규제 리스크가 전혀 없는 **TSMC({{LIVE:tsm}})**와 **구글(4Q {{LIVE:google_per4q}}배)**에 아껴둔 달러·현금 분할 탄약을 최우선 배치할 것!",
        "implicationHistory": [
            {"time": "12/11 08:00", "text": "🟢 TSMC 11월 매출 +63.5%(누적 NT$5.05조 +45.3%) 신기록에도 -4.73% 급락 ➔ 1Q×4 {{LIVE:tsm_per1qx4}}배 역대급 괴리 타점!"}
        ],
        "actionPoints": [
            "TSMC({{LIVE:tsm}}, 1Q×4 {{LIVE:tsm_per1qx4}}배) — 11월 매출 +63.5% 실물 검증 완료, 오늘~다음 주 초 2차 분할 매집 1순위",
            "원/달러 1,329원대 단기 급등 부담 시 이미 확보해 둔 달러 예수금 우선 활용"
        ],
        "sources": ["Yahoo Finance 실시간 TSM ({{LIVE:tsm}}, 4Q {{LIVE:tsm_per4q}}, 1Q×4 {{LIVE:tsm_per1qx4}})", "TSMC IR / TradingView / KuCoin / GuruFocus (Dec 10 TSMC Nov net revenue NT$561.91B +63.5% YoY / -4.3% MoM; Jan-Nov cumulative NT$5.05T +45.3% YoY; stock drops -4.73% to $324.26)"]
    },

    # ==========================================
    # 3. 미래기술 · 우주/양자 & SMR 희비 (agenda_168 ~ 169)
    # ==========================================
    {
        "id": "agenda_168",
        "asOfDate": "2026-12-11",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "NEW",
        "deltaLabel": "🚀 [스페이스X '2027년 AI 컴퓨트 10GW 증설·루이지애나 발사기지' 선언!] + IBM 투자자 데이 '양자컴 2030년 연 $50억 · 10년 내 연 $300억 매출 잠재력' 공식 발표 & 클라우드플레어 '2027 PQC 전환' 가속!",
        "title": "[12/11 모닝·우주/양자] 스페이스X '2027년 AI 컴퓨트 10GW 증설·루이지애나 새 발사장' 선언 & IBM '양자컴 2030년 $50억·10년 내 $300억 매출' 공식 제시!",
        "subtitle": "Nscale이 자금난으로 멈춘 날 스페이스X는 10GW 독자 AI 인프라 폭주 예고… IBM·구글·화이자 양자 상용화 로드맵도 구체 숫자로 증명!",
        "chartImage": "assets/charts/agenda_168.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/10~11 우주 AI & 양자컴퓨팅 4대 초대형 선언 (스페이스X 10GW · IBM $300억 · PQC 2027 · 화이자)",
            "subtitle": "스페이스X CFO의 10GW AI 컴퓨트 청사진과 IBM의 $50억~$300억 양자 매출 전망이 2027~2030 미래기술 성장 축을 구체화!",
            "center_label": "스페이스X AI 10GW &\nIBM 양자 연 $300억!",
            "badge_text": "10GW AI & $30B QUANTUM",
            "nodes": [
                {"title": "스페이스X CFO '2027년 10GW AI'", "metric": "올해 말 ~3GW ➔ 2027년 +10GW", "desc": "브렛 존슨 스페이스X CFO가 웰스파고 TMT 서밋서 2027년 10GW AI 컴퓨트 증설 가시권 & 루이지애나 대형 발사 인프라 계획 공개!", "color": "#0284c7"},
                {"title": "IBM 양자 '2030년 $50억 매출'", "metric": "10년 내 연 $300억 잠재 시장", "desc": "12/10 IBM 리서치 투자자 행사서 결함허용 양자 로드맵 기반으로 2030년 연 $50억 수주·10년 내 $300억 매출 잠재력 공식 발표!", "color": "#7c3aed"},
                {"title": "클라우드플레어·마이크로칩 '2027 PQC'", "metric": "완전 PQC 전환 2027년으로 단축", "desc": "NSA 경고와 '지금 수집, 나중에 해독' 위협에 클라우드플레어·마이크로칩·QuSecure가 2027년 완전 양자내성암호 전환 가속!", "color": "#059669"},
                {"title": "퀀티넘·NVDA·화이자 신약 AI-양자", "metric": "LLM + 양자화학 회로 자동 합성", "desc": "거대언어모델(LLM)과 양자화학 시뮬레이션을 결합해 신약 후보물질 발굴 하드웨어 사이클을 획기적으로 단축(화이자 협력)!", "color": "#d97706"}
            ]
        },
        "keyMetrics": [
            {"label": "스페이스X 독자 AI·발사 확장", "value": "2027년 AI 컴퓨트 '+10GW' + 루이지애나 발사 인프라", "change": "브렛 존슨 CFO(웰스파고 서밋): 테슬라 합병 결렬 직후 독자 AI 컴퓨팅(올해 ~3GW ➔ 내년 +10GW)·스타십 재사용 가속 천명!"},
            {"label": "IBM 양자컴퓨팅 공식 매출 목표", "value": "2030년 연 ~$50억 / 10년 내 연 $300억 잠재력", "change": "12/10 요크타운하이츠 IBM 리서치 투자자 데이 발표 — 어제 구글×MIT 상용 계약에 이어 IBM도 수익화 숫자를 공식 제시!"},
            {"label": "바이오·보안 융합 가속", "value": "화이자×퀀티넘×NVDA 신약 / 클라우드플레어 2027 PQC", "change": "단순 physical 큐비트 경쟁에서 '실전 금융(JP모건)·신약(화이자)·2027 PQC 보안 전환' 매출화 단계로 급진전!"}
        ],
        "facts": [
            "테슬라 합병 협상 종료 직후 **브렛 존슨(Bret Johnsen) 스페이스X CFO**가 웰스파고 TMT 서밋에 등판해 월가를 뒤흔든 독자 확장 계획을 공개했습니다(TradingView). 존슨 CFO는 스페이스X가 올해 말 목표인 ~3기가와트(GW)에 더해 **2027년에만 10기가와트(10GW) 규모의 AI 컴퓨팅 용량을 추가할 가시권**을 확보했으며, 스타십 재사용 고도화와 함께 **미국 루이지애나주에 대규모 신규 발사 인프라**를 구축할 계획이라고 밝혔습니다.",
            "양자컴퓨팅 상업화 숫자가 이틀 연속 쏟아졌습니다. 어제 구글의 MIT 상용 양자컴 계약에 이어 **12월 10일 IBM은 뉴욕 요크타운하이츠 IBM 리서치 투자자 행사에서 결함허용(fault-tolerant) 양자 시스템을 기반으로 2030년까지 연간 약 50억 달러 수주, 10년 내 연간 300억 달러 규모의 양자 매출 잠재력**을 공식 제시했습니다(IBM·CASRAI).",
            "동시에 시카고 Q2B 콘퍼런스에서는 **JP모건체이스·퀀티넘·엔비디아·화이자(Pfizer)**가 LLM과 양자화학 회로를 결합해 신약 발굴 주기를 단축하는 실전 사례를 선보였고, **클라우드플레어·마이크로칩·QuSecure** 등은 2027년까지 완전한 **양자내성암호(PQC) 전환**을 앞당기고 있습니다(Cloudflare·Quantum Computing Report)."
        ],
        "previousImplication": "구글-MIT 첫 상용 양자컴 계약과 PQC 보안·AI 전력 인프라 투자를 강조함 (12/10 이브닝).",
        "newCatalyst": "스페이스X CFO '2027년 10GW AI 컴퓨트·루이지애나 발사장' 발표 + 12/10 IBM '2030년 양자 연 $50억·10년 내 $300억' 선언 + 클라우드플레어 2027 PQC 가속.",
        "updatedImplication": "Nscale이 자금난에 멈춘 바로 그날, **스페이스X(10GW AI)와 IBM(양자 $50억~$300억)**은 초대형 자본력 기반의 미래 인프라 가속을 선언함! 또한 PQC 완전 전환 시한이 **2027년**으로 당겨짐에 따라 **클라우드플레어·팔로알토·CIBR ETF 등 사이버보안 + TSMC·K-전력기기(10GW 전력 공급!)**가 가장 확실한 실적 수혜 축으로 굳어짐!",
        "implicationHistory": [
            {"time": "12/11 08:00", "text": "🚀 스페이스X '2027년 10GW AI 컴퓨트·루이지애나 발사장' & IBM '양자 2030년 $50억·10년 내 $300억' 공식 선언!"}
        ],
        "actionPoints": [
            "스페이스X 10GW AI 인프라 증설 ➔ 결국 TSMC 첨단 칩 + 초고압 변압기/가스터빈/우라늄 전력 병목 수혜 재확증",
            "구글(MIT)·IBM($50억) 양자 상용화 & 2027 PQC 조기 전환 ➔ 글로벌 사이버보안(NET·PANW·CIBR) 중장기 코어 유지"
        ],
        "sources": ["TradingView (SpaceX CFO Bret Johnsen at Wells Fargo TMT Summit: line of sight to add 10 GW of AI compute in 2027 on top of ~3 GW in late 2026 & new Louisiana launch infrastructure)", "IBM / CASRAI (Dec 10 IBM Research investor event projects ~$5B annual quantum book by 2030 & $30B annual revenue potential within a decade)", "Cloudflare / Microchip / Quantum Computing Report (PQC transition pulled forward to 2027; Quantinuum, NVIDIA & Pfizer LLM-quantum chemistry drug discovery)"]
    },
    {
        "id": "agenda_169",
        "asOfDate": "2026-12-11",
        "category": "frontier",
        "categoryLabel": "미래기술 · 우주 · 로봇 · 원전 · 바이오",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 [SMR 옥석 가리기 직격탄!] 루마니아 국영원전(Nuclearelectrica), '뉴스케일(SMR)' 도이체슈티 SMR 사업 협력 전격 파기!(계약·재무 조건 미충족!) vs 래디언트 '칼레이도스' 초소형 원자로 임계 초읽기 & 뉴욕주 홀텍·테라파워·X에너지 1GW 자격 승인!",
        "title": "[12/11 모닝·원전충격] 루마니아 국영원전 '뉴스케일(SMR)' 계약 전격 파기!(재무·계약 미충족) vs 래디언트 초소형 원자로 임계 임박 & 뉴욕주 홀텍·테라파워·X에너지 1GW 승인",
        "subtitle": "이틀 전 주주 집단소송에 이어 루마니아 핵심 프로젝트마저 결별… 'SMR 스타트업 추격 금지 ➔ 우라늄·검증 원전 주기기 집중' 경고 100% 대적중!",
        "chartImage": "assets/charts/agenda_169.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/10~11 글로벌 차세대 원전·SMR 4대 극명한 승자 vs 패자",
            "subtitle": "같은 원전·SMR이라도 상용화·재무 검증에 실패한 뉴스케일은 추락한 반면, 초소형 원자로(래디언트)·뉴욕주 1GW·우라늄은 질주!",
            "center_label": "뉴스케일 루마니아 파기!\nvs 뉴욕 1GW · 래디언트 임계",
            "badge_text": "SMR SHAKEOUT",
            "nodes": [
                {"title": "루마니아 '뉴스케일(SMR)' 파기", "metric": "도이체슈티 77MW 프로젝트 결별", "desc": "루마니아 국영원전 Nuclearelectrica가 계약·재무 조건 미충족을 이유로 뉴스케일과 협력을 종료하고 새 미국 SMR 파트너 물색!", "color": "#e11d48"},
                {"title": "래디언트 '칼레이도스' 첫 임계 임박", "metric": "미 아이다호 국립연구소(INL) DOME", "desc": "이동형 상업 초소형 원자로(마이크로리액터) 기업 래디언트가 연료 장전을 마치고 INL DOME 시험대서 최초 임계 달성 카운트다운!", "color": "#059669"},
                {"title": "뉴욕주 전력청(NYPA) 1GW+ 승인", "metric": "홀텍 · 테라파워 · X-에너지 통과", "desc": "뉴욕주 전력청이 1GW 이상 신규 원전 건설을 추진할 적격 개발사로 홀텍·테라파워(빌 게이츠)·X-에너지를 공식 승인!", "color": "#0284c7"},
                {"title": "한국 원전·우라늄 수혜 재확인", "metric": "두산에너빌리티 · 삼성물산 · URA", "desc": "뉴스케일 단일 스타트업 리스크를 피하고, 어떤 노형이 채택되든 필수인 우라늄(URA·센트러스)과 한국 주기기/시공에 집중!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "뉴스케일(SMR) 대형 악재 연쇄", "value": "루마니아 도이체슈티 SMR 사업 공식 결별!", "change": "이틀 전 오리건 연방법원 주주 집단소송에 이어 간판 해외 사업이던 루마니아 국영원전 계약마저 파기 — 새 미국 파트너 물색!"},
            {"label": "승자 진영 대형 마일스톤 (12/10)", "value": "래디언트 '칼레이도스' 임계 임박 + NYPA 1GW 승인", "change": "아이다호 국립연구소(INL)서 이동형 원자로 첫 임계 초읽기 + 뉴욕주 전력청 홀텍·테라파워·X-에너지 적격 심사 통과!"},
            {"label": "원전 포트폴리오 절대 원칙", "value": "단일 SMR 스타트업 배제 ➔ 우라늄(URA)·한국 주기기", "change": "노형 간 승자독식 경쟁이 치열해진 지금, 우라늄·농축(URA·센트러스·카메코)과 멀티노형 주기기(두산에너빌리티)가 유일한 안전승부!"}
        ],
        "facts": [
            "이틀 전 본 브리핑이 주주 집단소송을 근거로 **'단일 SMR 스타트업 추격 금지'**를 경고한 뉴스케일 파워(NuScale Power · NYSE: SMR)에 또 하나의 치명타가 터졌습니다(NucNet·SeeNews·Morningstar). **루마니아 국영 원자력공사(Nuclearelectrica)가 뉴스케일이 77MW 모듈 배치를 위한 핵심 계약 및 재무 조건을 충족하지 못했다며 간판 프로젝트인 도이체슈티(Doicești) SMR 사업 협력을 전격 종료**하고 새로운 미국 SMR 파트너를 물색한다고 발표했습니다(뉴스케일은 부지 적합성·비표준 계약 조건 탓이라 반박).",
            "반면 차세대 원전 시장 전체는 오히려 강하게 전진하며 승자 재편이 뚜렷합니다. 미국 초소형 원자로 기업 **래디언트(Radiant)는 연료를 완전 장전한 이동형 상업 마이크로리액터 '칼레이도스(Kaleidos)'가 아이다호 국립연구소(INL) DOME 시험대에서 최초 임계(first criticality) 달성을 불과 며칠 앞두고 있다**고 밝혔습니다(World Nuclear News).",
            "또한 **뉴욕주 전력청(NYPA)은 1기가와트(GW) 이상의 신규 원자력 발전 프로젝트를 추진할 적격 사업자로 홀텍(Holtec), 빌 게이츠의 테라파워(TerraPower), X-에너지(X-energy)를 공식 승인**했습니다(Utility Dive). 개별 SMR 노형 기업 간 치열한 탈락전이 전개되는 만큼, 투자자는 특정 노형에 베팅하기보다 **모든 원전의 공통 분모인 우라늄·농축 연료(URA·카메코·센트러스)와 멀티 노형 주기기(두산에너빌리티·삼성물산)**에 집중해야 합니다."
        ],
        "previousImplication": "뉴스케일(SMR) 주주 집단소송을 짚으며 단일 SMR 스타트업 추격 금지 및 우라늄(URA)·한국 원전 주기기 집중을 권고함 (12/09 모닝).",
        "newCatalyst": "12/10 루마니아 국영원전 뉴스케일(SMR) 도이체슈티 협력 전격 파기 vs 래디언트 '칼레이도스' 초소형 원자로 INL 첫 임계 임박 & 뉴욕주(NYPA) 홀텍·테라파워·X에너지 1GW 승인.",
        "updatedImplication": "이틀 전 **'뉴스케일 등 단일 SMR 스타트업 배제'** 경고가 루마니아 국영원전 계약 파기라는 초대형 악재로 100% 적중함! 반면 뉴욕주 1GW 승인(홀텍·테라파워·X-에너지)과 래디언트 임계 임박이 증명하듯 원전 르네상스 자체는 더욱 강해지고 있으므로, **노형 탈락 리스크가 0%인 우라늄/농축(URA·센트러스)과 복수 노형 핵심 기기를 공급하는 한국 원전 주기기(두산에너빌리티·삼성물산)**에 집중할 것!",
        "implicationHistory": [
            {"time": "12/11 08:00", "text": "🚨 루마니아 국영원전 '뉴스케일(SMR)' 계약 파기(경고 적중!) vs 래디언트 초소형 원자로 임계 임박 & 뉴욕주 1GW 승인!"}
        ],
        "actionPoints": [
            "뉴스케일(SMR) 등 재무·계약 지연 리스크가 노출된 개별 SMR 스타트업 저가 물타기 절대 금지",
            "원전 섹터 투자는 노형 무관 공통 수혜축인 우라늄 ETF(URA)·센트러스·한국 원전 주기기/시공(두산에너빌리티·삼성물산)으로 압축"
        ],
        "sources": ["NucNet / SeeNews / Morningstar (Dec 10 Romania's state-owned Nuclearelectrica ends Doicești SMR collaboration with NuScale Power citing unmet contractual & financial conditions, seeks new US SMR partner)", "World Nuclear News (Radiant's fueled 'Kaleidos' microreactor days from first criticality at INL DOME test bed)", "Utility Dive (New York Power Authority qualifies Holtec, TerraPower & X-energy for 1+ GW of new nuclear generation)"]
    },

    # ==========================================
    # 4. 전쟁 · 지정학 · 이스라엘 정권교체 확정! (agenda_170)
    # ==========================================
    {
        "id": "agenda_170",
        "asOfDate": "2026-12-11",
        "category": "geopolitics",
        "categoryLabel": "전쟁 · 지정학 · 방산 · 원자재",
        "importance": "CRITICAL",
        "deltaStatus": "NEW",
        "deltaLabel": "🏛️ [중동 역사적 정권교체 확정!] 이스라엘 크네세트 '찬성 58 vs 반대 50(기권 12)' 가결 — 가디 아이젠코트 제15대 총리 즉시 취임 & 베냐민 네타냐후 시대 공식 종결! + 미 베센트, 전 우크라 의원 연계 이란 원유 밀수망 신규 제재!",
        "title": "[12/11 모닝·역사적전환] 이스라엘 '찬성 58 vs 반대 50' 정권교체 가결! 가디 아이젠코트 제15대 총리 즉시 취임 · 네타냐후 야당 전락 & 미 대이란 원유망 추가 제재",
        "subtitle": "리베르만 국방·라피드 외무·골란 내부안보 내각 출범… 중동 극단 확전 리스크 완화 vs 우크라 러 정유소 타격·대이란 제재는 지속(WTI {{LIVE:wti}} {{LIVE:wti_chg}})!",
        "chartImage": "assets/charts/agenda_170.svg",
        "chartConfig": {
            "type": "infographic",
            "title": "12/10 이스라엘 정권교체(58:50 가결) 4대 핵심 구도 & 글로벌 안보·유가 파장",
            "subtitle": "장기 집권 네타냐후 총리가 야당으로 물러나고 군 참모총장 출신 아이젠코트 제15대 총리가 즉각 취임하며 중동 새 장 개막!",
            "center_label": "이스라엘 '58 vs 50' 가결!\n아이젠코트 취임 · 네타냐후 퇴진",
            "badge_text": "NETANYAHU OUSTED",
            "nodes": [
                {"title": "크네세트 58:50 극적 가결", "metric": "찬성 58 · 반대 50 · 기권 12", "desc": "120석 의회서 중도·좌·우파+UTJ 일부 및 아랍계 정당(라암 등) 외부 지지로 소수 연정 신임투표 통과 — 네타냐후 시대 종료!", "color": "#059669"},
                {"title": "제38대 새 안보 내각 즉시 취임", "metric": "총리 아이젠코트 · 국방 리베르만", "desc": "가디 아이젠코트 제15대 총리, 아비그도르 리베르만 국방장관(총리 대행), 야이르 라피드 외무장관, 야이르 골란 내부안보장관 취임!", "color": "#0284c7"},
                {"title": "미 대이란 밀수망 신규 제재", "metric": "전 우크라 의원 바란스키 제재", "desc": "베센트 미 재무장관이 미 해상봉쇄를 뚫고 수억 달러 이란 원유를 운송한 전 우크라 지방의원 빅토르 바란스키 유령회사망 제재!", "color": "#d97706"},
                {"title": "WTI $81대 하락 · 러 정유소 타격", "metric": "WTI {{LIVE:wti}} ({{LIVE:wti_chg}})", "desc": "네타냐후 퇴진·강달러 속 WTI {{LIVE:wti}}($81대)로 하향 안정! 한편 우크라의 러 정유시설 연쇄 드론·미사일 타격은 계속!", "color": "#7c3aed"}
            ]
        },
        "keyMetrics": [
            {"label": "12/10 이스라엘 크네세트 신임투표", "value": "찬성 58 · 반대 50 · 기권/불참 12 (가결!)", "change": "가디 아이젠코트 제15대 총리 즉시 선서 취임 — 베냐민 네타냐후 장기 집권 공식 종료 및 야당석 이동!"},
            {"label": "신임 제38대 내각 성향과 리스크", "value": "취약한 소수 연정 (국방 리베르만 · 외무 라피드)", "change": "중도·좌·우·초정통파·아랍당 외부지지가 얽힌 취약 연정 — 중동 외교 협상력 회복 기대 vs 내각 안정성 시험대!"},
            {"label": "에너지·안보 전선 실시간", "value": "WTI {{LIVE:wti}}({{LIVE:wti_chg}}) / 미 대이란 제재 · 러 정유소 피격", "change": "미 재무부 바란스키 이란 원유 밀수망 추가 제재·우크라 러 정유소 타격 지속에도 유가는 $81대 안정 유지!"}
        ],
        "facts": [
            "12월 10일(현지시간) 이스라엘 크네세트(의회)에서 **찬성 58표, 반대 50표, 기권·불참 12표**로 **가디 아이젠코트(Gadi Eisenkot) 야샤르(Yashar)당 대표가 이끄는 제38대 새 연립정부가 공식 출범**하며 베냐민 네타냐후 장기 집권 시대가 막을 내렸습니다(Al Jazeera·Times of Israel·CNN·AJC). 전직 군 참모총장 출신 아이젠코트는 가결 즉시 이스라엘 제15대 총리로 선서 취임했고, **아비그도르 리베르만(국방장관 겸 총리 대행), 야이르 라피드(외무장관), 야이르 골란(내부안보장관)**이 함께 취임했습니다.",
            "중도·좌파·우파·초정통파(UTJ 일부)와 아랍계 정당(라암 등)의 외부 지지로 간신히 성립한 소수 연정인 만큼 정국 안정성은 향후 시험대에 오르겠지만, 일방적 중동 전면전 확전 우려는 상당 부분 완화될 전망입니다.",
            "한편 **스콧 베센트 미 재무장관은 미 해군 봉쇄를 피해 수억 달러 규모의 이란 원유를 밀수출해 온 전 우크라이나 지방의원 빅토르 바란스키(Viktor Baranskyi) 연계 유령회사망에 신규 제재**를 부과했고, 우크라이나군의 러시아 정유시설 연쇄 드론·미사일 타격도 이어지고 있습니다(Jamaica Gleaner·Barchart). **WTI 유가는 강달러와 이스라엘 정권교체 속 {{LIVE:wti}}({{LIVE:wti_chg}})**로 $81대 안정세를 유지했습니다."
        ],
        "previousImplication": "이스라엘 54석+아랍당 기권 초박빙 표결 결과 확인과 원유 투기 배제·K-방산 코어 유지를 권고함 (12/10 이브닝).",
        "newCatalyst": "12/10 이스라엘 크네세트 58:50 가결로 가디 아이젠코트 제15대 총리 즉시 취임·네타냐후 퇴진 확정 + 미 베센트 이란 원유 밀수망 추가 제재 + WTI $81대 안정.",
        "updatedImplication": "네타냐후 퇴진과 아이젠코트 총리 취임으로 **중동발 유가 $100+ 전면전 테일리스크가 크게 낮아지며 WTI $81대 안정(인플레 완충)** 구도가 굳어짐! 반면 리베르만 국방장관 체제의 안보 억제력, 미 대이란 해상봉쇄·제재, 우크라의 러 정유소 타격이 계속되므로 **원유 투기는 계속 배제하고 K-방산·KRX 금** 중심 방어 전략을 유지할 것!",
        "implicationHistory": [
            {"time": "12/11 08:00", "text": "🏛️ 이스라엘 58:50 가결! 아이젠코트 제15대 총리 취임·네타냐후 시대 공식 종료! WTI {{LIVE:wti}} $81대 안정!"}
        ],
        "actionPoints": [
            "이스라엘 정권교체로 중동 전면전 프리미엄 완화 — 원유 선물 투기 배제 유지(WTI $81대 안정은 한국 증시·인플레 우호)",
            "미 대이란 제재·우크라 전선 지속 및 한국 국방반도체법 시행 ➔ K-방산 핵심 코어 유지"
        ],
        "sources": ["Yahoo Finance 실시간 CL=F ({{LIVE:wti}})", "Al Jazeera / The Times of Israel / CNN / AJC / AA (Dec 10 Israel Knesset votes 58-50 with 12 abstentions to swear in Gadi Eisenkot as 15th Prime Minister, ousting Benjamin Netanyahu; Avigdor Liberman Defense Minister, Yair Lapid Foreign Minister, Yair Golan Internal Security Minister)", "Jamaica Gleaner / Barchart (Dec 10 US Treasury Sec Bessent sanctions former Ukrainian regional lawmaker Viktor Baranskyi's illicit Iranian oil network; ongoing Ukrainian strikes on Russian refineries)"]
    },

    # ==========================================
    # 5. 한·미 증시 · 12/11 한국장 긴급 개장 전략 (agenda_171)
    # ==========================================
    {
        "id": "agenda_171",
        "asOfDate": "2026-12-11",
        "category": "equities",
        "categoryLabel": "한·미 증시 · 산업 · 세테크",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🚨 [12/11 09:00 한국장 하방 경보!] 간밤 다우 -3.13% · SOX -4.69% · 마이크론 -3.97% · 원/달러 '{{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})' 직격탄 개장! 단, 어제 '기타법인 자사주 +9,439억' 방패 & 삼성 4배·SK 4.7배 초저평가 — 공포 손절 금지 & 2차 분할 대기!",
        "title": "[12/11 모닝·개장전략] 오늘 09:00 코스피(전일 {{LIVE:kospi}}) 뉴욕 -3%·SOX -4.7%·환율 {{LIVE:usdkrw}} 직격탄 개장: 공포 손절 금지 · 자사주 방패 속 2차 분할 매집 작전",
        "subtitle": "전일 네 마녀의 날 기타법인(+9,439억) 매수 확인… 오늘 장초반 외인 패닉 매도로 5,200선 테스트 시 아껴둔 현금으로 삼성·SK 2차 분할 찬스!",
        "chartImage": "assets/charts/agenda_171.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "kospi",
            "title": "코스피(KOSPI) 최근 10거래일 실시간 추이 ({{LIVE:kospi}})",
            "subtitle": "실시간 API 연동 차트 · 12/10 네 마녀의 날 5,351 마감 뒤 12/11 09:00 뉴욕 -3% 폭락 충격파 시험대 진입!",
            "labels": ["11/27", "11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08", "12/09", "12/10"],
            "values": [4915.68, 5221.17, 5284.58, 5348.86, 5518.27, 5241.55, 5223.94, 5328.41, 5260.88, 5351.09],
            "unit": "pt",
            "color": "#d97706",
            "benchmark_val": 5200.0,
            "benchmark_label": "철벽 지지선 5,200pt",
            "badge_text": "LIVE {{LIVE:kospi}}"
        },
        "keyMetrics": [
            {"label": "오늘(12/11) 09:00 개장 악재 3종", "value": "SOX {{LIVE:sox_chg}} · 마이크론 -3.97% · 환율 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})", "change": "간밤 뉴욕 3대 지수 -3% 폭락 + 원/달러 1,329원대 상승으로 개장 직후 외국인 매도(6거래일 연속 우려) 하방 압력 불가피!"},
            {"label": "한국장 최강 2대 방어막", "value": "기업 자사주(+9,439억/일) + 4배대 PER(삼성 {{LIVE:samsung_per1qx4}} · SK {{LIVE:skhynix_per4q}})", "change": "화요일(12/8)에도 -2%대 개장을 기업 자사주 매수로 +2% V자 역전시킨 실전 경험 + 브로드컴 $1,250억·TSMC +63.5% 실물 실적!"},
            {"label": "12/11 금요일 실전 실행 수칙", "value": "시초가 공포 손절 금지 · 장중 눌림 2차 분할 매집", "change": "어제 저녁 CPI 앞두고 아껴둔 현금 2차 탄약을 오늘 장초반 패닉 투매(삼성 18만 초반 · SK 120만 초중반)에서 침착히 분할 배치!"}
        ],
        "facts": [
            "오늘(12월 11일 금) 오전 9시 한국 증시는 간밤 **뉴욕 다우 -3.13% · 나스닥 -3.03% · 필라델피아 반도체(SOX) -4.69% · 마이크론 -3.97% 급락**과 **역외 원/달러 환율 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})** 급등이라는 직격탄을 안고 개장합니다(한국경제TV·업코리아뉴스).",
            "어제 12월 10일 코스피(전일 종가 **{{LIVE:kospi}}**)가 **기타법인(기업 자사주) +9,439억 원** 매수에 힘입어 5,351선까지 회복했으나, 오늘 개장 초에는 외국인의 6거래일 연속 순매도 출회와 함께 강한 갭하락 변동성이 불가피합니다.",
            "그러나 이번 주 화요일(12/8)에도 장초반 -2~4% 급락을 **기업 자사주 한도 100% 완화('기타법인')와 4배대 초저평가 실적(삼성전자 전일 {{LIVE:samsung}} · 1Q×4 {{LIVE:samsung_per1qx4}}배, SK하이닉스 전일 {{LIVE:skhynix}} · 4Q {{LIVE:skhynix_per4q}}배)**이 통째로 뒤집었던 전례를 기억해야 합니다. 게다가 브로드컴 FY27 AI $1,250억·TSMC 11월 +63.5%·AMD 'HBM 공급 부족' 발언이 한국 메모리 업황의 최강 호황을 재입증했으므로, 오늘 아침 공포 손절 대신 **아껴둔 현금의 2차 분할 매집 기회**로 활용해야 합니다."
        ],
        "previousImplication": "오늘(12/11) 미 CPI 결과 확인 후 2차 분할 탄약을 삼성·SK에 배치하도록 권고함 (12/10 이브닝).",
        "newCatalyst": "12/10 뉴욕 다우 -3.13%·SOX -4.69%·마이크론 -3.97% 폭락 & 원/달러 1,329원(+0.9%) 급등 속 12/11 09:00 한국장 갭하락 시험대.",
        "updatedImplication": "어제 저녁 **'1차만 분할하고 2차 탄약은 미 CPI 확인 후(12/11) 쓰라'**는 전략이 오늘 아침 대형 갭하락 저가 매수 기회로 완벽 보상받음! **신용·미수 0% 및 시초가 공포 손절 절대 금지** 원칙 아래, 오늘 오전 패닉 투매가 진정되는 10:00~14:00 구간에서 **삼성전자(1Q×4 4배 이하 테스트 시)·SK하이닉스(4Q 4.5배대)·K-방산**에 2차 분할 탄약을 침착하게 집행할 것!",
        "implicationHistory": [
            {"time": "12/11 08:00", "text": "🚨 12/11 09:00 뉴욕 -3%·SOX -4.7%·환율 {{LIVE:usdkrw}} 직격탄 개장 — 공포 손절 금지, 자사주 방패 속 2차 분할 찬스!"}
        ],
        "actionPoints": [
            "09:00 시초가 갭하락에 패닉 손절 및 반대매매 유발 신용 매수 절대 금지",
            "10:00 이후 외인 투매 속도·기타법인 자사주 유입 확인하며 아껴둔 2차 현금 탄약으로 삼성·SK·K-방산 분할 매집"
        ],
        "sources": ["Naver Finance 공식 KRX KOSPI ({{LIVE:kospi}}) / 삼성전자 ({{LIVE:samsung}}) / SK하이닉스 ({{LIVE:skhynix}}) & Yahoo Finance KRW=X ({{LIVE:usdkrw}})", "한국경제TV / 업코리아뉴스 / 뉴데일리 (12/11 뉴욕 다우 -3.13%·나스닥 -3.03%·마이크론 -3.97% 급락 및 달러 강세로 코스피 개장 하방 압력 경계; 전일 코스피 5,351.09·삼성 186,900원·SK 1,268,000원·기타법인 +9,439억)"]
    },

    # ==========================================
    # 6. 금 ($/oz) · 구리 강달러 눌림 (agenda_172)
    # ==========================================
    {
        "id": "agenda_172",
        "asOfDate": "2026-12-11",
        "category": "gold",
        "categoryLabel": "금 ($/oz) · 안전자산",
        "importance": "HIGH",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🟡 [강달러 105.67(+0.97%) 직격탄!] 국제 금 선물 '{{LIVE:gold}}({{LIVE:gold_chg}})' $3,705 급락 & 구리 '{{LIVE:copper}}({{LIVE:copper_chg}})' $5.50 후퇴 — 단, 칠레 구리 광산 감산·톤당 $12,100대 수급 타이트 불변 · KRX 금 비과세 저가 보강 타점!",
        "title": "[12/11 모닝·금/구리] 달러 105.67(+0.97%) 폭등에 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,705 급락 · 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) $5.50 후퇴: 강달러 발작이 준 실물 보강 찬스",
        "subtitle": "매파 연준·강달러·마진콜 유동성 매도에 동반 조정… 원/달러 1,329원(+0.9%)이 국내 KRX 금 가격 낙폭을 완충 & 칠레 구리 감산 바닥 견고!",
        "chartImage": "assets/charts/agenda_172.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "gold",
            "title": "국제 금 선물(GC=F) 최근 10거래일 실시간 추이 ({{LIVE:gold}}/oz)",
            "subtitle": "실시간 API 연동 차트 · 12/10 DXY 105.67 급등·증시 폭락 마진콜 매도에 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,705 조정!",
            "labels": ["11/30", "12/01", "12/02", "12/03", "12/04", "12/07", "12/08", "12/09", "12/10AM", "12/11AM"],
            "values": [3745.0, 3760.0, 3772.0, 3780.0, 3783.0, 3805.0, 3783.6, 3806.6, 3840.2, 3705.4],
            "unit": "$",
            "color": "#d97706",
            "benchmark_val": 3700.0,
            "benchmark_label": "핵심 지지선 $3,700/oz",
            "badge_text": "LIVE {{LIVE:gold}}"
        },
        "keyMetrics": [
            {"label": "국제 금 강달러·유동성 조정", "value": "{{LIVE:gold}} ({{LIVE:gold_chg}})", "change": "DXY {{LIVE:dxy}}({{LIVE:dxy_chg}}) 급등 + 뉴욕 -3% 폭락 시 현금화(마진콜) 매물 출회로 $3,700선 테스트!"},
            {"label": "구리 후퇴 vs 칠레 실물 공급 부족", "value": "{{LIVE:copper}} ({{LIVE:copper_chg}}) / 톤당 $12,100+", "change": "단기 매크로 투매로 $5.50선 후퇴했으나 세계 최대 생산국 칠레의 연간 광산 생산량 감소로 실물 재고 타이트 불변!"},
            {"label": "한국 KRX 금현물 환율 완충", "value": "원/달러 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}}) 상승이 낙폭 방어", "change": "국제 달러 금값 -2.54% 하락의 상당 부분을 원/달러 +0.90% 상승이 상쇄 — KRX 금현물(10~15%) 미달 비중 저가 보강 구간!"}
        ],
        "facts": [
            "12월 10일(현지시간) 뉴욕 증시 3% 폭락과 함께 **달러인덱스(DXY)가 {{LIVE:dxy_chg}} 급등한 {{LIVE:dxy}}**로 치솟자 무이자 실물 자산에도 현금화 매물이 쏟아졌습니다(Finanzen.at·Share Talk). **국제 금 선물(GC=F)은 {{LIVE:gold_chg}} 하락한 {{LIVE:gold}}/oz**로 $3,700선 지지 테스트에 들어갔습니다.",
            "주식시장 폭락 초기에는 레버리지 계좌의 마진콜을 메우기 위해 수익이 나 있던 금·은까지 기계적으로 동반 매도되는 현상이 흔히 발생합니다. 특히 한국 투자자의 경우 **원/달러 환율이 {{LIVE:usdkrw}}({{LIVE:usdkrw_chg}})로 동반 상승**하면서 원화 기준 KRX 금현물의 실제 하락폭은 국제 달러 시세보다 훨씬 작게 완충됩니다.",
            "**구리 선물(HG=F)도 {{LIVE:copper_chg}} 밀린 {{LIVE:copper}}/lb**를 기록했으나, 글로벌 지표가 여전히 **톤당 $12,100 이상 역사적 고점대**에 머물러 있고 최대 산지 **칠레의 실제 광산 생산량이 전년 대비 뚜렷하게 감소**한 데이터가 확인돼 실물 공급 부족 펀더멘털은 전혀 흔들리지 않았습니다(Share Talk)."
        ],
        "previousImplication": "국제 금 CPI 대기 숨고르기 속 비과세 KRX 금현물 10~15% 및 구리 광산주(COPX) 코어 유지를 권고함 (12/10 이브닝).",
        "newCatalyst": "12/10 DXY 105.67(+0.97%) 급등 & 뉴욕 -3% 마진콜 매도에 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,705 급락 · 구리 {{LIVE:copper}}({{LIVE:copper_chg}}) $5.50 후퇴 vs 칠레 구리 감산 확인.",
        "updatedImplication": "주식 -3% 폭락 + 강달러 발작으로 금이 하루 만에 $3,840 ➔ **{{LIVE:gold}}**로 $130+ 빠진 것은 **전형적인 '마진콜 유동성 세일'**임! 연준 2027 물가(2.7%)·CPI 3.7% 고물가가 꺾이지 않은 이상 $3,700 부근은 **비과세 KRX 금현물(10~15%) 미달 비중을 채울 최상의 눌림목**이며, 구리 광산주(COPX) 역시 칠레 감산 펀더멘털을 보고 흔들리지 말고 보유할 것!",
        "implicationHistory": [
            {"time": "12/11 08:00", "text": "🟡 강달러 105.67·마진콜 매도에 국제 금 {{LIVE:gold}}({{LIVE:gold_chg}}) $3,705 급락 · 구리 {{LIVE:copper}} 후퇴 — KRX 금 저가 보강 구간!"}
        ],
        "actionPoints": [
            "강달러·마진콜 동반 매도 공포에 비과세 KRX 금현물 투매 금지 — 비중 10~15% 미달 시 $3,700선 눌림 분할 보강",
            "칠레 구리 광산 감산·톤당 $12,100+ 실물 타이트 확인 — 구리 광산 ETF(COPX) 코어 보유 유지"
        ],
        "sources": ["Yahoo Finance 실시간 GC=F ({{LIVE:gold}}) / HG=F ({{LIVE:copper}}) / DX-Y.NYB ({{LIVE:dxy}}) / KRW=X ({{LIVE:usdkrw}})", "Finanzen.at / Share Talk (Dec 10 Gold slides as surging DXY ~105.5-105.7 & hawkish Fed weigh on non-yielding bullion; copper stays tight above $12,100/t as Chile mine output falls despite higher export revenues)"]
    },

    # ==========================================
    # 7. 비트코인 95%+ & 한국 부동산 고금리 압박 (agenda_173)
    # ==========================================
    {
        "id": "agenda_173",
        "asOfDate": "2026-12-11",
        "category": "crypto",
        "categoryLabel": "비트코인 95%+ (만원)",
        "importance": "CRITICAL",
        "deltaStatus": "CHALLENGED",
        "deltaLabel": "🔴 [나스닥 -3%·강달러 105.67 동조 투매!] 비트코인 '{{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}})' $46.8K 후퇴 + 국내 고금리 장기화 우려에 건설·부동산 업종(-1.46%) 동반 약세 — 강달러 진정 확인 후 분할 매수!",
        "title": "[12/11 모닝·비트코인/부동산] 나스닥 -3%·강달러 105.67에 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $46.8K 후퇴 & 국내 고금리 장기화에 건설·부동산(-1.46%) 압박",
        "subtitle": "전일 $51K 고점 대비 이틀 만에 $4,000+ 되돌림… 단 주말 저점($40,800) 대비 15% 위 방어 중 · 무레버리지 현물 95%+ & 부동산 영끌 금지 불변!",
        "chartImage": "assets/charts/agenda_173.svg",
        "chartConfig": {
            "type": "line",
            "liveChartSymbol": "btc",
            "title": "비트코인 원화 시세(BTC-KRW) 최근 10거래일 실시간 추이 ({{LIVE:btc}})",
            "subtitle": "실시간 API 연동 차트 · 12/10 나스닥 -3%·강달러 105.67 동조 하락에 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) 6,230만원대 후퇴!",
            "labels": ["12/02", "12/03", "12/04", "12/06", "12/08", "12/09AM", "12/09PM", "12/10AM", "12/10PM", "12/11AM"],
            "values": [6600, 6450, 6100, 5600, 6274, 6265, 6423, 6597, 6326, 6232],
            "unit": "만원",
            "color": "#e11d48",
            "benchmark_val": 6200,
            "benchmark_label": "단기 지지 테스트 6,200만원",
            "badge_text": "LIVE {{LIVE:btc}}"
        },
        "keyMetrics": [
            {"label": "비트코인 강달러·나스닥 동조 하락", "value": "{{LIVE:btc}} ({{LIVE:btc_chg}}) / {{LIVE:btc_usd}}", "change": "나스닥 -3.03%·DXY 105.67 급등 직격탄으로 $46,800선까지 후퇴 — 그러나 주말 저점($40,800) 대비 여전히 +14.8% 상회!"},
            {"label": "암호화폐 대응 원칙 (비트코인 95%+)", "value": "선물·알트 배제 / $45K~$47K 구간 분할 대기", "change": "어제 '$50K 추격 금지'로 큰 손실을 방어 — 강달러 105.7 진정과 미 ETF 4일 연속 유입 여부 확인하며 무레버리지 분할!"},
            {"label": "한국 부동산·건설주 고금리 직격", "value": "건설·부동산 업종 -1.46% / 서울 매매 2주 연속 하락", "change": "미국 11월 CPI 3.7%·매파 연준(2027 4.625%) 확정 ➔ 국내 주담대 고금리 장기화 & 연말 매수 심리 냉각 지속!"}
        ],
        "facts": [
            "12월 10일(현지시간) 뉴욕 나스닥 -3.03% 폭락과 달러인덱스 105.67(+0.97%) 급등이라는 글로벌 리스크오프 폭풍에 **비트코인 역시 {{LIVE:btc_chg}} 하락한 {{LIVE:btc}}({{LIVE:btc_usd}})**로 $46,800선까지 밀려났습니다(TradersUnion).",
            "어제 오전 $50,000(+5.8%) 돌파 직후 추격 매수를 원천 금지한 덕분에 불과 24시간 만에 365만 원가량의 급락 손실을 완벽히 피했습니다. 다만 직전 주말 저점($40,800)과 비교하면 여전히 약 15% 높은 수준에서 바닥을 다지고 있고, 미국 현물 ETF가 3거래일 연속 순유입을 유지했던 만큼 **DXY 105.7 강달러 진정 여부와 6,000~6,200만 원대 지지력**을 확인하며 **비트코인 95%+ 무레버리지 현물 분할**로 대응해야 합니다.",
            "한편 국내 부동산 시장 역시 간밤 미국 CPI 3.7% 확인으로 **고금리 장기화(한은 2027년 추가 인상 우려)** 부담이 더욱 커졌습니다. 전일 코스피 반등장 속에서도 국내 건설·부동산 관련 업종이 **-1.46%** 부진한 흐름을 보였고(뉴데일리), 서울 아파트 매매가 2주 연속 하락(-0.05%) 국면에서 무리한 대출 매수는 철저히 자제해야 합니다."
        ],
        "previousImplication": "전일 $48K 반락 시 22:30 미 CPI 확인 후 6,200~6,350만원대 현물 1차 분할과 서울 부동산 영끌 금지를 권고함 (12/10 이브닝).",
        "newCatalyst": "12/10 미 CPI 3.7%·나스닥 -3%·DXY 105.67 급등에 비트코인 {{LIVE:btc}}({{LIVE:btc_chg}} · {{LIVE:btc_usd}}) $46.8K 후퇴 + 국내 고금리 장기화 압박 속 건설·부동산(-1.46%) 약세.",
        "updatedImplication": "비트코인이 예고한 **6,200만 원대({{LIVE:btc}})**에 정확히 도달했으나 강달러(105.67) 여진이 남아 있으므로 **소액 1차 선발대만 열고 나머지 현금은 $44K~$46K 추가 흔들림 대비용으로 아껴두는 분할 전략**이 안전함! 국내 부동산 역시 미국 3.7% CPI로 금리 인하 기대가 완전히 소멸했으므로 **12/31 서울 토허제 결론 이후 내년 1분기 급매 조정**까지 느긋하게 관망할 것!",
        "implicationHistory": [
            {"time": "12/11 08:00", "text": "🔴 나스닥 -3%·강달러 105.67에 비트코인 {{LIVE:btc}}({{LIVE:btc_usd}}) $46.8K 후퇴 & 국내 건설·부동산 고금리 압박 지속!"}
        ],
        "actionPoints": [
            "비트코인 6,232만원($46.8K) 도달 — 1차 소액 분할만 무레버리지 현물(비트코인 95%+)로 접근, 잔여 탄약은 강달러 진정 확인 후 투입",
            "미 CPI 3.7%로 고금리 장기화 확정 — 국내 부동산 대출 영끌 절대 금지, 12/31 토허제 결정·내년 1분기 급매 관망"
        ],
        "sources": ["Upbit/Yahoo Finance 실시간 BTC-KRW ({{LIVE:btc}}) / BTC-USD ({{LIVE:btc_usd}})", "TradersUnion (Dec 10 Bitcoin slips below $48,000 toward $46.8K amid hawkish Fed tightening fears & broader tech risk-off)", "뉴데일리 / 한국경제TV (12/10~11 국내 증시 건설·부동산 업종 -1.46% 부진; 미 CPI 3.7%·고금리 장기화 우려로 국내 대출금리 및 주택 매수심리 압박 지속)"]
    }
]
