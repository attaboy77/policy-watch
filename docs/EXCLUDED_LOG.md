# 필터 제외 목록 (EXCLUDED_LOG)

생성 시각: 2026-12-01 19:13:21 +0900

이번 수집 실행에서 필터에 걸려 빠진 항목 전부다(2026-10-29부터 — 규칙과 사유 코드는
`docs/FILTER_RULES.md`). `excluded:…`는 정제 파이프라인(`main.build_data_json`),
`collect:…`는 수집 단계(각 어댑터)에서 빠진 것이다. 여기 없는데 안 보이면 필터가
아니라 메일·화면 표시 조건이거나, 그 소스가 실패해 전일 캐시를 쓴 경우다.
**과다 필터링 점검용**: 실제로는 우리에게 적용되는 항목이 있으면(오제외)
`sources/_config.py`의 해당 키워드를 빼거나 예외 조건을 추가할 것.

- 금감원 심사·감리지적사례 중 FSS/24xx 이전·공개번호 없는 행: 178건 (제목은 남기지 않음)
- 네이버 검색 결과 중 카테고리 미분류: 1400건 (제목은 남기지 않음)

| 사유 | 건수 |
|---|---|
| excluded:company_event | 1 |
| excluded:company_self_activity | 8 |
| excluded:corporate_pr | 4 |
| excluded:doc_variant_merged | 1 |
| excluded:duplicate_exact | 4 |
| excluded:financial | 1 |
| excluded:foreign_news | 1 |
| excluded:foreign_tax | 18 |
| excluded:google_url_unresolved | 1 |
| excluded:industry_specific | 8 |
| excluded:manual_id | 2 |
| excluded:no_regulatory_signal | 85 |
| excluded:other_industry_tax | 38 |
| excluded:related_news_attached | 2 |
| excluded:similar_news_merged | 85 |
| excluded:smb_only | 6 |
| excluded:standard_setter_governance | 1 |
| collect:event_announcement | 39 |
| collect:incident | 4 |
| collect:law_name_mismatch | 7 |
| collect:no_category | 292 |
| collect:noise_keyword | 6 |
| collect:non_kifrs | 31 |
| collect:old_year | 8 |
| collect:out_of_scope | 207 |
| collect:out_of_window | 192 |
| collect:tax_subject | 54 |

## excluded:company_event (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | financialreview.co.kr | [강동형 칼럼] 대손세액공제, 부도보다 대손확정일이 가른다 | http://www.financialreview.co.kr/news/articleView.html?idxno=46483 |  |

## excluded:company_self_activity (8건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 한국세정신문 | 장상록 한국지방세연구학회장, '재개발·재건축 취득세 실무' 발간 | https://www.taxtimes.co.kr/news/article.html?no=277994 |  |
| tax | sejungilbo.com | 김주영, 조세특례제한법 개정안 발의…2031년 말까지 연장 | https://www.sejungilbo.com/news/articleView.html?idxno=61103 |  |
| esg | ESG경제 | TNFD, ISSB에 자연 관련 공시 기준서 도입 촉구 | https://www.esgeconomy.com/news/articleView.html?idxno=17565 |  |
| esg | joongdo.co.kr | 인천항만공사, '2025 지속가능경영보고서' 발간…5개년 ESG 정량 성과 공... | https://www.joongdo.co.kr/web/view.php?key=20261130010010289 |  |
| esg | zdnet.co.kr | 코오롱베니트, ESG 공시 의무화 앞두고 통합관리 사업 확대…공급망 실사까지 지원 - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTFBWM0xPLW1iR3p4UmM4NkgzZTk5U1cxY0VoamZ0LWZsQ0JwM3ozdTBnbmQwamt2SDNpZy03VHVCOTkzeEhwWHdzblNXcU52dGxtY0Q5Z3VB?oc=5 |  |
| esg | m.ekn.kr | TNFD, “자연공시 실무서 아닌 공시기준으로”…ISSB에 제도 강화 권고 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1ZRHhKeVl5Yi1rVTdJcGwyQ0dnUUFyR01SZGQtX252WTRVaTU1NEVDQVFmSncwcHYtMDZwbW1qUmhjN052U1IzSks1Ym5ISXhYWHNkdGo5bHg3Qzg?oc=5 |  |
| kifrs | view.asiae.co.kr | 화우, 장석일 전 금감원 전문심의위원 영입…회계감리 대응 강화 | https://view.asiae.co.kr/article/2026112613375378875 |  |
| kifrs | futurechosun.com | 회계기준은 제각각, 보고는 중복…‘회계기본법’ 제정 목소리 나와 | https://futurechosun.com/?p=163501 |  |

## excluded:corporate_pr (4건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | 조세일보 | 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 | http://www.joseilbo.com/news/news_read.php?uid=580818&class=18&grp= |  |
| icfr | ddaily.co.kr | “횡령 방지 내부통제 공시 확대”…금감원, 기업 회계관리 강화 | https://www.ddaily.co.kr/page/view/2026120115030072514 |  |
| icfr | newsis.com | 2029년부터 내부회계관리 확대 시행…금감원, 유의사항 안내 | https://www.newsis.com/view/NISX20261201_0003890163 |  |
| icfr | asiae.co.kr | 중대 보안 취약점 방치 땐 CEO 책임…금융당국, 금융사 내부통제 강화 추진 - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1wVHBFeHhiNjhDb1pVRzYwbXFYTmRrZmhpOFNWS0laVUNkeGZ4NUdGQVY2eGJBWmdlRHJ6SFFsaEM5bW5RQ0FyazRqY0tUWmhnRHJYVjdLSUZwUjJRd2Y3TQ?oc=5 |  |

## excluded:doc_variant_merged (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | 금융감독원 | 내부회계관리제도 평가·보고 지침 Clean ver. ('24.12.23 개정) | https://www.fss.or.kr/fss/bbs/B0000155/view.do?nttId=189616&menuNo=201177&pageIndex=1 | → 대표: 내부회계관리제도 평가·보고 지침 ('24.12.23 개정) |

## excluded:duplicate_exact (4건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | 내부회계관리제도운영위원회 | 모범규준 | https://www.k-icfr.org/sub/menu/guideline.asp |  |
| icfr | 내부회계관리제도운영위원회 | 중소기업 내부회계관리제도 설계 및 운영 적용기법 전문(2021.5.11. 제정) | https://www.k-icfr.org/sub/menu/guideline.asp?rWork=TblRead&rNo=38&rGotoPage=1&rSchText=&rType=1 |  |
| icfr | 내부회계관리제도운영위원회 | 내부회계관리제도 설계 및 운영 적용기법 전문(2021.5.11. 개정) | https://www.k-icfr.org/sub/menu/guideline.asp?rWork=TblRead&rNo=36&rGotoPage=1&rSchText=&rType=1 |  |
| icfr | yna.co.kr | 2029년 연결내부회계관리 확대…자산 5천억원 이상 상장사 대상 | https://www.yna.co.kr/view/AKR20261201060600002?input=1195m |  |

## excluded:financial (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | newsworks.co.kr | 금감원, 증권사 발행어음·IMA 내부통제 '고삐'…모범규준·TF 가동 - 뉴스웍스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1vbk55YWxXWG1IdVdWeUQ4N3hRTENQNTJ2MU5vRHVoSUd3aEFWbzMtMEdSalNOQ0V0c295d3FFbENLQ1oyQWZLZEhwU2xianFXd2hkLUlQcmNIUHYtODg3LWhEblNvV0RVTHpubE1ya9IBc0FVX3lxTFBVWkwtM3MzbHl6RzhDaTRSd3BBVnRINjFTQWVhTms3UGQ1YjJpbU95NmFMd2JacXZnOFlSaHdRQzAyeVI3V05hVzB5amM0UE5qZXdxVVRhX2FpSHBmUzh1aU1mQVR4d3BYVmgyNnZTRDBuNDg?oc=5 |  |

## excluded:foreign_news (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 임팩트온 | EU 배터리 공급망 실사 완화…면제기준 5배 확대, 대기업 협력사 관리 의... | https://www.impacton.net/news/articleView.html?idxno=30929 |  |

## excluded:foreign_tax (18건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | dgmbc.com | [글로벌+] 베트남 수출 업체, 부가세 환급받는다!···노점상 풍경 변화... | https://dgmbc.com/NewsArticle/868677 |  |
| tax | ferrotimes.com | 베트남 진출기업 부가세 환급길 열려…장기 지연 애로 해소 | http://www.ferrotimes.com/news/articleView.html?idxno=51011 |  |
| tax | viva100.com | 베트남 내국수출입 부가가치세 환급 소급 적용 방침 | https://www.viva100.com/article/20261021500003 |  |
| tax | busan.com | 베트남, 내국수출입 부가세 환급 소급적용…한국기업 유동성에 큰 도움... | https://www.busan.com/view/busan/view.php?code=2026102017145939514 |  |
| tax | dnews.co.kr | 베트남에 묶인 韓기업 400억 부가세, 4년 만에 풀린다 | https://www.dnews.co.kr/uhtml/view.jsp?idxno=202610201401483130324 |  |
| tax | hellot.net | 정부, 3년 넘게 막힌 베트남 부가세 환급 길 열어...진출기업 유동성 숨... | https://www.hellot.net/news/article.html?no=115621 |  |
| tax | naeil.com | 베트남 진출기업 ‘부가세 사태’ 해결 | https://www.naeil.com/news/read/605679?ref=naver |  |
| tax | straightnews.co.kr | 베트남 진출기업 '부가세 환급 지연' 해결…400억원 이상 자금 부담 완화... | https://www.straightnews.co.kr/news/articleView.html?idxno=313518 |  |
| tax | pinpointnews.co.kr | 베트남 진출기업의 내국수출입 부가가치세 환급 길 열렸다 | https://www.pinpointnews.co.kr/news/articleView.html?idxno=496751 |  |
| tax | 일간NTN | 베트남 진출기업 부가세 환급길 열려…세무 불확실성 해소 큰 도움 | http://www.intn.co.kr/news/articleView.html?idxno=2054159 |  |
| tax | etnews.com | 베트남 진출 한국기업 부가세 환급길 열렸다…최소 400억원 규모 | https://www.etnews.com/20261019000431 |  |
| tax | tfmedia.co.kr | 묶였던 부가세 환급에 발 동동…범부처 공조로 베트남 진출 기업 숙원 ... | https://www.tfmedia.co.kr/news/article.html?no=208162 |  |
| tax | news1.kr | 베트남 진출기업 '부가세 환급' 숙원 풀려…법 개정 전 거래도 소급 | https://www.news1.kr/economy/trend/6325051 |  |
| tax | news.einfomax.co.kr | 李대통령 "베트남, 韓기업에 부가세 환급 소급 적용…최소 400억 규모" | https://news.einfomax.co.kr/news/articleView.html?idxno=4440003 |  |
| tax | 조세일보 | 베트남 진출기업 부가세 환급 가능해져…과거 거래도 대상 | http://www.joseilbo.com/news/news_read.php?uid=577706&class=7&grp= |  |
| tax | 한국세정신문 | 베트남 진출기업 내국수출입 부가가치세 환급 길 열려 | https://www.taxtimes.co.kr/news/article.html?no=277366 |  |
| tax | 파이낸셜뉴스 | 베트남 진출 기업 최대 애로 '내국수출입 부가가치세 환급지연' 해결 | https://www.fnnews.com/news/202610191714419790 |  |
| tax | sejungilbo.com | 베트남 진출기업 부가세 환급 지연 해결…400억원 이상 환급 길 열렸다 | https://www.sejungilbo.com/news/articleView.html?idxno=60696 |  |

## excluded:google_url_unresolved (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | biz.newdaily.co.kr | 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 | https://news.google.com/rss/articles/CBMigAFBVV95cUxNYng5RFd4YjFudHZQNlVYYUVFZkRucGNXVzBhRDJOOW5ZbHR4ejR2SmI2M0ZtUzRocW9nZVpoeDIxM294OUJ6ZW9Sd3YybG1jR1c0dmx1M2Nkc0JjR2tzNmJOTDcyZE1xdGtrUFh1dTNOYVhodjNja3NlV1luRnJfaNIBgAFBVV95cUxNYng5RFd4YjFudHZQNlVYYUVFZkRucGNXVzBhRDJOOW5ZbHR4ejR2SmI2M0ZtUzRocW9nZVpoeDIxM294OUJ6ZW9Sd3YybG1jR1c0dmx1M2Nkc0JjR2tzNmJOTDcyZE1xdGtrUFh1dTNOYVhodjNja3NlV1luRnJfaA?oc=5 |  |

## excluded:industry_specific (8건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 2025년 제1117호 보험계약 | https://kasb.or.kr/front/board/comm020View.do?boardMngNo=&boardNo=&cmtreadSeq=&seq=494&siteCd=002000000000000 |  |
| kifrs | 한국회계기준원 | 2022년 제1117호 '보험계약'과 제1109호 '금융상품'의 최초 적용 - 비교정보 (제1117호 보험계약) | https://www.kasb.or.kr/front/board/comm020View.do?siteCd=002000000000000&seq=316&searchfield=ALL&searchword=%EA%B3%B5%ED%91%9C&s_date_start=2022-01-01&s_date_end= |  |
| kifrs | 한국회계기준원 | 2021년 제1117호 보험계약 | https://www.kasb.or.kr/front/board/comm020View.do?siteCd=002000000000000&seq=300&searchfield=ALL&searchword=1117&s_date_start=&s_date_end= |  |
| kifrs | 한국회계기준원 | 2018년 제1117호 보험계약 | https://www.kasb.or.kr/front/board/comm020View.do?siteCd=002000000000000&seq=231&searchfield=ALL&searchword=1117&s_date_start=2018-01-01&s_date_end= |  |
| kifrs | 한국회계기준원 | 2017년 제1104호 ‘보험계약’과 제1109호 '금융상품'의 동시 적용 | https://www.kasb.or.kr/front/board/comm020View.do?siteCd=002000000000000&seq=220&searchfield=ALL&searchword=&s_date_start=2017-12-01&s_date_end=2017-12-31 |  |
| kifrs | 한국회계기준원 | 2015년 건설계약 공시 (제1011호 건설계약, 제1037호 충당부채, 우발부채, 우발자산, 제1115호 고객과의 계약에서 생기는 수익, 제2115호 부동산건설약정) | https://www.kasb.or.kr/front/board/comm020View.do?siteCd=002000000000000&seq=166&searchfield=ALL&searchword=1115&s_date_start=2015-01-01&s_date_end= |  |
| kifrs | 금융감독원 | K-IFRS 제1117호‘보험계약’관련 사전공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=36151&menuNo=200435 |  |
| kifrs | hapt.co.kr | '공동주택 회계 감리' 법안에 "옥상옥(屋上屋) 규제" 지적 | https://www.hapt.co.kr/news/articleView.html?idxno=169530 |  |

## excluded:manual_id (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 공정한 표시와 IFRS 회계기준서의 준수 IAS 1 ‘재무제표 표시’[IAS 8 ‘재무제표의 작성 기준’] | https://www.kasb.or.kr/front/board/View016002.do?siteCd=002000000000000&seq=40688&ctgCd=016002&replySummary=Y | 결론이 '별도 기준 제정 없이 현행 규정으로 충분' — 바뀌는 게 없음 (KASB 질의회신 '공정한 표시와 IFRS 회계기준서의 준수', 10/30) |
| tax | 일간NTN | [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는? "사실판단 해... | http://www.intn.co.kr/news/articleView.html?idxno=2053355 | 주거용 오피스텔 임대·양도 부가세 — 제조업 법인과 무관 (일간NTN [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는?, 11/20) |

## excluded:no_regulatory_signal (85건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | 일간NTN | 금융감독원, 내부회계관리제도 관련 법규 적용에 유의 | https://www.intn.co.kr/news/articleView.html?idxno=3000646 |  |
| icfr | 파이낸셜뉴스 | 연결 내부회계 의무, 2029년 자산 5000억 이상 상장 지배회사로 확대 | https://www.fnnews.com/news/202612011044218988 |  |
| icfr | segyebiz.com | 금감원, 내부회계관리제도 관련 법규 적용 유의 | http://www.segyebiz.com/newsView/20261201510533?OutUrl=naver |  |
| icfr | datatooza.com | 아메리칸 리소시스, 2025년 정정 사업보고서 제출…내부통제 중대한 취약점 추가 식별 - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTE1meDZRVzdyVzZSNTNublp1QkhlTkZNVjMxdXR0M2pqY1FRME5MZS1XdUlLdnRMNXlISUlYVkwybHVpRjlSQTNMcWRidUpNRTJjYjFPV1p4STF4OUg0YkhZVE9CUWRyN3RpWVc5Z0o5U2loZVk?oc=5 |  |
| icfr | enewstoday.co.kr | 신외감법, ‘감사 품질·투자자 보호’ 개선 효과 미비 - 이뉴스투데이 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBETExmZXlycGxuSndvSW5tRENIdmdVeFVya1RSOHZZdmlUb2lsUXVvMFVCWHpoTDJWQXEtNWF1X2htRG1fWHRuRDB3VGFxUjUyaG5La3FhMW1uYTkxZjN1YTAweFVZOHdiZ19FejdxelrSAXRBVV95cUxPOEFoSERVakpVNHBWMFc3d0VycnRMSkxoanFtSFhmUS1BTndKclpYaFlQTzhqQlZTWkkzOHcwUlNKQWhjWXJfWkJJQWxvMnh3ZmxxcTQ0dFpqQjZsc2Z4TmNyeWVXYjdsWi1lbTdhRUNPeDVOUw?oc=5 |  |
| icfr | insjournal.co.kr | GA 검사 대응, 정도영업이 답이다...③"서류만 갖춰선 부족", 상시 내부통제로 '취약점'부터 잡아야 - 보험저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1wNE1tMXlPTk1hQXNhbzcxdm1CbkFKbHBnNzk3VGRKc3FwX1c0cU1seVVWNmlKMVA0Uzl2dGR0cllJSHZpa2w4a3hpT0Z0TzhKby0yUm9OaUtieC03aGlnU2M1WXp1NmdVdGJzNnNfTQ?oc=5 |  |
| icfr | news1.kr | 최운열 한공회장, 세계에 신외감법 성과 알려…"韓 회계투명성 껑충" - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9ITUEzOUMwcWJBVFF4cWRyT2NmZ2xKeHh1V2o0RVhVVmF6T3RkYUxzMGlCRFVtZ0pqNkdMV1hpUTdRaWpCOXVIc0lQY0Q2NUZCcHRoR3pCdnZNTkVyZFpR?oc=5 |  |
| icfr | lawtalk.co.kr | 회사 재무제표를 부풀렸는데 외감법 위반으로 처벌되나요 - 로톡 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE5SNHVGNVhqcF9pRjBSSFEtUzNPWWtJQldRYVAyY1hXZW1xaFB3ZWdKd1JHcXhXQ2YwQWU4cVBnWXNPcHZwYlhmU3NMWk9fd2M?oc=5 |  |
| tax | 한국세정신문 | 세무사회 "카드 매출 세액공제 현행 유지…전자신고 세액공제 원상회복... | https://www.taxtimes.co.kr/news/article.html?no=278009 |  |
| tax | 한국세정신문 | 조세심판원 "재산세 납부 의무자가 반드시 종부세 납세의무자는 아냐" | https://www.taxtimes.co.kr/news/article.html?no=277875 |  |
| tax | 한국세정신문 | 111일 만에 전입신고…실거주 확인 땐 취득세 감면 | https://www.taxtimes.co.kr/news/article.html?no=277876 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(67) 대도시 내 부동산 취득세 중과, '형식' 아닌... | https://www.intn.co.kr/news/articleView.html?idxno=3000354 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(64) 토지의 무상사용과 재산세 비과세의 실질 | http://www.intn.co.kr/news/articleView.html?idxno=2054488 |  |
| tax | 매일경제 | 내년부터 중소개발사 게임제작비 세액공제 | https://www.mk.co.kr/article/12222826 |  |
| tax | 매일경제 | 분식회계와 법인세 환급 [이창희의 국가, 기업, 조세] | https://www.mk.co.kr/article/12222128 |  |
| tax | 한국경제 | 올해 자사주 매각차익도 법인세 안 물려…3월 6일 이후 매각분만 | https://www.hankyung.com/article/202611309714i |  |
| tax | 이데일리 | “형 집이 왜 내 집이야?”…잠깐 얹혀살았을 뿐인데 '재산세 2배'[세금... | https://www.edaily.co.kr/News/Read?newsId=01079126645650312&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 서울경제 | 승용차 개소세 보전 예산 ‘0원’…국내 생산 세액공제도 공회전 | https://www.sedaily.com/article/20119059?ref=naver |  |
| tax | 서울경제 | 與, SK ‘트리니티팹’ 지원 기업 법인세 감면 추진 | https://www.sedaily.com/article/20118946?ref=naver |  |
| tax | sejungilbo.com | [법인세법] 정부안 대비 주요 수정내용 상세본 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1ucXhPYy1mZkxZcm1NQ0lpMXpkRGtDemY1bElpc1paanVhOFJqaTUxYjFxcFNOUHFYWXcwQjBpV1Q4a0doNmlXZGR2MkhNNUtXcXh2a2FhaEsyb01ZZmo3ejlUbzRqSHhkMXpSMw?oc=5 |  |
| tax | e-platform.net | 국내생산세액공제 대상에 전기자동차 추가 | http://www.e-platform.net/news/articleView.html?idxno=107467 |  |
| tax | viva100.com | 조현신 경남도의원, 지방세제 개편 위한 경남도의 적극적인 대응 촉구 | https://www.viva100.com/article/20261201500997 |  |
| tax | polinews.co.kr | [경제, 알고 보면] 12월에 신용카드를 많이 쓰면 연말정산 환급금도 늘... | https://www.polinews.co.kr/news/articleView.html?idxno=749696 |  |
| tax | sejungilbo.com | 이건태, 도시철도건설용역 부가세 영세율 2030년까지 4년 연장 추진 | https://www.sejungilbo.com/news/articleView.html?idxno=61246 |  |
| tax | etnews.com | 중고휴대폰 세액공제, 국회 상임위 넘었다…2028년 시범 적용 | https://www.etnews.com/20261130000318 |  |
| tax | koscaj.com | "하도급받은 공사액보다 더 큰 세금계산서는 가공거래" | https://www.koscaj.com/news/articleView.html?idxno=327682 |  |
| tax | sejungilbo.com | 사무장에게 상호 빌려주고 세금계산서 발급한 회계법인…심판원 "가산세... | https://www.sejungilbo.com/news/articleView.html?idxno=61223 |  |
| tax | fieldnews.kr | [단독] 국세청 조사대로 법인세 낸 인천공항공사, 4년치 환급 거부 뒤집... | http://www.fieldnews.kr/news/articleView.html?idxno=33316 |  |
| tax | updownnews.co.kr | 기아, 현대카드 포인트 부담분 부가세 환급 불발…"결정 존중·소송 취하... | https://www.updownnews.co.kr/news/articleView.html?idxno=319665 |  |
| tax | dnews.co.kr | 도시철도 영세율 연장 입법 ‘잰걸음’…JTX·수도권서남부선 세 부담 ... | https://www.dnews.co.kr/uhtml/view.jsp?idxno=202611181437550170654 |  |
| tax | sejungilbo.com | [판세] 과세기간이 다른 여러 국가의 소득, 외국납부세액공제 계산방식... | https://www.sejungilbo.com/news/articleView.html?idxno=60678 |  |
| tax | sejungilbo.com | [판세] 사업 관련성 없는 지출의 매입세액공제 여부와 부가세법상 '수입... | https://www.sejungilbo.com/news/articleView.html?idxno=60677 |  |
| tax | sejungilbo.com | [절세톡톡] 일시적2주택 취득세, 용도변경도 종전주택처분일까요? | https://www.sejungilbo.com/news/articleView.html?idxno=61088 |  |
| tax | sejungilbo.com | [절세톡톡] 매매계약에 따라 상가로 용도변경후 양도한 경우 부가가치세... | https://www.sejungilbo.com/news/articleView.html?idxno=59962 |  |
| tax | the-today.com | 미국 보수 세액공제 막힌 구본성…쟁점은 근무지... 왜? | https://www.the-today.com/news/articleView.html?idxno=93441 |  |
| tax | fieldnews.kr | [단독] LH, 서울시에 옛 서울의료원 부지 무상 제공했는데 재산세…심판... | http://www.fieldnews.kr/news/articleView.html?idxno=32880 |  |
| esg | 임팩트온 | KSSB “EU, ISSB 공시 인정하고 필요한 정보만 추가해야”…해외 공시매체 인터뷰서 밝혀 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1QTEJtQU9nQkpqX1BCR24zM1RuQlNhNGJqQXlTUmpCNWJtNVh0VkM0TS1TbFJmYW5GbHpGNWVzbTdSMUVJSElhOFk2LURqX1B2OWNhby1aTHRqWE5oS0FwazFqNWxRb1pVSGc?oc=5 |  |
| esg | 임팩트온 | 한국 기업 ESG 공시 아태 2위…자발적 공시 평가 반영하니 1위 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1nVEhIaldGUWdTUzdQQjVqNE5kZTREWDFkb25GX1BfdmpyRDFJRGxtOFAtdUdXc09sV0hvVlhhaXZ0UkdzV2VFZzRyUXRrTUs1dzhxU2NiQUN2aWxOTVpSM1BFYjR0OXN1VXc?oc=5 |  |
| esg | 임팩트온 | GRI, 식음료 산업 전용 공시기준 만든다 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE84ZFBJaEdtUlNMazEzdVRFN241MXNlMTRkZUtucld6Ry0xRkROaXlYcjhtdUQ4amE2MGczNDI5SXRhNmNmZXp0X0ZmaFZwRDRRa2hDMHA3RURNUEpJWU13SzYtTmh5WjZ0Z1E?oc=5 |  |
| esg | 임팩트온 | 노르웨이 국부펀드, EU 역외기업 공시에 자발적 ISSB 보고서 활용 요구 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1MWmtQakwyaG5XUW92Vk9OUGdQaWpYbFI4N2ZGNG9DNko2V01IRVo0RTM1bUkwcUIwc1MtNGMzZFFlTG96Zmpoc2hDc1VKYlFETHQ3b1Q3cWJ6ZjVZdXh1Tl9kVUE5blRvOUE?oc=5 |  |
| esg | 임팩트온 | 일본 금융청, 인적자본에 주목한 이유..."ESG 공시, 투자자에게 쓸모 있어야" - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1wbl9FYkhYT2Q4MXJBcnRNSTJEb2ZrNnZEUXdob1FWRUdqcGdwd2JodXNrQXdGV25UNWVZeC1ZSDBxLUZFYWRRcS1zMzcwb19SbVROYmdIVERrRkZmYkRSQ1FhaHBsQk5lNEE?oc=5 |  |
| esg | CPA뉴스 | 2028년 시작되는 지속가능성(ESG) 공시 제도화 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9YWWlTdzE5aE13VmhNQk4yZUJtZ0c1OVFDSzEzTFdlTDM3WnlMTHUxVzVPMVdtTTd0RHNNUko4alpKZXJFcmVlM2x6elFHTmp0TDIzVjVERjdScWk4U3Uza2htRTJuNXBz?oc=5 |  |
| esg | 한국경제 | ESG 공시 표류와 RE100 위기…한국 경제 골든타임은 지금[기고] | https://magazine.hankyung.com/business/article/202611172333b |  |
| esg | m-i.kr | 정년연장에 ESG 공시·산안법까지…재계, 규제 부담 커진다 - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBST1RjTGF3cThWcDVKYUo4bmVGa05ZR1UyazZCTl9UWTdJd25xRHdPc3JDNndVMkFSQV9QNG5SR2FELURHb0tydDJHWXdvb1h4YVM2dG9Ub3ZieTZxYWxzZUN4ako?oc=5 |  |
| esg | biz.chosun.com | 법무법인 바른, 10일 ESG 공시·외부 인증 대응 세미나 개최 | https://biz.chosun.com/topics/law_firm/2026/12/01/F6BZSBDV4VGK7AWO5FGEABC44Q/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| esg | pressian.com | 한국산업단지공단, ‘글로벌 탄소 규제 및 지속가능성 공시 대응 컨퍼런... | https://www.pressian.com/pages/articles/2026120106543717588?utm_source=naver&utm_medium=search |  |
| esg | netzeronews.kr | ISSB, 스코프3·금융배출량 디지털 공시체계 개편 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5maUMwMVNPaE1tN2tMRVlnUDQxMk5JVmhTNjFxVVVLRk80cVlhb0M5NlNMWkVPTVNucmhZQzZra3p3YWVEUGZMYzFRNTkxOWpSVVpiLTJab2JONUUtckJBV2oybXd3U2FSZmfSAW5BVV95cUxPeTk2RGtlRWlNb1QyT0pZUFBKTjItWXlUNGVKaW8xRUlYSmY5NWp1N1ZVQ0RkR0tqWmxndHctRS1EbXRwdndjcTF4cTBwdWJiU3VnNUdkeWlIQjFTLTBobWJNOENnZzJYNWpQT1VhQQ?oc=5 |  |
| esg | sateconomy.co.kr | "ESG 공시·CBAM 탄소배출량 산정 기준 달라...수출기업 부담 가중" | https://sateconomy.co.kr/news/view/1065592439329819 |  |
| esg | delighti.co.kr | "사업보고서 편입되는 ESG 공시, 법적 리스크·내부통제 철저히 대비해... | https://www.delighti.co.kr/news/articleView.html?idxno=125917 |  |
| esg | kidd.co.kr | 지속가능성 공시, 법적 책임에 대비한 내부 통제 구축 필요 | https://kidd.co.kr/news/248323 |  |
| esg | yna.co.kr | 인사말 하는 조영준 대한상의 지속가능경영원장 | https://www.yna.co.kr/view/PYH20261130161300013?input=1196m |  |
| esg | kpenews.com | [ESG전략] 사회공헌 프로젝트 인정 한화호텔·최신 ESG 공시 기준 적용 ... | https://kpenews.com/View.aspx?No=4328948 |  |
| esg | news2day.co.kr | [2026 대한민국 지속가능경영 소통대상] 한국환경산업기술원, 녹색금융... | https://www.news2day.co.kr/article/20261126500379 |  |
| esg | hansbiz.co.kr | ESG 공시 입법 지연…2028년 거래소 의무공시 대안 부상 | http://www.hansbiz.co.kr/news/articleView.html?idxno=887652 |  |
| esg | kdfnews.com | KB증권, ESG 공시체계 개선 성과…지속가능성보고서상 2년 연속 | http://www.kdfnews.com/news/articleView.html?idxno=191429 |  |
| esg | energydaily.co.kr | [초점] 환경정보 공개가 '기업 경쟁력'…ESG 공시·EU 공급망 규제 대응... | https://www.energydaily.co.kr/news/articleView.html?idxno=205428 |  |
| esg | joseplus.com | 회계기준원, KSSB 공시기준 파일럿 테스트…전문가 TF 논의 착수 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE1RaUpIeDFhcmlxZnNlRzdmaGpSQlVFSmNZVW5SZEE1a3JEQVEtQzc0MGJBWlg4dVRiSF80ZmREakM4NGVqbTJYcFhQNURTVV9DZ0J5T3JBd2TSAVNBVV95cUxQVXlNZWU5R19CVWs4MUZ3S3lnTEhGRGxmTlZCcXcwM1I2RkpwMWhDN2x0TkNkTlhyaGdKZ0FoZmU1T1BxRElhZ1N3M09ZaTJqTDAzYw?oc=5 |  |
| esg | fairn.co.kr | BSI 영국표준협회, 지속가능성 공시 대응 세미나 - 공정뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBwelNZa29VbG4wQ2ItN3hhemZZQk96bmVOMUloemI3bGp2TXBtYnhLMnc3OEtlbC1PMmM4WUtzRUZ3TmJUQmU5bGJ2cHl4bm5WZkswTVplc21mbk91dVI3S1ZUM09TdVhjTmc?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 2028년부터 본격화되는 지속가능성 공시제도, 지금 무엇을 준비할 것인가 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFBjZ0hCNjdsZ18ySnhycVRpbW5jZk1CVkZrZzVVMnQwdUtNRW1PTjZEMjZDSGZCbXJEQTh6cWhfUmkyNWI5cHFNejczel9GVFpaMkhQWm5sN2l1RnRhemdR?oc=5 |  |
| esg | netzeronews.kr | 글로벌 금융기관 15곳, ISSB에 '자연공시' 독립기준 촉구 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBWSU1hS3pCWXdscVV2YWZpVnlUNDNxRElVemdIeC1ZWWhWMnc4cGJEaDFYUkpyZHM5MGlGM2dGTEFvREYzUV9XbHFyZ0sxNUJXbFVpZ0xPSmdCUk5ONU9rODB0MXF5RTVrbkHSAW5BVV95cUxQQ2F5ZmhEaVFoZkNzSWpPUGtMM3NoYjdMTGYzQXE5LUFPRkFqa2t5ZU5EZTRCVXNwdzRXeXl5SmQtVFBEbzJfeUxmSURiSEdwZ3dFbkViMFBrdV9xbFJZYVV1MEhkNU5PYmFpNmJOdw?oc=5 |  |
| esg | news2day.co.kr | [ESG 인사이드 (97)] 지속가능성 공시, 기준이 아니라 경영을 보라(上) - 뉴스투데이 | https://news.google.com/rss/articles/CBMiXkFVX3lxTFBlZEU4bFlrVWI0Unk0WFZRNUFzU2d5cV9nQUtQMGk1bXdSV2hhN3dNN084Q1hzeEV4THdoc2pyUFY1OU5pTHY4SV81M1l0OE5PZkh6QjVOQ21FWTNuNWc?oc=5 |  |
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 | https://www.intn.co.kr/news/articleView.html?idxno=3000418 |  |
| kifrs | 조세일보 | 감리지적사례-회계기준 관련 [재무회계] 회계부정 적발과 분식회계 중심... | http://www.joseilbo.com/news/news_read.php?uid=575253&class=18&grp= |  |
| kifrs | 조세일보 | 감리지적사례-매출채권 허위계상 [재무회계] 회계부정 적발과 분식회계... | http://www.joseilbo.com/news/news_read.php?uid=576157&class=18&grp= |  |
| kifrs | 조세일보 | 감리지적사례-회사 자금 유용 [재무회계] 회계부정 적발과 분식회계 중... | http://www.joseilbo.com/news/news_read.php?uid=575552&class=18&grp= |  |
| kifrs | 한국경제 | 관광객 2000만 시대, 낙수효과 계산서 [재무제표 AI 독해] - 한경매거진 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBmMDVaNmMwUTF4S08zTEU5M1JfRm4xSnk3ZXVYdnNmSVR6OVdZR0dGQXVnS1BEV0g4WklRUklGRVZCdER5Z2tYWlJoVXA5NTd5dFBYZkFLTE41LWZtVF80LXlnU0lSTU9jXzNybg?oc=5 |  |
| kifrs | 한국경제 | 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... | https://www.hankyung.com/article/202611200435r |  |
| kifrs | 머니투데이 | [단독]IFRS "PRS는 한국만의 문제"…당국, 파생상품→대출 변경 속도 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE0waVgzWVE4aTVUSEY3b2I5azFxQU9WMzItdFlUdEc0ZnVKUkVCWkV6a01jUlVVSUFVOWR6SHNvdjR1dW96NlpGOXNMcGdvM3p0d3l6Ty1fY25LOHRkd1U0QlU1ZlVudmUt0gFuQVVfeXFMT0E1QnpKUzA0TVZzWmF0dmdGa00tSEJ4TFFpS0JlWDIwLVVkNmU0MWNyRElNVWZEUXhaT3NaVmdxYXdxSElNMkhUQUZxeU01R0duS1JZY2pRSkNBT044Yzk2VEptUDRBNzlRMW56bkE?oc=5 |  |
| kifrs | 머니투데이 | 당국 'PRS 그림자대출로 악용 우려'…20조 시장 자금조달 비상 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBjVVFDVjZqWE9Lczc0eWppN2hwdlNQUXNwNGdPUUY1RmV4SHV1clY4eFh6QjZRLUJ0RWFEZjlNOUpZZWt3djF1TU5vVW1VZmhjc3duUGkxY1NoeXYzeVFXYWwwMnpKd1c50gFuQVVfeXFMUG83ZFRXRjhTUXByajBKeW55ZHpIbTFuTUI2UzU4RkszcHN3S0ZnT19zdnBxX2JuYmp4Y0stYlkxNDRSQVdEd1JENHdpaHRQMDRNTlRNRm1aYWJoTUJqTHRINERsRHdkR3RxSTAzSVE?oc=5 |  |
| kifrs | 이데일리 | 낡아도 너무 낡았다…한신평, 평가방법론 4건 중 1건 8년 넘게 ‘방치’ - 마켓인 | https://news.google.com/rss/articles/CBMickFVX3lxTE1zZ1A3LU9YZXNveFlVcTJ3MzUwZVBSczlJTWJCREJUNnhHbDZJcmVuS1RRcFdzV3RqRnhWNVhtOVJMeDE5aEY5dEl3bEVscENNQ2FkVGxNX1hZdXpVbkxaZ3J5NHphUVNuVlAyQ25iVDJ4dw?oc=5 |  |
| kifrs | biz.newdaily.co.kr | 국제시세·회계기준 무시, 손실보전액 30%도 못 미쳐 … 석유 최고가격제 법정 공방 불가피 - 뉴데일리 경제 | https://news.google.com/rss/articles/CBMie0FVX3lxTE53OEVJRWFSQlJTMDdCNzFYNUhMZFFnMlprNldRYUdibk9TNEJkTnkzbWJiV1pjMTBDQXo3bWo4V01KVTUxZ0dzT05sWVJSclNtZXMwY0h2U1lGQUs5MzdhLUFMR0Q5ZDZQREE1VEJuMl9yVE5YQklzcUM0Z9IBgAFBVV95cUxNSVZvVVlIQVlpcVJtbGFzcWJiZURaX3JMUTk4NzNmSWFuNHFWeDJHSkotVDl1NFViOEdUTEpWQ0x3MGZGSnkweTVTMXpCSkh2bGw0SUN3bzNOV3hpZndQa0xYQ2lVdWRsQzk2aVl4UVpQQy1oNjRMeHR4ZFpicUZfcw?oc=5 |  |
| kifrs | livebiz.today | [재무제표 이야기] LG화학, 체질 개선 끝에 기대되는 ‘2027년 모멘텀’ - 생생비즈플러스 | https://news.google.com/rss/articles/CBMibEFVX3lxTFB2V2xobHJnVmg2UVdOVjlER3k1T1ZDU2F3NlY5M0ZZdTlEN2NGaEdsaE15N0FrbXFYMXJSdTBkZDlpSlJWejBDSEFFbDh6UW9qLUd4RXEwWFp6ZldRN2xjbTIwX2RYM3RySk92eg?oc=5 |  |
| kifrs | datatooza.com | CH 로빈슨, RXO 인수 관련 프로포마 결합 재무제표 공시 - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTE1scWQwckhWYXVHM3pGdWppdHZadXFoWHZLSWlycmo0UGJMemRrSXFNamJpS1FmcUNrNUNmbXJ0a0hVd09RMzFOZVI4bWJkU1VnZUZ4QS1LTzRJa2JOMmF6czFoeTlscEQtUXBCbkpkenNXa28?oc=5 |  |
| kifrs | datatooza.com | 브리아셀 테라퓨틱스, 지분 약 78% 자회사 브리아프로 연간 재무제표 공시 - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTE4yN3FTblZWWnprNWpieVVFUUg4NlpUcU40aUFQLXlnWUVrUEplckw4Tk9EcjVMaktuQjhQeGd1SHdUcHJJMkg5SFlHYUo0d3RmRGpQOTMwNU42cUswblcteW9MWEpUTG1leFZnU3gzMjdPNG8?oc=5 |  |
| kifrs | youthdaily.co.kr | 항공기 팔아 당기순익 늘린 제주항공…부채비율 하락은 "대출 회계처리" - 청년일보 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE5KMmdhVzV1UzlzSXo4SU5UNGFlQmNOTHF0RUFtTFc2NFFJMVlqZGZkZkFWaTU4M1hVWC1kdUhMTFJlY1lSeU1NN1loM0JLYlhsVGIxblhMVWVGREdXNXNlQ3hSbl9oY1U?oc=5 |  |
| kifrs | asiatoday.co.kr | 밀양시, 내년 예산 ‘일반회계’ 기준 1조원 시대 개막 - 아시아투데이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE02S0pLVk1XNmQxZkt1M2lsRngtMWZFaFJxQmEtdmdPUWFWOEt0c01jdDVzZGdWNDQ0dlphdDlxOHlMa3MtOEIwcFlsa0c5c1d5eWxEeU9sVDBuaDBMcTZMQVpONlk4ZlF4NVd1RWVB?oc=5 |  |
| kifrs | etnews.com | 덕산일렉테라, 2020억 RCPS 보통주 전환 완료 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTFBwSmNUVFZhODVrLUxuUjZWZlZCM0ZPeEVvdXBBSkFCVzRQa0RvX0lwWGNOV2dnWnlZcFQ1WnpUSVJSRlFTVDhzSURvMHFtQQ?oc=5 |  |
| kifrs | nanumy.co.kr | 양승우 전 안진회계법인 대표, 2026년 회계인명예의전당 헌액 - 나눔경제뉴스 | https://news.google.com/rss/articles/CBMibEFVX3lxTE92MkFpLXFqZlBjZTVfYjNkOU53cXlQVU84UHpJVzc1RkZtUk16bnFOMGZfTzlIWE1Sb3pWX0hhZllWbTJlU1h5R08wcUllem15cmJaUWdHdWx5TTVCZVBieGk3bTg2VHRjaVlDNg?oc=5 |  |
| kifrs | digitaltoday.co.kr | 아이에스티이, 에스케이하이닉스와 62억1000만원 규모 반도체 FOUP Cleaner 장비 판매계약 - 디지털투데이 | https://news.google.com/rss/articles/CBMie0FVX3lxTE8zaV9CUTNRNUh4M3Jaa3BUQ1RFbF9YMW5zM2NvQkhrVHloUHFZVHIteDE3LUtUSE5KcW93TmxTN0xYclFBRnpHZ1ltU2ZhaFM1QmNOeGFWeGhrSGNmMGRSN0Q0TnU1cU5ZS0RZangtZWd2U092NEY1MTJjcw?oc=5 |  |
| kifrs | jabon.co.kr | 두나무 올해 흑자 898억…빗썸식 회계면 944억 적자 - 자본시장뉴스 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTFBxcmcxcUEyalZNb1lsNHZneUpoYi1MRlNvUWdfcHFPYVpQOXlvR29MeHVNTnp3RERtV0dCdTJKWUZ6MWRVaUtieThiVkUyN0JtYV9NRERQeHpxbmsxdnlrQXZmZ0pxWmc?oc=5 |  |
| kifrs | digitaltoday.co.kr | 원익QnC, 943억원 규모 신규 시설투자 결정 - 디지털투데이 | https://news.google.com/rss/articles/CBMie0FVX3lxTE1nSmttV09zZWhDaWtSVzA3cXhUQ0lRRHdpMHJEMlNRaUhmRTVKeHNjcTZHbm1xeENPSEpGZDVWNnBNUkVYYUhOX1pXdjY4dE1VLVM4dnZucEZPQ0VNM19MNV9TQkRaUUdwVXBWTGIySEZVNGR3X1cwbTc2OA?oc=5 |  |
| kifrs | vegannews.co.kr | 윈하이텍, 삼성물산과 91억원 카이로스 FAB 공사 계약 - 비건뉴스 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE8zOHNoM2lhRmFZWVgtQ3I1bFhDVlZ3ajZyNWFCOVo0aDhNVnZsSlVhYVFYZGp1azJid2g4NEdSWlp0MmtBMlZwM1IzXzFRdGYyQzdtY3hyTXdtXzZ2d0JCeEFNTm9EUQ?oc=5 |  |
| kifrs | seoultimes.news | 영풍 석포제련소, 환경법령 위반·처분 109건…올해도 과징금 부과 - 서울타임즈뉴스 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1MdWZhWFRxVk94NkFlZ1VncExjMzBnTzNsWlhUYXFkeDJqZVpIYUR1ZFB3bzJxb2x6Ry1MWHpSYXBTLWlwaUt5d2ZVTEt3S2pPSzMwbjFUampLSXhKYmVtM1B3X3F5M3NucFJz?oc=5 |  |
| kifrs | g-enews.com | 금감원 "내년 K-IFRS 제1118호 본격 적용…기업들, 점검 철저히" | https://www.g-enews.com/view.php?ud=202610130814147179923c501012_1 |  |
| kifrs | ebn.co.kr | '감독회계 포획'에 갇힌 K-IFRS17…보험사 회계 착시와 주주환원 훼손 | https://www.ebn.co.kr/news/articleView.html?idxno=1729955 |  |

## excluded:other_industry_tax (38건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | dailian.co.kr | 할인해 겨우 버틴 11월 車 내수…내년 전기차 세액공제 '기대감' (종합) | https://www.dailian.co.kr/news/view/1722109/?sc=Naver |  |
| tax | econovill.com | 전기차 세액공제 파란불…"산업 생태계와 고용 유지 도움" | https://www.econovill.com/news/articleView.html?idxno=759115 |  |
| tax | news1.kr | 전기차 세액공제 대상 포함…찻값 얼마나 싸질까 | https://www.news1.kr/industry/auto-industry/6372093 |  |
| tax | news.tf.co.kr | "전기차 팔면 손해?"…국내생산세액공제, 현대차·기아 해결책 될까 | https://news.tf.co.kr/read/economy/2395621.htm |  |
| tax | electimes.com | 내년부터 국내 생산 전기차에 세액공제…'미래형 에너지' 분야 신설 | https://www.electimes.com/news/articleView.html?idxno=375530 |  |
| tax | newsian.co.kr | [초점] 중국산 공습에 국산 전기차 세액공제 '반격 카드' 급물살…화색... | https://www.newsian.co.kr/news/articleView.html?idxno=102372 |  |
| tax | newsis.com | 국산 전기차 세액공제 급물살…LG엔솔·SK온 등 '전방 수요' 반등 기대 | https://www.newsis.com/view/NISX20261201_0003890419 |  |
| tax | press9.kr | 전기차도 국내생산 세액공제 대상에…완성차 업계 투자 유인 확대 | http://www.press9.kr/news/articleView.html?idxno=87360 |  |
| tax | smedaily.co.kr | 국내 생산 '전기차' 가격 내릴까 생산세액공제 국회 재경위 통과 | http://www.smedaily.co.kr/news/articleView.html?idxno=366851 |  |
| tax | biz.newdaily.co.kr | EV3·EV4는 전기차 세액공제 못 받는다 … 3분의 1로 쪼그라든 '반쪽짜리... | https://biz.newdaily.co.kr/site/data/html/2026/12/01/2026120150135.html |  |
| tax | biz.heraldcorp.com | 시동 건 전기차 국내생산세액공제…지역별 차등·지원액 과제 | https://biz.heraldcorp.com/article/10955065?ref=naver |  |
| tax | biz.heraldcorp.com | 전기차 생산세액공제 시동…지원 금액·지역별 차등 여전히 과제 [비즈... | https://biz.heraldcorp.com/article/10954808?ref=naver |  |
| tax | pointdaily.co.kr | 국산 전기차 '국내생산세액공제' 상임위 통과…중국산 공세 방어막 마련 | https://www.pointdaily.co.kr/news/articleView.html?idxno=328120 |  |
| tax | 한국경제 | [김보형의 뷰파인더] 전기차 세액공제 '그림의 떡', KGM·르노·GM '어쩌... | https://magazine.hankyung.com/business/article/202611247835b |  |
| tax | seoul.co.kr | 국산 전기차도 세액공제 받는다… 1주택 종부세 차등 적용 | https://www.seoul.co.kr/news/economy/2026/12/01/20261201008005?wlog_tag3=naver |  |
| tax | donga.com | 국산 전기차 싸진다, 내년 세액공제 대상 포함하기로 | https://www.donga.com/news/Economy/article/all/20261201/135118906/2 |  |
| tax | vop.co.kr | [기자수첩] 전기차 생산 세액공제가 해결해 줄 수 없는 현대차의 과제 | https://vop.co.kr/A00001697841.html |  |
| tax | news2day.co.kr | 전기차도 국내생산 세액공제 받는다…국회 재경위 소위 통과 | https://www.news2day.co.kr/article/20261130500129 |  |
| tax | ekn.kr | 中 전기차 추격에…국회 재경위 ‘국산 전기차’ 세액공제 의결 | https://www.ekn.kr/web/view.php?key=20261130029436780 |  |
| tax | news.kbs.co.kr | 전기차도 국내생산세액공제 포함…1주택 종부세 공제 ‘실거주 차등’ | https://news.kbs.co.kr/news/pc/view/view.do?ncd=8726204&ref=A |  |
| tax | biz.chosun.com | 전기차도 국내생산 세액공제… 가상자산 과세는 2년 유예 | https://biz.chosun.com/policy/policy_sub/2026/11/30/47WJOP4KXZDATNLKJA7WY7FXIA/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| tax | newsis.com | 국내서 생산·판매한 전기차도 세액공제 혜택 받는다 | https://www.newsis.com/view/NISX20261130_0003889521 |  |
| tax | joongang.co.kr | 전기차 국내생산 세액공제…종부세, 1주택 14억까지 안 낸다 | https://www.joongang.co.kr/article/25483289 |  |
| tax | news.tf.co.kr | 전기차, 국내생산세액공제 포함…"완성차 생태계 강화 기대" | https://news.tf.co.kr/read/economy/2395193.htm |  |
| tax | seoulfn.com | 국산 전기차도 생산 '세액공제' 받는다···조특법 개정안 국회 소위 통... | https://www.seoulfn.com/news/articleView.html?idxno=644388 |  |
| tax | etnews.com | 전기차 국내생산세액공제 '청신호'…완성차 “환영” | https://www.etnews.com/20261130000476 |  |
| tax | businesspost.co.kr | '전기차 생산 세액공제' 국회 상임위 통과될 듯, 현대차·기아 전기차 산... | https://www.businesspost.co.kr/BP?command=article_view&num=453282 |  |
| tax | dt.co.kr | 中 전기차 저가 공세 맞불… ‘국산 전기차’도 세액공제 받는다 | https://www.dt.co.kr/article/12098052?ref=naver |  |
| tax | 이데일리 | “여보, 전기차로 바꿀까?”…400만원 세액공제 승부수, 中 공세 맞불 | https://www.edaily.co.kr/News/Read?newsId=03365286645650968&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 머니투데이 | 車업계 "전기차 세액공제 큰 도움될 것, 충분한 감면 필요" | https://www.mt.co.kr/industry/2026/11/30/2026113015525935071 |  |
| tax | asiatime.co.kr | 전기차 국내생산세액공제 문턱 넘었다…실효성은 시행령에 달려 | https://www.asiatime.co.kr/article/20261130500388 |  |
| tax | etoday.co.kr | 전기차 생산세액공제 도입 가시화…현대차·기아 경쟁력 회복 기대 | https://www.etoday.co.kr/news/view/2654799 |  |
| tax | newsis.com | '국내생산세액공제에 전기차 포함' 조세소위 통과…車업계 "중요한 진전... | https://www.newsis.com/view/NISX20261130_0003889052 |  |
| tax | metroseoul.co.kr | 재경위 조세소위, 국내생산세액공제 대상에 '전기차'도 포함 | http://www.metroseoul.co.kr/article/20261130500370 |  |
| tax | ddaily.co.kr | 중국산 전기차 점유율 급증에 놀란 국회…'전기차 국내생산세액공제' 신... | https://www.ddaily.co.kr/page/view/2026113013143725330 |  |
| tax | view.asiae.co.kr | 실거주 1주택 종부세 공제 14억…전기차 생산세액공제도 재경위 통과 | https://view.asiae.co.kr/article/2026113019051408016 |  |
| tax | news.mtn.co.kr | 전기차 생산세액공제 상임위 의결…K배터리 우대할까 | https://news.mtn.co.kr/article/2026120116342674611 |  |
| tax | mydaily.co.kr | 국내 생산 전기차 세액공제 첫 관문 통과…대당 150만원 간극 | https://www.mydaily.co.kr/page/view/2026120111530747749 |  |

## excluded:related_news_attached (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 | https://www.edaily.co.kr/News/Read?newsId=01207046645650968&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 관련 보도로 붙음: 2026년도 K-IFRS 제,개정 내용 설명회 개최 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 | https://www.tfmedia.co.kr/news/article.html?no=208000 | → 관련 보도로 붙음: 2027년 K-IFRS 제1118호 시행, 준비상황을 점검하세요 |

## excluded:similar_news_merged (85건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | 이데일리 | 금감원, "내년부터 자금부정통제 공시 전면 시행"…기업 내부회계 관리... | https://www.edaily.co.kr/News/Read?newsId=02981526645674256&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 대표: 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 |
| icfr | seoulfn.com | 금감원, 내부회계관리제도 적용 확대···자금부정통제 공시 전면 시행 | https://www.seoulfn.com/news/articleView.html?idxno=644461 | → 대표: 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 |
| icfr | srtimes.kr | 금감원, 자금부정통제 공시 전면 시행…연결내부회계 적용도 확대 | http://www.srtimes.kr/news/articleView.html?idxno=219153 | → 대표: 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 |
| icfr | view.asiae.co.kr | 연결내부회계 확대·자금부정통제 의무화…금감원, 내부회계제도 유의... | https://view.asiae.co.kr/article/2026120110525828354 | → 대표: 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 |
| icfr | newsfc.co.kr | 금감원, "자금부정통제 공시 전면 시행"…기업 내부회계 관리 강화 | http://www.newsfc.co.kr/news/articleView.html?idxno=82873 | → 대표: 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 |
| icfr | dailian.co.kr | 2029년 연결내부회계관리제도 확대…자산 5000억원 이상 상장사 대상 | https://www.dailian.co.kr/news/view/1721808/?sc=Naver | → 대표: 연결 내부회계 의무, 2029년 자산 5000억 이상 상장 지배회사로 확대 |
| icfr | hansbiz.co.kr | 2029년 연결내부회계관리 확대…자산 5천억원 이상 상장사 대상 | http://www.hansbiz.co.kr/news/articleView.html?idxno=889148 | → 대표: 연결 내부회계 의무, 2029년 자산 5000억 이상 상장 지배회사로 확대 |
| icfr | mediapen.com | 2029년부터 연결내부회계관리 자산 5000억 이상 상장사로 확대 | https://www.mediapen.com/news/view/1141513 | → 대표: 연결 내부회계 의무, 2029년 자산 5000억 이상 상장 지배회사로 확대 |
| icfr | sateconomy.co.kr | 상장폐지해도 내부회계관리 의무 남는다…자산 규모 따라 적용 기준 달... | https://sateconomy.co.kr/news/view/1065585630008907 | → 대표: 연결 내부회계 의무, 2029년 자산 5000억 이상 상장 지배회사로 확대 |
| icfr | pointdaily.co.kr | 금감원, 내년부터 횡령 예방 내부통제 공시 전면 확대 | https://www.pointdaily.co.kr/news/articleView.html?idxno=328176 | → 대표: “횡령 방지 내부통제 공시 확대”…금감원, 기업 회계관리 강화 |
| icfr | newspim.com | 금감원, 기업 횡령 방지 위한 내부통제 공시 전면 시행 | https://www.newspim.com/news/view/20261201000369 | → 대표: “횡령 방지 내부통제 공시 확대”…금감원, 기업 회계관리 강화 |
| tax | dailypharm.com | 매약 비중 큰 약국 세부담 피했다…카드세액공제 현행 유지 | https://www.dailypharm.com/user/news/345217?REFERER=NP | → 대표: 세무사회 "카드 매출 세액공제 현행 유지…전자신고 세액공제 원상회복... |
| tax | 매일경제 | "전입신고 늦어도 실거주땐 취득세 감면" | https://www.mk.co.kr/article/12214810 | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | news1.kr | 조세심판원 "첫 집 전입신고 111일 만에 마쳤어도 취득세 감면 인정" | https://www.news1.kr/politics/president/6360765 | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | biz.sbs.co.kr | 조세심판원 "전입신고 늦어도 실거주 땐 취득세 감면 유효" | https://biz.sbs.co.kr/article_hub/20000347776?division=NAVER | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | yonhapnewstv.co.kr | 조세심판원 "전입신고 늦어도 실거주 땐 취득세 감면" | http://www.yonhapnewstv.co.kr/news/AKR20261120103447oGO | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | yna.co.kr | 조세심판원 "전입신고 지연돼도 실거주 확인시 취득세 감면" | https://www.yna.co.kr/view/AKR20261119156700001?input=1195m | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | taxwatch.co.kr | 111일 만에 전입신고…취득세 감면 인정된 이유 | https://www.taxwatch.co.kr/article/tax/2026/11/19/0002/naver | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | gameshot.net | 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... | https://www.gameshot.net/common/con_view.php?code=GA6b0e5459f0d1e | → 대표: 비거주 '예외 사유'·전기차 세액공제…세법개정안, 재경위 의결 |
| tax | news1.kr | [속보] '전기차 국내생산세액공제' 등 세법개정안, 野퇴장 속 재경위 통과 - 뉴스1 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5CbDBsY3YwWVZWTG52QmVQcWp3Z1dzTlNJVDRkcktYM3ZrOExhZjdNUDFSSllEaVY4MTVGb3I4NFhCWnd3a1ppemVVbU8zWFdja3VqUVhUc2dGZw?oc=5 | → 대표: 비거주 '예외 사유'·전기차 세액공제…세법개정안, 재경위 의결 |
| tax | ajunews.com | 전기차 세액공제 신설·종부세 공제 14억원…세제개편안 재경위 통과 | https://www.ajunews.com/view/20261130190020203 | → 대표: 비거주 '예외 사유'·전기차 세액공제…세법개정안, 재경위 의결 |
| tax | inews24.com | 중소기업 게임 세액공제 10% 적용…재경위 전체회의 통과 | http://www.inews24.com/view/2032117 | → 대표: 비거주 '예외 사유'·전기차 세액공제…세법개정안, 재경위 의결 |
| tax | it.chosun.com | 내년부터 중소 게임사 제작비 10% 세액공제… 국회 상임위 통과 | https://it.chosun.com/news/articleView.html?idxno=3000000002301 | → 대표: 내년부터 중소개발사 게임제작비 세액공제 |
| tax | techm.kr | [테크M 이슈] K콘텐츠 수출 주역 '게임' 세액공제 길 열렸다...내년부터... | https://www.techm.kr/news/articleView.html?idxno=157963 | → 대표: 내년부터 중소개발사 게임제작비 세액공제 |
| tax | asiatoday.co.kr | 용인시, 중부권광역급행철도 사업 ‘청신호’…부가세 영세율 적용 세법개정안 상임위 통과 - 아시아투데이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5sUS00a0JkZnhWREFEVmZOVEhXWHRlWnB5X2V4NGlmcVFPZDJIS0loX3RtRWY1WldvMzZZR1ZjN2ktODI0Q0FRWGlDVmRkUExSc2UxbThGZl91R3BTZHdJY1RNMFJxVmdPOGhoT0tB?oc=5 | → 대표: "'용인특례시 JTX 사업' 영세율 적용 확대"…세법개정안 상임위 통과 - 뉴스핌 |
| tax | joongangenews.com | 용인특례시, 중부권광역급행철도(JTX) 사업 '청신호'…'부가세 영세율 적용' 세법개정 - 중앙이코노미뉴스 | https://news.google.com/rss/articles/CBMickFVX3lxTFBzLVJkY2FUNjBENFZvdmFNWlJkMUFGMnN4M3JOWnZ5R25nS1hBSkhGX3NWYnlJMWxOZWhUS190YVBkeXJDRVZCLUotMDU3ZFprT1lSOWE5OF8xZWVPVVB4akxMSTJSQTNrMDNXT2g3TG0tUQ?oc=5 | → 대표: "'용인특례시 JTX 사업' 영세율 적용 확대"…세법개정안 상임위 통과 - 뉴스핌 |
| tax | game.donga.com | 게임 제작비 10% 세액공제안 상임위 통과…2027년 중소 게임사 대상 | https://game.donga.com/125366/ | → 대표: "'용인특례시 JTX 사업' 영세율 적용 확대"…세법개정안 상임위 통과 - 뉴스핌 |
| tax | etoday.co.kr | 중소 게임사 제작비 10% 세액공제…국회 상임위 통과 | https://www.etoday.co.kr/news/view/2655434 | → 대표: "'용인특례시 JTX 사업' 영세율 적용 확대"…세법개정안 상임위 통과 - 뉴스핌 |
| tax | zdnet.co.kr | 게임 제작비 세액공제 길 열렸다…중소기업 10% 공제안 상임위 통과 | https://zdnet.co.kr/view/?no=20261201152223 | → 대표: "'용인특례시 JTX 사업' 영세율 적용 확대"…세법개정안 상임위 통과 - 뉴스핌 |
| tax | etoday.co.kr | JTX 부가세 '최대 9000억' 피할 길 열렸다…이상일 건의 9일만에 상임위... | https://www.etoday.co.kr/news/view/2655461 | → 대표: "'용인특례시 JTX 사업' 영세율 적용 확대"…세법개정안 상임위 통과 - 뉴스핌 |
| tax | thisisgame.com | 게임도 제작비 세액공제 받는다… 중소 게임사 10%, 2027년부터 적용 | https://www.thisisgame.com/articles/433662 | → 대표: [기획] 게임콘텐츠 제작비용 세액공제 첫 도입 물꼬…중소 개발사 숨통... |
| tax | news1.kr | 게임업계 숙원 '제작비 세액공제' 첫발…중소 게임사 10% 공제 | https://www.news1.kr/it-science/game-review/6372315 | → 대표: [기획] 게임콘텐츠 제작비용 세액공제 첫 도입 물꼬…중소 개발사 숨통... |
| tax | digitaltoday.co.kr | 게임 제작비 세액공제 첫발…중소 게임사 10% 공제 추진 | https://www.digitaltoday.co.kr/news/articleView.html?idxno=719650 | → 대표: [기획] 게임콘텐츠 제작비용 세액공제 첫 도입 물꼬…중소 개발사 숨통... |
| tax | theviewers.co.kr | 게임 제작비도 세액공제 받는다…중소 게임사 개발 부담 완화 | https://theviewers.co.kr/View.aspx?No=4338193 | → 대표: [기획] 게임콘텐츠 제작비용 세액공제 첫 도입 물꼬…중소 개발사 숨통... |
| tax | sateconomy.co.kr | 중소 게임사 제작비 10% 세액공제…모비릭스·썸에이지 등 주목 | http://sateconomy.co.kr/news/view/1065620590472970 | → 대표: [기획] 게임콘텐츠 제작비용 세액공제 첫 도입 물꼬…중소 개발사 숨통... |
| tax | etnews.com | 게임 제작비 세액공제 첫발... 중소 게임사 제작비 10% 돌려받는다 | https://www.etnews.com/20261130000497 | → 대표: [기획] 게임콘텐츠 제작비용 세액공제 첫 도입 물꼬…중소 개발사 숨통... |
| tax | ggilbo.com | '월세 세액공제' 신청 조건·방법은?... 구비 서류도 관심 | https://www.ggilbo.com/news/articleView.html?idxno=1196703 | → 대표: 가상자산 과세 2029년으로 2년 유예…월세 세액공제 한도 1400만원 |
| esg | 임팩트온 | 美 강제노동 규제 따르다 中서 제재받을 수도…공급망 실사 딜레마 | https://www.impacton.net/news/articleView.html?idxno=30917 | → 대표: EU 배터리 공급망 실사 완화…면제기준 5배 확대, 대기업 협력사 관리 의... |
| esg | 파이낸셜뉴스 | "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심... | https://www.fnnews.com/news/202611301203453885 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | 이데일리 | ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5RU3E5Sy1HWThETU15X0xDOC1lRWxRekFqTkNkcTZCaWdSVUhOcFl3Q0IyN25TREtMVGxQNWUwZ0haU0lOWG9fVmF4TG9YWUZmbC1udmtibzNVU05KNVZmMlpnT1lISEtwOS1ocXE5dmNiVVU?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | hankookilbo.com | 2028년 ESG 공시 의무화… 기업들 탄소 관리·법적 리스크 대비해야 - 한국일보 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9oMG5VVnFpN3V1UTdZQ2NsNUMtMGRXMXdBelFMRXJYbGJCc01tdXg5cTY2d0xfcVpzUEpWRXh2RVpqbUZUNG5xb3BYczJzRExuLWhLVlZBWmRlVkhFZDJsYVRfNVNfaVdvblhWWFhMaTNwbWfSAXNBVV95cUxPaDBuVVZxaTd1dVE3WUNjbDVDLTBkVzF3QXpRTEVyWGxiQnNNbXV4OXE2NndMX3Fac1BKVkV4dkVaam1GVDRucW9wWHMyc0RMbi1oS1ZWQVpkZVZIRWQybGFUXzVTX2lXb25YVlhYTGkzcG1n?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | newsis.com | "ESG 공시 의무화, 법적 리스크 선제 대응해야"…대한상의 콘퍼런스 개최 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1HREZHS3JxYURCOUFFYXlEaS12STdMWlJ3dl9nemtaZmt0b3dwTk52bFhKaGpuVWVyVkg2UW1uamJRRDNjT0JtV0JJb2t3ZkhtYTdYY1VWcTI1U3JRR3NVX9IBeEFVX3lxTE5oa09FeDhNRWJsUXRHUWU2V205RGRxanlERzJidnA1Nkpfa2s3aEpaUjNINndaRWdWY1d6TmluWmJWYkUzVm4wT3d4SFpNQ1VjTFRMRm1XV0FKQ0gtVV9pQ290dkpFTlA4TVoyNGR5Z3JiRjJoNU1lTA?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | viva100.com | 1년 남은 ‘ESG 공시’ 의무화⋯ “법적 리스크 점검 서둘러야” - 브릿지경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFB0dGxDZVRaSHdaRHA2TGkyeERzR0xHTzdCUllqdzdXZDFiRXVMcm5VMVN3WV9vc3Jma0dic2NwWkhKamU2QUlZNm0xbXBZVUNvUGVya2xyZmhLZw?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | worktoday.co.kr | ESG 공시 의무화 1년 앞두고 기업 대응 본격화 … “탄소 데이터·법적 리스크 대비, 지금이 골든타임” - 워크투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1icnNKdThDejJkT0JHNXN5eU1kYjNoWTIyRHMxeWw1TmpCODBuLW1EU1hFeUFYbjc0aHZWSVRvcTNCdEQ2T1VyTnRCR2phVEgtWllhYTF3R1IyN284LWpEOEdiS19KMnNfcjFMMw?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | hansbiz.co.kr | ESG 공시 의무화 앞둔 재계…“법적 면책 장치 보완해야” - 한스경제 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBQcEJaN2dYWURvbG1nY0dDajlvXzNIelptMXhPM2FBZ0xxcFlUSUhpOHhhZWJEeHFNNkdoT25EQlAydkxPMU0wZE9DRElBbTQydTE5WmhOdVcxTjN5cHpoNjFiUWxidGRWMjJOdW45SdIBb0FVX3lxTFBQcEJaN2dYWURvbG1nY0dDajlvXzNIelptMXhPM2FBZ0xxcFlUSUhpOHhhZWJEeHFNNkdoT25EQlAydkxPMU0wZE9DRElBbTQydTE5WmhOdVcxTjN5cHpoNjFiUWxidGRWMjJOdW45SQ?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | dailian.co.kr | ESG 공시 의무화 1년 앞…기업들 "탄소 데이터·법적 리스크 지금 대비해야" - 데일리안 | https://news.google.com/rss/articles/CBMi7gFBVV95cUxOVkJLbm9QaHhMeERpUi1iWDlUN1d6ZnZCT2NlNldDcjF2MF9sRXZNQ3lwbWgycVJWOW1wZmtPQTF5V185SFVUMy1HNDN6VXE3d3dxS1llTVVsMDNmeVF0WHVpX0wxNnM2d1N0MXg4ancyMVhKQnk4aWRadGtiOUg3UWpESTJkV2pfN09zRTlldGMydTFlQ2hoNjRUQ2VxZ05ZWUlMNWduYld6XzJuYm9OUThUWUpqVF9aUFVRSkdacmctcldVRGtIQTJqUWtsRkZsNlZzRlk0RzNXSFpJOS1KelFWREtuRTZXeGhheHhn?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | twaslnews1.twaslnews.com | 2028년 ESG 공시 의무화…상의 ‘법적 리스크 대비해야’ - شبكة تواصل الإخبارية | https://news.google.com/rss/articles/CBMiU0FVX3lxTE9aQXkxV2RCMUJoSURCRk1KamlUSVJsRmNJQy1pbk5tcEpDNndGY0Zxc21FSmtmMmMxVER5bHZ0TkRMeHVvNm03SG1TTTlOcUV5MFRr?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | hankookilbo.com | 2028년 ESG 공시 의무화… 기업들 탄소 관리·법적 리스크 대비해야 | https://www.hankookilbo.com/news/article/A2026113016420005386?did=NA | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | dailian.co.kr | ESG 공시 의무화 1년 앞…기업들 "탄소 데이터·법적 리스크 지금 대비해... | https://www.dailian.co.kr/news/view/1721438/?sc=Naver | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | viva100.com | 1년 남은 ‘ESG 공시’ 의무화⋯ “법적 리스크 점검 서둘러야” | https://www.viva100.com/article/20261130501157 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | asiatoday.co.kr | [포토]대한상의, ESG 공시 의무화 대비…기업 대응 전략 논의 | https://www.asiatoday.co.kr/kn/view.php?key=20261130010011626 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | hansbiz.co.kr | ESG 공시 의무화 앞둔 재계…"법적 면책 장치 보완해야" | http://www.hansbiz.co.kr/news/articleView.html?idxno=888570 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | yna.co.kr | 2028년 지속가능성 공시 의무화…"법적 리스크 대비 서둘러야" | https://www.yna.co.kr/view/AKR20261130046400003?input=1195m | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | e-platform.net | 2028년 3월 ESG 공시 의무화, 기업 법적 리스크 대비 서둘러야 | http://www.e-platform.net/news/articleView.html?idxno=107433 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | dt.co.kr | ESG 공시 의무화 1년 앞…대한상의 “기업들, 법적 리스크 대비 서둘러... | https://www.dt.co.kr/article/12097958?ref=naver | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | worktoday.co.kr | ESG 공시 의무화 1년 앞두고 기업 대응 본격화 … "탄소 데이터·법적 리... | http://www.worktoday.co.kr/news/articleView.html?idxno=92902 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | g-enews.com | 1년 남은 ESG 공시 의무화…"데이터 체계·법적 리스크 점검 서둘러야" | https://www.g-enews.com/view.php?ud=20261130083639310427fa31d75c_1 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | newsis.com | "ESG 공시 의무화, 법적 리스크 선제 대응해야"…대한상의 콘퍼런스 개... | https://www.newsis.com/view/NISX20261130_0003888575 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | metroseoul.co.kr | ESG 공시 1년 앞으로…"탄소 데이터·법적 리스크 대비해야" | http://www.metroseoul.co.kr/article/20261130500384 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | efnews.co.kr | 2028년 ESG 법정공시 의무화 ... "탄소 데이터·법적 리스크 대비, 지금이 골든타임" - 파이낸셜신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTFB1YkttX1ZxZzM3VUJmRGZXYjRBUXB1S1B2WkVDNTB4TElrX0NtSzdQR1BvTGRVNl9JbnJmdWZVMEk2RTV0cS1KN19yTDJoSWZ3M1FfN2tpSXhXMDAyc2hodmZMdXNFQldOVE9Z?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | m-i.kr | ESG 공시 의무화·탄소 규제 대응…대·중소기업 공급망 상생 해법 모색 | https://www.m-i.kr/news/articleView.html?idxno=2023645 | → 대표: 정일택 금호타이어 사장 "ESG 공시 의무화 선제 대응…데이터 관리 고도화" - 파이낸셜뉴스 |
| esg | edata.ekn.kr | ESG 공시 의무화 코앞으로…기업별 데이터 관리 ‘제각각’ - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE4tMXlWRVBfMUpGeEtzWDZ3RjNjV2VRd2lyRThnVzRtcFlFNW92blhGZFNMSXN1Mk1icDZLVzlQWmIyblBJNDVCa0dkalVlMFQzblo5UF9NelBIZ0VwcEE?oc=5 | → 대표: 정일택 금호타이어 사장 "ESG 공시 의무화 선제 대응…데이터 관리 고도화" - 파이낸셜뉴스 |
| esg | econonews.co.kr | 대한상의, 2028년 ESG 공시 의무화 앞두고 기업 대응방안 모색 - 이코노뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1oa0dFSXdCZmRFSE1ndjY2S0tNR3FqUFdPakZ6QUM5QnV2SmtWWXFfR2t3RXl1ZEtyRUJELWFuMXZvVDJfV0RueXNrVVl6OFFEZUxwVllFT09hMnpyekFEWThkeHVOd3dNc1Z2SHVtaw?oc=5 | → 대표: 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 |
| esg | ziksir.com | 2028년 ESG 공시 의무화···대한상의 “제도 연착륙 위해 정책적 지원 뒷받침 필요” - 직썰 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBIMUtJcXpnVTNDSWtnNFNGSDRNMW9GVkxRWnhRZzVXazFPNlFLSGlld3Z6Sm5OWWltU2FjV1BLMlBka3pTT05aNS0ySDBvQWhFRWk3UW1mV2hmNTBxbkJ0YmRiemhSendTQTRQRNIBbEFVX3lxTFBIMUtJcXpnVTNDSWtnNFNGSDRNMW9GVkxRWnhRZzVXazFPNlFLSGlld3Z6Sm5OWWltU2FjV1BLMlBka3pTT05aNS0ySDBvQWhFRWk3UW1mV2hmNTBxbkJ0YmRiemhSendTQTRQRA?oc=5 | → 대표: 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 |
| esg | m-i.kr | ESG 공시 의무화 1년 앞으로…경제계 "면책 장치 보완해야" - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBham5EQXRPSWRPT0IybjdKSmZPLS1yb05CVk0wNjdybEdwelZjUFgzSU8xZm1jVEpYYVBQYWVTQlJwUDNUUWhBNGtjcUtBZktDRDNobmJyNXhUQ0NOWmpDWnU3c1E?oc=5 | → 대표: 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 |
| esg | ziksir.com | 2028년 ESG 공시 의무화···대한상의 "제도 연착륙 위해 정책적 지원 ... | https://www.ziksir.com/news/articleView.html?idxno=155212 | → 대표: 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 |
| esg | m-i.kr | ESG 공시 의무화 1년 앞으로…경제계 "면책 장치 보완해야" | https://www.m-i.kr/news/articleView.html?idxno=2025141 | → 대표: 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 |
| esg | pinpointnews.co.kr | 2028년 ESG 공시 의무화…에코아이·에코프로에이치엔 수혜 기대 커지나 | https://www.pinpointnews.co.kr/news/articleView.html?idxno=509562 | → 대표: 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 |
| esg | biz.newdaily.co.kr | 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 | https://biz.newdaily.co.kr/site/data/html/2026/11/30/2026113050069.html | → 대표: 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 |
| esg | econonews.co.kr | 대한상의, 2028년 ESG 공시 의무화 앞두고 기업 대응방안 모색 | http://www.econonews.co.kr/news/articleView.html?idxno=447904 | → 대표: 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 |
| esg | m-i.kr | 정년연장에 ESG 공시·산안법까지…재계, 규제 부담 커진다 | https://www.m-i.kr/news/articleView.html?idxno=2025619 | → 대표: 정년연장에 ESG 공시·산안법까지…재계, 규제 부담 커진다 - 매일일보 |
| esg | tw.tradingview.com | [단독] 국회 예정처 "ESG 공시, 주요국 대비 지체…제조 기업 사각지대" - TradingView | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9RajdIazJ3M2hCWWx6N2RPc2s5aUZLVk9sb0Z5MFRXZHBEMG41Q2VHUHc5MnBiUGx1STAyNGpENDBUS21wcEFPS2FtcVV3RGpyV012R1YyOTFIR01qX1dEZzR1NDZlMEQt?oc=5 | → 대표: 당정 'ESG 공시 의무화' 연내 입법 추진, 국회 심사 재개에 적용 범위·기업 부담 절충 주목 - 비즈니스포스트 |
| esg | seoulfn.com | 회계기준원, KSSB 공시기준 전문가 TF 가동···실무 쟁점 52건 논의 - 서울파이낸스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBycHhoWWZqWWRDeFVnV3k5UHZWYktkOFRyaUdodjBSV21ZRmhPSzZNaXk0b3JrVW5UbmFzaklYNmtTWFlza0ticG9fS2JRNnl0VFNYQndsLTVxZXY2VDZyRWtzeVdtWXdyTGc?oc=5 | → 대표: 회계기준원, KSSB 공시기준 파일럿 테스트…전문가 TF 논의 착수 - 조세플러스 |
| esg | paxetv.com | 상장협, ESG 공시 실무교육 실시…2028년 의무화 대비 지원 - 팍스경제TV | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBWVlJBV0tobXZxeWRCVEctRkpCeVptamdtX3czV2F1UldncUNvMzQwRmg1QnlhbVhXcTdRbjVJVEVhWWVoSzdKbmt5clJCSHIycHVUUHVYRmFuaFMtV3UzMzRDLVMtbUph?oc=5 | → 대표: ESG 공시 의무화 앞두고 기업 실무 점검···상장협, 대응 교육 강화 - 여성경제신문 |
| kifrs | 조세일보 | 감리지적사례-하도급계약: 유상사급 거래 [재무회계] 회계부정 적발과 ... | http://www.joseilbo.com/news/news_read.php?uid=575130&class=18&grp= | → 대표: 감리지적사례-회계기준 관련 [재무회계] 회계부정 적발과 분식회계 중심... |
| kifrs | 조세일보 | 감리지적사례-전환사채 [재무회계] 회계부정 적발과 분식회계 중심으로 | http://www.joseilbo.com/news/news_read.php?uid=576027&class=18&grp= | → 대표: 감리지적사례-매출채권 허위계상 [재무회계] 회계부정 적발과 분식회계... |
| kifrs | ajunews.com | 금감원, 내년 새 회계기준 시행 앞두고 K-IFRS 설명회 개최 | https://www.ajunews.com/view/20261130073816481 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | dailian.co.kr | 실무사례까지…금감원, K-IFRS 제·개정 내용 설명회 개최 | https://www.dailian.co.kr/news/view/1720784/?sc=Naver | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | yna.co.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 | https://www.yna.co.kr/view/AKR20261128054000002?input=1195m | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | view.asiae.co.kr | 금감원, 내달 K-IFRS 제·개정 설명회…선착순 각 350명 | https://view.asiae.co.kr/article/2026112716555610618 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | econovill.com | "내년 회계기준, 어떻게 달라지나"…금감원, 내달 K-IFRS 설명회 | https://www.econovill.com/news/articleView.html?idxno=758832 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 | https://www.newsis.com/view/NISX20261128_0003887122 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | pointdaily.co.kr | 새 'K-IFRS' 도입 대비…금감원, 내달 제·개정 설명회 연다 | https://www.pointdaily.co.kr/news/articleView.html?idxno=327957 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | asiatime.co.kr | 금감원, 내달 회계기준 개정 설명회…실무 대응 지원 | https://www.asiatime.co.kr/article/20261127500383 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | news1.kr | 금감원, 내달 K-IFRS 개정 설명회…기업 회계 실무자 등 대상 | https://www.news1.kr/finance/financial-policy/6369594 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |

## excluded:smb_only (6건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 일간NTN | "소상공인 지원 위해 '세액공제 축소 정책' 국회가 원상회복 해야" | https://www.intn.co.kr/news/articleView.html?idxno=3000613 |  |
| tax | tfmedia.co.kr | 세무사회 “소상공인 핵심 세액공제 유지·원상회복돼야” | https://www.tfmedia.co.kr/news/article.html?no=209334 |  |
| tax | 조세일보 | 세무사회 "소상공인 신용카드 매출 세액공제 유지…전자신고 세액공제... | http://www.joseilbo.com/news/news_read.php?uid=580716&class=10&grp= |  |
| tax | gnmaeil.com | 부가세 간이과세 2억원으로 상향 추진 | http://www.gnmaeil.com/news/articleView.html?idxno=598793 |  |
| tax | yangsanilbo.com | 윤영석, 부가세 간이과세 기준 2억원 상향 추진 | http://www.yangsanilbo.com/news/articleView.html?idxno=128709 |  |
| tax | imaeil.com | 부동산 중개수수료 요율표는 상한…부가세 10%, 간이과세 중개업소는 4... | https://www.imaeil.com/page/view/2026101018554473359 |  |

## excluded:standard_setter_governance (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 한국회계기준원 | 2026년 제9회 지속가능성기준위원회(IFRS 재단 정관 개정 공개초안에 대한 검토의견) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1133 |  |

## collect:event_announcement (39건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융감독원 | 합병 등 기업조직개편의 공정성을 제고하기 위한 「자본시장법 시행령」 개정안 국무회의 의결(12.1) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250125&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 제5차 소비자위험대응협의회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250077&menuNo=200218 |  |
|  | 금융감독원 | 금융에 이야기와 상상을 더하다 제21회 금융공모전 시상식 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250034&menuNo=200218 |  |
|  | 금융감독원 | 불법사금융 근절 및 피해예방, 지원 협력체계 구축을 위한 금융감독원-부산광역시-부산경찰청간 업무협약 체결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249960&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원은 제8기 옴부즈만을 신규로 위촉하였습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249917&menuNo=200218 |  |
|  | 금융감독원 | 회계부정, 안심하고 신고하세요. 국민권익위원회-금융감독원, 신고자 보호 강화를 위한 업무협약 체결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249890&menuNo=200218 |  |
|  | 금융감독원 | 금융소비자 중심의 금융감독 실현을 위한 제5차 금융소비자보호자문위원회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249855&menuNo=200218 |  |
|  | 금융감독원 | 제1회 퇴직연금 장기투자 캠페인 출범식 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249713&menuNo=200218 |  |
|  | 금융감독원 | 자동 가입되는 시민안전보험, 보험금 청구까지 꼭 챙기세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249656&menuNo=200218 |  |
|  | 금융감독원 | 2026년 제49회 보험계리사 및 손해사정사 최종 합격자 발표 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=229239&menuNo=200218 |  |
|  | 금융감독원 | 의료기관 부당청구 방지 및 보험사기 근절을 위한금융감독원-건강보험심사평가원 간 업무협약 체결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228833&menuNo=200218 |  |
|  | 금융감독원 | 금융위원회, 제5차 금융업권 생산적 금융협의체 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228598&menuNo=200218 |  |
|  | 금융감독원 | 금감원, 보험회사 성과평가 관행 개선 워크숍 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227573&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 제4차 소비자위험대응협의회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226953&menuNo=200218 |  |
|  | 금융감독원 | 보다 다양한 금융회사들이 AI 보안위협에 철저히 대비할 수 있도록 제2차 망분리 규제 긴급 완화 조치를 추진합니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226501&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 이화여대와 공동으로 Future Climate Finance in the era of Green Transition 국제 컨퍼런스 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226303&menuNo=200218 |  |
|  | 금융위원회 | 합병 등 기업조직개편의 공정성을 제고하기 위한  「자본시장법 시행령」 개정안 국무회의 의결(12.1). 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88283?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 정책브리핑(금융위원회) | 합병 등 기업조직개편의 공정성을 제고하기 위한  「자본시장법 시행령」 개정안 국무회의 의결(12.1) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791724&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
| esg | news1.kr | "ESG 공시 정교화"…KCC, 지속가능성보고서 12년 연속 수상 - 뉴스1 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE1hcjlQcXhLWjFRZmhhajFIMTFHaG5tUW9rRzNNdDVyUjdYMTNCRTNjdExIVl8zeGp0bjZQcUo4S2N1clJvc0dNU0gzWTFCRUQ1MHdlRXV4bktiWUFk?oc=5 |  |
| esg | cnbnews.com | 한국산업단지공단, '글로벌 탄소 규제 지속가능성 공시 컨퍼런스' 개최 | https://www.cnbnews.com/news/articleView.html?idxno=1025994 |  |
| esg | asiatoday.co.kr | [포토]ESG 공시 대응 컨퍼런스에서 개회사하는 조영준 원장 | https://www.asiatoday.co.kr/kn/view.php?key=20261130010011623 |  |
| esg | asiatoday.co.kr | [포토]대한상의, 글로벌 탄소규제·ESG 공시 대응 컨퍼런스 개최 | https://www.asiatoday.co.kr/kn/view.php?key=20261130010011621 |  |
| esg | smartbizn.com | 한샘, ESG 공시 기준 선제 반영···지속가능성보고서상 2년 연속 수상 | https://www.smartbizn.com/news/articleView.html?idxno=160624 |  |
| esg | thefirstmedia.net | 한샘, 지속가능성보고서상 2년 연속 수상…글로벌 ESG 공시 기준 반영 | http://www.thefirstmedia.net/news/articleView.html?idxno=214622 |  |
| esg | ziksir.com | KB증권, ESG 공시 경쟁력 인정…지속가능성보고서상 2년 연속 수상 | https://www.ziksir.com/news/articleView.html?idxno=154641 |  |
| esg | newsis.com | KB증권, '지속가능성보고서상' 2년 연속 수상…"ESG 공시 우수성 입증" | https://www.newsis.com/view/NISX20261125_0003882475 |  |
| esg | sateconomy.co.kr | KB증권, 지속가능성보고서상 2년 연속 수상…투자자 중심 ESG 공시 강화 | https://sateconomy.co.kr/news/view/1065573636733530 |  |
| esg | newslock.co.kr | 한샘, 지속가능성보고서상 2년 연속 수상…ESG 공시 기준 반영 | http://www.newslock.co.kr/news/articleView.html?idxno=140912 |  |
| esg | viva100.com | KB증권, 지속가능성보고서상 2년 연속 수상…ESG 공시 역량 인정 | https://www.viva100.com/article/20261125500542 |  |
| esg | ilyoseoul.co.kr | KB증권, '지속가능성보고서상' 금융부문 수상… KSSB 반영해 ESG 공시 체... | https://www.ilyoseoul.co.kr/news/articleView.html?idxno=525532 |  |
| esg | news1.kr | 한샘, ESG 공시 투명성 인정…KRCA 2년 연속 수상 | https://www.news1.kr/industry/general-industry/6365297 |  |
| esg | joongangenews.com | KB증권, KSSB 기준 반영한 ESG 보고서로 2년 연속 수상 | https://www.joongangenews.com/news/articleView.html?idxno=566386 |  |
| esg | kpenews.com | KB증권, ESG 공시 신뢰성 높인다..지속가능성보고서상 2년 연속 수상 | https://kpenews.com/View.aspx?No=4328140 |  |
| esg | thepublic.kr | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 강화 | https://www.thepublic.kr/news/articleView.html?idxno=328481 |  |
| esg | news1.kr | "ESG 공시 정교화"…KCC, 지속가능성보고서 12년 연속 수상 | https://www.news1.kr/industry/sb-founded/6366089 |  |
| esg | thefirstmedia.net | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 고도화 | http://www.thefirstmedia.net/news/articleView.html?idxno=214593 |  |
| esg | the-pr.co.kr | KCC, 지속가능경영 12년 내공…보고서상 연속 수상 | https://www.the-pr.co.kr/news/articleView.html?idxno=63488 |  |
| esg | bizwnews.com | KCC, '12년 연속 우수보고서상' 수상…"지속가능경영 경쟁력 입증" | http://www.bizwnews.com/news/articleView.html?idxno=153071 |  |
| esg | yna.co.kr | 글로벌 탄소 규제 및 지속가능성 공시 대응 컨퍼런스 | https://www.yna.co.kr/view/PYH20261130161100013?input=1196m |  |

## collect:incident (4건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | digitaltoday.co.kr | 휴림로봇, 회계처리기준 위반 항소심 무죄 판결에 검찰 상고장 제출 - 디지털투데이 | https://news.google.com/rss/articles/CBMie0FVX3lxTFBUQnU5NXltRk1KMEFvVGxsdVd0blR3ZWRuRnlKZTB1STVoeFJ3aGhUSGhnMTI5R2JYZjVWVC1oUkxnZF9XdDEwTVE3Q0c0Y0lYNVR6R0ZaTkF4anc2OWFRWER0WG5lTUNocFZrYVRSdVZWb0F0ckhyRnk0dw?oc=5 |  |
| kifrs | nbnbiz.co.kr | 삼성·SK하이닉스 LTA, 재무제표 '물음표'…구속력 논란 - nbn 시사경제 | https://news.google.com/rss/articles/CBMiakFVX3lxTE0yOGVRb3FjX2VDRWhialZLWFJjU0txZWpmUVFsSFpIOW9XM3d1b2JQRU1tSWI1Q2tMU00zNFd1RVlMTVFlUU55V2ltX3cyNTJmRXJ1WjBNNzIwbVdLbEZ2WHJQUk5GN05ialE?oc=5 |  |
| kifrs | datatooza.com | 휴림로봇, 회계처리기준 위반 혐의 무죄 판결에 검찰 상고 - 데이터투자 | https://news.google.com/rss/articles/CBMickFVX3lxTE4yUHlxbGp3NE5PTXdLLXlqZzJNLUJzVWMzOU1aeE04b0U1TlZqbGU0RUhGVGlFM0xWVXVpYmMtcDRDbVh2VzhpM04wRmFzOUhtTWpadTJBdGxVNmZaV1NYRnpFamRSNUJmYkozZ2FWTi13UQ?oc=5 |  |
| kifrs | ynenews.kr | 죽도시장 수산 상인회 생선부산물 판매수익 횡령 의혹… 경찰 수사로 밝힌다 - 영남경제 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE13WklDSzhsTUREMW0tTV9VaUxLdzVfdF9kNFVQaXp3dkpUU2NRSFprUXF0LUgwd1lNdXNMMnJLV3kxZGZmYWVRY2c5U1k2ek9TbUpYZFBiU3IyQS1TRS1PTzNkV1loYXM?oc=5 |  |

## collect:law_name_mismatch (7건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 법제처 | 지방교부세법 (검색어 '지방세법') |  |  |
| tax | 법제처 | 지방교부세법 시행령 (검색어 '지방세법') |  |  |
| tax | 법제처 | 지방교부세법 시행규칙 (검색어 '지방세법') |  |  |
| tax | 법제처 | 지방세특례제한법 시행령 (검색어 '지방세특례제한법') |  |  |
| tax | 법제처 | 지방세특례제한법 시행규칙 (검색어 '지방세특례제한법') |  |  |
| tax | 국민참여입법센터 | 지방세특례제한법 시행령 일부개정령안 입법예고 | https://opinion.lawmaking.go.kr/gcom/ogLmPp/89360 |  |
| tax | 국민참여입법센터 | 지방세특례제한법 시행규칙 일부개정령안 입법예고 | https://opinion.lawmaking.go.kr/gcom/ogLmPp/89358 |  |

## collect:no_category (292건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융감독원 | AI와 금융이 서로의 성장동력이 되는 선순환 구조를 만들어 나가겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250179&menuNo=200218 |  |
|  | 금융감독원 | 커버드콜 ETF 관련 투자자 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250116&menuNo=200218 |  |
|  | 금융감독원 | 몰라서 못 찾은 퇴직연금, 아직 1,710억원 남아 있습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250114&menuNo=200218 |  |
|  | 금융감독원 | 26.10월중 기업의 직접금융 조달실적 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250110&menuNo=200218 |  |
|  | 금융감독원 | 개정 전자금융거래법 시행(12.17.)에 맞춰전자금융업 대주주 변경허가, 등록 매뉴얼을 제정하였습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250103&menuNo=200218 |  |
|  | 금융감독원 | 보험 광고에 대한 금융소비자보호법 위반 제재 조치 및 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250092&menuNo=200218 |  |
|  | 금융감독원 | 우체국 소포상자로 민생금융범죄 피해 예방 알린다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250091&menuNo=200218 |  |
|  | 금융감독원 | 26.12월부터 고난도 ELS 낙인근접 알림 등 투자자 정보제공이 대폭 강화됩니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250090&menuNo=200218 |  |
|  | 금융감독원 | 전세 계약이 조기 종료되었다면 보험료도 환급받으세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250089&menuNo=200218 |  |
|  | 금융감독원 | 「금융권 시장안정 긴급 점검회의」 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250086&menuNo=200218 |  |
|  | 금융감독원 | 26.9월말 국내은행 BIS기준 자본비율 현황(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250081&menuNo=200218 |  |
|  | 금융감독원 | 금융투자상품을 처음 만드는 단계부터 금융소비자가 더욱 충실히 보호되도록 하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250078&menuNo=200218 |  |
|  | 금융감독원 | 2026년도 금융회사 지역재투자 평가결과 발표 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250066&menuNo=200218 |  |
|  | 금융감독원 | 금융시장 동향 및 증시안정조치 진행상황 점검 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250058&menuNo=200218 |  |
|  | 금융감독원 | 금융회사 검사, 제재, 인허가 전반의 공공성과 투명성을 제고합니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250056&menuNo=200218 |  |
|  | 금융감독원 | 2026년 1~3분기 국내은행 영업실적(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250053&menuNo=200218 |  |
|  | 금융감독원 | 26.9월말 보험회사 대출채권 현황 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250054&menuNo=200218 |  |
|  | 금융감독원 | 다음 미션만 성공하면 수익금이 2배 나만 아는 '꿀알바'가 아닌 '팀미션사기' 입니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250035&menuNo=200218 |  |
|  | 금융감독원 | 26년 부적격 유사투자자문업자 직권말소 처리 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250033&menuNo=200218 |  |
|  | 금융감독원 | 이용은 편리하게, 보호는 두텁게 선불전자지급수단을 개선하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250032&menuNo=200218 |  |
|  | 금융감독원 | 보험 판매수수료의 과도한 경쟁을 억제하여 소비자의 보험료 부담을 낮추겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250030&menuNo=200218 |  |
|  | 금융감독원 | 포용금융 활성화를 위한 기획형 샌드박스 사업자 모집 개시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250029&menuNo=200218 |  |
|  | 금융감독원 | 건전성 규제 금융 공급 연체채권 관리체계를 종합적으로 정비해 일회성이 아닌 지속가능한 포용금융을 실현하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250028&menuNo=200218 |  |
|  | 금융감독원 | 26.9말 국내은행 부실채권 현황(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250026&menuNo=200218 |  |
|  | 금융감독원 | 언론사 기자 등의 부정거래행위 등 불공정거래 행위에 대한 조치 의결(2건) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250022&menuNo=200218 |  |
|  | 금융감독원 | AI 금융사기 대응역량 강화를 위한 2026 세계투자자주간 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250018&menuNo=200218 |  |
|  | 금융감독원 | 금융시장 위기 대비체계를 한층 더 강화하였습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250017&menuNo=200218 |  |
|  | 금융감독원 | 금융회사가 기업의 저탄소 전환에 필요한 자금을 지원할 수 있도록 실무기준을 마련하였습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250016&menuNo=200218 |  |
|  | 금융감독원 | 환매중단펀드를 보유한 퇴직연금 계좌도 실물이전이 가능해집니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250013&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 모험자본 활성화 추진 성과 및 향후 계획 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250012&menuNo=200218 |  |
|  | 금융감독원 | 2026년 1~9월 보험회사 경영실적(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250011&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 건전한 시장질서 확립 및 투자자 보호를 위한 증권사 랩어카운트 담당 임원 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249967&menuNo=200218 |  |
|  | 금융감독원 | 「디지털자산업의 혁신과 이용자 보호에 관한 법률」 제정안 입법 추진 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249968&menuNo=200218 |  |
|  | 금융감독원 | 불법공매도 합동점검TF 운영 개시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249965&menuNo=200218 |  |
|  | 금융감독원 | 보험업법 시행령, 금융기관검사및제재에관한규정 개정안 입법예고(’26.11.25.~’27.1.4.) 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249964&menuNo=200218 |  |
|  | 금융감독원 | 부산 해양금융 경쟁력 강화를 위한 2026 부산 해양금융위크 및 해양금융컨벤션 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249959&menuNo=200218 |  |
|  | 금융감독원 | 개정 특금법에 따른 기존 가상자산사업자 신고접수 결과 및 향후 심사절차 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249958&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사,감리결과 조치 - 제20차 금융위원회('26.11.23.) 조치 의결 - | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249953&menuNo=200218 |  |
|  | 금융감독원 | 주요국 증시 변동성 확대에 따른 단계별 시장안정조치 시행 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249949&menuNo=200218 |  |
|  | 금융감독원 | 불법 사채 무력화 속도전, 무효 확인에 AI 투입 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249944&menuNo=200218 |  |
|  | 금융감독원 | 카카오페이,토스,네이버페이에서도 '주민등록증 진위확인' 가능... 전자금융거래 안전성 강화 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249945&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 가상자산사업자 대상 침해사고 대응 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249933&menuNo=200218 |  |
|  | 금융감독원 | 2026년 10월 외국인 증권투자 동향 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249931&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 퇴직연금 사업자 임원 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249922&menuNo=200218 |  |
|  | 금융감독원 | 깜빡 잊고 지나가버린 지난 3년간 실손보험금, ‘실손24’를 통해 한방에 청구하고 받을 수 있습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249919&menuNo=200218 |  |
|  | 금융감독원 | 저축성보험, 만기 후에도 최대 3년까지 연금으로 전환할 수 있습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249916&menuNo=200218 |  |
|  | 금융감독원 | 금융소비자보호처장, 인천대학교 방문 교육 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249914&menuNo=200218 |  |
|  | 금융감독원 | 26.6월말 기준 금융회사 해외 부동산 대체투자 현황 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249913&menuNo=200218 |  |
|  | 금융감독원 | 전동킥보드로 사고 내고 음주운전 차량 표적 사고 유발까지... 자동차 보험사기, 이렇게 예방하세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249905&menuNo=200218 |  |
|  | 금융감독원 | 자산운용사 침해사고 대응 관련 릴레이간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249903&menuNo=200218 |  |
|  | 금융감독원 | 26.9월말 국내은행의 원화대출 연체율 현황(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249902&menuNo=200218 |  |
|  | 금융감독원 | 全금융권이 상시적으로 철저하게 보안 관리에 임하도록 IT자산 식별, 관리를 의무화하고 취약점 점검, 평가 제도를 내실화하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249899&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 금융권 침해사고 관련 대부업권 설명회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249888&menuNo=200218 |  |
|  | 금융감독원 | 전금업자, 온투업자 침해사고 대응 관련 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249883&menuNo=200218 |  |
|  | 금융감독원 | 2026년 상반기 전자금융업 영업실적 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249882&menuNo=200218 |  |
|  | 금융감독원 | 흔들리지 않는 노후 준비의 기본 원칙 퇴직연금 가이드북을 적극 활용하세요! | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249868&menuNo=200218 |  |
|  | 금융감독원 | 랩 어카운트 관련 주요 분쟁사례 및 투자자 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249867&menuNo=200218 |  |
|  | 금융감독원 | 정부는 최근 발생한 금융보안원의 침해사고와 관련하여 철저한 원인조사 및 재발방지 대책 마련을 지시하였습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249862&menuNo=200218 |  |
|  | 금융감독원 | 금년 세무사시험 수석합격자(한OO씨)의 CPA시험 부정행위 언급과 관련하여 안내드립니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249859&menuNo=200218 |  |
|  | 금융감독원 | 불법사금융 원스톱 지원, 이제 센터 방문 없이도 신청 가능합니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249857&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 2026 세계투자자주간 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249856&menuNo=200218 |  |
|  | 금융감독원 | 신뢰받는 자본시장, 현장에서 묻고 답을 찾다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249834&menuNo=200218 |  |
|  | 금융감독원 | 26년도 상반기 기술금융 테크평가 및 품질심사평가 결과 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249830&menuNo=200218 |  |
|  | 금융감독원 | 가상자산사업자에 대한 최고 수준의 보안 강화 조치를 통해 이용자의 자산과 정보를 철저히 지켜나가겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249825&menuNo=200218 |  |
|  | 금융감독원 | 증권사 발행어음, IMA 부문 C-level 임원 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249824&menuNo=200218 |  |
|  | 금융감독원 | 인터넷, SNS상 코스닥 추가대책에 대한 허위정보 관련 투자자 유의사항 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249822&menuNo=200218 |  |
|  | 금융감독원 | 누가 내 신분증과 위임장을 들고 주민센터에 왔다고요 100% 보이스피싱 사기입니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249820&menuNo=200218 |  |
|  | 금융감독원 | 미공개 무상증자정보를 이용한 내부자등에 대한 중대범죄수사청 고발,통보 조치의결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249817&menuNo=200218 |  |
|  | 금융감독원 | 금융회사 지배구조의 공정성과 투명성을 제고합니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249815&menuNo=200218 |  |
|  | 금융감독원 | 26.6월말 금융복합기업집단 자본적정성 비율 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249814&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사,감리결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249812&menuNo=200218 |  |
|  | 금융감독원 | 건설노동자, 플랫폼노동자와 프리랜서에 대한 포용금융으로 금융이용 문턱 낮아진다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249806&menuNo=200218 |  |
|  | 금융감독원 | 2026년 10월 가계대출 동향(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249804&menuNo=200218 |  |
|  | 금융감독원 | 증권사의 '주식정보 제공서비스' 이용시 숨어있는 이용료를 미리 확인하고 이용하세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249801&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 부동산신탁사 임원 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249795&menuNo=200218 |  |
|  | 금융감독원 | 이찬진 금융감독원장, 회계법인CEO 및 전문가 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249790&menuNo=200218 |  |
|  | 금융감독원 | 보이스피싱 피해로 멈춘 일상, 금융권이 '다시, 일상으로' 이어드립니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249776&menuNo=200218 |  |
|  | 금융감독원 | 상장사 대상 '2026년도 찾아가는 불공정거래 예방교육' 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249775&menuNo=200218 |  |
|  | 금융감독원 | 증시 변동성 완화를 위한 신용공여 담보비율 유지의무 면제조치 시행 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249770&menuNo=200218 |  |
|  | 금융감독원 | 군장병 대상 금융교육강사 양성 연수를 실시합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249769&menuNo=200218 |  |
|  | 금융감독원 | 정부와 퇴직연금사업자가 함께 안정성과 수익성을 갖춘 퇴직연금 생태계를 만들어 나가겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249765&menuNo=200218 |  |
|  | 금융감독원 | 국내외 주식시장 변동성 확대로 단계별 대응조치 가동 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249759&menuNo=200218 |  |
|  | 금융감독원 | 금융권은 개인정보 유출 사고에 따른 보이스피싱 예방에 총력 대응하고 있습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249758&menuNo=200218 |  |
|  | 금융감독원 | 포용금융, 이제 차주의 체감성과도 살펴보겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249746&menuNo=200218 |  |
|  | 금융감독원 | AI시대, 거세지는 침해위협에 맞서 全 금융권이 튼튼한 보안체계로 무장하도록 혁신적인 정책과제를 적극 추진하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249742&menuNo=200218 |  |
|  | 금융감독원 | 홍콩 H지수 ELS 관련 은행, 증권사 검사 결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249736&menuNo=200218 |  |
|  | 금융감독원 | 계리가정보고서 도입 등 보험업감독규정 개정안 금융위원회 의결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249734&menuNo=200218 |  |
|  | 금융감독원 | 베트남, 인도네시아 보험감독당국 초청 세미나 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249719&menuNo=200218 |  |
|  | 금융감독원 | 금감원장, 임원회의(11.3.) 당부사항 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249709&menuNo=200218 |  |
|  | 금융감독원 | 코너스톤투자자 제도 등 도입 관련 자본시장법 시행령 개정안 국무회의 의결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249707&menuNo=200218 |  |
|  | 금융감독원 | 글로벌 해킹 위협에 대비한 국내 가상자산사업자의 사고대응력 제고를 위해 긴밀하고 신속하게 대응해 나가겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249686&menuNo=200218 |  |
|  | 금융감독원 | 생산적 금융의 온기를 지방과 중소기업까지 이어갑니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249682&menuNo=200218 |  |
|  | 금융감독원 | 사회초년생 청년 운전자가 자동차보험 할인혜택을 쉽게 받을 수 있도록 가입 절차를 개선합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=249670&menuNo=200218 |  |
|  | 금융감독원 | 2026년 9월 외국인 증권투자 동향 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=248185&menuNo=200218 |  |
|  | 금융감독원 | 보험회사 계리담당 부서장 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=247849&menuNo=200218 |  |
|  | 금융감독원 | "금융회사의 부실 확산에 신속, 선제적으로 대응하여 금융시장의 안정 및 소비자 보호를 위한 「금융회사 신속정리제도」 도입을 추진합니다." | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=247688&menuNo=200218 |  |
|  | 금융감독원 | 보험사기 연루 보험업종사자에 대한 등록취소, 업무정지 등 제재 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=247619&menuNo=200218 |  |
|  | 금융감독원 | 퇴직연금 기능강화를 위한 노사정 합의로 노동자의 든든한 노후소득 보장체계 구축 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=247600&menuNo=200218 |  |
|  | 금융감독원 | 26년 3분기 등록 ABS 발행 실적 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=247561&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사, 감리결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=247035&menuNo=200218 |  |
|  | 금융감독원 | 미공개중요정보를 이용한 내부자등에 대한 중대범죄수사청 고발, 통보 등 조치(2건) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=247026&menuNo=200218 |  |
|  | 금융감독원 | 빗썸 등 주요 가상자산사업자들에 대한 해킹사고에 대해 긴밀하고 신속하게 대응하고 있습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=246843&menuNo=200218 |  |
|  | 금융감독원 | 포용금융이 금융권에 뿌리내리도록 평가체계를 도입하고, 공공부문이 앞장서서 부실채권 관리체계를 개편하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=246792&menuNo=200218 |  |
|  | 금융감독원 | 금융회사 민원, 분쟁업무 모범관행 설명회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=246791&menuNo=200218 |  |
|  | 금융감독원 | 건전한 경쟁질서 확립 및 투자자 피해 예방을 위해 증권업계 이벤트 실시 기준을 대폭 강화합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=246528&menuNo=200218 |  |
|  | 금융감독원 | 이찬진 금융감독원장, 은행지주 이사회 의장 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=246237&menuNo=200218 |  |
|  | 금융감독원 | 일본계 자본의 JYP 주식 공개매수 보도 관련 투자자 유의사항 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=245702&menuNo=200218 |  |
|  | 금융감독원 | 투자한도 100%는 상품의 원리금 보장성 표시가 아닙니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=245254&menuNo=200218 |  |
|  | 금융감독원 | 증권업계 신용융자 자율관리 강화를 위한 증권사 CRO 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=244991&menuNo=200218 |  |
|  | 금융감독원 | 26.9월중 기업의 직접금융 조달실적 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=244915&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원이 발급한 무효확인서를 토대로 최초 형사 무죄 판결이 확정되었습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=244231&menuNo=200218 |  |
|  | 금융감독원 | 간호조무사 대상 보험사기 예방교육 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243965&menuNo=200218 |  |
|  | 금융감독원 | 고수익 아르바이트와 통장매매의 유혹! 나도 모르게 금융사기 범죄자가 될 수 있습니다! | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243940&menuNo=200218 |  |
|  | 금융감독원 | 민, 관 합동으로 「지표금리 개편방안(3.30일)」을 차질 없이 추진하고 있습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243717&menuNo=200218 |  |
|  | 금융감독원 | 꼬리 자르기 사채 조직, 몸통까지 쫓는다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243716&menuNo=200218 |  |
|  | 금융감독원 | 여신전문금융업감독규정 개정안 규정변경예고(‘26.10.23.~12.2.) 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243352&menuNo=200218 |  |
|  | 금융감독원 | 26.8월말 국내은행의 원화대출 연체율 현황(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243351&menuNo=200218 |  |
|  | 금융감독원 | 유명 가상자산거래소의 블록체인 네트워크를 사칭한 가짜 체인 사기에 주의하세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243282&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사,감리결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243274&menuNo=200218 |  |
|  | 금융감독원 | 보증금 기반 비대면 신용카드 발급 서비스 등 혁신금융서비스 4건 신규 지정 의결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243112&menuNo=200218 |  |
|  | 금융감독원 | 신용정보법 과징금 부과의 예측 가능성을 한층 높였습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243111&menuNo=200218 |  |
|  | 금융감독원 | 군 장병의 경제관 확립과 금융역량 향상을 위해 국방(부)과 금융(위)이 손을 맞잡다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243107&menuNo=200218 |  |
|  | 금융감독원 | 안정적인 노후생활을 위한 소비자 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=243106&menuNo=200218 |  |
|  | 금융감독원 | 2027 사업연도 주기적 지정 등 감사인 지정결과 사전통지 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=242077&menuNo=200218 |  |
|  | 금융감독원 | 한국, IOSCO(국제증권감독기구) 주관 글로벌 투자자보호 AI 프로그램 개발 경진대회 본선 입상 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=242050&menuNo=200218 |  |
|  | 금융감독원 | ‘무기한 선물’ 이용자 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=241777&menuNo=200218 |  |
|  | 금융감독원 | 「유관기관 증시상황 긴급 점검회의」 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=241719&menuNo=200218 |  |
|  | 금융감독원 | 2026년 9월 가계대출 동향(잠정) 및 「가계부채 점검회의」 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=241690&menuNo=200218 |  |
|  | 금융감독원 | 잠든 선불충전금, 잊지 말고 사용하세요. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=241689&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사, 감리결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=241512&menuNo=200218 |  |
|  | 금융감독원 | 금융권 침해사고 재발방지를 위해 금융보안 관리체계를 전면 강화하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=241503&menuNo=200218 |  |
|  | 금융감독원 | 증권사의 영업점 개설 계좌와 관련한 매매수수료 차등 부과 관행을 바로 잡겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=241493&menuNo=200218 |  |
|  | 금융감독원 | 금감원, 중소금융업권과 함께 준법제보 활성화 방안을 마련하여 시행합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=241492&menuNo=200218 |  |
|  | 금융감독원 | 바젤은행감독위원회의 단순기본자본비율 규제이행평가(RCAP) 결과 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=241461&menuNo=200218 |  |
|  | 금융감독원 | 부동산 프로젝트 금융(PF) 상황 점검회의 겸 주택공급 촉진을 위한 금융지원 대책 점검회의 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=240529&menuNo=200218 |  |
|  | 금융감독원 | 투자자들이 공시정보를 손쉽게 분석, 활용할 수 있도록 Open DART 개선 및 XBRL 택사노미 정비를 추진합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=240528&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, PEF 운용사에 대한 내부통제 점검 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=239804&menuNo=200218 |  |
|  | 금융감독원 | 금융권의 소멸시효 연장 관행을 개선하기 위해 조건부 대손인정제도가 시행됩니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=239722&menuNo=200218 |  |
|  | 금융감독원 | 금융분쟁조정위원회, 예금부당해지에 따른 금융회사에 대한 책임 인정 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=238317&menuNo=200218 |  |
|  | 금융감독원 | 2026년 상반기 금융지주회사 경영실적 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=238310&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사,감리결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=238152&menuNo=200218 |  |
|  | 금융감독원 | "개인간 중고거래 신용카드 안전결제 서비스" 등 혁신금융서비스 24건 신규 지정 의결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=238150&menuNo=200218 |  |
|  | 금융감독원 | 투자자 중심 내부감사기능 강화를 위한 증권사 감사 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=238097&menuNo=200218 |  |
|  | 금융감독원 | 최근 금융권 개인정보 유출사고에 따른 보이스피싱, 스미싱 등 피해에 주의하세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=237928&menuNo=200218 |  |
|  | 금융감독원 | 취업준비생의 자산관리 역량 향상과 금융사기 피해 예방을 위한 2026년 청년 금융특강을 실시합니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=237663&menuNo=200218 |  |
|  | 금융감독원 | 전환하고 싶어요 한 마디면 보험료가 할인됩니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=237413&menuNo=200218 |  |
|  | 금융감독원 | 全금융권이 비상한 경각심을 갖고 침해위협에 대응해 나가겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=236976&menuNo=200218 |  |
|  | 금융감독원 | 최근 발생하는 금융권 침해위협에 면밀히 대응해 나가겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=234804&menuNo=200218 |  |
|  | 금융감독원 | 불법사금융 근절을 위한 4대 추가 제도 개선 추진 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=234367&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 신설 사모운용사 CEO 대상 설명회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=234345&menuNo=200218 |  |
|  | 금융감독원 | 노인의 날을 맞아 금감원-금융권 공동 고령층 집중 금융교육을 실시합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=234294&menuNo=200218 |  |
|  | 금융감독원 | 2026년 상반기 파생결합증권, 사채 발행, 운용 현황 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=234293&menuNo=200218 |  |
|  | 금융감독원 | 26년 상반기 가상자산사업자 실태조사 결과 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=233627&menuNo=200218 |  |
|  | 금융감독원 | 대형 IB의 모험자본 공급 현황을 점검하고 리서치보고서의 독립성, 신뢰성 제고 및 중소형주 커버리지 확대 방안을 마련하였습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=233557&menuNo=200218 |  |
|  | 금융감독원 | 보험상품 방송광고 건전화를 위한 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=233554&menuNo=200218 |  |
|  | 금융감독원 | 금융시장 상황점검회의 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=233555&menuNo=200218 |  |
|  | 금융감독원 | 법인 대표이사의 시세조종행위 등 불공정거래 행위에 대한 적발 조치(3건) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=232881&menuNo=200218 |  |
|  | 금융감독원 | 범 금융권, 유관기관과 함께 「사회진출前 금융소양교육」을 전면 실시합니다! | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=232662&menuNo=200218 |  |
|  | 금융감독원 | 주요 민원사례로 알아보는 금융채권추심 관련 소비자 유의사항 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=232661&menuNo=200218 |  |
|  | 금융감독원 | 의료계,플랫폼 협력으로 “실손24” 연계율 제고 나선다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=232597&menuNo=200218 |  |
|  | 금융감독원 | 26.8월중 기업의 직접금융 조달실적 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=232572&menuNo=200218 |  |
|  | 금융감독원 | 이찬진 금융감독원장, 증권회사 CEO 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=232288&menuNo=200218 |  |
|  | 금융감독원 | 취약계층 보호 및 금융소비자 편의 제고를 위해 은행권 최저생계비 조회용 계좌통합조회서비스를 시행합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=232271&menuNo=200218 |  |
|  | 금융감독원 | 합동대응단은 명문대 경영동아리 출신 정보카르텔을 적발하여 압수수색을 실시하고 혐의자 재산을 동결하였습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=232253&menuNo=200218 |  |
|  | 금융감독원 | 2026년 상반기 금융민원 접수 및 처리 동향 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=232216&menuNo=200218 |  |
|  | 금융감독원 | 2026년 상반기 보험사기 적발현황 및 대응방안 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=231823&menuNo=200218 |  |
|  | 금융감독원 | 휴면자산 환급실적 등을 공개하고 금융회사의 휴면자산 관리체계를 강화합니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=231822&menuNo=200218 |  |
|  | 금융감독원 | 금융소비자 보호에 관한 감독규정 개정안 규정변경예고 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=231802&menuNo=200218 |  |
|  | 금융감독원 | 이찬진 금융감독원장, 여명학교 북향민 청소년 대상 특강 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=231785&menuNo=200218 |  |
|  | 금융감독원 | 가상자산시장 불공정거래 혐의자 수사기관 고발,통보 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230579&menuNo=200218 |  |
|  | 금융감독원 | 기업의 가치를 보다 정확히 보여주기 위해 기업의 토지 공시지가가 주석에 공시됩니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230578&menuNo=200218 |  |
|  | 금융감독원 | 메리츠증권(주)에 대한 종합금융투자사업자 지정 및 단기금융업 인가 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230566&menuNo=200218 |  |
|  | 금융감독원 | 신라자산운용(주) 및 제니스투자자문(주)에 대한 금융투자업 인가(등록) 취소 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230565&menuNo=200218 |  |
|  | 금융감독원 | 이찬진 금융감독원장, 은행지주회장 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230549&menuNo=200218 |  |
|  | 금융감독원 | 해외 카드결제 취소시 환율 하락으로 발생하는 소비자 환차손 보상을 한층 강화합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230357&menuNo=200218 |  |
|  | 금융감독원 | 최근 국제분쟁 등으로 변동성, 괴리율이 증가하는 원자재 ETP(ETN, ETF) 투자 시 유의하세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230356&menuNo=200218 |  |
|  | 금융감독원 | 온라인투자연계금융업의 포용금융 역할 강화와 신뢰 회복을 지원하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230317&menuNo=200218 |  |
|  | 금융감독원 | '26.7월말 국내은행의 원화대출 연체율 현황[잠정] | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230298&menuNo=200218 |  |
|  | 금융감독원 | 풍성해야 할 한가위, ‘가짜 투자’에 눈물 흘리지 않으려면 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230052&menuNo=200218 |  |
|  | 금융감독원 | 무료 강연, 박람회에서 보험 가입 시 소비자 유의사항 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230051&menuNo=200218 |  |
|  | 금융감독원 | 투자자 중심 내부통제 강화를 위한 증권사 준법감시인 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230042&menuNo=200218 |  |
|  | 금융감독원 | 주요 민원사례로 알아보는 은행 이용시 소비자 유의사항 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=230013&menuNo=200218 |  |
|  | 금융감독원 | 추석 명절 전후 보이스피싱 피해에 주의하세요! | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=229732&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 금융권과 함께하는 추석맞이 전통시장 나눔 활동 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=229241&menuNo=200218 |  |
|  | 금융감독원 | 2026년 8월 외국인 증권투자 동향 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=229235&menuNo=200218 |  |
|  | 금융감독원 | 금융소비자보호 성과 대국민 보고대회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=229095&menuNo=200218 |  |
|  | 금융감독원 | 금감원, 금융상황 점검회의 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=229066&menuNo=200218 |  |
|  | 금융감독원 | 부실사업장 정상화를 통한 신속한 주택공급 권대영 금융위 부위원장, 캠코펀드 사업장 방문 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=229065&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사, 감리결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228895&menuNo=200218 |  |
|  | 금융감독원 | 내부자 등 미공개중요정보를 이용한 행위자에 대한 검찰 고발, 통보 및 과징금 부과(4건) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228868&menuNo=200218 |  |
|  | 금융감독원 | PG업권 보안 리스크를 빈틈없이 점검하고 AI 보안위협에도 철저히 대비하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228839&menuNo=200218 |  |
|  | 금융감독원 | 금융권 취업, 어떻게 준비할까 기업이 장애 청년에게 직접 들려준다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228837&menuNo=200218 |  |
|  | 금융감독원 | 26.6월말 기준 보험회사 지급여력비율 현황 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228836&menuNo=200218 |  |
|  | 금융감독원 | 신용정보법 과징금 산정의 투명성과 합리성을 높이도록 하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228834&menuNo=200218 |  |
|  | 금융감독원 | 금감원장, 임원회의(9.15.) 당부사항 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228620&menuNo=200218 |  |
|  | 금융감독원 | 주택공급 금융지원 프로그램 및 PF 사업장 매각설명회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228616&menuNo=200218 |  |
|  | 금융감독원 | 보이스피싱으로 인한 카드결제 피해 예방 및 구제를 강화하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228611&menuNo=200218 |  |
|  | 금융감독원 | 2026년 상반기 자동차보험 사업실적(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228597&menuNo=200218 |  |
|  | 금융감독원 | 보험권 소비자보호,보상담당 부서장 확대 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228414&menuNo=200218 |  |
|  | 금융감독원 | 기후금융 협업체계를 강화하여 우리경제 탄소감축과 녹색전환을 충실히 지원하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228399&menuNo=200218 |  |
|  | 금융감독원 | 26년 3분기 혁신금융서비스 지정 정기신청 개시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228070&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 테크파인더 쇼케이스 2026 참가기업 공개모집 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228069&menuNo=200218 |  |
|  | 금융감독원 | IFRS17 체계下 계리가정 보고서 도입으로 보험부채 평가의 합리성과 신뢰성을 제고하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227769&menuNo=200218 |  |
|  | 금융감독원 | 2026년 2분기 자산운용회사 영업실적(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227746&menuNo=200218 |  |
|  | 금융감독원 | 금감원장, 금감원-지자체-금융권 공동개최 해외IR 참석 및 영국 금융감독당국 최고위급 등 면담 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227683&menuNo=200218 |  |
|  | 금융감독원 | 2026년 2분기 증권, 선물회사 영업실적 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227674&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사, 감리결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227588&menuNo=200218 |  |
|  | 금융감독원 | 삼성증권(주)에 대한 단기금융업 인가 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227563&menuNo=200218 |  |
|  | 금융감독원 | 프런티어 AI 기반 보안위협 대비 강화 등을 위한 전금융권 CISO 간담회 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227558&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 금융업계의 다크패턴 예방을 위한 상시협의체 킥오프 회의 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227559&menuNo=200218 |  |
|  | 금융감독원 | 공모 목표전환형 펀드 현황 및 투자자 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227554&menuNo=200218 |  |
|  | 금융감독원 | 2026년 8월 가계대출 동향(잠정) 및 가계부채 점검회의 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227555&menuNo=200218 |  |
|  | 금융감독원 | 주택공급 촉진을 위한 금융지원 대책 점검회의 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227556&menuNo=200218 |  |
|  | 금융감독원 | 해외 부동산펀드 등 고위험 펀드의 투자자 보호를 강화하기 위한 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227544&menuNo=200218 |  |
|  | 금융감독원 | 고령층의 금융사기 피해 예방 및 디지털 금융 소외 방지를 위한 FSS 시니어 금융아카데미를 신청하세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227394&menuNo=200218 |  |
|  | 금융감독원 | 금융권 보이스피싱 대응역량 제고를 위한 우수사례 포상 추진 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227219&menuNo=200218 |  |
|  | 금융감독원 | 누군가에게 비상장주식 투자 권유를 받고 있다면 회사정보와 투자권유자의 실체를 반드시 확인하세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227218&menuNo=200218 |  |
|  | 금융감독원 | 개정 상법 정착 등을 위한 26.3분기 찾아가는 기업공시 설명회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=227195&menuNo=200218 |  |
|  | 금융감독원 | 사망자 명의의 불법 금융거래, 사망신고 ‘다음 날’부터 즉시 막는다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226954&menuNo=200218 |  |
|  | 금융감독원 | 금융 인허가, 등록 사전협의 절차가 더욱 편리해집니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226952&menuNo=200218 |  |
|  | 금융감독원 | 2026 범금융권 보이스피싱 예방 주간 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226951&menuNo=200218 |  |
|  | 금융감독원 | 금융, 외환, 부동산 등 부문별 리스크 종합 점검 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226661&menuNo=200218 |  |
|  | 금융감독원 | 토큰증권 정책방향 발표 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226659&menuNo=200218 |  |
|  | 금융감독원 | 2024 회계연도 감사전 재무제표 점검결과 및 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226487&menuNo=200218 |  |
|  | 금융감독원 | 투자성 상품 가입시간 단축을 위한 가입절차 합리화,간소화 방안 마련 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226486&menuNo=200218 |  |
|  | 금융감독원 | 신속한 주택공급 촉진을 위해 수도권 주거용 PF 사업장의 지연요인을 파악하고 현장 맞춤형 밀착관리를 실시합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226484&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사, 감리결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226359&menuNo=200218 |  |
|  | 금융감독원 | 상장사 IR 담당 임원의 불공정거래 혐의 적발,조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226357&menuNo=200218 |  |
|  | 금융감독원 | ‘보이스피싱 근절 종합대책’ 1년, 발생건수 40%,피해액 43% 감소 성과 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226356&menuNo=200218 |  |
|  | 금융감독원 | 26.9.10.부터 자동차보험 치료비 보상 절차가 개편됩니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226318&menuNo=200218 |  |
|  | 금융감독원 | 국민의 건전한 금융 투자 역량을 강화하는 안전한 금융생활 캠페인을 추진합니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226317&menuNo=200218 |  |
|  | 금융감독원 | 소상공인의 금융접근성이 높아집니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226307&menuNo=200218 |  |
|  | 금융감독원 | 26.6말 국내은행 부실채권 현황(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=226296&menuNo=200218 |  |
|  | 금융감독원 | 건설회사의 건설계약 관련 우발부채 주석공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=132630&menuNo=200435 |  |
|  | 금융감독원 | 가상자산 관련 주석공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=132533&menuNo=200435 |  |
|  | 금융감독원 | 전기오류수정 관련 주석공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=132530&menuNo=200435 |  |
|  | 금융감독원 | 온실가스 배출권과 배출부채 관련 주석공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=36150&menuNo=200435 |  |
|  | 금융감독원 | 개발비 관련 주석공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=36149&menuNo=200435 |  |
|  | 금융감독원 | 금융상품(제1109호), 수익(제1115호) 관련 주석공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=36147&menuNo=200435 |  |
|  | 금융감독원 | 금융자산 양도 관련 주석공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=36146&menuNo=200435 |  |
|  | 금융감독원 | 공정가치 측정 관련 주석공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=36145&menuNo=200435 |  |
|  | 금융감독원 | 타 기업에 대한 지분의 공시 관련 주석공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=36144&menuNo=200435 |  |
|  | 금융감독원 | 특수관계자거래 주석공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=36143&menuNo=200435 |  |
|  | 재정경제부 | 한일 양자간 통화스왑 연장 계약 체결 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080102&menuNo=4010100 |  |
|  | 재정경제부 | 전략경제자문단 에너지분과 현장 방문 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080091&menuNo=4010100 |  |
|  | 재정경제부 | '26.10월 국세수입 동향 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080086&menuNo=4010100 |  |
|  | 재정경제부 | '26.10월 산업활동동향 및 평가 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080090&menuNo=4010100 |  |
|  | 재정경제부 | 아세안+3 거시경제조사기구(AMRO)  2026 연례협의 실시 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080089&menuNo=4010100 |  |
|  | 재정경제부 | 시장상황점검회의 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080084&menuNo=4010100 |  |
|  | 재정경제부 | 「한중일 및 아세안+3 재무차관 및 중앙은행  부총재 회의」 참석 및 주요인사 면담 결과 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080066&menuNo=4010100 |  |
|  | 재정경제부 | 개인투자용 국채 12월 발행 미실시 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080049&menuNo=4010100 |  |
|  | 재정경제부 | 26.12월 국고채, 재정증권, 원화표시 외평채 발행 계획 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080077&menuNo=4010100 |  |
|  | 금융위원회 | AI와 금융이 서로의 성장동력이 되는선순환 구조를 만들어 나가겠습니다. - 「AI와 금융이 만드는 새로운 미래를 위한 간담회」 개최. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88286?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 온라인을 통한 신종 미신고 가상자산 영업에 적극 대응하겠습니다. - FIU, 12.1(화) 「신종 가상자산 영업행위 대응 관련 민간 전문가 간담회」 개최. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88280?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 몰라서 못 찾은 퇴직연금, 아직 1,710억원이 남아 있습니다!. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88279?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 내년 5월부터 잠자는 카드포인트,  지역사랑상품권으로 바꿔 동네 상권서 쓴다 | https://www.fsc.go.kr/no010101/88269?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 새도약기금, 채무자 상환능력 심사를 거쳐 장기연체채권 2.3조원(15.3만명) 소각 | https://www.fsc.go.kr/no010101/88268?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 보험 광고에 대한 금융소비자보호법 위반 제재 조치 및 유의사항 안내 | https://www.fsc.go.kr/no010101/88267?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | ｢금융권 시장안정 긴급 점검회의｣ 개최 | https://www.fsc.go.kr/no010101/88266?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 국민성장펀드가 AI 인프라, 미래항공 모빌리티, 수소 전지 등 분야를 적극 지원합니다. | https://www.fsc.go.kr/no010101/88265?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 2026년도 금융회사 지역재투자 평가결과 발표 | https://www.fsc.go.kr/no010101/88261?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 「서민의 금융생활 지원에 관한 규정」 일부개정고시안 재규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4193 |  |
|  | 금융위원회 | 「상호금융업 감독규정」 일부개정고시(안) 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4192 |  |
|  | 금융위원회 | ｢금융기관검사및제재에관한규정 일부개정고시안｣ 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4191 |  |
|  | 금융위원회 | 「보험업법 시행령」 일부개정령안 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4190 |  |
|  | 금융위원회 | 「전자금융감독규정 」일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4189 |  |
|  | 금융위원회 | 「예금자보호법」 일부개정법률안 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4188 |  |
|  | 금융위원회 | 「금융산업의 구조개선에 관한 법률」 일부개정법률안 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4187 |  |
|  | 금융위원회 | 「한국주택금융공사법 시행령」 일부개정령안 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4186 |  |
|  | 금융위원회 | 「여신전문금융업감독규정」 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4185 |  |
|  | 금융위원회 | 「한국산업은행법 시행령」 일부개정령안 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4184 |  |
|  | 금융위원회 | ｢전자등록업규정｣ 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4183 |  |
|  | 금융위원회 | 「주식ㆍ사채 등의 전자등록에 관한 법률 시행령」 일부개정령안 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4182 |  |
|  | 금융위원회 | ｢증권의 발행 및 공시 등에 관한 규정｣ 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4181 |  |
|  | 금융위원회 | ｢금융투자업규정｣ 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4180 |  |
|  | 금융위원회 | 「자본시장과 금융투자업에 관한 법률 시행령」 일부개정령안 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4179 |  |
|  | 금융위원회 | 「신용정보업감독규정」 일부개정고시(안) 규정변경 예고 | https://www.fsc.go.kr/po040301/view?noticeId=4178 |  |
|  | 금융위원회 | ｢은행업감독규정｣ 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4177 |  |
|  | 금융위원회 | ｢금융소비자 보호에 관한 감독규정｣ 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4176 |  |
|  | 금융위원회 | 「자본시장과 금융투자업에 관한 법률 시행규칙」일부개정령안 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4175 |  |
|  | 금융위원회 | ｢증권의 발행 및 공시 등에 관한 규정｣ 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4173 |  |
|  | 금융위원회 | ｢자본시장과 금융투자업에 관한 법률 시행령 일부개정령안｣ 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4172 |  |
|  | 금융위원회 | 「보험업감독규정」 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4171 |  |
|  | 금융위원회 | 「자본시장특별사법경찰 집무규칙」일부개정훈령안 행정예고 | https://www.fsc.go.kr/po040301/view?noticeId=4170 |  |
|  | 금융위원회 | 「자본시장조사 업무규정」일부개정고시안 행정예고 | https://www.fsc.go.kr/po040301/view?noticeId=4169 |  |
|  | 금융위원회 | 「단기매매차익 반환 및 불공정거래 조사·신고 등에 관한 규정」일부개정고시안 행정예고 | https://www.fsc.go.kr/po040301/view?noticeId=4168 |  |
|  | 금융위원회 | 「전기통신금융사기 신고포상금에 관한 규정」일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4167 |  |
|  | 금융위원회 | 「전기통신금융사기 피해 방지에 관한 규정」일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4166 |  |
|  | 정책브리핑(금융위원회) | AI와 금융이 서로의 성장동력이 되는선순환 구조를 만들어 나가겠습니다. - 「AI와 금융이 만드는 새로운 미래를 위한 간담회」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791777&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | 몰라서 못 찾은 퇴직연금, 아직 1,710억원이 남아 있습니다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791710&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | 온라인을 통한 신종 미신고 가상자산 영업에 적극 대응하겠습니다. - FIU, 12.1(화) 「신종 가상자산 영업행위 대응 관련 민간 전문가 간담회」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791712&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국세청) | 2026년 국세행정포럼, '국세를 넘어, 국경을 넘어' 새로운 미래를 여는 국세행정의 역할과 과제 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791512&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |

## collect:noise_keyword (6건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 일간NTN | 주가 누르기 상장주식 평가제도 2028년 시행…2026 세법개정안 재경위 통... | https://www.intn.co.kr/news/articleView.html?idxno=3000629 |  |
| tax | news.einfomax.co.kr | '주가 누르기 방지법' 2028년 시행…전기차 생산세액공제 신설 | https://news.einfomax.co.kr/news/articleView.html?idxno=4447297 |  |
| tax | 조세일보 | '주가 누르기' 과세 2028년으로…재경위, 세법개정안 의결 | http://www.joseilbo.com/news/news_read.php?uid=580760&class=7&grp= |  |
| tax | newsis.com | 국회 재경위, 與주도로 전기차 국내생산세액공제·주가 누르기 방지법 ... | https://www.newsis.com/view/NISX20261130_0003889493 |  |
| tax | hankookilbo.com | 與 내년도 세법개정안 단독 처리… '주가 누르기 방지법' 통과 | https://www.hankookilbo.com/news/article/A2026113017360004430?did=NA |  |
| tax | biz.chosun.com | 생맥주 가격 안 오를 수도…국회, 주세법 재검토 요청 | https://biz.chosun.com/policy/politics/assembly/2026/11/25/GOKIPKGU6VG7NJH2GDIW3F5D3M/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |

## collect:non_kifrs (31건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 종전기업회계기준과 일반기업회계기준 질의회신 비교표 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40533&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 일반기업회계기준 질의회신 정비목록 24-1 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40531&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 일반기업회계기준 질의회신 정비목록 21-1 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40530&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 일반기업회계기준 질의회신 정비목록 20-1 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40529&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 일반기업회계기준 질의회신 정비목록 19-1 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40528&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 일반기업회계기준 질의회신 정비목록 17-1 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40527&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 2026년 제10회 회계기준위원회(일반기업회계기준 개정안 – 제4장 연결재무제표 등) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1130 |  |
|  | 한국회계기준원 | [일반기업회계기준] 2023년 부채의 유동·비유동 분류 | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2023년 국제조세개혁 – 필라2 모범규칙 | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2023년 국제조세개혁 – 필라2 모범규칙 | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2022년 소규모비상장 지배기업의 비외감기업 연결제외 | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2022년 수익관련보조금 | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2022년 고객 예수금의 현금흐름표 분류 | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2020년 종속기업의 범위: 적용유예 | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2020년 일반기업회계기준 연차개선(2020년) | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2019년 일반기업회계기준 연차개선(2019년) | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2018년 일반기업회계기준 연차개선(2018년) | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2018년 일반기업회계기준 연차개선(2018년) | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2018년 일반기업회계기준 연차개선(2018년) | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2017년 일반기업회계기준 연차개선(2017년) | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2017년 일반기업회계기준 연차개선(2017년) | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2016년 일반기업회계기준 연차개선(2016년) | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2016년 일반기업회계기준 연차개선(2016년) | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2015년 건설계약 공시 | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2015년 물적분할(불비례적 인적분할 포함) 회계처리 변경 | https://www.kasb.or.kr/front/board/List2006.do |  |
|  | 한국회계기준원 | [일반기업회계기준] 2015년 일반기업회계기준 연차개선(2015년) | https://www.kasb.or.kr/front/board/List2006.do |  |
| kifrs | 금융감독원 | 매출 및 매출원가 허위계상 (FSS/2505-01) — 관련 기준서: 일반기업회계기준 제2장, 제16장 | https://www.fss.or.kr/fss/bbs/B0000135/view.do?nttId=194369&menuNo=200448 |  |
| kifrs | 금융감독원 | 무형자산(개발비) 과대계상 (FSS/2409-11) — 관련 기준서: 일반기업회계기준 제11장 | https://www.fss.or.kr/fss/bbs/B0000135/view.do?nttId=138392&menuNo=200448 |  |
| kifrs | 금융감독원 | 재고자산 허위계상 및 감사인의 독립성 의무 위반 (FSS/2409-07) — 관련 기준서: 일반기업회계기준 제7장 | https://www.fss.or.kr/fss/bbs/B0000135/view.do?nttId=138383&menuNo=200448 |  |
| kifrs | 금융감독원 | 공사수익 및 공사미수금 과대계상 (FSS/2405-03) — 관련 기준서: 일반기업회계기준 제16장, 제5장 | https://www.fss.or.kr/fss/bbs/B0000135/view.do?nttId=135710&menuNo=200448 |  |
| kifrs | 금융감독원 | 매출 및 매출원가 허위계상 (FSS/2405-02) — 관련 기준서: 일반기업회계기준 제16장 | https://www.fss.or.kr/fss/bbs/B0000135/view.do?nttId=135709&menuNo=200448 |  |

## collect:old_year (8건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 국세청 | 2024년 개정세법 해설 | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=7133&nttSn=1333184 |  |
| tax | 국세청 | 2023년 개정세법 해설 | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=7133&nttSn=1322892 |  |
| tax | 국세청 | 2022년 개정세법 해설 | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=7133&nttSn=1303856 |  |
| tax | 국세청 | 2021년 개정세법 해설 | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=7133&nttSn=1294867 |  |
| tax | 국세청 | 2020년 개정세법 해설 | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=7133&nttSn=54244 |  |
| tax | 국세청 | 2019년 개정세법 해설 | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=7133&nttSn=54245 |  |
| tax | 국세청 | 2018년 개정세법 해설 | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=7133&nttSn=54246 |  |
| tax | 국세청 | 2017년 개정세법 해설 | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=7133&nttSn=54247 |  |

## collect:out_of_scope (207건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 한국회계기준원 | [공지사항] 한국회계기준원 홈페이지 유지보수 입찰공고 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] '26년 12월 KARI Accounting and Sustainability Research Seminar 안내 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] K-IFRS 제1118호 정착지원 TF 논의 내용(6차) | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] 홈페이지 게시_본인 인증 서비스 일시 점검 안내(2026. 11. 14.(토) 22:00 ~ 2026. 11. 15.(일) 04:00 ) | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] '26년 11월 KARI 실무 세미나 안내 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] IASB 정보요청서, IFRS 9 '금융상품', IFRS 7 '금융상품: 공시' 위험회피회계 사후이행검토(PIR) 국내 의견조회 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] ISSB 자연 관련 공시 실무서 공개초안 요약자료(Snapshot) 국문본, ISSB 아웃리치 세션 및 국내 의견수렴 일정 안내 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] '26년 11월 KARI Accounting and Sustainability Research Seminar 안내 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] [외부행사 안내] EFRAG, 비EU 기업 대상 ESRS-40a 공개초안 글로벌 아웃리치 세미나 개최 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [세미나] IASB 위원(Nick Anderson) 초청 투자자 세미나: K-IFRS 제1118호 ‘재무제표 표시와 공시’ | https://www.kasb.or.kr/front/board/calViewA.do?seq=1129 |  |
|  | 한국회계기준원 | [세미나] 회계기준원-환경산업기술원, 지속가능성 공시기준 이행지원 세미나 | https://www.kasb.or.kr/front/board/calViewA.do?seq=1127 |  |
|  | 한국회계기준원 | [세미나] 한국회계기준원 개원 27주년 세미나: 지속가능성 공시, 새로운 기준의 시대 | https://www.kasb.or.kr/front/board/calViewA.do?seq=1125 |  |
|  | 정책브리핑(외교부) | 재외국민 보호망을 더욱 촘촘하게! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791807&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 민간재해예방기관 「안전혁신 어워즈」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791806&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 새만금개발청·전북특별자치도 RE100산단 조성 청사진 제시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791804&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | 해경청, 지문감정 분야 한국인정기구(KOLAS) 국제공인시험기관 인정 획득 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791800&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 제8차 국민연금기금운용위원회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791799&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 2026년도 한미 주한미군지위협정(SOFA) 민군관계 분과위원회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791801&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(외교부) | '모두가 잘사는 균형성장', 지방민생외교에서 답을 찾다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791796&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 국방부, 2026년 「영평훈련장 갈등관리협의회」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791795&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 2027학년도 대학수학능력시험 이의신청 심사 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791792&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 국경 없는 아동성착취물 범죄,  국제공조로 정조준, 경찰청·미(美) HSI·체이널리시스 공동대응 프로젝트 가동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791798&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰, 범정부 마약범죄 전면전 최전방 선봉으로 총력 대응 선언 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791797&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 일시보호소부터 거리 현장까지, 한파 대비 노숙인 보호대책 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791794&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 국립수목원, 2017년 책임운영기관 지정 이후 첫 국무총리 표창 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791791&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 해양수산부, 해양생태과장 개방형 직위 공모 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791789&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 청년임업인 대상 국유림 공동산림사업 공모 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791783&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 국산목재 수급 안정 기반 강화…산업계와 협력방안 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791781&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(법제처) | K-City 찾은 법제처,  자율주행자동차 기술 개발 현장 의견 청취 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791784&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 『화이트햇 2026』 콘테스트 시상식 및 콘퍼런스 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791788&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 국방반도체법 하위법령 제정으로 12월 10일 본격 시행 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791787&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 벤처기업 4만개, 매출 천억원 벤처 1천개 시대가 열렸다법정행사 첫발 떼는 '2026 벤처주간' - 2026 벤처주간(12.1~12.4) 개최 - | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791779&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 1,146조원 공유재산, 중앙-지방이 함께 지역경제 성장 동력으로 키운다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791776&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 2027년 지방소멸대응기금 기초지원계정, 주민 체감도 높이고 성과에 따라 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791774&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행안부, 민관 협력으로 일상 속에서 '복지위기 도움 정보' 알린다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791772&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 호흡기세포융합바이러스(RSV) 감염증 2주간 2배 증가, 예방수칙을 지켜주세요!(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791768&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 화장품 수출 시장 동향·규제·평가 정보 AI 기반 플랫폼에서 한눈에 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791770&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | "기부로 바꾸는 행복한 내일" 연말연시 나눔에 함께해 주세요 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791769&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] '초안전사회' 모두의 안심 365 프로젝트 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791767&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 새만금개발청, 태양광 발전시설 안전사고 예방 총력 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791763&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | (참고) 「(약칭)초광역특구법 관련 원포인트 사회적 대화」 제12차 실무협의체 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791759&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | '사장님 전용 AI' 무료로 이용하세요! - 소상공인 AI 도우미 시범 운영 개시 - | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791765&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 방송미디어 인공지능 전환 촉진을 위한 학술토론회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791761&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 에볼라 국내 유입 가능성 낮지만, 철저한 대비를 위해 위기경보 '관심' 유지(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791749&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 관세평가분류원, '품목분류 연구논문 시상식' 및 '제13차 관세품목분류 정기 학술세미나' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791758&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국민통합위원회) | 통합위, 두 번째 「음악으로 만나는 국민통합」 성료 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791748&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | (참고자료)최고가격제 시행에 따른 2026년 2분기 정유사 손실보전금액 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791746&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 통신비 부담 완화와 대포폰 예방, 더 속도 낸다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791744&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 질병관리청 국립마산병원, 책임운영기관 최우수기관 선정으로 대통령표창 수상(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791740&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 가맹 생태계 체질개선 방안 대토론회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791739&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 2026년도 재외공관장회의 계기 AI·첨단기술 심층토의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791743&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 대형급 산불진화헬기 도입 지연에 대비해  산불진화 전력 보강 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791738&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 함께 여는 내일(My Job)  2026 장애인고용안정 페스타 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791736&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 차별은 지우고, 상생은 더한  공정일터 20곳 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791735&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | [국방부·방사청 공동] 국방반도체법 하위법령 제정으로   12월 10일 본격 시행! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791728&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 일하는 사람의 내일을 위한 새로운 해법, 국민과 함께 찾는다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791734&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | [기품원] 국방우주 표준화 첫 성과 공유... 국내 우주산업 도약 기반 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791727&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | 중소·벤처기업의 방산 문턱,  사업 참여 비용 보상으로 낮춘다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791726&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 법무부, 상법 개정을 통한  기업지배구조 개선 성과를 국제사회와 공유 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791715&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | 공공부문 균형인사 우수성과 기관 한자리에, 성과 확산 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791733&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 유엔환경계획과 손잡고 환경문제 인공지능 해법 찾는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791719&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 질병관리청 '말라리아 조기진단' 정책, 정부혁신 왕중왕전 국무총리상 수상(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791633&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | [12.1.행사시작(14시)이후] 에이즈 제로, 보건의료 접근성 확보가 만들어 갈 성과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791714&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 찾아가고, 함께 만들고, 지켜가는 「안전보건관리체계 구축 컨설팅 우수사례 발표대회」 시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791708&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 노동감독관 직무집행법 시행령 제정안, 근로기준법 시행령 개정안 및 사회적기업 육성법 시행령 개정안 국무회의 심의·의결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791707&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 노동복지 전문성을 나눔으로...근로복지공단, 지역사회공헌 인정기관 첫 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791706&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(기획예산처) | 관계부처 합동 제18차 재정집행점검회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791709&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 정보보호 최정예 인재, 민·관이 함께 키우고 성장을 뒷받침한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791760&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 중기부, 지역 창업 생태계를 이끌  창업중심대학 6곳 신규 모집 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791705&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 2026년 팁스(TIPS) 성과공유회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791704&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청, 마약 공급 단계부터 원천차단 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791701&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 신속한 피해자 보호와 접수 부담 최소화 등 성희롱·성폭력 방지 우수사례 공유 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791702&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청, 아세아나폴과 손잡고  초국가범죄 공동대응 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791700&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | 농식품부 국립종자원장 등 19개 개방형 직위 채용 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791699&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 경기 안성 소재 돼지농장 예찰 검사에서 구제역이 확인되어 방역관리 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791698&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 국민 안전권 보장, 「생명안전기본법」 시행에 맞춰 시행령 제정·공포 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791697&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 12월 17일부터 1년 6개월간소규모 주거용건축물 양성화 시행 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791694&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 민관 협력 청소년 디지털 안전망 구축 '2026 디지털 세이프 토론회(포럼)' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791691&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 인공지능으로 식량안보 지키고 기후위기 맞선다 "책임운영기관 서비스 혁신 공유대회" 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791693&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 2026년 10월 온라인쇼핑동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791690&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 「고령자 삶의 질 2026」보고서 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791689&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 물위기 시대, 발전용댐의 새로운 역할을 논하다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791688&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 토양의 가치를 지켜온 30년을 돌아보다… 2026 세계 토양의 날 기념행사 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791687&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | [12.2.수.조간] 12월 1일 한랭질환 응급실감시체계 운영 시작 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791686&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | ㈜시몬스의 대리점법 등 위반행위 제재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791685&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 겨울철 온열피복,  안전 수칙 확인하고 따뜻하게 입으세요! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791684&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 첨단산업 국제표준 선점 성과 가시화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791682&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 한-인도 포괄적경제동반자협정(CEPA) 제14차 개선협상 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791681&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 대·중소 유통이 손잡고 국내 유통산업의 미래를 논한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791680&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 정신응급 대응부터 퇴원 후 관리까지, 정신건강 관리체계 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791679&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 2026년 11월 수출입 동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791678&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 지역에 활력을 불어넣은  도시재생, 성과와 미래 나눈다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791677&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 올해의 좋은 건축, 한자리에서 만나다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791676&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 경상권 건설현장 불법하도급 28건 적발 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791675&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 은퇴 후에도 안심하고 건강한 삶을 누릴 수 있도록… 「은퇴자마을법」 하위법령 제정안 입법예고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791674&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 국립종자원, 공직 AI 실무인재 'AI챔피언' 4명 배출 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791673&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농관원, 2026년 친환경축산직불금  22억 원 지급 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791672&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 한우자조금관리위원회 특별감사 결과 및 제도개선 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791671&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 북부지방산림청, 2026년 가을철 산불조심기간 막바지 총력 대응 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791668&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 장애에 대한 이해와 존중, 일상 속 변화로 이끈다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791670&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 거동 불편한 중증장애인 집에서 재활치료 받도록 '방문재활 서비스' 신규 도입 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791669&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(법제처) | Strengthening Safety for Children and Solidifying Foundations for Defense Semiconductor Technology | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791664&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(법제처) | 우리 아이 안전은 더 촘촘하게,  국방반도체 기술은 더 탄탄하게 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791663&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 개선 경찰제복 12월 순차적으로 착용 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791662&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 중국 주요 언론사 기자단 방한 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791661&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | 국민권익위, 아시아옴부즈만협회(AOA) 이사회 및 국제 옴부즈만 서밋 참석 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791660&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국가보훈부) | 권오을 장관, 제복근무자 감사,응원 위해 근무 현장 잇달아 방문 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791654&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국가보훈부) | 보훈부, 겨울철 '취약계층 국가유공자 집중지원대책' 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791653&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 감염병 매개체·기생충 관리 성과 공유, 기후변화 대응 강화(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791655&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(병무청) | 병무청,「제5기 공정병역 국민모니터단」공개 모집 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791657&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(병무청) | 병무청, 12월 14일·21일 병역판정검사 휴무 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791656&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 한-몽골 '수출입 안전관리 우수업체 상호인정약정(AEO MRA)' 발효 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791652&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 몰라서 못 찾은 퇴직연금, 아직 1,710억원이 남아 있습니다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791651&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 미래 의료환경 대비, 의료 AI·의료데이터 활용 성과 공유 및 활성화 위한 협력 방안 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791650&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | (참고) 심야 시간 全 직원 호출 등 논란 DL이앤씨(주) 본사 기획감독 착수 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791649&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 2026년 11월 수출입 현황 [잠정치] | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791648&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 조달청, AI 제품 공공조달 진입 문턱 낮춘다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791632&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 동서트레일 이용객 10명 중 7명은 외지인  - 국립산림과학원, 빅데이터 분석으로 인구감소지역 방문·소득 연계 가능성 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791647&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 묵은 마음 털고, 새해에는 둥실! 국립무형유산원 2026 송년공연 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791639&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 명성황후 국장을 기록한 의궤의 국역서 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791637&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 「문경 관음리 망댕이 가마 및 부속시설」 국가민속문화유산 지정 예고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791634&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 산업부, 美 301조 과잉생산 관세 대응 민관합동 TF 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791645&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | K-조선 기자재, MASGA로 기회를 열다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791644&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 서울 도심 대형 전광판에 '한복'과 '길놀이' 뜬다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791630&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 2026년 제53차 위원회 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791640&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 올겨울, 과학관이 전하는 따뜻한 인사 "Science Greetings!" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791766&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 인공지능 시대, 단순한 지식 전달을 넘어 혁신으로··· 미래 과학자를 길러내는 과학교사 30명 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791745&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | "감기는 걸리지 말고, 노래로 들으세요" 가수 이기찬과 함께하는 감기 예방 캠페인(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791629&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 「2024 희귀질환자 통계 연보」 공표(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791628&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 화장품 안전 기반을 강화하고, K-뷰티 글로벌 경쟁력 높인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791625&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 의약외품 생리대 원료 심사 사례집 및 체크리스트 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791624&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 2026 자주하는 질문집 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791623&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 식품 부당광고 판단기준·위반 사례 담은 가이드라인 배포 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791620&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | '달리는 국민신문고', 의령·김천·금산 찾아 주민 목소리 듣는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791622&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "무단 방치된 개인형 이동장치, '민원 처리 시스템'으로 빠르게 수거!", 보행 안전 높인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791621&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 소비자 보호를 고려한 식품의 기준·규격 개선 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791619&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, '혁신의료제품 신속심사 4년-GIFT 성과브리프' 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791618&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 국립생약자원 생약누리  '제주에서 찾는 백두산호랑이의 발자국' 기획전시 개막 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791617&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] "청년의 거절이 캠퍼스를 넘어 사회의 메아리로" '대학생 마약예방 활동단' 성과공유회 성료 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791616&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리, 강원 강릉 산불 대응 긴급지시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791615&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, '초기 알츠하이머병 치료제의 임상시험 시 고려사항(민원인안내서)' 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791614&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | 화장품이 막힌 코를 뻥 화장품 부당광고 속지마세요 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791613&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | 식약처, 세계 최초 '규제시스템 역량강화 및 훈련' 분야 WHO 협력센터 지정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791612&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 학교체육의 디지털 전환 이끈 ㈜에어패스,  '대한민국 스포츠산업대상' 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791611&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 지역관광 이끈 관광두레 주민과 청년, 올 한 해 성과 나눈다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791610&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 재난현장부터 행정혁신까지… 소방청, 하반기 국민안전 우수 특별성과 68건 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791609&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 교육의 변화를 이끌 2030청년을 모집합니다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791608&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 푸른 점 안의 작은 점, 위치를 찾아온 인류의 여정과 만나다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791605&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 안전한 수돗물 공급을 위한 전국 활성탄 국가비축망 완성 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791607&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 이동소음 규제지역 관리 우수 지방정부 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791606&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | [12.1.석간] 선박 위생관리 체계 국제 표준화, 12월 1일부터 본격 시행 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791604&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행정안전부 장관, 강원 강릉시 산불 발생 관련 긴급지시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791627&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(재외동포청) | 김경협 재외동포청장, 재외공관장들과 재외동포 민원 해소에 총력 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791802&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(재외동포청) | 러시아·CIS 고려인 청년, 모국에서 미래를 그린다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791659&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 2026년 제5차 충청북도 건축물 미술작품 심의결과 공고(소방청 미술작품 결과 11월 13일 공고) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791747&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(성평등가족부) | 원민경 장관, 성폭력 피해자 권리보호 현장 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791665&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(성평등가족부) | 국민의 평온한 일상을 지키는 ｢모두의 안심 365 프로젝트｣ 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791785&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(성평등가족부) | 이주노동자 인신매매 피해 예방·보호 위한  국제협력 방안 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791731&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(성평등가족부) | 성평등가족부, 2026년 여성친화도시 정부포상 수여 및 신규 지정도시 협약식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791729&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(성평등가족부) | 청소년 통학·문화·교육 지원 우수 지방정부 19곳 정부포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791717&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 한일 양자간 통화스왑 연장 계약 체결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791720&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(인구전략위원회) | "인구의 판을 바꾸다, 대전편" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791741&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리 주재 재외공관장 만찬간담회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791603&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부 장관, 고병원성 조류인플루엔자 대비 경기도 포천시 방역 현장 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791643&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 2026 세제개편안 재경위 전체회의 통과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791569&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(개인정보보호위원회) | 개인정보위, 직원들이 직접 인공지능으로 업무 개선에 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791568&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 동네 소상공인이 온라인 스타로… 742대 1 뚫고 '왕중왕' 가린다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791566&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 지역 여건에 맞게 골목형상점가 지정기준 합리화한다 - 전통시장법 시행령·시행규칙 개정안 입법예고 - | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791565&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 토마토갈색주름과실바이러스 확산 방지, 농업인 여러분의 적극적인 신고와 협조가 중요합니다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791559&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 국립축산과학원·한국전기안전공사, 축산농가 재해 예방에 손잡다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791557&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 통도사 사찰림 소나무재선충병 선제적 대응 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791564&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, 맥류 파종 지연 현장 긴급 점검… "늦파종 기술지원으로 안정 생산에 총력" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791555&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 기업과 해외산림투자 민관협력 활성화한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791562&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌 자원 '왕겨', 발효식품 원료로 등재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791553&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 엘니뇨로 올겨울 과수 언 피해 우려 커져, 배수·보온 관리 철저 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791551&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 국무조정실장 주재 외국인투자기업 규제합리화 간담회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791537&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 가을비로 파종 시기 놓친 사료용 '트리티케일', 봄 파종으로 전환 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791549&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | "건강기능식품 소재, 한 권에 담았다" 농촌진흥청-한국농업기술진흥원 디렉토리북 공동 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791547&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 케이(K)-낙농기자재 중앙아시아 수출 기반 넓혀 '한-카자흐스탄 국제 낙농 성과공유회' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791545&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농산물 유통·소비 현장 목소리, 농업 연구개발에 반영 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791543&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 한-인니, 3년 만에 경제협력위 재개 경제협력 2.0 본격 가동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791538&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 2026년 케이(K)-라이스벨트 성과공유회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791541&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 소뼈 콜라겐 소재, 세포실험서 근육세포 위축 완화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791539&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 한국 개발 '가뭄 저항성 콩', 남미 시장 진출 첫걸음 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791534&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 인공지능의 핵심, 소프트웨어 대도약을 견인한 소프트웨어 산업 유공자 포상 수여 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791703&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | '제2의 라면' 함께 키울 파트너 찾는다 「2027 NEXT K-푸드 매칭 컨퍼런스」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791519&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 제22기 해외안전여행 대학생  서포터스 수료식 개최(11.30.) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791536&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | "부모 세대 김장 줄이면, 사 먹는 수밖에" 달라지는 김장 풍경 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791532&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, 국산밀 산업 활성화… 생산·가공·소비 현장 목소리 듣다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791530&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청 케이(K)-농업기술, '개발협력의 날' 정부 포상 2관왕 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791528&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 영농부산물 안전 처리 수요 늘어…파쇄지원단 역할 돋보여 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791526&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 토마토갈색주름과실바이러스 공적 방제 농가, 손실보상금 산출 기준 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791524&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 임실군에 저지종 수정란 19개 보급…올해 수정란 지원 마무리 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791522&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 접목선인장 수출 경쟁력 높일 유망 계통 한자리에 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791520&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 법무부, 외국인 불법 배달라이더 근절을 위해 배달 플랫폼 업체와 간담회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791518&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청 개발 기술로 전통장류 품질·관리 수준 끌어올린다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791515&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 국산 겨울 시금치, "살짝 데쳐도 항산화 성분 그대로!" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791513&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 지역 복지 현장 이끌 '핵심 리더' 70명 배출, 공공복지 미래 연다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791511&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 서부지방산림청, 벌목작업 중대재해 예방을 위한 합동점검 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791510&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 충주국유림관리소, 산림사업장 안전사고 예방에 총력 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791508&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 2026 국방 홍보 영상 공모전 시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791506&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | "성과엔 확실한 보상"… 중기부, 장관 취임 후 첫 특별성과 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791504&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 이탈리아에서 우리 운전면허증 교환 재개로 우리 국민 불편 해소 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791503&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 현장의 목소리를 담아 동물복지 정책의 내실을 다진다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791642&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(행정중심복합도시건설청) | 행복청, 행정수도 광역교통기반 확충, 광역교통개선대책 4차 변경안 대광위 통과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791502&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 출신보다 실력, 연차보다 성과, 능력 중심 인사혁신 실천 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791501&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 지식재산처가 이끈 자료 표준, 세계지식재산기구(WIPO) 국제표준으로 최초 채택 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791500&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-01&endDate=2026-12-01&srchWord=&period= |  |

## collect:out_of_window (192건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융위원회 | 「대부업등 감독규정」 일부개정고시안 규정변경예고 (게시 2026-08-27) | https://www.fsc.go.kr/po040301/view?noticeId=4165 |  |
|  | 금융위원회 | 「금융위원회와 그 소속기관 직제 시행규칙」 일부개정령(안) 입법예고 (게시 2026-08-11) | https://www.fsc.go.kr/po040301/view?noticeId=4164 |  |
| tax | 국민참여입법센터 | 법인세법 시행령 일부개정령안 입법예고 (예고 시작 2026-08-07) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88012 |  |
| tax | 국민참여입법센터 | 법인세법 일부개정법률안 입법예고 (예고 시작 2026-08-04) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/87940 |  |
| tax | 국민참여입법센터 | 부가가치세법 일부개정법률안 입법예고 (예고 시작 2026-08-04) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/87934 |  |
| tax | 국민참여입법센터 | 소득세법 시행령 일부개정령안 입법예고 (예고 시작 2026-08-07) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88010 |  |
| tax | 국민참여입법센터 | 소득세법 일부개정법률안 입법예고 (예고 시작 2026-08-04) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/87942 |  |
| tax | 국민참여입법센터 | 국제조세조정에 관한 법률 일부개정법률안 입법예고 (예고 시작 2026-08-04) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/87944 |  |
| tax | 국민참여입법센터 | 조세특례제한법 일부개정법률안 입법예고 (예고 시작 2026-08-04) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/87946 |  |
| tax | 국민참여입법센터 | 지방세법 일부개정법률안 입법예고 (예고 시작 2026-08-27) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88260 |  |
| tax | 국민참여입법센터 | 지방세법 시행령 일부개정령안 입법예고 (예고 시작 2026-08-27) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88292 |  |
| tax | 국민참여입법센터 | 지방세특례제한법 일부개정법률안 입법예고 (예고 시작 2026-08-27) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88256 |  |
| kifrs | PwC | GAAP 2026.06 - PwC | https://news.google.com/rss/articles/CBMiYkFVX3lxTE10WnRURVJhbE95UUxFdUVuVnlWakhCaEhMaXVxczhhdjlnbzJXQ251by1aUEd5NlpHTG9mbkZyMlBGREppZk9xYXNpVDRBc25ZdkhOVFgxQlBidTVIR3J4UzdR?oc=5 |  |
| kifrs | 금융위원회 | 알림마당 - 금융위원회 | https://news.google.com/rss/articles/CBMiTEFVX3lxTFBRdXVWSmo1Q05xMzhXeW42YTdHNnJqNXZUT3FxeGNFU2pzcDFKUE1sMklESEVqd3ljN1VRVlVpZ243Qjdaa045MGF0QW0?oc=5 |  |
| kifrs | crowe.com | 일반기업회계기준 및 한국채택국제회계기준 제•개정(금융위, 증선위) - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTFAzN1JEWkExdldzcU9LdWhzZGE5NnN5eW0xRG5FUmM4LUlMOHhzQ2tacGttTllYNkJteDdGdG9mX3hfV0xGUmU3bW9OY05FOWVWOXZoLWF4eG4?oc=5 |  |
| icfr | 한국경제 | 외감법은 경찰, 자본법은 중수청…분식회계 수사 차질 불가피 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8wOF91b3FKNTlVV3FUM3J2amdHek9VS29CTHZ1N3d3NFJiOWtOakNkRVRPSzhFd3ZKMHM3RkRmcW9QeE9hRFV4NHNhbmQ5Q0RSNUpIbEYyOG9zUQ?oc=5 |  |
| icfr | newsroad.co.kr | "내부통제 효과적" 자평한 빗썸 경영진…감사·회계법인은 "취약점 발견" - 뉴스로드 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5Cdzl4cjBaTmg1YmMwNTFrUm16YmVUcW9lTlBfcU1YWFBXR3kzeGkzWEtibERzajFnMG92Wk9oYWh6Y3FHRTdDNEJJVkNVZWxXLVdLYWpTUm5CWThiTGV0cURIcldhZDRMYU04?oc=5 |  |
| icfr | news.koreanbar.or.kr | ‘통과 목전’ 비밀유지권부터 외감법까지… 변협 추진 입법, 어디까지 왔나 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9rRC1majFwY1RhWm1sblJhbnFmcXppU2owcjhmRmZOcmxNb3drX3MwWTNPR0Q5VjFUTGNLWXRaOC1ZZmJNWVhTT2VlV3UySWh0UmVXQTRmMTg1bXRxVlo2S0g5VWZ4Y0xJdC1oY201VQ?oc=5 |  |
| icfr | mediapen.com | 신외감법 후 외부감사 기업 증가…지난해 4만 2891사 - 미디어펜 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1scWRLWExwNnFZVlItbzk2QnhHMGo4VkdGc0Y5Y2dseDMtOGFxNDB0LWhTalFDV3J2ODNudEFnTllWZS1odGEweG52dU0zVGlLRFpNVdIBWEFVX3lxTE9KMnZUVy1CTWIybHRmSFFvZ1lqWkJibTIyNzN5eWg2V3lVeVRlLWhYaXJ2VnRKSmVOMXR4b1FxQVpnTnFya3kzV2tLbEh3OUJ4X2hSUVhiTEI?oc=5 |  |
| icfr | EY한영 | EY한영 설문조사, 국내 기업들 신외감법 도입 효과 확연… 83% 회계투명성 개선 체감 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE1SVm4xNGFDcVUzcDBKZWVPb09fd05NcFB5RmpuOW9jeVVrVXMtTjhOQU80MHZEWHJCUVh5VE9pMGJBeU1QYk1UWU1DZVBnUjQ4ZGNvTDhvb1V5ZkRiTDZ5ZnBVT2FtWFdGOEc3dE5VN09mLWZVbmQ4aXZLdVE1ZDQ?oc=5 |  |
| icfr | safetimes.co.kr | '한국판 삭스법' 완화될까 … '신외감법' 5년만 누더기 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1TSjE4VU1MTkcybmtWUFhvYTM4U0tJS19EZlhWMy12Y2FhLTZJRnRHcy1uQkVaNUZqMDJkLWRnVm4yWEYwWGpvSkhYN1FkOTdQTGRkU3JoYUhDd3JmVFhHREpqWFZWaDFlTm8xejNIZ9IBc0FVX3lxTE9YYUxEcFBCLW1xZ19RcTEwX1hzamVlY0QySi1yQ2RrOHNWVGNjbUdJYTg2eEtkd0N0Y2RDT1lUVEI1ckZ2Q0tvM2FBTVBMYV93NnVQSWNVcXNXejg3VWdtNWR5SFE0aFlDbGJSVnFBVmQ4LTQ?oc=5 |  |
| icfr | joongang.co.kr | "5년 간 감사비용만 2배" '신외감법', 정부는 "일부만 보완" 왜 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1CWGlXei1TcmFmakl1RUhIbmh0R3pJS2xIWmY4cFh4V3ppT2tvOHUtcjdLaTl0VDBuUTBhWENyX3dFcVhtTE92VDU0RmVWT3NBWE9IakVR?oc=5 |  |
| icfr | 매일경제 | 내부회계관리제도 모범규준 규정화된다 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE5jbEMtcmhHcFdSd2lSYU9xbWtFY21HVnI2bTNwcXcxUnVSUmZJaktVSzZzelZEM2xYOUgxZVNkbkZkNU9yU0t6emU3NnJvdDhr?oc=5 |  |
| icfr | dealsite.co.kr | 더코디, 회계조작 정황에 외감법 위반 의혹까지 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE1lVFFZeTZTYjczY0ZEWURUMHlDT1U3UjE5Mk1UVUExaDg1bDFJektIZDdwY25iRGxVWEliRWo1NEphSzRNYmdNdWdCQUpjQlU?oc=5 |  |
| icfr | lawtimes.co.kr | 유한회사에 대한 외감법 적용 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1FLUo3c1YzSlVQbVNDSHZZUFdfUDVyZ1FqZm93dzl3MFpUbVhXZTY1YXdBYjB4WFF2cjlFU2pVbHNIdlcwdGtOYzJrYUVwcGxOSEM1OXVsUXBiTi02M0E0dFN5ZEVIUGx5cWx2YXVn0gFyQVVfeXFMTldaZG54anZ2MkVIQW81YloyNFZISUNPVUhvdUJCNXd6YnJ6aV9XdWRWOXA0Y1FMeGRPcFowb0dSWExpMG1wSTJMc1JKM1ZPMmFEUzh5MlZURV9EZVFrNExocTREQTcyMGh5TF9rVUVIc1ln?oc=5 |  |
| icfr | lawtimes.co.kr | 주식회사 등의 외부감사에 관한 법률 시행 및 시행령/시행규칙 개정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5YczBOSVZJRVJMTGtyQkRxaXF0Vm01ZlR0Y01HZ25hakVXOWhoUWJRLXhfV3Ftc3ZNNWZsSldQaURSUUliZW56dmd6eDZ6aGdmelFqWkt1U0xMbHkwYUJzQzRvUGF1UlJpaTh4Z0Rn0gFyQVVfeXFMT3BKcmdfUEJVc3dmRjVzZFhPQzAyNEdUMEtMNW1MZmdTeUZaRkYtYVVneDJwbzViS3l5NEdvaW9mUVBoRFNCck9XZDM2aDhuWTB5RG1tOE9vQ010MXlqV2c4RGQ5UG9BODN1YkFzT3BYell3?oc=5 |  |
| icfr | news.bizwatch.co.kr | '신외감법 아버지' 최운열, 한공회 회장 당선 - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1ETWIzSm5ORHhWOFBHZ3BCYmt2N1laVVVIQXRPaDJVWmEyYXNYc1B5RmJYSUhZaWdwdDFnV2dmekY1bG9aQjZzazQ0Q1NEY1BNM0h1dlVoMnVEVkdhVzhXTUtyaDJsNDNtNkE?oc=5 |  |
| icfr | biz.chosun.com | 신외감법 효과 끝났나… 회계법인, 성장세 주춤 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxQUm1NS2l2eUNoQmVvMGxQTmIzdDRMRmhWcnBDRkhSMDl3MFdkVGZTNUI2cXRUVENWVkdtRGw0anhYWU1rZk5BRE9vYXhkMG8ycklqbmY1WlBRVk4wcVpPRUw2cVJWeXotSGVvZTltUHk0RFdMcHhVRzNhY3hXNF9zQ1VqZkprMVpF0gGcAUFVX3lxTFBvOXhIVjJnMVdEd2F2bVNnZnRZdkY5ZFJRZU5ESVN0cnlvMk9aYmd5cjlKbTZWTDV2TEF6dG1nTGk5a1daQi0xOE91bno4RUltazMtZUFocEk2d0NkM1h2XzBxYTZ6eHgyMTFQOFNBYW42VUpVZUF4Vlo3cUcyVTZHbWEwLUVLb0J6MDk5OW5uc0tjTVhhZzc0RmlRZg?oc=5 |  |
| icfr | 한국경제 | 新외감법 4년 만에…회계사 몸값, 상장사보다 더 뛰어 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8tT01TR29FZkUtcHpOSmVST2VFZEV5RUh4d2tFT3hQcTktMUFfRnFwbUF4dnpLQTNKODRXUEI3QTVGbW5OMWVXRkliR3huY09CTEVneHZId3VaZw?oc=5 |  |
| icfr | news.koreanbar.or.kr | 서울변회 “외감법 개정안 발의 환영… 국회 조속한 통과 필요” - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5MdnZCcEdDV09IaWw1VTFJcGVzMlUwMjl5X0V1cm5FMUF6V1VTSnhVZkRZS0NOS2NnUmRlOWtmNTN2Ql9pX3g5RUJRMjhFVlRlcURfbGRNbTF1NlRZdGRaSDV6M2d2MVJlMjl6TXY0MA?oc=5 |  |
| icfr | hitnews.co.kr | 신외감법과 회계감리 리스크 관리 공유자리 마련 - 히트뉴스 | https://news.google.com/rss/articles/CBMia0FVX3lxTE52T25BXzJ6Tm5TaFNYcVdNZk9KeVZ6d09RSVp2WmNLa2owckdQMUhjSTFsZ1JXalFoUjFFT1QwQURycDZrUzlXTDFycHZ2Vko2M1lLX2J2TDlISUlac3NSc3hHRU1rVF8tamNF?oc=5 |  |
| icfr | crowe.com | 내부회계관리제도 위반에 대한 점검결과 및 유의사항 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ER3ZUdU1Wb1FkYjhrSWhCSUtWOWZ5dHllWU5tMHpPQ3NXSlRRNi1PM3BnNDliZjY0TXEtNkZNdHlyRFM4SVB6M3RMRFpvendjN241alBNc2M?oc=5 |  |
| icfr | skkuw.com | 신외감법, 얼룩진 회계부정 지울 수 있을까 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBQUkRSQWdfMzd6aHpxOG84TDhqYXFyeVNJUzJnYjQ5eF8wc2pPdU9Pa0hFVC1sbTIzWnZhd3NiWGl5T1hzbGhlUmtaLTEwX29rLUZRaXV6eDhfbjhRS3Y1SUo2ckTSAWhBVV95cUxQc2tHUFNoSWM1U2c4ZzF0WkZuTU5JVlZPbEJHaGxqQ1BvNDhZMk9qU1o1SjFnT0M3YTRPbEJiZS0wcHlRNTNZU1p4a0tKZ3FoOWNWd0I1czNiRHZqVm80aklhZjdYbEg3aw?oc=5 |  |
| icfr | crowe.com | 신외감법 시행 이후 과징금 부과현황 및 시사점입니다. - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ONmp6d3VTVEVzdFBQUUprMEFZaXh3SzJ1Wml1dHdHWV9DR2NBQVpsZHJhMU5PSUtWOEwwN1RDbEthcnBYTGcxTHo1Q3hnOXFKeHZIclhiTEE?oc=5 |  |
| icfr | skkuw.com | 양날의 검 신외감법, 좋게 쓰려면 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9pb05fYnpsS1lVRWNJcEdocHRMdDF2LVc3ODVrOFp5YWttRHVEdDYyV1FwSERlZzcxUEFLQnF0emhvNnFpYW11U1hROWlEM0VwMGR1Um1pa0xRajlxSVktM0VEQ2rSAWhBVV95cUxNOTN1dzB0OG02SEJDY2J2WHVaVGF1eHdyVnBEYS1jN3JORE1kbUhSbW8zbTUzT09xWm5zVDRXdU1UZ0V0T0YxcVRXZXV3Nm04elpZRE9obzVLM3BmZkxtUFNzd3NYSDN0Vw?oc=5 |  |
| icfr | 이데일리 | 국내 기업들 83% "회계투명성 개선 체감"...신외감법 도입 효과적 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE01cF9QZC1aZEw0WDJzWTNlNmJ5eXFwZU13dW9ndmFOMHRtWTR0NFlrbzJFTTRacVhEZUM3Nms0NmtsdFl5MlFQN3BnU2lTSlZMWF9YeW96RENNLXAwbU1mRUVhWDRoNll0XzZ0SHo5RDdwUUU?oc=5 |  |
| icfr | news.kbs.co.kr | [자막뉴스] MBN 회계부정, 증선위 “외감법 위반·검찰 고발” 결정 - KBS 뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9MLXBSSGdScURicHhvZXNONHh4Z2NlSmI2S1hmR2o2NTk4RVpEcm1DWVVLTnMxRkdzcnFmZnJVVXc4VENWWVVYNXQxNEFDZk1vNDdCSzBtaTg1WHM?oc=5 |  |
| icfr | news.koreanbar.or.kr | “기업 외부 감사인에 변호사 반드시 포함”… 이정문 의원, 외감법 발의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5ET254R1JIeWVNLWFKNlBVTUNJdkdzdHJqSTVKTURkeVZMYkxpc2RxZzlSU0p2a3pXbWxCNFQ0U0tRbVpaWk9zajZEYWZwSW5UQmY1ZFlnSmxpUFdqT2YxWFI3Wkp2R2RsUFljS2FDYw?oc=5 |  |
| icfr | 매일경제 | "신외감법 시행 3년…외국인 투자자도 기업 투명성 개선 인정" - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE4wVlVodXJlT256M0hxZEJESVQtX1J0S0I2aUk5b3VNUlFscHZ4NEhzcU1XQnhxcmlIczFkeVRyalo3X1h0MGNlRV9YS3B4b0k?oc=5 |  |
| icfr | 매일경제 | 윤훈수 삼일회계 “외감법 3년 기업 회계 투명성 제고 기여” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTFA4VjhHOTRoUnJKU1JHaE1pY2ZsY2IxRFJ3b2hqVmJwUU1pV3JTTXNLeFJ5dmwzVnRTQWw4ZWxvZVBqc0pScUpicnp2TW9xRGc?oc=5 |  |
| icfr | lawtimes.co.kr | 「주식회사등의 외부감사에 관한 법률 시행령」 개정안 입법예고 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1GUXd1R3FkbUJ2eU9BWTVIT1ZDZ2x6dHdOa3JVWmZ1VkxQby03V0dXeVJ3NzNCR1JaV2tjaTEyUTN2ZG5LdmozYUNQYXBjRlhSeHRJTWJmRUVpU09MV1dyWTZBX0RWOU5iLVdlNUJn0gFyQVVfeXFMUEdsbDB4aXg5dWhKMERoOS1NcVh4S3FBT3NRTXc0X0VieXpWZ1VKcWpSMTM4QlBTa24zQTRYSFZmVm1scFhwU1FOYkNSb0gwaWdZLW5sVVB5NlRiYk5NOXlWRk1tWXpBTl9uaFhVd2RPUS13?oc=5 |  |
| icfr | newstomato.com | (신외감법 도입 4년④)"유례 없는 감사인지정제 폐지해야" - 뉴스토마토 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SYVZyanVjZE9LQzY5OTdsWEtDNWhDMmxFZmh4eGNyYnN5RWZkZmNhdjd4M3Rra1FrRVh5dVFwem9CUjM1WkpOUlBaSUZ2ZzBzalJnaFN2M0tFSlQzaTJFeQ?oc=5 |  |
| icfr | ESG경제 | 공인회계사회 새 회장에 최운열 전 의원 당선..."신외감법 유지해야" - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5wczU3VWVubFMtUTdpOUI4Sm5XQUozYW9mVjRwQVY5TlEtRE5heC1nSnZrWV8waWZjNktsX2MxZk14TC1sRTdCdUxhbDdtZldlQkhsRElIVFBya25mLW5PLUFMd2xpR3c0X3VV?oc=5 |  |
| icfr | 한국세정신문 | 금감원, 상장사 내부회계관리제도 평가·보고기준 마련 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBvVVdNMHBLV3hMUzBpZTRsejB5VEp5d0w0UkhLbkxObXJGVk5mN3lDYW8tNUYzdlQ1UDd0cmZQZWsyczRXSWkyMXRINXc1VUQ1djJhODBHaGtoeC01eVE5eVFQS2g?oc=5 |  |
| icfr | newspim.com | '신외감법 도입' 회계사 인력난 가속도...시간제 고용도 나와 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9jN0V1bGFpbDFpcGJOcTRFR0JOR0lCT0ZKUy0yS21MQ1NQYVUwbHY0RWFKRUs4M0cwUVJsZEhuR2tGUjlLUlBDeU4zRjlWRFhpUjg5Ukc0VGY5UzNX?oc=5 |  |
| icfr | ceoscoredaily.com | 금감원, ‘여전업권 내부통제 모범규준’ 마련 - CEO스코어데일리 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5uT1g3UWpVTlBNRkRaZ0lXdFpDT1RuekF3QmIwVlE2NFJaTTJYRmZSaU5fRERFUWdoaldUc3BYZ05pU3h6RldDSFA3cUxpME1nMzRtMG1QWmdrNU1jcUgzRDM2WmdnZw?oc=5 |  |
| icfr | tfmedia.co.kr | 기업 재무담당자 70% 이상, 신외감법 ‘긍정적’…회계투명성 대폭 개선 - 조세금융신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5BeFRkTl9qUGNmOTNkX1R6UlcwYXZzYTFIc3NHdklsRGZ1N2NUd00yRjVmYUI5TDdNSVRwZlhxY0gxMHhqWjlnbk9NUWJqeG1UZU1uYThRSlM5R014YlJBRjB6N0lXUQ?oc=5 |  |
| icfr | investchosun.com | 두산에너빌리티, 회계 논란…신 외감법 이후 강화한 제재에 치열한 공방전 예고 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPd3hmMGM1TkJ4dFQwVkt5a3hmYmdZbmctQy1GYnpoR2JyUGN1MURsVWFyUWhtVENCaF9wUk1wZW5sYWhXSmp2OTBLeHFQN0pPRk5ESnZHTndNXzJzbmFjc1E4aTlzcXJOLUNKV3I0UVhhNXdFVS1wbUMtYmR3TElGVTRCMA?oc=5 |  |
| icfr | asiae.co.kr | [단독]기업 부담만 키운 신외감법.."4년간 감사보수 84.1% 올랐지만 품질은 '미미" - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5RMHZERGlUd2hxZmhqQjV6X3VTcjBBb1c5RG9UU3E3MldUd3VKTUxtTFBMdUt0YXFoYVFmSkJUZU1PdGpUemtDQktTWlpLUnktaEgtM1VPa3lvdUVkejJNbQ?oc=5 |  |
| icfr | m.ekn.kr | 금융당국, 여전사 내부통제 모범규준 시행...동일부서 5년 초과근무 금지 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzUkZ2RFlzUjE5OUZ4b3ZxOURwN3ZORVo1UWFXTDBrckdQREVSMmVpbUFkU0VqQzlHNkVVVjBvLWRPUURzenpUNkVjZXBrTlpMblpmMDdmWXFjcnc?oc=5 |  |
| icfr | ibtomato.com | 신외감법 시대…발등에 불 떨어진 코스닥 - IB토마토 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1wTnhJTjNyNlBDcXBLejBQRm16NmxYYjlGa2htY1poZkVTTVVMcGFkNW15M2xwMUFYRDZlLUN1SEE2M3JpT1oxZ3MtYlFIai1nWHdKTTlkVDB5VFlUTVR6MnAxVFJWendn?oc=5 |  |
| icfr | 머니투데이 | 신외감법 주도했던 회계전문가…'회계기본법' 제정까지 힘 싣는다 - 머니투데이 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9zZ2tGSkR1eU54TFk4RnYyTUlzcFhjbWNDdlpuTHkxNUppQnVQdHhQcjRtY1RsT2JkT0xudVpxdlVHSG9MSW9nWDhNa3FvRS1pUl9qTFlRcUtQMkRUY3hqSHphMTNRN0Yz0gFuQVVfeXFMTTlSZmpjcWZ5eDdQZTVwRjZPQzBmSXFScEN0bFlyanVlLUlTdGN2Mi10alpTZTd5ckVxei0zTGxWLUNPQTVISTNhb05PeUpXaFFwcXRHTzdUYm1xRG5zSDRLcUxsUXlVcy14LUhqQUE?oc=5 |  |
| icfr | joseplus.com | 더존비즈온, 내부회계관리제도 시스템 ‘DICS’ 출시 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5YdU02NTVNcUpacFpVMVJmT1YxZnR5amRUOFk4Q1hXM2VuZ25MZUc4U2ItbEc4ZGpUVmlFZTQxZ2tDclQxaFlTakp5eVptTHdkQThsanc0TFjSAVNBVV95cUxNSTNmUGJpUVlGTXlxODlYR0h4RXJ5eVdwV3cyMVdTN1A5WllFcVQyMEVmZ2FJZFpqVWRpNUlQcjJpb0tnVWk1RktqdEdxMDd1aU81dw?oc=5 |  |
| icfr | 매일경제 | “외부감사 대상인지도 모르는데”…감사인 선임부터 하라는 외감법 - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBfb3RIa3ZJZXVfMGlqNXVPSzh1bXhyMDdxRXY5Zm9tM2xselczNFhncmwwWGk3VE1McW5RZ1cwY0tydHBEdW5oRWpfUm9JMEVINFdhUg?oc=5 |  |
| icfr | core.asiae.co.kr | [Why&Next]‘회계사의 꽃’ 파트너 승진, 신외감법 도입 후 최저수준 전락 - 아시아경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE1GQ0paYVh4cms0bTZZVFotNGI5OUI2cnpILU9TVi1qZmZ1MHFlbnRrZnhRNUJ6Y280OGl4TFV0QkpTOGtOV0UtM2Y2Q1JvdmVJTmxLLUxobk9jLV9CM3locm1B?oc=5 |  |
| icfr | zdnet.co.kr | "중견·중소기업도 '신외부감사법' 곧 적용...미리 준비해야" - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE94ODR2UVJKYTdMMjEwVWZRRW9vUlFQdkc0enB5RFBiVTgxRjBKUENtLTFUeXpneU5nZ1k5THlfa05PZWdZZTAyZFFVZFBmaEt6MFlJY2h3?oc=5 |  |
| icfr | 한국경제 | 회계기준 위반 내부감사에 과징금…외감법 개정 후 첫사례 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5lQlUwNGVxRFhSVUUzSlRnemExbzQ2M0Zka3ZMS0pna0RFOFZVODRiLWJwN1Z1dF8ydS1JaEdFdXhHeVlUM3c3UHpXZ05oamt6a0NBY000a1NEdw?oc=5 |  |
| icfr | fortunekorea.co.kr | 글로벌 기업 깜깜이 실적 드러날까… 금융위 외감법 개선 검토 - 포춘코리아 | https://news.google.com/rss/articles/CBMickFVX3lxTE9GQnJfSm5OMk5pOWVUUC14aFBrQUJUZEJuMnVzLS01MU0tM3M5UzA5RzNPTnVfS21iUzI1QzZxNmU0a09iUG1RU0ZEY1hPdUtzNEFDME9pS1JqdmlFZkhULXUyWXh6ejZ5WU8xWTRmMFhYUdIBdkFVX3lxTE1Md0FkSEpRTmxlZENOUXBSRmtDMzBoZjl6dE1xTi1QcmtsN0d0OTR0NXhyVjdGUGpGSlc3dXpoRnNBQldzcWlzU2NzRlhsdlJieGhUS3o0ZUtFcnFTLWdCdmtDbmdaOVVIR0RRMU10LURKRXBIUlE?oc=5 |  |
| icfr | businesspost.co.kr | 카드사 준법감시조직 확대, '여전업권 내부통제 모범규준' 시행 앞두고 긴장 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9XcUxKY1p0b2VRblVXa2txOXp6OHpwcmRtVXQwMXpqNzI3a25KMFVaeVRqNFhiRWFBd3ZsX19rV0tJQmJDN3l6cHUtN3h4OGhhZVc2N3VKZDQwRjI1MU5fN1NMTjdXaUp0d1ZNdTVOY25IQTA?oc=5 |  |
| icfr | newsis.com | 초유의 오스템임플란트 횡령, '신 외감법 무용론' 번지나 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SR1lOd2VmanJnVW9FQXRwSVJYUlIzSkNnRndGNEcyRmlxUGxiUUE4VHkyZUwxbFZOMk1wMWZ0dXh3QUlkOXlUWHNvYlh2Qm80QlhOMGlydTJvTXNyQVF3N9IBeEFVX3lxTE1CUVJtSHR0MHpJa2JOZ1dtODNsZUp4ZlEtZ0g0ZEFpNDVzNHM5RlZndGdpS2xoc3hDcUVuOUsybGxVQUotSzJmdlRadEdPX1lhMlVMTzN2RzJaakNuWmJrZko3ajBfbmVNVXZ6eWpOemh4ZVNrOWEzcQ?oc=5 |  |
| icfr | khan.co.kr | 은행권, 내부통제 모범규준 마련...고위험 비예금상품 판매시 손실위험 정확히 설명해야 - 경향신문 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBUQ0l5TDdIX0ZNeVBKcWROYW9vZ0liZWJ1bzNGaVZhdHlDdUdYWm1xSWMtWkhQSUJ2LVMyOWQ3NU4xRWhCQ3R3VVBsMWJhMklxYUpJTEhaZ2d0d9IBX0FVX3lxTFA5X21XQUxJSnI1Um9ZaGNScHFsOFYtQ2xRQjMwa0hUQjJoeU5NeWtpVURONTVnSkd0cTYtN2ZZSFpmd0RLTWRRa2NpSzdSdmFzbU9IMG1TT0dzYU9CT3Fz?oc=5 |  |
| icfr | crowe.com | 외감법 시행령 개정안(금융위, 2014.3.24.) - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5VTm1YRW9LcGZYRnJXLWNYcGhVeTZDemhhU2J4c1dBQ3NEeGZsaVNwYkxxNEZNS1lzNDlRNTFPamhNY3Y0T3RvdWlhdmRIWjVsOHZMTlB1RUE?oc=5 |  |
| icfr | investchosun.com | 올해 외감법 전면 시행, 표준감사시간제 도입 등 실무적용 진통 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPU094cWNReEdYMkZncmkzdVR4eXkyX1BITTU2RXlEZzhBdDc3eVRSM3B0LUJ3VW85dzFZVF93NHBIVEdXc1ZqdFRXUGN2R0VlQUFadkw4V0ktTVE5N2t0clhDZ0NneUxWa3diWWExT0FhV21GVmpiZkxtN3JmSmo3MnZiRQ?oc=5 |  |
| icfr | 한국경제 | 新외감법 5년간 감사보수 급증…"중소기업 회계비용 부담 심각" - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5ieTJMTTF5dmsteU5Vbk9DTWR0LXI2REVHb1lTZTF0aDVPMVIydTN5bGV4RU9hRDFOeE5jejVaNkF6NlRaVXpuY0s4eWZmN25lY2pyeUpxZmIwZw?oc=5 |  |
| icfr | byline.network | ‘신외감법’ 적용받는 유한회사 – 글로벌 빅테크 기업들 - 바이라인네트워크 | https://news.google.com/rss/articles/CBMiTEFVX3lxTFA5WXBCTzF6LXIyb3R6MDNzazViYWVBNzVjOHVCMlJncXdyUTdxQmdmMTFPNVpNckVFYXBlTVp5TkFZY0MxcWROUy1NdDk?oc=5 |  |
| icfr | dealsite.co.kr | 新 외감법 11월 시행…감사인 선임기한 45일로 단축 - 딜사이트 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE1NaWU4UmFfaG45YU96emctbzJraVJoTzJ1Z1pWdUJiRE1uTHFkOExPejVSMDdWZzJpRHJUbkpkMTAxT21NY0Q0Nm13ZXZZZw?oc=5 |  |
| icfr | sisaweekly.com | [단독] 금감원, ‘선행매매’ 하나금융투자 내부통제 취약점 조사한다 - 시사주간 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5fXzBXR0Z0R0h0TVJsZmRvcFZEZ1hmc0duTDNNb1lRMGN6RlBPZjB3b1M2a05IZm1saXlhM0M3SFNWVU9uNTQ1WDNQRHNDUXBwa2NwSUhXemlsblZZWThTeFdrSWNYQXFxRDVqRQ?oc=5 |  |
| icfr | paxetv.com | [1분 영상] 최운열 신임 공인회계사회장 "회계투명성 높이려면 신외감법 유지해야...감사 비용은 투자" - 팍스경제TV | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9tWWdmYkxZY2dXTDVBV2xJeFUtLXU0S213RklleTJDZUlCd0ZSQTFyc0FPdjVhYXBGZjBQTXNaUHNsYXpGMzZlMWNMNGMyVlZSNWc2WEd6c0NtX0VibnVjVXphVmdpbldj?oc=5 |  |
| icfr | zdnet.co.kr | 더존비즈온, 내부회계관리제도 시스템 'DICS' 출시 - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE5ZWDVfQU95b2dIdy1LZE1MZWxXRUNPY3gzTUxjLUNMdDVjU0draEpfMWZJOEJzN1gtb05BVUZiNE1xODV3LW5TTmR0VnA1YnJYV1ZhbEZB?oc=5 |  |
| icfr | 매일경제 | 삼일PwC 윤훈수 대표 연임 신외감법 회계품질 강화 성과 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE83a3Z3OEV1NUlXYkduTHJ6SkRldDk1V0JyaVBXdTNqdlFJUnNhVkZybkdRekhNTHFUOVFNWGVvNTVyZzRwOVh6b1dxZU9jM0xQ?oc=5 |  |
| icfr | 매일경제 | 신외감법 적용으로 2020년 달라지는 규정. - 매일경제 | https://news.google.com/rss/articles/CBMiU0FVX3lxTFBXT3J2cVgzODYtbnFFZkVxcHVsNHYtd0R5LU54SmRyWXFBTy1UWnU1dHJQYUpoSW5tUlRUTGM2SHc3b0dtN3JPSnBxQUNTSUVwcXhR?oc=5 |  |
| icfr | infostockdaily.co.kr | 구글·애플도 외부감사 받는다…新외감법 국무회의 통과 - 인포스탁데일리 | https://news.google.com/rss/articles/CBMidEFVX3lxTE9Kam5CNFJQNDh2bVZEZ1E4Wk82MURsd2ozUGlwWWNjUXhHWTQ1bTV4ZVJPdGlPN1pKWTlSX2ZkS3hoUVdtbUV1LUtxWHIxcEZPZGVxZEs0TERQZkt4NnJHM3d0NTI2NTRJaVdGRm0zc19IMi05?oc=5 |  |
| icfr | 한국경제 | [한경 CFO Insight] 신외감법 2년...감사비용 70% 폭등 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBCc1VNZVE2U181NVZDQzlZYnpVM2E1MEtxdXRDS00tUGVlN0ZSTFVzNTRhWFQxc1NKUFFtYjVKWEFDUmZkZVItN21jdkJvSFphVUVVY19QNVVlUQ?oc=5 |  |
| icfr | news2day.co.kr | 한국캐피탈, 내부회계관리제도 고도화 나서…투명성·신뢰성 제고 - 뉴스투데이 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE1fVjl2UnRnek5jelpoRk9reU55VW5IR2ZuSGpGbkVzNkVuYllnbExVWUZlMTU0N2JLalhEdmhwSmtPcDdYQ01ua3RJTkU0dFBxUVBQdEtmdHBaOWl5Z1E?oc=5 |  |
| icfr | etnews.com | 씨에이에스, 新외감법 대응 위한 내부회계관리시스템 'ControlWare' 재출시 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE03bTFIY0VhM3FDbE83bncta3kwdFFMNHFpY1NVb0lZV3drZWpOWUViNzZSekhXM0VxVmJCZ0VPSmdHQTlocUdkY3IzNlNTQQ?oc=5 |  |
| icfr | newscj.com | 금감원, 여전업 내부통제 모범규준 4종 제·개정 - 천지일보 | https://news.google.com/rss/articles/CBMiakFVX3lxTFB0QTlNOVN0VHVIT0FTSjljVGVFaGkxV1BCYzRZZnFWNFpCZWMweHFnN000WExSTXhlN1FYTlhZRlZHa0xDcElIa3l2cWF5LXdITktTYjNZQVNYOWNFT3ZPbEEyaXM2MWp5R2c?oc=5 |  |
| icfr | newswell.co.kr | ‘신외감법’은 분식회계 때려잡았을까 [사자경제] - 뉴스웰 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1uanRDX2xxdzlFYkx5MHQzcGh6YlUyWFlBdEl1ZmZNbU9KVVptbzNaNEpFWUFYN3BVd2tXdGpUb29hODR5RGtuaVlsaDVhdS1xY3IzZi1wOUZxeWdrVzk3UFdab3I1MDliLVNB?oc=5 |  |
| icfr | joseplus.com | 세무사회, “외감 대상법인 확대 골자 ‘외감법 시행령 개정 재고돼야” - 조세플러스 | https://news.google.com/rss/articles/CBMiU0FVX3lxTE5OQkNBc2ZGSmhIWWNBQURUNTFsbE9rSEhmSmxKUjNJMW1kX1BLc2RHM3FHejZTdklQV285dFZaUmV5aTRuaU4zUWRfa0NCTXJ6RHI00gFTQVVfeXFMTk5CQ0FzZkZKaEhZY0FBRFQ1MWxsT2tISGZKbEpSM0kxbWRfUEtzZEczcUd6NlN2SVBXbzl0VlpSZXlpNG5pTjNRZF9rQ0JNcnpEcjQ?oc=5 |  |
| icfr | businesspost.co.kr | 회계사 영입경쟁에 몸값 오른다, 신외감법 도입에 M&A 활성화도 영향 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTFBKcW11cFF6SEtOWllzdXk1WDAyaF9Ib1V4RXNoRjlZOWFreTRfWkd5UGtwci05TzVJREE0SDhfV2lOZllIQV9RWm9rblNUM0FuMnR0RXBTSDdsWnN6MjZrbU5qQkE1Y0RiMV9Wc3AyWnloTlE?oc=5 |  |
| icfr | ajunews.com | [경계불문 DX] 신외감법 시행에 ERP 회사 더존비즈온 바빠졌다 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5DUVhuQ0cyWmN2YmtERDB3aWRYTmVGMGlfek8yQ3lQTVpkTFdMLTZKVkpqZDN6RnhpQUhLcTVUa19CdlROS25TdUdkcU9rc0IyNkRYMUhKM2tIQdIBWEFVX3lxTE5NT1pQdWFtT0RrNS1SbG1Fdmx1SmhJYlVMcjQzSmpMenpNbFhtUWVNZldfc3FyekduZTkyakl0YTlHZ0R4MkZxN002Zy02cWV4cTlGMGlfR1Y?oc=5 |  |
| icfr | itdaily.kr | 더존비즈온, 내부회계관리제도 시스템 ‘DICS’ 출시 - 아이티데일리 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE1CODVGNXBKQjRGMjhVY1pUU3JiQXIwU25Ga2NkeU9IR0xaVzlwYXVxdkZSeFVWWG00WXprcHlIRlM4R0ljbFhvWmFMeGRPTlRnbm1uT19JWHdrS1FzdFhTbTJjZEU2QQ?oc=5 |  |
| icfr | fntimes.com | 증선위, 외감법 위반 현대회계법인 회계사에 감사 1년 제한 조치 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE1ySlhLTlhpYk12dzAyVFdWcExWd1N1R2R2ZDdDZXpvZi1iTUEzTW1YMlZPR3FfRGxfV2p5SnJiaElfSDduUmM2VkFPNnhmQS1TbEk2WlY1TlFzRlpiTGdWNDMxeW1ERnBxNjBBREk0ZlZHQUtyanFGWFRYQVE?oc=5 |  |
| icfr | donga.com | 카드사 고위험업무 5년 초과 근무 못한다…여전업권 ‘내부통제 모범규준’ 시행 - 동아일보 | https://news.google.com/rss/articles/CBMidkFVX3lxTFB0NUVYMHh1RFBxTUpQTG9IbGVXRkRKRGQzcFdBanRCWUZsbkFlU0c2ZTVhYTdCWDZwRURKYkIyN1hIY1JtYjJyVnVBaW5VMWdteFNvZldWQkhlTHdrdVgyQlgzb1IzcW9uZlRtSGZXaXBkcnd4MFHSAWZBVV95cUxNMVltbFQybjRZSU5tN2w1X2ZOeWFnZ3gyVVFrTkJZTUNiU2NIZjQzc0JOYm40VlNibDVjYXZhTVNZRlgtMU1kWG05WUMzWVR2VXdoRk51QS1nc1JNR19MX3BEV0V5cGc?oc=5 |  |
| icfr | 서울경제 | 카드·캐피탈사 순환근무 강화…금감원 내부통제 모범규준 정비 - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5yMmlfZHJmeGF0N3BFaW0tS1NmZUZXM2dEQXBCUmM5NHV5aEJwcXNCN0Z4bG5ZWlhsaGpuU3FGUDgwQlZ3NTRWM3R4QVRVUUcyVHfSAVNBVV95cUxPZ2JSaTVKelZ2S2NNQTQtNzRyaHQzODQ2THVqOWFOVHhVaEltN3NpdmRfR3VIaG9WZzRXanRaOWdndkJHYUFMWDRXUWh4NS1HWVFoTQ?oc=5 |  |
| icfr | biztribune.co.kr | 금감원-여신금융협회, 금융사고 예방 '여전업권 내부통제 모범규준' 시행 - 비즈트리뷴 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1lVGxvUjhBejhNT0I0M1R1QkY2czc3VUxBWWFoZjAyeEJycXJtNGxIMFdHaFppOVlSX3RrU3lqOUdtYkE0cGZmRlNJaVBIZW10ZVB3VnJQTFRYOU5WYkZ0WDlSN1pPRDBmVEJoVEZDdVQ?oc=5 |  |
| icfr | fntimes.com | 금감원, 신외감법·K-IFRS 제·개정 내용 설명회 개최 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE51eTFBa0dYOXQ5UEt2bmF4SFUtZ0cwS0l0NjZRSUZTYlQ5d01iOGNPNHBQTTBvQTA5N2lycVJYc0s3NW16T091M2xmRjVydmRJekFheUU1TXhvZU94MXNaZVBvQUVMLWtMUXdvWkcwalR4NTZIbUpnV1JSZnA?oc=5 |  |
| icfr | fntimes.com | 신외감법 시행 4년차…감사인 선임제도 위반 기업 전년비 177%↑ - 금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE1scHBINWVyT3R0NmVEdzNYeVAyLW9qaEJic2JFSjlJc1ZHTHdydzlYOHJQRXh3X3Rqa1RqcVlVM0tYREQ5UjBhMUNVbFAzQ3JyTU1obGlkeVRSM0tzV0NSMkcySy1vZlM4TWwyQUplTWNOcWo2aWg0NC1DcVE?oc=5 |  |
| icfr | fntimes.com | 신외감법 시행 이후 과징금 증가 추세…외감법상 204억원 - 금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTFBCWC1kVEs3cUJ3RFQ4aGw1OVMzaGhUMGhHcUNGLV9zV0ViMmI4MUlBZGt6ckV1ZVhTcEE3WVJ0ZS1fc0JId2d2RXRibUI2S2w3bi1ESFlBM1J0QkQtZ3NEYzJla19pc0RGdy00TnRhWkpISGp4dFU1aExZazY?oc=5 |  |
| icfr | fntimes.com | [프로필] 최운열 한국공인회계사회 회장…신외감법 주도한 전문가 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE4wWUZmaWJVbHVCRHNmQng0VFYxZG9kTGVuQmhqSmtlekt4MEZtODRIWTU0ZjhYczd1dzZIaWlCTzJBNURnWVJqRmp3ejA3end6ZUZMTzZtbkxYMmV6b2dCQWJKVGRjc2QxV2dUVUdSSWNydy1YdndvbzBZTWg?oc=5 |  |
| icfr | etnews.com | 더존비즈온, 내부회계관리제도 시스템 'DICS' 출시 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE1iaUMtMm55MWd3dEp4WUpqdWpyUW5qSHVTNVBPQ0dhYUF6S2xDdXlMX2ZkeU5FRE1ReTdycWMyeE9rSHc4amZrSTdnV2Jtdw?oc=5 |  |
| icfr | 일간NTN | 외감법인 주주 500명 이상이면 정기공시 의무발생…"IPO 예정기업 유의해야" - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE90S3ctZnFaZkQ2T0t1VmVXRWNnS3Y4ZjUzVVJPalhHbUxuU0dtWkZiM1l0R1RHZlNsdU9SZXlMaE9hczI4al9rM2ZKazljbmhSN3lXVThzUkV1ZF9iZWpRemVPbENUa2RFd3c?oc=5 |  |
| icfr | newsis.com | 금감원, '알기 쉬운 신외감법 가이드북' 개정판 발간 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBUTld5Y21uSHZJQ2lhMTlHMDRvNVBQVW1NaVRZbEtIdW5JcHppMHlEV2s4YTQxX2RYb3JrQmtWYS1DN3RZUlV4ZERXQmVuaGpqTURVQlpXbWJtS3pQTzZSddIBeEFVX3lxTE41OFRNcWhBbGlfVU02TVh6cXJnZmhCb04xTXdEaGlzNmUwYWMzNkI1MG11YkQ5TS1kTy1GaGxtdjdCTEZPV0FXeWtkVXRlai0tbmZUSDBUbFJvak03VWhqRkRENDQxOHFnSlhqbWprM21fT1J4M0MySg?oc=5 |  |
| icfr | 매일경제 | ‘新외감법’으로 상장사 회계법인 교체 쓰나미-삼성전자 감사인 누가?…빅4 판도(삼일·삼정·한영·안진) ‘흔들’ - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFA5cno2VzNKMGd0UlJ4UjI1Q3hSamxObEItQWNqYThZcElJYm4tR25UZGVOYkhVNUhYcXBMNlpGV1hLQ0hOQUZnck1jdFBHWXlLcXk4Vw?oc=5 |  |
| icfr | sejungilbo.com | [재계리포트] 新외감법 ‘그룹 연결회계관리’ 비상…더존비즈온 ‘EFIS 10’ 주목 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFAwMkJtZHdlX3lNSUxIMWRMMkNZb0tRbjJkNHF2Sm0zbm5GeFdjeGE0R2RRRFhyX3FSbXJRTXpPVmpBSHlKR0R2NzVPTGtES1pTZjhhd1hkbjNzQ0dXZGFxWVZ4dnZaelltNnZ1Zg?oc=5 |  |
| icfr | m.bikorea.net | 더존비즈온, ‘딕스’ 출시 - BI KOREA | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1oSE9NUDlTaGlDenVfdHhWYVZMcVFJSUxGUU95ZHAtNVh6Q1hQSlZSNmVFM3RZWUdDb2ZfZmFnNmpyWm96RUVGOFBWM0RBdXlISlBuSkt2QU9weEYybFZMUkF0TUE?oc=5 |  |
| icfr | 서울경제 | [시그널]삼덕 '新외감법 수혜' 업계 5위로 컸지만…허술한 내부통제로 신뢰 흠집 - 서울경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE1wcVNrS0Rqd20wX1JaekpRX09kT1NaZmRjY2xBY1RqcWQxM2NzMlJ5UVpUVGgwRHBNOVR1WWlIaHItYmdCSXp1MFk3WGRyY29xTWVZTUNpWUI5dW5jWE9LZFZR?oc=5 |  |
| icfr | biz.sbs.co.kr | 씨에이에스, 외감법 개정따라 내부회계관리운영 소프트웨어 재출시 - SBS Biz | https://news.google.com/rss/articles/CBMiU0FVX3lxTE9CdDhZWEJKNm1ZdWRTcDM0RndZMkY5dGo0cjZCU3RucHBFM1BVeUk3cVFzMEF6WGdMWC0yNEsycTNJRWtTYlltcXNIa0pjaTZDaHhn0gFYQVVfeXFMT3lNY1Y5VUxSOHVnU0ZiWEZyb1M1V1ZMVElxZnIyU0U4TlEtTHE5aHVwekdxU2p5amVVcDYtaWpzcHBqUl9JT3RyM0RELVpKTmJ1RzJYSGszUg?oc=5 |  |
| icfr | fntimes.com | 삼성 등 금융그룹, 내부통제 구축·통합 공시 도입…감독 모범규준 5월 시행 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE5GRTk0ekFOakRta0tINzdwNTFSQU1yb3hzNkRKbHN4dkxVSkwwWXRHa3l6UVBSdFdBV2JxT2JGV2tlbzQ2RU1nUGRIdDVYVTNPWmh6eFJZT2ZaUEJVWGduZXdOOXhiOFFCaWJhQmktelFFcjJ0U3FJS2lpQ2Q?oc=5 |  |
| icfr | 파이낸셜뉴스 | [인터뷰] 채이배 의원 "외감법 개정의 주역이 회계개혁 완수해야" - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE9wdUF6OXdLMktRWk9RTlBNaEIybnUzb1NaYmgzTkZ6Q3VLcndXNmRCQlhzeFhyTWFBZnU5WXVIVl9aQWplZFdnT3ZReGkzaDJDMTNVUkJhTXhndw?oc=5 |  |
| icfr | mdtoday.co.kr | 새 외감법 시행으로 상장폐지사유 발생 기업 증가 - 메디컬투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Ial8wQ3JZWnhiVWprVkhOMV9JUTNyZXk5Q01CMWFsbXBReURBN1pJd2xsX0VhY2JmMEN2QzFVZlJIc040bTZkLTEtVzJ6UzYtdWFuTlhsOHlHUlR1Y2l5R1QwdGh5bURtLU5MdQ?oc=5 |  |
| icfr | sejungilbo.com | 전규안, “신외감법, 기업부담으로 작용한 측면, 기저효과 영향 보수정상화 과정이다” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBsRWt5LS1Yb21JWFRMNUJGdHdJSUdrbnE4UFktTTV5cjNQZWpFN2x0aXo5VW5RdjE5NUtvSXd1UEJ4Y2lUdmtDZU5Gc25NcHZoOUt3bmg4VVZDNUIzU2w3eTE0NDNQQkhkMXdQZg?oc=5 |  |
| icfr | koreatimes.com | 뉴욕커뮤니티은행 시간외 주가급락… “내부통제 중대 취약점” - 미주한국일보 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE00RU5BZlV4WWcxME1wMkxFT1dJdG9HUFNwNW9ybFdVX01pbDYzbXcycGpKUjRkendXc0FtcmpaOEwyUnJjT0NBRDlabmEtZ2VqellSOA?oc=5 |  |
| icfr | 일간NTN | 여전업권 금융사고 예방을 위한 '여전업권 내부통제 모범규준' 시행 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE5YVW5sNE1GN19VOTFHTVd6OGxFWE04LTA1d09Id25RTVd4VVhiU2pQdlAwRGlaUklEZjRzOU5oRDZJWmdDTGJ3ckU4U3Y5Z2t5OXVEUF8tdnY1WVFHQjFaeFYzYzVxa2RjbFE?oc=5 |  |
| icfr | ajunews.com | [기업쇄신]최종만 부회장 “신외감법으로 회계부정 어려울 것 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE04aDRvZjFQWkc5Tl94eFpxYmRaWFczbG5VdHBGREhIN0JaSy1MRnBqZ3hTdlpodmItZHhrR2lsRmpWRTdWdTZkQ0FYUFZkcndwNDF3QnRPbUY3d9IBWEFVX3lxTE8zdlk3LWJBOFZWZzVRbmtsWjhUNU1Sci0wazNJRVZtNDA4VXEySXBzWXhPcWVibmhGb1FDc2hBQjFpSm5PTU5BR2o2VlAzU1F4c1Y5YWtZYUQ?oc=5 |  |
| icfr | sejungilbo.com | 외감법 시행령 의결…재무기준 감사인 직권지정 사유 삭제 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9PNU0zR3U2TVgyaDV2dURKYjFCUEgyeUx2NU9xV2pKaDVWejUxMXJxWXJuR2RKWFpKb1NIMndscWNnT21IWi13dEh1MHYwM2FDTnNzVGFTVHRCbG50THdrOFE4MkFkQlU3YkIzXw?oc=5 |  |
| icfr | sejungilbo.com | 더존비즈온, 내부회계관리제도 시스템 ‘DICS’ 출시 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE8wbVA1bV91THUxeGRfdFo3SzItRkQ5M2RmNDNFeG1QUzZQS0ZQR1RFemphaWRHcVlnbWZHN0FlVy0waWFuMlIta2EwQWJOdy1qWWZIV0drcmJWTEFSLXVpZDZrQVRsQW1YeDBJUg?oc=5 |  |
| icfr | biz.heraldcorp.com | “신외감법 시대인데…” 여전히 60위 밖인 한국 회계 투명성 순위 - 헤럴드경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE9FSG1PaDBKX0YyUGxNMU5ZSzhEbWg3SDB1V2JzUzV0dEJ5Rkc4U0xMaThpMkVRako4bm44NGY3UVRMUjZBNWdIRDlYSWNMREhqeElEeA?oc=5 |  |
| esg | PwC | 지속가능성(ESG) 공시 제도화 확정 - PwC | https://news.google.com/rss/articles/CBMiqgFBVV95cUxQZFhyeXl2dTMtUEhMSDJRNHlmWGhZVFNuVGt2SzBTYnRzNTJhQ21NVlAzRHk3Ym9ESl9MbWZibnh4aG15V1lnLUdId0ZBY2RqR2VZd25QbjNhSlB5M19wQk5JcXdGVEdpRkFSYjZvRDFRSzRlNVNjSWtQQkV5UUlfSWJoVGFlVTh0MUsxYVZoQmp4MWhDTWxuX0c0V1EyV3B5SHBjX0dZRGNWZw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 미뤄졌던 ESG 공시 의무화, 2028년부터 단계적 시행 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1BdXB6anZGSm9NNDRObEsyRjJJbGJlOUxnWk8yOFVUVXRsLTAxU0FMUDMwMXo1TXZzakNuanlEeHBaWnpFLXRWR3lXZ0ZJemhIcEo1MDVDX3JONFNvN20w?oc=5 |  |
| esg | KPMG | 지속가능성 의무공시 시대, 기업의 공시는 어떻게 달라지는가? - kpmg.com | https://news.google.com/rss/articles/CBMibkFVX3lxTE1qWkg4MnRXWGhoQ0RHdFdwMlJOUTg4bm1FSWtobWw4X1JNdE0tTUlndWJ6QmktSHFidGgxVUFxQVBQeUhNbE9VTFdvcTV1OXVWYTdObFhLdElZYTg0NkQ0MUwwN0ZabGlVU3hMeWFR?oc=5 |  |
| esg | ESG경제 | 정부·여당 ESG 공시 입법안 나왔다…제3자 인증 의무화 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE44WUtnTkREZjU4RzdtSFZIcG1PcUo2czNDX0RKdWFITEVsZXppZDk1QU5aS0JMdHRfTVFXOGR3WjVNc3R4eVNKZU9GeXVuNVplZkFIdjhwRmhTcGVxazZxeTNDSzRZbjQ4MUZmOQ?oc=5 |  |
| esg | lawtimes.co.kr | 지속가능성(ESG) 공시 제도화 방안 확정에 따른 기업의 대응 전략 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFB2aGRwZ0x1V05meG5NY3I0ZFUtSmQ5bkZQSFN2c19wbzAxNjVZVzRNRElMSDdhWjJPeXdPRUd5Q2RBcWhwVWtQbkxka3FjQW1NOE9IR1dFeGtta3N3YVdOSDZzcTB3NFZjbVd3NHdn0gFyQVVfeXFMT1hzSVFtUURPX2hWY1VYeXYxS1I5OHUxQzE4enl0eFhLOGlFek5tdGxIUWRMNkpyYUdISm5mbmRXQ0V4WXJmT2xmR1J5eno3YW9pamo4MnpoVlkwZmVtLXh6WFRGRjJkd29iRVdJNzAyckRR?oc=5 |  |
| esg | lawtimes.co.kr | 금융위, 지속가능성(ESG) 공시 로드맵을 통한 제도화 방안 확정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9HODdkYURIX08xRXZZWV80VG1LOExsYUlhYnhpbUlFWlJ6enFCM3ExRUdkekhEY180Sk9OS3lqenJhQmZ0WHRuVENaVWEyWTZQQ1lUTTkyUFgyT2pxdC01ek1JRXpOWm1hZXhPNTBn0gFyQVVfeXFMUFdFT2FsVlNLc1UyZHRRQUdzOGgzN2FXSWs4dnpXdncxVlMwbUlvRThTNi1OZldobktzSkVvS01PUk1IRHNHWVFXdXh2WXVHZHBMaUlRb1RkeGFBbjJnOVFhZk5pNmloSXp4OFBIdlZpTFV3?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 또 연기…국회 일정에 당정 협의 보류 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE10b2lHcFJxSk1ZN0ZNMUZFLUxzajM4XzktSUZzU1NaQ1B2WDNGX194UF9EUnVOZTJPcjBjTC1FbDI2R0xGSWFQTUc5d01xZ2NVRWZQVEwzcXlQQXM0aFFUYTJmS09iSGZjX2c?oc=5 |  |
| esg | joongang.co.kr | 2028년부터 자산 10조 상장사 ESG공시 의무화…재계선 “기업 부담 가중" - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE00a0pwNnpEYU9UbzdhYUVGWThwVlY3OUlmRzVLaFM0azBDVkpHMGtDMVpPODZuZGJIbTJ4ZEI0XzRiMnV3aXpLbmk0T0QtcU95UXUyVWln?oc=5 |  |
| esg | joongang.co.kr | [사설] ESG 공시 의무화…기업에 부담 떠안겨선 안 된다 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1hOUU4ajk1NHRSRnpIR2FqQ3FvWjNqOEJFc2kzZW40bjljbzVTdGg5d29zNkpQcTQtSWRMVkhsXzc0V1RWc1VsRWllN000NmtwS0NHT1Vn?oc=5 |  |
| esg | 한국경제 | ESG 의무공시 본격화, 기업 밸류업 골든타임 왔다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBMMkdOYi1ka3NqWVdLWHZPalRkcWplcUhuOWw2ODJwSTF3SUtUd3AwTlhhc2ZQZElaczlkdjRwSnotLVFyLWtHaDRIdG9RcW12VDB0UlRNNFk5QQ?oc=5 |  |
| esg | 임팩트온 | 이웅희 위원, "ESG 공시 로드맵, 당정청 조율 단계"...상반기 발표 목표 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1FSV9UekJiTzFXSUd6SWYxOWpyY3RIMkFSajZFVC1GYWJhRjYtd3JCTTBkbEpQMWJkcWNpRjN3LV9HSDBCWnFlUE1BbTJpQTdGZDBfV2pwZV85SWN2YXJNN3Q1WmhaODlYYUE?oc=5 |  |
| esg | electimes.com | ESG 공시 로드맵 확정…10조 이상 코스피 상장사부터 의무화 - 전기신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5XUnhUekpXVlVFZEFuR0ZtdldTYlhvX1A4Yk84UVZqc0xCLTVYQVlTT2wwLWZRUkNGb0FpWTZaeEJzUFNXWVpwYlFJQUhvTmR3aEtOS0FKeFVvQzBiVGJObkF4X3phc1VScmJMQdIBcEFVX3lxTE5HcHpjSzJTMnQyakNLT190LUVLX3ZGNXM0LWJKVzA1cXlHcjhVc1dWY1V4OGFrcG42REdfMWJRVmlXVUcwZ2JYTXE5ZE1BamduRllrbGZReTBqbjRUeWVQZUl2cEdfZ09CRVFRemlvS3Q?oc=5 |  |
| esg | edata.ekn.kr | 2028년 ESG 공시 의무화…10조 이상 기업부터 적용 - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9JT2doTTBTd2habVdUZVAwSWx6bWZnS0txQnF3SzF2U0ViU3d6TFMzOHBWa2FzMVBoUDY2cF9BRk1RQnZPekpZN2ZDMjdMYnNxcFg0ZjhFVElIY1FtbGc?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] ESG 경영의 주객전도, 보고서가 아닌 운영체계가 필요하다 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9tWktmcTYyVFQ0LXlXN01SNUFBUFB1S1MtY0NVaXVNMUpxd0d6aGFvd0EycU95Z0JzQW93Ul9OQllDRFBTcDFsUjdYZzhfLUVreE92LWFwSmtwd2tpaHJB?oc=5 |  |
| esg | hellot.net | ESG 공시 3년 유예에 안심? “지금이 공급망 데이터 준비 골든타임” - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE5iaGx6SGNQX1VPUDZ1cEJqcmg2T3FjM2JoRnV0d2hHWVRuYm8xaEhDd0FnVTItSHphSzVsWmpxd3djTVN5dWtGS0RtajZhTU9IT0ZySFFSbDh2R3pPLVFv?oc=5 |  |
| esg | etnews.com | '자산 10조' ESG 공시 의무화…상장사 부담 커진다 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTFAxclQ0TTYtZDdKc1VBMVhrVlhhZ0oycmdLU21rTHUwWk1UNTV0aUZzREZQa1FscWRVQU4yc0dFajJ4QVFpV1ZEUldBeW5YZw?oc=5 |  |
| esg | 이데일리 | ESG 공시 의무화, 10조 이상 상장사로 확대…제도 안착 시험대 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9fZ280ZEZXcEFOWWxXV3Z5X2JXcGczQTRPcUNvTXVDdW5hQmlhZEVLTVhJZ0VRYnpJTHQ3cHdlMjg5QmlYZnBWN1BDU2hWZDlRMW5ub1lpMmk4QVFoODZpcndnVE1PcHU5Qmhsbmw1eU5iWHM?oc=5 |  |
| esg | hydrogennews.co.kr | ESG 공시 의무화 앞두고 '양극화'…중소 제조기업 지원 관건 - 수소신문 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5kdXpRWlJQTVRseXpxamJseDlTZ0NHOFNmRm0tYjFnMVhVcVc5RXR4SFRMUHVZZ3dLajYyX0pQMHBCWFlkS1FITkFHWmlxZlZ1eEljVWQza2Z0QjU0V2s2NXIxSF85RWtOSEdOMW9SU3XSAXRBVV95cUxPQi1BNnFqNThPQXhiQnp1SVlNTWJuYkhDMnBjTlJGYXJVX195V2hkbkpQSFpsQ1hLQlBsUTlRZHVJeE5jNElZY3NUTzhNT0pLeXl5d0F5R09rcG1INE56dE8xbnk0aXZqZFRnYkRBLXlSdjhmSQ?oc=5 |  |
| esg | ESG경제 | [ESG 신간] 'KSSB 법정공시 전환 2026' 실전 가이드북 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBrUzRGU3pWdmpXamtLdlFab3psaXNSNWQ4UzVhTm12SDlsNkt1U2xxVFY0VFVGY2JScGxPX1o3cGRaY2JqSlJWT2QxRURKSGItTWVyLW4zY2h6bTNRYy1EOS1YUE9wUWJxamd5ZA?oc=5 |  |
| esg | ESG경제 | 이억원 금융위원장, "ESG공시 일본보다 적극적인 안으로 확정" - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE83TWVDTHh5Y091YkphbVBfemk1R01QbXE2RXh3dWowb3JvTDBZdnhJVTZWZnZFWC1Ld2tXcUFnc2o1b0pXQmlFN2lNZlJGRS1LTUpfdW9kN1dvVVd2OHI0bnFNaU1GUTZINHdYVw?oc=5 |  |
| esg | 한국경제 | 자산 10조 넘으면 ESG 공시 의무화…상장사 부담 더 커졌다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBwMjd4R2ZGNDZMejN3dFVaVy0td3k4LVRyMVBjZGw4RV9Bd1pGNWprbk1XVERmUnlYc2toaEZtUVNVRXg2T1BuQVFqZFpGdXRNWWgzQmJ4QnFEQQ?oc=5 |  |
| esg | yna.co.kr | 이억원 "연결자산 10조 이상 코스피 상장사부터 ESG 공시의무화" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBoQnh0am0tSlNDaGp3WlZvdHV6LUYyOWZYOXVkcEN4clo0S2dCYUJ4bmxROWJCZU1Sc2NQa2Jtd0hic0txM1NRaHo0dXlOSmxvWU9hWF9pR2VTZWPSAWBBVV95cUxQeGtfQmVIWGQ3ZVlhV2VRM19SbVRMWlUyWHBYMnFVLWlfbTdlaEE0VHpCQlR4dFI4VkxPV3BCNkNWWHlkeWgyTjdDQmtjclBfMWRDbmJETHQ0Q25YbkRJWks?oc=5 |  |
| esg | ESG경제 | ESG 공시 로드맵, 첫술에 배부를 순 없다 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBPX2hhTW1EMXNjREQ0VUNMX1JwMmNuWERxcm5QQ25RMkNvM0VaTXR6aGwwVmtvcXF1YnY3aWYtUGtsNW1ibFJ3QUtETlVEZ3AxU3lwU0tIam1XaHdvd3pTcXVBQ1BOYUktaWs4VA?oc=5 |  |
| esg | energydaily.co.kr | ESG 공시 '법정 의무화' 추진… 지속가능보고서 제출·검증 의무 강화 - 에너지데일리 | https://news.google.com/rss/articles/CBMickFVX3lxTE41X1hTNERSeFU0a3VfQ3duWjBQVTROSGxxcVFYem9MbVVnaTRfb3JtNGpNSmR2dk1RTmdOd0FPZGJkX2lPaWRnS203R2lYVUw4ZmFPc3JRVEtJUXk1RHVSNGI2YTRnZ3dNc0F3QUoyaW5NQQ?oc=5 |  |
| esg | greened.kr | ESG 공시 2028년 의무화…건설사 4곳 첫 대상 예상 - 녹색경제신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1nVjVuUEFfNndhRDNqdndTXy1VWHVwc05Xbk1zVFpCaHo4SjItamNJeWlpZE5faTVwOWlSb09iV2ROYVFHMHV4U3JzVlAwVDNiT0dVcWUwMkFVMldHY0dRQm92Y1V5ZWZn?oc=5 |  |
| esg | netzeronews.kr | 닻 올린 'KSSB 법정공시 전환' 실전 나침반 "눈길" - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1XdmdXS2VwaGRQaGI0Zi16Zm40bkZYOHZYX1A0VDJmQkYxUEFhUVpkRHFocDdfaDAwTUNmd3AzWEFhMVEzdExpZzUxbVFjdlhNcmVwOXhjYUplUno0V2UwOWRqVUJBUWNNYlE?oc=5 |  |
| esg | ESG경제 | [해외브리핑] 싱가포르, ESG 공시기준 초안 공개...스코프1·2 먼저 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFB2d2RieWdDdXRHVU1aY2VlSkVIX1hQS2gtencwUkFZWVJwY094Yk0tcFlTZjliWVZ5YUhodU1McW5veTBNN0JRNTgtcDVqMG0tdjI2d0FzdGtUa1ZHTFNJeGt4eVhkaWdRQUV3cA?oc=5 |  |
| esg | 머니투데이 | 자산 10조 이상부터 'ESG 공시'의무화… 코스피 291개사 대상 - 머니투데이 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1oeXI4Q0J0TDlvTmtsamdzTUo2RkstMk8tbnNKRFRmR3JBaWExYmhINVVPTFFuYlk4MVVPUVYxMm5HVXNsR2U5T1JzRmdNQkVzMlY5emRwd1JsSGZYbG5Da3FnanFBVDFj0gFuQVVfeXFMTk41Y2xPazBIaFRJSThZVTdWeTUtX2hYYlJyeXkwMFI5Z0hTSlFoMmctZEtpX2tpQ1NkUzBSRExJMFhzN3gydmNXNng5QzlBcjB2U1g5Q01wQjJlVVNtWmhnZ3F0bFF4Qkw3Z2pNWEE?oc=5 |  |
| esg | greenpostkorea.co.kr | 4대 금융지주 ‘2025 ESG보고서’ … KSSB 도입 등 "업계 최초" 경쟁 치열 - 그린포스트코리아 | https://news.google.com/rss/articles/CBMidkFVX3lxTFBYTkk4Si1fYThuZk9xdnBYeEE1MG1TTVhQS1RSdTR0Rk9SdVhGYlZvT3E2R2ZXSjlreDR2RTVNZkpvV1BZRGZlMDJIX293RElqM1lieUZrYVZjRER3SWctai0wT19uQTVoTFd5a2NDYzI3aTBmanfSAXpBVV95cUxNZE9FRGVwd1pjMENfc1FlbXZSdVB1aHF5TmppaUpzOXdlVjZkNG9ZVDJfVDczSGhrV1NUMmREM3RYT0VCZGpvMkhzcXNOSnJPWVJ5T1ZqMDRJeTdHa1BjYWxjQ2MteWZ3ekJRX2tzS3ZRYURHUS1zb1lXUQ?oc=5 |  |
| esg | sdgnews.net | 【ESG 공시 대전환④】 ESG는 규제가 아니라 국가 경쟁력…'지속가능성 자본주의' 시대가 열린다 - SDG뉴스 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE1HanZVZ1ppRm9vRlBRXzhMMUlRQWtqWUxDTGV4ZzV0LWhTMlhLZE1DM0NsTVIwbmZ4M2pHNC1LUFdJR29PQlBkWXdMQzRCWUJqdzRkWWZ2ZmdVa0hySXNrRGVsaWZoaFnSAWtBVV95cUxOam1qc05UNEQ1Tm1xbWNXVUZRNXpxZThXT1psdnBDWW1yU01UR0ZpVXU5dWpBMS11X243RUlIVmZlYnFpQmdoOGE1Y0NIVWRVUVdKNDk4QnBvVkQyX2hTZFktX3Uta3hlZEQycw?oc=5 |  |
| esg | newstree.kr | 'ESG 공시' 2028년 전격 도입...'자산 10조 이상 상장사' 의무화 - 뉴스;트리 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE54SllKYmtLZ0JmSEMydXBsTmNZVExUSm9wU0JpeUl6bnNCZXg5S1JQdWduMTJ0WjhRbHBxOV9HYVhQbDZRX1dfZTF5YjVESkhaOGR3LVdwaE11ZjlL?oc=5 |  |
| esg | 머니투데이 | ESG 공시 초안보다 확대 '자산 30조→10조'…코스피 291개 대상 - 머니투데이 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1Ic3E2TlBKb3RkLWdUdUJ5Z214ZU1jbERRVjVieGx6T1NyRFR4YzhoOGcwX3FFT3Mza3hEVUR6cDZmY1hFR0tfOGxQTGJEcmc4N0pnMjFPeTBCUUQtcFV3eWZ5a2lJM2NX0gFuQVVfeXFMT1ZaVW1ramR5VmpJLWUtanZ5Qk02dFFMQnU2bmlEVzRwX05lME15VGNDdEdRXzlhOHdYNDlfT3lLR3c5REFWU2pYbTdWbHhHY2wxeWtVZmJCNzZQTUNTN3ZuTVZZYjV2ZHd2OThsSFE?oc=5 |  |
| esg | lawtimes.co.kr | ESG 공시 제도화 관련 이슈리포트 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5EMkpMWHJyY2VNTVVVNmtTY3kwZWZYWVZiVUJJckppUG1jVXVKNTgtVVNNUUR3ZjhRM1ZET1lVQjhsRVZsRUhiSUdkSTg4Zk1zbURTVWRoYXNrc0hzMjFmNFI0RDhqSDlZNWU5NGFR0gFyQVVfeXFMTjVFZ25veU9tNzdSeXRNRmFEc0t5MlY0ZVBOaV9mUTctZW1JeG5DNnA4amE4TmZRVEFxa2FfN1RDNkN2ZmkzVXNpeWk4V21FOXdYaURLWmc5eTZ2SE9nV3dScVFzM3JmTVNsUWlvSjZkZTNn?oc=5 |  |
| esg | ESG경제 | ESG공시 로드맵 확정 막판 진통...발표 5월 초로 연기 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Sd0U3WnpadDd3RUJXbGhrb001NW03SWZPYXI5SUlrX3VtVjBucGJDN1lYUU4taEpNSFZEVjVLaDJwRzNOcUwzSTBsV3JzVWoyZ01BeUp4ajhGbmxJVE9kOVB0NmpIa3RkZE1SQw?oc=5 |  |
| esg | thedailyeconomy.kr | ESG 공시, 2028년부터 대폭 확대…자산 10조 이상 코스피 기업 의무화 - https://www.thedailyeconomy.kr/ | https://news.google.com/rss/articles/CBMicEFVX3lxTE1jZm5pSjVVaVN2aEl4YmZuOFI3MkpCYlNrNEtCT1NEYVJJOGdMWnNCOXBCSXpFbG1id2pWZERGTUE3U1hYbl94d0JZQmJHY0NzNnBBdTJqMDcwTExYWGJBZ3pNNkZxMUpYbi1jekdZUjg?oc=5 |  |
| esg | lawtimes.co.kr | 금융위원회, 지속가능성 공시 로드맵 발표: ESG 공시 제도화의 본격 개막과 시사점 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVEVSX2pWYkx2QUFiakxBejZKeEE4R2NSUTdZTklmaDdSSzBldDd2ampaUnBadjlfWEgtU3FPcHBKNGc1SEM3b2tROFU4NWNZUzVpXzRvNEY1V1oyaHNfZnNIQy1IZjVoZHpHc3l30gFyQVVfeXFMTS1NcDE3Sm5xZVFlbjJ2ajJqVGNpWmRUVFM2X0tjM0tIdE9NSHp2NmtyNEcwc1JPU1o4MXdEVXJVWnJfdmJLN090T1JRU3JEai1aejhxMVhxQXpGdVJvY0xGSTA1NlJIcElPTUoyVlZnUFpR?oc=5 |  |
| esg | 이데일리 | 이억원 "연결자산 10조 이상 코스피 기업부터 ESG 공시 의무" - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5YTjEwbmxBTWlJZUlPSkVCQ3JaTzJhOEZUUlVDaXh5LUx1cUZVXzE3QVYzUVFoaU1UU2ljMWhlRTZhRHFrODNKWUdRWTdFWUkwTjREanRHaEQwcmNoS0VkZXl1X0ZOTEZWNjI4RTFURTZkcUU?oc=5 |  |
| esg | 한국경제 | ESG 공시 로드맵 확정…10조 이상 기업부터 첫 적용 - 한경매거진 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBNSi1jOHJWMGZBWlJGbFEtODYxLUptaVliMWI1THFGNjhEU2NEYWpta0FtRlFieFN4MkpjcWp2RHFYcmcxQks0VUN2TWxpdFp0eHJ1cXdkS2FRaFBFZTU4UFBfWG5aR1BLSGRlZg?oc=5 |  |
| esg | edata.ekn.kr | ESG 공시 의무화 충돌…“글로벌 기준에 맞춰” vs “기업 부담 적게” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5ud29WMHQ5RnNleWFLbDR2TFJfSzh2UXlZWjZoWndQUnp6NHI3NWJmaUlfOFgwcXFSM1liQ1E0MEZZZWhDMXRsZjhiT0g2SW91azQybGw1aGVDSUMxZ0E?oc=5 |  |
| esg | m.ekn.kr | ESG 공시 의무화 충돌…“글로벌 기준에 맞춰” vs “기업 부담 적게” - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9EWXdPc0xMbjZHaDlIS3JCaHlveDRwUXV4d0Qzenpud0gzdjRabWQzQW5zMmxyTVJzZmVqUTZYazRfb3h1dlcyaDJTNHJydGpNYnZsY3ZBQnhtVkk?oc=5 |  |
| esg | seconomy.kr | ESG 공시 2028년 의무화···자산 10조 기업부터 ‘탄소 성적표’ 공개 - 공유경제신문 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9qMnQ5d3NHZXBuaEV3TV9nbUVLaW4zQ0VvN2owejZfcW1ZVHM5WmRVSVlJaV9XcEJFQzBXSE1TTmRjQzA0S1o3bDRkaUQzWnIwcTBXbFhMUTdCRG9lLVhfbG5tb3FqY3RmMUE?oc=5 |  |
| esg | ESG경제 | [신간] ESG공시 대응 한 권에…'지속가능경영 보고와 검증' - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE85d3c3VHFuQXNkNG5UQkFNb1M4TERPYVRjNDExOElUcEc4aHZGXy1keExOMmU3VHlLOHZ1cGtKc2JDczVMRmo2Y2hlZlVFeHF0OFY3c1JyNnhKOXdnZ0dWOW9kV29hTjlyZ19nVg?oc=5 |  |
| esg | ccej.or.kr | [공동기자회견] 금융위원회는 반쪽짜리 ESG 공시 로드맵을 즉각 폐기하고 국제 기준에 부합하는 법정 공시 체계로 전환하라 - 경제정의실천시민연합 | https://news.google.com/rss/articles/CBMiR0FVX3lxTE5XOVdUY012NVZXOUtHdWtzX1JnYTd1aUlOOWJJb2FwSHlqZ1d0N0VWVk50bkMwcGNqbTFxNjhKd2JEeFAzWURZ?oc=5 |  |
| esg | energyprosumer.info | ESG 공시 의무화 대응 전문인력 양성과정 확대 편성 - 에너지프로슈머 | https://news.google.com/rss/articles/CBMiTEFVX3lxTE96QmpoQXJwVXRPcnlwN2VrRFZZZHpzSVZ1RzZiV2haajRTRmxDZklkRGVkVFhmRWszWmM0eE1JLUR1T1JqOTlVSHc3dmM?oc=5 |  |
| esg | busan.com | 코스피 10조 이상 상장사, 내후년부터 ESG 공시 의무화 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1SUzNES21YX3JvS0hjM2RrSDRLMWY3T0VWOVBVV2k0UGZiM1NhalJ5MVltcHBPYmNqYlhPZzBuTDBPdDhBVmZOalo2cm5VVWV4SG5za3pieXg0c0J5OTRyMWp6NS1vOW0tS3V5NWM2ckNBeDhu?oc=5 |  |
| esg | 임팩트온 | 【클릭ESG】 “3월엔 추정치, 6월엔 정정?”…ESG 공시에 IR 부서가 난색 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9oay01YjlVajVfZ3NoS0V6OHJTbVZaZHJIaTlqQlZzZkhNeWRaeEpQU0tET1l4VVNDdlE1Zm1QM2k4NjdvcGtjbFFtRndwUUtyaFdVdzU4MXlOY2tqMmtkeE1WelRiNVBYTlE?oc=5 |  |
| esg | kbthink.com | "ESG 공시, 홍보가 아니라 책임"…2028년 의무화에 재계 '긴장' - KB Think | https://news.google.com/rss/articles/CBMickFVX3lxTE5abVIyYkJSajVjMEhXZ21uVFl3WThTNXlhVDlobDBIWVBZeDBiVzdDTWRzOU4xVFktVFdpWm9WVHJ2WXVZclRKUjNZX3B6NEgyUnhrR0VWZUdwTmZsSWVydEdxU0s5V0ZxNUZUR2ppdGMzQQ?oc=5 |  |
| esg | netzeronews.kr | 한정애 의원, 'ESG 공시 의무화' 법안 발의 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE53MnVvandUR3lCRjExelB4MUhjVTBtRHU1eXlvVWcxTTFwQndfNzAwbHZXcUJscWN6QTY2VXEzbWpjQXlST3Q5ZkFNVlY1TjNHZEloQ0s0N1daOUtfVVRic1RYTG10ZjEwMFHSAW5BVV95cUxPTnl3czhTNWJlaWxSd0lYV1hJUW5CblZyV0ZfNDhNeGwxYkxGYTBPdnQxV2RUeFFMQ0V1dmgwN1hMOS0yVjh2MVZJMWEzRW0zVC1CZFNmUFlia19reFpQSm5lck5tS3RaM1ppaHU4Zw?oc=5 |  |
| esg | safetimes.co.kr | ESG 공시 2028년부터 의무화 … '그린워싱' 책임 강화 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9ya3ltZnBNSTJMSjlvbmdSRHdCV243TTl0WGJXYXhMY0xoN2YteEdETDhIcVhIR2pqLXEzbU9TcmsyZ0pkWTJDOXYxMzVQMTh5TExOcFFhRERVOUV5YmdFNUU3X3YzWlFLS2hpR1Aya9IBc0FVX3lxTE5GYnNFWlNVc0RaN1lWVjJyN2JOdnRuSk5wQ1RpNzdxeHI0WDV5OUo3T0pzbUNQQ0FEb2dQOHR3bXJhQ2syYU52VUJyMEl0MGYxclJnampIZkdVQ01kM1hWVGZwZGJCWTkyNGNyT3dTVlVVSFU?oc=5 |  |
| esg | hkbs.co.kr | ESG 공시 의무화 대비···전문인력 양성 확대 - 환경일보 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1VaWtkdW1NV3pJY1NTSDYwbTJhaTRPZW82WEFTcDFRcE9BNC1FN3lTTnlnb0RkQUpMSmRXOXVqTEtlMm9NYzVqS2NyMUhlWTJleFJEdEZDcFhBYWVMUk5Od3JTektGem9r?oc=5 |  |
| esg | socialimpactnews.net | 경제·환경 단체, ESG 공시 로드맵 '실효성 논란’ 제기…"국제 표준 준수해야” - 소셜임팩트뉴스 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5MWWUxdDB2Zm1PSWJWYUJ5aWZnc1pYWE1iVUJ5ekppZ1NrNUJBT3p2bzFFYUF1X0RCMl9hQ3JXSE5sT0V0alA3TnhTa1F2MVRFWldOckNVbzcyRWZYY1phcmthR3ZKeEN2ZmJraGI3eUU5bk0?oc=5 |  |
| esg | cenews.kr | 롯데건설, 글로벌 ESG 공시 기준 담은 지속가능경영보고서 발간 - 건설이코노미뉴스 | https://news.google.com/rss/articles/CBMiZkFVX3lxTFA2MHZhNXlOZncwT2hiUEYzeHUyeUhsci1lQTlLTmxHRzliR21Hc284ck8yaVgxSmJQT2ttRnZncGRJc3pOM0FwQWlpTUhGOXNXeU5OWVNQM2tFempCS25rQ1JINEhrZw?oc=5 |  |
| esg | news.mtn.co.kr | ESG 공시 의무화 본궤도…기후·거버넌스 대응 주목 - MTN 머니투데이방송 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1ZYjdkVUM3UXFLc1I4MndSOGxjVlBTLVdzQUUtcEdaaU9JSUU3ZVNIY1RuSHRlX0JCMGZYa2NLQUNISG02UmlCWEYxRnBZblB2ZnJVZHhpcHJZejlDcl9TM2Z1QW0?oc=5 |  |
| esg | ESG경제 | 하나금융, 공시 넘어 기후금융 관리 강화…KSSB·전환금융 동시 대응 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1IUFFLR0dBamZfTThZako0aEZUZGdSVjQ2eWxLVmRsOGV3WEp0VU11dGVsS1hwR2FNcVRYZkx1a1FoaGFBckVRd1ctdXdrMkRCR1lMSVQwdmwyV0xBQ2dkMFJRVDVzNF9XX0MwWA?oc=5 |  |
| esg | newspim.com | [종합] 당정, ESG공시 법정공시 전환 확정...2028년 107社 대상 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE8tYWZaS1REeTVxSXNDaFFWNWwtZlBnSGY1Uk03M1UwUURhZkFiVlVVZkoxM3BZTzFGNlIxT1hOSGRqLTY5MThLOW1aRjlsTEtQbEZNRTJYMDYxNTFZ?oc=5 |  |
| esg | newsfc.co.kr | '자산 10조' 코스피 상장사부터 ESG공시 의무화 - 금융소비자뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5renNiRTJnemsyc0NGTFdta0M4N1NiY0ZfZDcwbHY1dzJYSXRjaHRxMkpOZXVtT24wdXRYQ0NpVWxLTmdoSllyVFE0REc4cnNqQ0Z5RG5xUnZGMktCUk5McFVkd2hiRnBJekE?oc=5 |  |
| esg | ESG경제 | 금융위, 지속가능성 공시 로드맵 이달 발표 목표 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBIM3YtSXZjVkl3M0Rya2hPZWNjUlNTUGFDR0FXbTlfOG9aVkljRE1fUzJtMUxGb0c0UW1wUFpkbDJGME43MTQyU1V2Q2hpcXRRMUd6ZDUwb3doM0FxdzRPaGlUYlcwajhOZktSSg?oc=5 |  |
| esg | ESG경제 | KoSIF “ESG 공시 3년 면책 과도…스코프3 유예는 1년이 타당” - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBFQlhHQm1ZdVdfWVhHQ0dJTW9waU95VnhWNWd0Z256M2lMOGRtbjZIU2Y5bU5NQ1lvTVNnZGpKbm1fVnFhbThFbTlTVUkzZFVoa3c1Um5fLUZrU2RCMWVyS0tCRERSNHVQRHJvaw?oc=5 |  |
| kifrs | 한국경제 | 회계기준원, 지속가능성기준 자문위원 10명 위촉…공시 이행지원 강화 | https://magazine.hankyung.com/business/article/202608126865b |  |
| kifrs | tfmedia.co.kr | 회계기준원, 지속가능성기준 자문위 신임 위원 10명 위촉 | https://www.tfmedia.co.kr/news/article.html?no=206420 |  |
| kifrs | 임팩트온 | 기후위험, 재무제표 주석까지 들어온다…회계기준원, 공시 사례 공개 | http://www.impacton.net/news/articleView.html?idxno=19406 |  |
| kifrs | ESG경제 | 재무공시와 기후공시 연계 강화...회계기준원, 기후위험 공시 사례 제시 | https://www.esgeconomy.com/news/articleView.html?idxno=15878 |  |
| kifrs | tfmedia.co.kr | 회계기준원 IFRS 20 간담회에 에너지 기업 ‘쫑긋’…IASB 부위원장도 참... | https://www.tfmedia.co.kr/news/article.html?no=204787 |  |
| kifrs | 일간NTN | 회계기준원 지속가능성기준위원회, 지속가능성 공시기준 첫번째 세트 의... | http://www.intn.co.kr/news/articleView.html?idxno=2049269 |  |
| kifrs | tfmedia.co.kr | 회계기준원 KSSB, 지속가능성 공시기준 첫 번째 세트 의결 | https://www.tfmedia.co.kr/news/article.html?no=201983 |  |
| kifrs | 매일경제 | 국제회계기준 해석委, 일탈회계 관련 기준개정 필요없다 의견 | https://www.mk.co.kr/article/11489251 |  |
| kifrs | 이데일리 | 한국회계기준원 "국제회계기준 해석위, 일탈회계 극히 예외적…기준개... | http://www.edaily.co.kr/news/newspath.asp?newsid=04060646642397208 |  |
| tax | tfmedia.co.kr | [신간] 정종채 변호사, 26년 조세현장 경험 담은 《조세법 대계》 펴내 | https://www.tfmedia.co.kr/news/article.html?no=206845 |  |
| icfr | 한국세정신문 | '회계부정 포상금 상한 폐지' 외감법 시행령 공포 | https://www.taxtimes.co.kr/news/article.html?no=275268 |  |
| icfr | news2day.co.kr | 김현정 의원, 고의 분식 회사관계자의 과징금 상향하는 외감법 개정안 ... | https://www.news2day.co.kr/article/20260114500002 |  |
| icfr | 조세일보 | 與, 고의 분식 회사관계자 과징금 상향 외감법 개정안 발의 | http://www.joseilbo.com/news/news_read.php?uid=560684&class=18&grp= |  |
| icfr | kgnews.co.kr | 김현정, 고의 분식 회사관계자 과징금 올리는 ‘외감법 개정안’ 제출 | https://www.kgnews.co.kr/news/article.html?no=881132 |  |
| icfr | incheonilbo.com | 고의 분식 회사관계자 과징금 '두 배'…김현정 의원, 외감법 개정안 발... | https://www.incheonilbo.com/news/articleView.html?idxno=1314393 |  |
| icfr | dailyt.co.kr | 김현정 의원, 고의 분식 회사관계자의 과징금 상향하는 외감법 개정안 ... | https://www.dailyt.co.kr/newsView/dlt202601130009 |  |
| icfr | news.koreanbar.or.kr | '통과 목전' 비밀유지권부터 외감법까지… 변협 추진 입법, 어디까지 왔... | https://news.koreanbar.or.kr/news/articleView.html?idxno=34797 |  |
| icfr | shinailbo.co.kr | 금융위, 회계부정 제재 강화 후속조치…외감법 시행령·감사규정 개정 ... | http://www.shinailbo.co.kr/news/articleView.html?idxno=2152790 |  |
| icfr | tfmedia.co.kr | [감사인세미나] 최운열 회계사회장 “외감법‧공인회계사법상 형벌규정... | https://www.tfmedia.co.kr/news/article.html?no=194910 |  |
| icfr | news.koreanbar.or.kr | "기업 외부 감사인에 변호사 반드시 포함"… 이정문 의원, 외감법 발의 | https://news.koreanbar.or.kr/news/articleView.html?idxno=33201 |  |
| icfr | kbanker.co.kr | 회계부정조사단에 '10년↑ 전문가' 포함…외감법 손질 | https://www.kbanker.co.kr/news/articleView.html?idxno=219315 |  |
| icfr | 한국세정신문 | 외감법 시행령 입법예고…지정 유예요건 미유지시 감사인 지정 | https://www.taxtimes.co.kr/news/article.html?no=268901 |  |
| icfr | etoday.co.kr | 분식회계로 돈 못 벌어도 최대 10억 벌금…외감법 개정안 본회의 통과 | https://www.etoday.co.kr/news/view/2452467 |  |
| icfr | 한국세정신문 | 상법‧외감법 개정안 등 국회 본회의 통과 | https://www.taxtimes.co.kr/news/article.html?no=268817 |  |
| icfr | 한국세정신문 | '지배구조 우수기업 주기적 지정 유예' 외감법 시행령 이달 입법예고 | https://www.taxtimes.co.kr/news/article.html?no=268815 |  |
| icfr | 한국세정신문 | 이상휘 의원, 외감법 개정안 발의…배수벌금형·벌금상한액 함께 규정 | https://www.taxtimes.co.kr/news/article.html?no=268780 |  |
| icfr | 이데일리 | 금감원 "2024회계연도서 내부회계관리제도 위반 14건…과태료 부과" | http://www.edaily.co.kr/news/newspath.asp?newsid=01725286642401800 |  |

## collect:tax_subject (54건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 재정경제부 | 2026 세제개편안 재경위 전체회의 통과 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080101&menuNo=4010100 |  |
| tax | lawtimes.co.kr | 2026년 정부 세제개편안 – 가업승계 관련 개정사항 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBBNGJIZVlYa0tTNmc1NF9hYUZBVzVIcFRDc21aV0NUOTdtbmF1Ukw0VDQxNUY2T3k3b0ZQbTMwNGROTGpSTFdrTHZpT0JmTGR6NS1IQmQtYzF1cEpLLUdEY2h2WWFmdzk3UmJKX2930gFyQVVfeXFMTzNRUzY1VTZGZ091OHFLRzluTTJVQ2RLQmZENTVQNl9uZlJpdk5abXI0a2VmRlc1d05sUUduZ2d2akdfbTUwUUNCWW5hdGYwUnd6YmtGZGpVLXcwZGsydGhjMzlQdDlkS3pLT3kzeHhNZnhR?oc=5 |  |
| tax | news.koreanbar.or.kr | [국회단상] 세법개정안과 ‘거주’의 정의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBYUmhtbTZ0UFVnckgyalZVakZIbTR6b0RoY0ZkckN0N2RvYzZYVDU4cUVpOGtKT1loUXB1aXhaSUFXMnZmeGw0YjQzbTJpR1NZUXRKVmlsQUl3N1dyemVwckk0eDdMQmV5ZmR6dDdTaw?oc=5 |  |
| tax | daenews.co.kr | 정부 세법개정안, 세수 얼마나 바뀌나…국회서 여야·전문가 토론:동아경제신문 & daenews.co.kr - 동아경제 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE9FcWU2RXNFenNRUnYyVUVzdFVjZHdvWGJhbEw2c2VWc0NmaWh2RHV5T29iRUlyVGtseHMyRHkxRlN3RG84QlHSAWJBVV95cUxNc2phRE9Fem1ZUUdTTndwOTlpNlBXNGpwVW1MTEhDeFhiR1hpNWVFU3pkVzFaUEh2UTNSLVJxSjhXdHBHTXNGRGF4TkZTVnVSc2pGSVBSeG9ZeERnNnd5QlBSUQ?oc=5 |  |
| tax | 한국세정신문 | 한국조세법학회·국회입법조사처, 30일 '세법개정안 쟁점' 추계학술대회 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1yMHdHRnYwQWhEN0s5V2ZxNG02aFloamNqalgtc19vdFNwQjI5UldRTXhtTzhyeDB1ZVNiU0FObndnM1p4WFJtWV9scnIyRHJwa05iWHF0eUtuUzdROTllOVNuMWE?oc=5 |  |
| tax | everynews.co.kr | 국힘·개혁신당 '수도권 주거 혁신포럼' 의원들 "부동산 세법개정안 전면 수정하라" - 에브리뉴스 EveryNews | https://news.google.com/rss/articles/CBMibkFVX3lxTFBFN2ZhWEk2ZTZqcnNhTWdaY0g3WDl5V09BWkkzZ0EzOWFWdVJPWDlPd1ZNUDZoUGhVSHpnSE41b3c5eWhfVUdESFlzNGhZdzh1QVJLUlk0aVF3cmZJSHNVV3c5Z3hsTnBSbWV6YmxB?oc=5 |  |
| tax | busan.com | 국세청, 재경부에 건의한 세법개정안, 반영률 18.7% 그쳐 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTFBKVUtHdkhVdjJxdHpONlM0VVhvQ0dDRktsMWh3UVdOMk0xbG9ZZjVpUUhYdk9LM0M3V3ZsZmtkV000Zm1XTEtybzJGem12bXUyTkVaQ3h4UGU1SXhGMWxiODl1N18zWmx1TWotSUpFWXppYXNK?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 관련 입장발표 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9WeXlSSUIwZUVTUEg2amFnNWJqbTRLa0prcFBodkozdVpGRzVTMW44YkVoS0haLU43TDc1Vnh1T2hQdFhCN0JtbENmRl9iNjNHYVJrLTI2Ukt4QkXSAWBBVV95cUxPM3ducDJrU2lIdTJELXlCSk5SSi1xMUx2M1dYODU4NUF3UWR6STF0d21RbWkzTjFoYlVyc2xiNE5aS28wSmczTjVuWldkM0NXWjBRMWgwRGFVUnVvbHVzTE4?oc=5 |  |
| tax | news.jtbc.co.kr | 실거주 1주택자 종부세 공제 14억원으로…세법 개정안 재경위 통과 - JTBC | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1GekRQcVJEU2ZoUW1rcmFnOE54S1FJb2pZZ2lzU1U5QTB4T20zWW1xc01XU09ycnYwRE42MlFDM2ZpSTZqdjdiSzhxT3g0aGdhVkZzdQ?oc=5 |  |
| tax | m.ignnews.kr | 고동진 의원, 부동산 세제개편안에 강남구민 의견 반영 촉구 - 강남포스트 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE5xU0FuX2xzZWJrSHU3a3dQampWd0ZkeVpCSG83eGVodnJSbmdlb0dJSFdQcVU3T1VydGEzTllRMWg4Rk1FcDNEYjEyY21BclR0MGoxNWZrbW5WUHZLVzFhcjhjTQ?oc=5 |  |
| tax | donga.com | 국힘-개혁신당 “세법개정안 철회해야…다음 총선은 부동산 심판선거” - 동아일보 | https://news.google.com/rss/articles/CBMiqgFBVV95cUxPQVRRVkVUSUJBS1lGRklLWFNKZXlJeUZGUGtMRzhGTk5qa1JCVkVud29qUEZGb2FnOVZpWVR6TnQyZEVCT3lTZkxVMldYVmVncTA5WUw3eW9ENmtCUVpwaE9QMXR6YklmNy1JWkd3V2pCTDN1SnBSRG1NSUkxOUszTUItZzBFUno2LUE1aFlwZk81OWZ4NWM0VUtvTmM1RWpQTjA3YVFaYXVqQdIBZkFVX3lxTFB0M3ZES0NGMjlrNlczaTVrU0lMSkQwaVZzaXZVWUdDRkJqcmdiNGprczUwaWZma1UyOE9hSmZyUU5FX3liTFJYMExiczhyb2JvamY3dDBJU2h0UXRhVWhhQlZwd1ZHQQ?oc=5 |  |
| tax | wikileaks-kr.org | 국회 예산정책처, 9일 ‘2026년 세법개정안 토론회’ 개최 - 위키리크스한국 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBHVm1IeTZrc0NYZTluU2tjakR2d2Z4WEFrRzRtVzg1bnVkNlNKRTZobnhlV1BCY1VDc1ZSMDkwU0JXRWJUUGpYRFNUN01zYWM2dC1VVGdFbTB5Mk4zQjlHMklBRDYyNFU3MGNZZlE3Qzc?oc=5 |  |
| tax | mobile.newsis.com | 이재명 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMieEFVX3lxTE9RNUVkeUJpOTA5UVoxM2Q3UHdjTEs3Y0ZBT1F3YUdSb0V3cjd0b3lvd0dlM2pRZHF1eWNKN3ZCX292TjU5WkpzTEczemlrbVdKYW90My1wWnhEQnJhVzBPTE8wVDQwYnFoeXJUZUpjc0NDZVNVaTZvMdIBeEFVX3lxTE9RNUVkeUJpOTA5UVoxM2Q3UHdjTEs3Y0ZBT1F3YUdSb0V3cjd0b3lvd0dlM2pRZHF1eWNKN3ZCX292TjU5WkpzTEczemlrbVdKYW90My1wWnhEQnJhVzBPTE8wVDQwYnFoeXJUZUpjc0NDZVNVaTZvMQ?oc=5 |  |
| tax | sejungilbo.com | 국회예산정책처, 오는 9일 `26 세법개정안 토론회 개최 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5RRXJZOHc1RzlVakJaMnltS2VRVExTb3l2UHFpeGctSGR2SFJXdFBrWHY1dzAtVW1ob0doeDFBRmo1QWFTRDFwajU4YU1PcVctb1V6YzZNVV9wY2pBYi1VOXROWFRna1UxMllfTQ?oc=5 |  |
| tax | newsis.com | 수도권 주거혁신포럼 재경부 차관에 이재명정부 세법개정안 입장문 전달 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE8za0JJZW5DemVTbVFVNDFicG5uN3FwUl9mTVlkWkJGNTRkOG14TlZzZ1B5RkQtMzV5Yml6SkY2bGp5bTcxSUxWUDh6SjdPZ0lILVdnRThkWXItalJXeFpkMg?oc=5 |  |
| tax | news33.net | 국회예산정책처, 9일 2026년 세법개정안 토론회 개최…세수효과·세부담 쟁점 논의 - 창업일보 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9idnJUV05GRGV0LXQtZU1sM3lDTUdGeWJnek1HRFE1M2RVV2ktdUZaVWRZSFpoa1hBR0NINmg4ZFVkbTZmYXpic01PSEtIZlNxTVdBVU5oN244SWVTZ2JMVzhqb0Nqb0Zn?oc=5 |  |
| tax | newsis.com | 세법개정안 관련 입장 밝히는 박수민 의원 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1zU1RabUZhMDVpYzNPUG8wXzk0UEtlSXp0d1FCR3hxSk5SQ080OG50SG14VElTWGlPQ3QxZWVSb21EWkNxdjd0dHNIaWFwNFNraDl5V1dRTkYweGFDb292cQ?oc=5 |  |
| tax | sejungilbo.com | 국민의힘·개혁신당 수도권 의원 모임 “정부 세법 개정안, 국민 이사 발목 잡아…4대 원칙·8대 수정 요구” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1GWWZObzhTMTA5b2lQbjdNQkFZNTQ1cmlDeVVWbEZHWVk3Y3JjNmk2Nl9MbTFyOG5UcTdNYm9pd3V2TWQ5TklVRVhRTzBhaVZ0b2J4RTl5TGczWVJJcUwxQWEtSFRvcVNCaXBVUg?oc=5 |  |
| tax | mobile.newsis.com | 세법개정안 입장문 전달하는 수도권 주거혁신포럼 - 뉴시스 | https://news.google.com/rss/articles/CBMieEFVX3lxTE15ZEZlZnkwSFdDUjZfT0tULUR6RnJJQmtrRC1TcDNJb3JvSjk0cTdvdTMxRWtYZWZseVNvZ1diVFU1SjBGNURLNzFodTkxMk9EbnI1WmZvNUZFN0RXWE9JQThubndCZDZsczdrU3JwNm9JOENiSUxQbdIBeEFVX3lxTE15ZEZlZnkwSFdDUjZfT0tULUR6RnJJQmtrRC1TcDNJb3JvSjk0cTdvdTMxRWtYZWZseVNvZ1diVFU1SjBGNURLNzFodTkxMk9EbnI1WmZvNUZFN0RXWE9JQThubndCZDZsczdrU3JwNm9JOENiSUxQbQ?oc=5 |  |
| tax | news1.kr | 수도권 주거혁신포럼, '정부 세법개정안 수정 요청' - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTE1sUGVVb1BjeGdxYWdaWk12MWMtNHo0aFI1ellsRnNtbDZ4SWFzdGtJSzlvWGtVcDF1N3dkeDBuQUJ0MGJkTlB4MUFrTQ?oc=5 |  |
| tax | news1.kr | 재경위원장에게 정부 세법개정안 수정요구서 전달하는 박수민 의원 - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTFA3QmpNY1VFMklHZ2ZQdkpKRlc0Q1VHWFpvcjdnWjd5c29nRlVGcVZGRTRyTXV5SzE0cENMVzhDUU9BaDV2OEpsSVoxaw?oc=5 |  |
| tax | newsis.com | 국힘·개혁신당 '주거혁신포럼', 재경위 조세소위에 세법개정안 수정안 전달 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBsR2hwV0w1Sm1CS1hJY2dQSU91Vk1tMEJHZEppMHRRWW5mWGp6eThtam02SDNKYkxFWWI3YU8zc2hmMnAxUlE1N2hwdzV6ZTZ1ZEZLZ3pJdUZFc19BeTQzUNIBeEFVX3lxTFBTQ3RqRHJUdkJKdERiNkRQTWhhMFZZM1gta3M5MU5MSk14Y3RRYmM5d0ZPd2hQcGRiQ3FlZG9VMjJSRlRaNDlkUlYtNkpCTVNSZTM0UEpwYk5WaWZpal9EN0RVdUNYZUEzVmtGUWtkeV9EbjVuVk80MA?oc=5 |  |
| tax | sportsseoul.com | 국회예산정책처, ‘2026년 세법개정안 토론회’ 성료 - 스포츠서울 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFAxY2luMmRVY3NUUEZNdkVZQzVPUURuSXZYRW1uU3EtLTFRcXRDUGp6WTgxX0o2NzNaamducGdHbENLYlY4bU1iOUZHNThXUnNaMGMtNHU1S2U?oc=5 |  |
| tax | sejungilbo.com | 2026 세제개편안 국회 재경위 전체회의 통과 주요내용 | https://www.sejungilbo.com/news/articleView.html?idxno=61372 |  |
| tax | 한국세정신문 | 세제개편안 재경위 통과…가상자산 과세 2년 유예, 국세청 세무플랫폼 ... | https://www.taxtimes.co.kr/news/article.html?no=278017 |  |
| tax | ajunews.com | 재경위, 안덕수 국세청장 후보자 청문보고서 與 주도 채택...세법개정안... | https://www.ajunews.com/view/20261130174752025 |  |
| tax | ekoreanews.co.kr | '비거주' 종부세 공제 결국 12억, 재경위 통과 세제개편안 주요 내용 정... | https://www.ekoreanews.co.kr/news/articleView.html?idxno=89465 |  |
| tax | inews24.com | 국힘, 與 세제개편안 '단독처리'에 "재경위 법안심사 보이콧" | http://www.inews24.com/view/2031862 |  |
| tax | dream.kotra.or.kr | 모로코, 2027년 재정법안 발표, 수입 선납금 도입 등 세제 개편 추진 | http://dream.kotra.or.kr/kotranews/cms/news/actionKotraBoardDetail.do?SITE_NO=3&MENU_ID=80&CONTENTS_NO=2&bbsGbn=242&bbsSn=242&pNttSn=245194 |  |
| tax | newsnjoy.or.kr | "법 지키고 싶은데 방법 모르겠다"…개정 세법 앞 해외 선교 현장 고민... | https://www.newsnjoy.or.kr/news/articleView.html?idxno=400920 |  |
| tax | delighti.co.kr | 오세훈 "1주택자에도 세금폭탄…부동산 세제개편안 재검토해야" | https://www.delighti.co.kr/news/articleView.html?idxno=126011 |  |
| tax | 매일경제 | 오세훈, 정부 부동산 세제 개편 직격 “서민 전월세 값만 치솟아” | https://www.mk.co.kr/article/12223122 |  |
| tax | news.mtn.co.kr | 강남·한강벨트 아파트 거래 잠잠…세제 개편 눈치보기 | https://news.mtn.co.kr/article/2026120116344770438 |  |
| tax | wowtv.co.kr | 오세훈 "집 한 채 오래 지킨 게 죄냐"…정부 부동산 세제 개편 직격 | http://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612010139&t=NN |  |
| tax | 이데일리 | "세제개편 후 내년 4월까지 매물 출회 가능성↑" | https://www.edaily.co.kr/News/Read?newsId=03585046645674256&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 매일경제 | 오세훈, 정부 세제개편안에 "실거주 집착…국민들 부동산 지옥으로" | http://mbn.mk.co.kr/pages/news/newsView.php?category=mbn00009&news_seq_no=5233929 |  |
| tax | inews24.com | 배준영 "與, 핵심 세법 '단독 날치기'⋯국민 피해 책임져야" | http://www.inews24.com/view/2032450 |  |
| tax | 서울경제 | 오세훈 “1주택자도 세금 폭탄”…정부 부동산 세제 개편 재검토 촉구 | https://www.sedaily.com/article/20121242?ref=naver |  |
| tax | beyondpost.co.kr | 오세훈시장, "부동산 세제개편안, 사실상 장기보유공제 폐지" 전날 더불... | http://www.beyondpost.co.kr/view.php?ud=2026120114220694302aaae0046f_30 |  |
| tax | newspim.com | 오세훈 "실거주 집착이 국민을 부동산 지옥으로"…세제 개편 재검토 촉... | https://www.newspim.com/news/view/20261201000681 |  |
| tax | view.asiae.co.kr | 오세훈, 與 부동산 세제개편 비판…"평생 한 채 지킨 사람 세금폭탄" | https://view.asiae.co.kr/article/2026120113302727194 |  |
| tax | lawissue.co.kr | 오세훈, 정부 부동산 세제개편안 재검토 촉구... "1주택자에도 세금폭탄... | https://www.lawissue.co.kr/view.php?ud=2026120113251142b3279dfb36_12 |  |
| tax | wowtv.co.kr | "집 한 채 오래 지킨 것이 죄인 나라"…오세훈, 세제개편 직격 | http://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612010078&t=NN |  |
| tax | news.einfomax.co.kr | 오세훈, 與 부동산 세제개편안에 "국민을 부동산 지옥으로 내몰아" | https://news.einfomax.co.kr/news/articleView.html?idxno=4447429 |  |
| tax | 머니투데이 | 오세훈 "집 한 채 지킨 것이 죄가 되는 나라"…부동산 세제 개편안 비판 | https://www.mt.co.kr/estate/2026/12/01/2026120111561771632 |  |
| tax | 파이낸셜뉴스 | 오세훈 "집 한 채 오래 지킨게 죄인가...세제 개편안 전면 재검토하라" | https://www.fnnews.com/news/202612011137030817 |  |
| tax | munhwa.com | 오세훈 “민주당 부동산 세제 개편안, 사실상의 장특공 폐지” | https://www.munhwa.com/article/11635357?ref=naver |  |
| tax | biz.heraldcorp.com | 여야 합의 관행 걷어찬 ‘세법 개정안’ | https://biz.heraldcorp.com/article/10955174?ref=naver |  |
| tax | news.tf.co.kr | 오세훈, 부동산 세제 개편안 비판…"1주택자 노후 사다리 걷어차" | https://news.tf.co.kr/read/life/2395427.htm |  |
| tax | yna.co.kr | 오세훈 "1주택자에도 세금폭탄…부동산 세제개편안 재검토해야" | https://www.yna.co.kr/view/AKR20261201085400004?input=1195m |  |
| tax | etoday.co.kr | 오세훈, 부동산 세제 개편안에 "1주택자 노후 사다리까지 걷어차" | https://www.etoday.co.kr/news/view/2655213 |  |
| tax | news.cpbc.co.kr | 오세훈, 부동산 세제개편에 "정부 실거주 집착, 부동산 지옥으로 내몰아... | https://news.cpbc.co.kr/article/1177361?division=NAVER |  |
| tax | 조세일보 | 채권최고액, 순자산가액 부채로 볼 수 있을까 [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575604&class=7&grp= |  |
| tax | 조세일보 | 父 먼저 살던 임대주택에 자녀 전입…특례 기간은? [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575258&class=7&grp= |  |

