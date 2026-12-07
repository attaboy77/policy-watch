# 필터 제외 목록 (EXCLUDED_LOG)

생성 시각: 2026-12-07 19:30:22 +0900

이번 수집 실행에서 필터에 걸려 빠진 항목 전부다(2026-10-29부터 — 규칙과 사유 코드는
`docs/FILTER_RULES.md`). `excluded:…`는 정제 파이프라인(`main.build_data_json`),
`collect:…`는 수집 단계(각 어댑터)에서 빠진 것이다. 여기 없는데 안 보이면 필터가
아니라 메일·화면 표시 조건이거나, 그 소스가 실패해 전일 캐시를 쓴 경우다.
**과다 필터링 점검용**: 실제로는 우리에게 적용되는 항목이 있으면(오제외)
`sources/_config.py`의 해당 키워드를 빼거나 예외 조건을 추가할 것.

- 금감원 심사·감리지적사례 중 FSS/24xx 이전·공개번호 없는 행: 178건 (제목은 남기지 않음)
- 네이버 검색 결과 중 카테고리 미분류: 1452건 (제목은 남기지 않음)

| 사유 | 건수 |
|---|---|
| excluded:company_event | 4 |
| excluded:company_self_activity | 11 |
| excluded:corporate_pr | 1 |
| excluded:doc_variant_merged | 1 |
| excluded:duplicate_exact | 4 |
| excluded:financial | 5 |
| excluded:foreign_news | 3 |
| excluded:foreign_tax | 18 |
| excluded:industry_specific | 8 |
| excluded:industry_tax_program | 5 |
| excluded:manual_id | 2 |
| excluded:no_regulatory_signal | 109 |
| excluded:other_industry_tax | 36 |
| excluded:related_news_attached | 2 |
| excluded:similar_news_merged | 107 |
| excluded:smb_only | 10 |
| excluded:standard_setter_governance | 1 |
| collect:event_announcement | 29 |
| collect:incident | 1 |
| collect:law_name_mismatch | 7 |
| collect:no_category | 291 |
| collect:noise_keyword | 3 |
| collect:non_kifrs | 33 |
| collect:old_year | 8 |
| collect:out_of_scope | 208 |
| collect:out_of_window | 212 |
| collect:tax_subject | 61 |

## excluded:company_event (4건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | financialreview.co.kr | [강동형 칼럼] 대손세액공제, 부도보다 대손확정일이 가른다 | http://www.financialreview.co.kr/news/articleView.html?idxno=46483 |  |
| kifrs | 매일경제 | 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5mdFY1aERzd2ZQLUpWWHVjVWxVZEZHMWZFVTc3WHQ3MzQ4ckVHd3hpMlRTVHd6MFdUb2NvTlBaUmZzUTNCdUFqdC03bkZkR1FZNWc?oc=5 |  |
| kifrs | yna.co.kr | 금융위, '회계기준 위반' 금양에 76억3천만원 과징금 의결 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFA3ZXAtQlFZQjUwUV9rbDZDZ0dodTF2MGw1MG9NS09xRUFJekhCQlcxVk4wWkJmZVRoYlkwR2xNdGJEbmVrdU5LRV9qZXpzbkNXVVVNeXlDc3BRZ0XSAWBBVV95cUxQVjBoZ29XNWttV2hfYkFPTG1KWjRuTXRadFBtQnhON29lekYyck5PelV1b3hnbHZVa291TmpZQmdRak1FNmhKLTFTWkZsOGJSZnBUQV91eG9kNXNiV0sxcHE?oc=5 |  |
| icfr | thedailymoney.com | 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 | https://news.google.com/rss/articles/CBMickFVX3lxTE5KN1hXclZRei1LY3E2eFpla1V5R202cFFWb2xOVTF5VlNqZUhzZ0dqZG5qM2ROYVFCbll5TFpHOUZvSWMtOVJELWpzQkIwaThYalVWZjhrUDRSTkplY3VYTEhRY1JCX25RcW5CX0xRaTR6Zw?oc=5 |  |

## excluded:company_self_activity (11건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | etoday.co.kr | [ESGX 이슈 5] EU, 역외기업 지속가능성 공시 완화안 재검토…공시 범위... | https://www.etoday.co.kr/news/view/2656297 |  |
| esg | ESG경제 | TNFD, ISSB에 자연 관련 공시 기준서 도입 촉구 | https://www.esgeconomy.com/news/articleView.html?idxno=17565 |  |
| esg | yna.co.kr | 공급망 실사지침, EU에 직접 질문…산업부, 설명회 마련 | https://www.yna.co.kr/view/AKR20261207076800003?input=1195m |  |
| esg | econonews.co.kr | 대한상의, 2028년 ESG 공시 의무화 앞두고 기업 대응방안 모색 - 이코노뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1oa0dFSXdCZmRFSE1ndjY2S0tNR3FqUFdPakZ6QUM5QnV2SmtWWXFfR2t3RXl1ZEtyRUJELWFuMXZvVDJfV0RueXNrVVl6OFFEZUxwVllFT09hMnpyekFEWThkeHVOd3dNc1Z2SHVtaw?oc=5 |  |
| esg | wolyo.co.kr | 한정애, 'ESG 공시 의무화법' 발의…"기업 지속가능성도 사업보고서에" - 월요신문 | https://news.google.com/rss/articles/CBMiakFVX3lxTE4wRXg3TmtESjhFek4yekpHOUctaUFWSXlfTlJiTDU2NWVQZEV1UDZLWV9vTEVDUjVrczU1SG50SHRaZ0NwZ05yUURjQzJBbWR3R1JHaHNxQUdJOFZwbUxnNU9FYm9EUTFGV3c?oc=5 |  |
| esg | m.ekn.kr | TNFD, “자연공시 실무서 아닌 공시기준으로”…ISSB에 제도 강화 권고 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1ZRHhKeVl5Yi1rVTdJcGwyQ0dnUUFyR01SZGQtX252WTRVaTU1NEVDQVFmSncwcHYtMDZwbW1qUmhjN052U1IzSks1Ym5ISXhYWHNkdGo5bHg3Qzg?oc=5 |  |
| tax | 한국세정신문 | 장상록 한국지방세연구학회장, '재개발·재건축 취득세 실무' 발간 | https://www.taxtimes.co.kr/news/article.html?no=277994 |  |
| tax | etoday.co.kr | K배터리 세액공제, 시행령이 본게임…셀사는 환급, 소재사는 국산 인정... | https://www.etoday.co.kr/news/view/2656523 |  |
| kifrs | 한국세정신문 | 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5VRG5McUJSRjdzQXBoblpGYjBXaW4xTndXX0ZMTDhqbm5VQ0JrV1lQUzJKWDZtOWNrclV0ZjZZUFNYRW9UNEt3b3UwcFBtZjc4SXVSN0t3UHk3WmVPQTFFNkdNRm4?oc=5 |  |
| kifrs | news1.kr | 삼정KPMG, 9일 콘텐츠 산업 세미나…AI 도입·새 회계기준 대응 논의 - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1JaGhhR2VIM0sxTmlwclRibnZZY2p4Z0dTN2xFNDJGdmNTSlg5YkhTNGREU1NRS1c4Ykh5TDdUbnpLUlFvOTNTZTFSZzk0cVNHNnIwd0haVVh3blUzNlFj?oc=5 |  |
| kifrs | futurechosun.com | 회계기준은 제각각, 보고는 중복…‘회계기본법’ 제정 목소리 나와 - 더나은미래 | https://news.google.com/rss/articles/CBMiUkFVX3lxTFBhZ3dNVjNHQldlUXYzVlltVzgwTGtmb1ZMWlh1SHZwNDBhemYtTkF6c1dPVmxyNHE1dlVuSTg1ck1yUHB4MzVqdlRjQ3R5R296RXc?oc=5 |  |

## excluded:corporate_pr (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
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
| esg | joseplus.com | 회계기준원, KSSB 공시기준 파일럿 테스트…전문가 TF 논의 착수 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE1RaUpIeDFhcmlxZnNlRzdmaGpSQlVFSmNZVW5SZEE1a3JEQVEtQzc0MGJBWlg4dVRiSF80ZmREakM4NGVqbTJYcFhQNURTVV9DZ0J5T3JBd2TSAVNBVV95cUxQVXlNZWU5R19CVWs4MUZ3S3lnTEhGRGxmTlZCcXcwM1I2RkpwMWhDN2x0TkNkTlhyaGdKZ0FoZmU1T1BxRElhZ1N3M09ZaTJqTDAzYw?oc=5 |  |

## excluded:financial (5건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | g-enews.com | 금감원·회계기준원, “증권사 PRS, 대출채권으로 분류해야” - 글로벌이코노믹 | https://news.google.com/rss/articles/CBMiiAFBVV95cUxQVXJMaUVwdFd0aExSY0xzNU16VlhVY1hiMEQyMEpyQktzSHBVVUEySFE1RHFIRER3Sm8zQjZ4VzZKVlNEejhLSnd0WURnemllLTFKU1R6ZFlmRHY4NnlvdHJ4RWRiRi04REVHeWhGbzNwbzBJWVhkUUlSbWlzTTRPWXhWbFVKak8w?oc=5 |  |
| kifrs | newspim.com | 금감원, PRS 회계처리 기준 명확화…증권사 채권 인식 기준 제시 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFBrUVZBR3FrcFpHbWlfaDhZZmZNQ2ZjeTN1dXlaOVdKWDF2SGRCQ2tHVmRad3FRdEtMNlpDbFdObnAzeE0yaC1PRm00eUZFd2ZIRWpWcTljTy11UGd4?oc=5 |  |
| kifrs | 이데일리 | 금감원 “증권사 PRS, 주식 아닌 대출채권으로 인식해야” - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE1vbXRORGQwSktTTER5bl9xQ09jNEw5ZGdUaEZTVGFpSEZmTjEyTUVTNzVlNENHanUwQlZOSmlIajRwOXZTRGQyWncyS1U3TkpYVEZKNWNEUEU4RGNLUDZESHk3ajVhYWNCdXNKRko4bXpWcWM?oc=5 |  |
| kifrs | biz.sbs.co.kr | 증권사 PRS 회계기준 마련…위험·보상 양도자에 남으면 대출채권 - SBS Biz | https://news.google.com/rss/articles/CBMiU0FVX3lxTE5rRkFPd3JrYktZd21EeVNjSU1DT3NNb2M5ZWhxOHEydkR1NHBrOXlIMXdOejIzbUtBMWV6Zk1NNXhNYnNsQU9Ic0U2S1A4UzY3WEZJ0gFYQVVfeXFMUHlSWFNHdlI5ejl4alJ6eDgzLW1jYTA0NTVqRnZsWUdVSHhDNmhLYlBlRWoxaXZzMm9IRjNyOVZDdmVyTmo3aUNxX2tKdDRBR2lXeHZvdndrSA?oc=5 |  |
| icfr | newsworks.co.kr | 금감원, 증권사 발행어음·IMA 내부통제 '고삐'…모범규준·TF 가동 - 뉴스웍스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1vbk55YWxXWG1IdVdWeUQ4N3hRTENQNTJ2MU5vRHVoSUd3aEFWbzMtMEdSalNOQ0V0c295d3FFbENLQ1oyQWZLZEhwU2xianFXd2hkLUlQcmNIUHYtODg3LWhEblNvV0RVTHpubE1ya9IBc0FVX3lxTFBVWkwtM3MzbHl6RzhDaTRSd3BBVnRINjFTQWVhTms3UGQ1YjJpbU95NmFMd2JacXZnOFlSaHdRQzAyeVI3V05hVzB5amM0UE5qZXdxVVRhX2FpSHBmUzh1aU1mQVR4d3BYVmgyNnZTRDBuNDg?oc=5 |  |

## excluded:foreign_news (3건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | dailian.co.kr | 산업부, EU 집행위와 공급망 실사지침 설명회…"가이드라인에 우리 기업... | https://www.dailian.co.kr/news/view/1724004/?sc=Naver |  |
| esg | energy-news.co.kr | EU 공급망 실사 의무화…정부, EU와 기업 대응 논의 | https://www.energy-news.co.kr/news/articleView.html?idxno=230372 |  |
| esg | news2day.co.kr | [ESG 인사이드 (100)] EU ESG 공시 완화의 역설과 국내 기업의 선택 | https://www.news2day.co.kr/article/20261201500172 |  |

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
| kifrs | viva100.com | 전남광주교육청, 학교회계 기준 통합 추진…운영체계 정비 속도 - 브릿지경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5QSG9jUHFveG9MTmxndTFTakl3eGlPb0ZoZmlrZFkxeVFRbUZOMnRuVGd6dDJ2OE1INE5qMkdyNEhsejJhbTVURTdtWm1qOFhIZmFLcE1MYlEydw?oc=5 |  |

## excluded:industry_tax_program (5건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | updownnews.co.kr | 배터리 국내생산 세액공제 실효성 높인다…국회서 지원방안 논의 | https://www.updownnews.co.kr/news/articleView.html?idxno=319915 |  |
| tax | businesspost.co.kr | 중국산 공세에 국내 태양광 업계 고사 위기, 한국형 생산세액공제 실효... | https://www.businesspost.co.kr/BP?command=article_view&num=453866 |  |
| tax | newstnt.com | 황정아 의원, 대표 발의 '첨단산업 생산세액공제법(조세특례제한법 일부... | https://www.newstnt.com/news/articleView.html?idxno=732602 |  |
| tax | todayenergy.kr | 첨단산업 생산세액공제 도입···SMR 국가전략기술화 | https://www.todayenergy.kr/news/articleView.html?idxno=306456 |  |
| tax | gokorea.kr | 태양광·배터리 직접지원 논의 착수, 적자기업도 생산세액공제 가능해지... | https://www.gokorea.kr/news/articleView.html?idxno=887891 |  |

## excluded:manual_id (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 공정한 표시와 IFRS 회계기준서의 준수 IAS 1 ‘재무제표 표시’[IAS 8 ‘재무제표의 작성 기준’] | https://www.kasb.or.kr/front/board/View016002.do?siteCd=002000000000000&seq=40688&ctgCd=016002&replySummary=Y | 결론이 '별도 기준 제정 없이 현행 규정으로 충분' — 바뀌는 게 없음 (KASB 질의회신 '공정한 표시와 IFRS 회계기준서의 준수', 10/30) |
| tax | 일간NTN | [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는? "사실판단 해... | http://www.intn.co.kr/news/articleView.html?idxno=2053355 | 주거용 오피스텔 임대·양도 부가세 — 제조업 법인과 무관 (일간NTN [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는?, 11/20) |

## excluded:no_regulatory_signal (109건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | ESG경제 | ISSB, 기후공시에서 GHG 프로토콜 LSR 표준 "적용 의무 없다" | https://www.esgeconomy.com/news/articleView.html?idxno=17670 |  |
| esg | ESG경제 | ESG 공시 확대 요구한 국민연금…정작 투자 활용 기준은 불투명 | https://www.esgeconomy.com/news/articleView.html?idxno=17621 |  |
| esg | 임팩트온 | KSSB “EU, ISSB 공시 인정하고 필요한 정보만 추가해야”…해외 공시매체 인터뷰서 밝혀 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1QTEJtQU9nQkpqX1BCR24zM1RuQlNhNGJqQXlTUmpCNWJtNVh0VkM0TS1TbFJmYW5GbHpGNWVzbTdSMUVJSElhOFk2LURqX1B2OWNhby1aTHRqWE5oS0FwazFqNWxRb1pVSGc?oc=5 |  |
| esg | 임팩트온 | GRI, 식음료 산업 전용 공시기준 만든다 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE84ZFBJaEdtUlNMazEzdVRFN241MXNlMTRkZUtucld6Ry0xRkROaXlYcjhtdUQ4amE2MGczNDI5SXRhNmNmZXp0X0ZmaFZwRDRRa2hDMHA3RURNUEpJWU13SzYtTmh5WjZ0Z1E?oc=5 |  |
| esg | 임팩트온 | ISSB, 22일 자연공시 초안 공개…사업장 위치·가치사슬까지 평가 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5ibFRYdXJrMWtJRnhPUW1NTUR6bEZ1OWZ1ZUp4UmZIZ3hYNFUwZW5DUk4yZEhUSk5MVTZNdnQzaC1zajl0TzA5Tm9OTjI2SEdKaVE4WnN5NWFrVzRDYlp6MmtzbW5sU0dCX1E?oc=5 |  |
| esg | 임팩트온 | ISSB, 자연위험 노출 자산 금액·비율 공시 제안…공급망 위치도 반영 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5CaDVvOUluQ2JzNGRGNUxQaWctYVY0eEdyS0ZWTXQ3S3d6RmlZaG1CaWdJTkh6NFVuQktFYWZ5UUdVWnl2eWw1VGJDNjFELU9LTy1Ua2ptRFFabVR3aXNpLWhxQ3lsRFFla3c?oc=5 |  |
| esg | 임팩트온 | 일본 금융청, 인적자본에 주목한 이유..."ESG 공시, 투자자에게 쓸모 있어야" - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1wbl9FYkhYT2Q4MXJBcnRNSTJEb2ZrNnZEUXdob1FWRUdqcGdwd2JodXNrQXdGV25UNWVZeC1ZSDBxLUZFYWRRcS1zMzcwb19SbVROYmdIVERrRkZmYkRSQ1FhaHBsQk5lNEE?oc=5 |  |
| esg | CPA뉴스 | 2028년 시작되는 지속가능성(ESG) 공시 제도화 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9YWWlTdzE5aE13VmhNQk4yZUJtZ0c1OVFDSzEzTFdlTDM3WnlMTHUxVzVPMVdtTTd0RHNNUko4alpKZXJFcmVlM2x6elFHTmp0TDIzVjVERjdScWk4U3Uza2htRTJuNXBz?oc=5 |  |
| esg | 한국경제 | ESG 공시 표류와 RE100 위기…한국 경제 골든타임은 지금[기고] | https://magazine.hankyung.com/business/article/202611172333b |  |
| esg | 한국경제 | “우리 기업의 공시 법제화 대응은?”…‘제1기 ESG 공시 클래스’ 성료 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1YLWl5aDBYcXFEd3V5cnc1enhiaWlSVXF6Rlk3TnhlaUVZMEFBWHNGRmthSVhackFNUkpVNElVRVQtMF9SZUw4c3p5ZUxXRnRHOHVLRTY5OXY1dw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 2026년 지속가능경영보고서로 읽는 ESG 공시 흐름 다섯 가지 | https://www.hellot.net/news/article.html?no=116966 |  |
| esg | sisunnews.co.kr | 한국준법진흥원, 내년 1월 14일 '2027 준법·지속가능경영 ISO·ESG·CP 워크... | http://www.sisunnews.co.kr/news/articleView.html?idxno=251094 |  |
| esg | news2day.co.kr | 국회 금융입법 본격화...금융사 보안 책임·ESG 공시·디지털자산 규제... | https://www.news2day.co.kr/article/20261206500022 |  |
| esg | ccdailynews.com | 우석대 ESG국가정책연구소, 5일 'ESG 공시 제도화와 지역 중소기업의 대... | https://www.ccdailynews.com/news/articleView.html?idxno=2454931 |  |
| esg | fetv.co.kr | 하나금융, CDP 기후변화 대응 '리더십 A'…탄소중립·ESG 공시 선제 대응 | https://www.fetv.co.kr/news/articleView.html?idxno=314620 |  |
| esg | kpenews.com | [ESG전략] 사회공헌 프로젝트 인정 한화호텔·최신 ESG 공시 기준 적용 ... | https://kpenews.com/View.aspx?No=4328948 |  |
| esg | consumerwide.com | [기획, 전문가에게 듣다 ㊶] “ESG 공시 코앞, 그린워싱 철퇴”… 정지선 책임의 KSSB 해법 [BSI 코리아] - 가치소비뉴스 컨슈머와이드 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5DTFVJMWNKOF9nSkF5bUxoT2s4MHFZWGNGQ2FGUTRxZWVkSVo5YVBjZTlmdzVKOXd4Uko0Yk9qVk5DQ1U5TGJSNmNsNUpYOTViYmdiaTdoZzYzU0VLcElaQnhBWElOa3kxWkltZ29XTdIBc0FVX3lxTE9SV05oZDhxWEtjbHdPalh4TVZwa0RpRWVpUERoQ0RnajIyNjlrSmJzdTdGXzZSTDAxZjBCUWJfdlJNUUtuNU9pMzBQaFNQM1FhRTlZOWpQVTRFVGhiM1FvTERfZWc4dVA4bkVZX3RKSVB6V2c?oc=5 |  |
| esg | energydaily.co.kr | [초점] 환경정보 공개가 '기업 경쟁력'…ESG 공시·EU 공급망 규제 대응... | https://www.energydaily.co.kr/news/articleView.html?idxno=205428 |  |
| esg | fairn.co.kr | BSI 영국표준협회, 지속가능성 공시 대응 세미나 - 공정뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBwelNZa29VbG4wQ2ItN3hhemZZQk96bmVOMUloemI3bGp2TXBtYnhLMnc3OEtlbC1PMmM4WUtzRUZ3TmJUQmU5bGJ2cHl4bm5WZkswTVplc21mbk91dVI3S1ZUM09TdVhjTmc?oc=5 |  |
| tax | 한국세정신문 | 조세심판원 "재산세 납부 의무자가 반드시 종부세 납세의무자는 아냐" | https://www.taxtimes.co.kr/news/article.html?no=277875 |  |
| tax | 한국세정신문 | 111일 만에 전입신고…실거주 확인 땐 취득세 감면 | https://www.taxtimes.co.kr/news/article.html?no=277876 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(64) 토지의 무상사용과 재산세 비과세의 실질 | http://www.intn.co.kr/news/articleView.html?idxno=2054488 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(67) 대도시 내 부동산 취득세 중과, '형식' 아닌... | https://www.intn.co.kr/news/articleView.html?idxno=3000354 |  |
| tax | 매일경제 | "세무사 1만8000명 홍보대사로 …재정 취약지역 세액공제 우대를" | https://www.mk.co.kr/article/12227892 |  |
| tax | 이데일리 | 전입신고 깜빡한 사위…장인·장모에 '재산세 폭탄'[세금, 그 후] | https://www.edaily.co.kr/News/Read?newsId=01079126645675568&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 파이낸셜뉴스 | 지방교부세 보강 이어 법인세 지방이양까지..재정분권 논의 본격화 | https://www.fnnews.com/news/202612031640114025 |  |
| tax | 이데일리 | 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” | https://www.edaily.co.kr/News/Read?newsId=03424326645674912&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 이데일리 | “형 집이 왜 내 집이야?”…잠깐 얹혀살았을 뿐인데 '재산세 2배'[세금... | https://www.edaily.co.kr/News/Read?newsId=01079126645650312&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | sejungilbo.com | [`26 본회의 통과-조특법] 월세 세액공제 한도 1400만원으로 확대…'국내... | https://www.sejungilbo.com/news/articleView.html?idxno=61411 |  |
| tax | sejungilbo.com | [판세] 국가별 외국납부세액 공제한도금액 계산시 '국가'의 의미 | https://www.sejungilbo.com/news/articleView.html?idxno=61177 |  |
| tax | jeonmae.co.kr | 부산시, 취득세 과세기법 개발… 400억 원 숨은 세원 발굴 | https://www.jeonmae.co.kr/news/articleView.html?idxno=1319945 |  |
| tax | kukinews.com | 지목변경 취득세 ‘계산식 빈틈’ 찾은 부산시…400억 세수효과, 전국 ... | https://www.kukinews.com/article/view/kuk202612070147 |  |
| tax | news.mtn.co.kr | 적자 기업도 세액공제 혜택 누릴까…정부, 직접환급 검토 | https://news.mtn.co.kr/article/2026120510590523606 |  |
| tax | vegannews.co.kr | 인적용역 원천징수율 1월부터 2.2%로 낮아진다 | https://www.vegannews.co.kr/news/article.html?no=416971 |  |
| tax | zdnet.co.kr | "AIDC 세액공제, 반도체 수준으로 높여야" | https://zdnet.co.kr/view/?no=20261204172653 |  |
| tax | niceeconomy.co.kr | 반도체 시험시설 특례 통과…세수추계·부가세 빠져 | https://www.niceeconomy.co.kr/news/articleView.html?idxno=92163 |  |
| tax | hidomin.com | 인적용역 사업소득 원천징수세율 2%로 인하 | https://www.hidomin.com/news/articleView.html?idxno=732201 |  |
| tax | hidomin.com | 인구감소지역 주택 취득 세제 혜택 연장 | https://www.hidomin.com/news/articleView.html?idxno=732196 |  |
| tax | taxwatch.co.kr | 작년엔 안 됐는데 올해는 된다?…연말정산 체크포인트 | https://www.taxwatch.co.kr/article/tax/2026/11/27/0001/naver |  |
| tax | news.tf.co.kr | 다가오는 LG家 윤관 '법인세 불복' 2심…'세금 회피 검머외' 꼬리표 뗄까 | https://news.tf.co.kr/read/economy/2395881.htm |  |
| tax | dailypharm.com | 매약 비중 큰 약국 세부담 피했다…카드세액공제 현행 유지 | https://www.dailypharm.com/user/news/345217?REFERER=NP |  |
| tax | ajunews.com | 전기차 세액공제 신설·종부세 공제 14억원…세제개편안 재경위 통과 | https://www.ajunews.com/view/20261130190020203 |  |
| tax | koscaj.com | "하도급받은 공사액보다 더 큰 세금계산서는 가공거래" | https://www.koscaj.com/news/articleView.html?idxno=327682 |  |
| tax | sejungilbo.com | 사무장에게 상호 빌려주고 세금계산서 발급한 회계법인…심판원 "가산세... | https://www.sejungilbo.com/news/articleView.html?idxno=61223 |  |
| tax | fieldnews.kr | [단독] 국세청 조사대로 법인세 낸 인천공항공사, 4년치 환급 거부 뒤집... | http://www.fieldnews.kr/news/articleView.html?idxno=33316 |  |
| tax | kyeonggi.com | 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9VUkZjcmNGVThXaXFwdlpfS0pUVjVMQXJMYUJ4YnF5TVo0SjRHcXZiekNScnkzeWhaT25kWkhFTlhabGZZdmxnSllpU2YwWG53YjFfT3lzUWlSMkE?oc=5 |  |
| tax | contents.premium.naver.com | [2026 세제개편] 지금 안 팔면 세금만 4.5억 더 냅니다. 등록임대 아파트 매도 골든타임 총정리 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMiigFBVV95cUxQWDlDRG51cXFJa0EzNEE4QzMwY1RIQ0IyanVjZ1V2ZG14Qzd5a2x1Z3lZRnU1b1Y2N3Mtakx0eUFHTVhnODNXNWlJYzVrVml3aFJmUzhiMmJSLTNJRjZCblBkRmZhekwyTjBtM1NOTkplVU01QkZ6NnBucnBZTnNrXzZ4Z3E3TktILUE?oc=5 |  |
| tax | sejungilbo.com | [절세톡톡] 일시적2주택 취득세, 용도변경도 종전주택처분일까요? | https://www.sejungilbo.com/news/articleView.html?idxno=61088 |  |
| tax | sejungilbo.com | [절세톡톡] 매매계약에 따라 상가로 용도변경후 양도한 경우 부가가치세... | https://www.sejungilbo.com/news/articleView.html?idxno=59962 |  |
| tax | updownnews.co.kr | 기아, 현대카드 포인트 부담분 부가세 환급 불발…"결정 존중·소송 취하... | https://www.updownnews.co.kr/news/articleView.html?idxno=319665 |  |
| tax | sejungilbo.com | [판세] 과세기간이 다른 여러 국가의 소득, 외국납부세액공제 계산방식... | https://www.sejungilbo.com/news/articleView.html?idxno=60678 |  |
| tax | sejungilbo.com | [판세] 사업 관련성 없는 지출의 매입세액공제 여부와 부가세법상 '수입... | https://www.sejungilbo.com/news/articleView.html?idxno=60677 |  |
| tax | the-today.com | 미국 보수 세액공제 막힌 구본성…쟁점은 근무지... 왜? | https://www.the-today.com/news/articleView.html?idxno=93441 |  |
| kifrs | 조세일보 | 금감원, 회계법인·감사반 회계현안 설명회…감리 지적사례·감독방향 ... | http://www.joseilbo.com/news/news_read.php?uid=580980&class=18&grp= |  |
| kifrs | 한국세정신문 | 한국회계기준원, KSSB 비상임위원에 김정일 대한상의 상근부회장 선임 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1QQkdfaGlxSmJXLWJ6ZWxsbmxpZVhYZHJHRWl4V0VIalhpZEJEYXJIUy1CSFQ1MzF3TEM5Y1JWdkxvVmkzZDNQSUpyVTNFSExWS2t6Q01Qem9VTkM1TzVheWpUS3Y?oc=5 |  |
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTFBzeU9rNU1EdHUxZlZPOGFLOFljdWxrLXE5bDlVS0xod0kxUXl1dm5TNXRFTzVVYVlpNUtfaFpzdERFNkxYdmIxTm5vdFZTUm5GWnJvQVM5SDBfaDhid29DXzk2YWJLRllWeEE?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑨] 손익 분류 개편, 현금흐름표는? - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5kYi13cTFSSkpCS0VXWXdpMHBNdkJsMkEzR3ZuSjBvWG9iUkpnRXJxNnJnNllROGhOZWlVTXJ6QXRZU3ZRZ2U0d3h1UGZNYjIwbXdobGpsVUxhcDFjbkZPT1NNbHdCM2xD?oc=5 |  |
| kifrs | 한국세정신문 | "재무제표 정정 또는 고의·중과실로 손실 내면 이미 지급한 성과보수 환수" - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5yN0FYRC1aQ3dWWHFDanRvN3pudVRibXBrYk42bDVpZ3hrZnkwMGlGYkZFWXpGZlQzNGpYQTZYeXJnSnZ1ZkRsdHZaMEpkS0ZMRUg3Y1F6ZnRlSGtDQ284MmVMTTE?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑧] 현금흐름표도 함께 바뀐다 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5OWVd5Z0VCYWFKcFRxZ2MydDVicTBORGU5YzhnTFpXQ1NLRFJ0ZHNLVzRKd3N2SEZuQlJqTFZWb1ZidWN2MGJfQmM5ZzdWZmVvVXBTcGNlNFRhT2ZTT2pqYnZ6bEc3aXJv?oc=5 |  |
| kifrs | CPA뉴스 | '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBIQTJ0X1JOSU9ma2J1MTBkVG5aVVo5bmtPUF9PVy0tT3R4NFN1NE5CcndSOE9EQjgtVUNydXJXak9UcFpTZTFydUxzdnhnY1pqdy10U21mdVVSbVNNT0I2NEVocnhURmw4?oc=5 |  |
| kifrs | 조세일보 | [진단] 제각각 회계기준, '회계기본법'으로 통일되나 - 조세일보 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1iZExnWDViSmtJa1VsVmpUS3MtTHpYcDNDQU1iWkFWMlBkYi1QMjljcW9za0MwUjE5Vmg4V2dkdDg5blhYZjFrNkhDRmRkbnZ2bjVla0pOR2xMenlvUEc4?oc=5 |  |
| kifrs | CPA뉴스 | [재무제표 수다떨기] 기업 인수 뒤의 숨은 이야기, 외부평가 의견서와 M&A 공시 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFA4UVFYV2FvWGtPaTZjbVIxQjBESjVJenlJallEaERzQXhUczVGMm1KVmdYb1BwMzRlXzE0dXlhUXA5eS1ya0VwNVFRSnVWM08ybWJlalFfLUUzOUI0OTdVNUlaelFMTEFL?oc=5 |  |
| kifrs | EY한영 | EY한영 설문조사, K-IFRS 제1118호 준비 완료 기업 16%에 불과 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE93b0lTOVNRRHk3am03YUdVT0hoVWQ4WHZfWTI4NFRZVmVidDV3Y2hJNEtneTBIMnFOb2w5WEItT0ZtT1BjMW14U2psY0xqcWd2d19feUs1cUNncnl5Ukg3N180U05ad1FlWGo2TXo4UzcyVVdub2pZSzlxNUdBdzg?oc=5 |  |
| kifrs | 머니투데이 | "PRS는 대출" 금융당국, 회계처리 기준 손본다...기업은 자금조달 '비상' - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBUSmhWQWNlYi05cTZQSW1maE5WaXVMcW1FaEJheGxWYW9YMkN5dVRnWmQ5Y0RwLUdlZDZ5QzRJSHZCVGRTQWhidzE5VnpLT1VoUHZmdXNUWUlycTJ6Q1JtY3B2R0RhQjg50gFuQVVfeXFMTkg2anExMnltRDNqdDJuZnNveGxzM0FTUW5UYkdNZG53YVV4ZFdaSGtMcHQwUzE4M25fQXBTTjFJYVRfYnNpODM0NThBS3RrampVUWVQS2RfZHR2YWhZN0pyT2RTRlpOX2JQTFg5Y0E?oc=5 |  |
| kifrs | 파이낸셜뉴스 | 엔비디아, 젠슨 황 스캔들에 재무제표 뜯어고쳐야...'진퇴양난' - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBPZDAyYUVSMWJlSGEzVVNWLWJCUGstMXI5TTNJc0xNU3FDeGRFSjhKaGxhbFpNY0J2NllBbVZxNlFjNVNkbFo5WGViZ1VKNGsxakd4X28zNmZ5QQ?oc=5 |  |
| kifrs | 매일경제 | 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE1ITUwxLW9nQWx4U0gycHlMdWxqVDAyeHRvLWxqRnpKT2FjVDI0SXluZlRQeWF5RWNlbHlmZEhPUGZYekhlZk1pUGNoSkRzRVdkbHc?oc=5 |  |
| kifrs | 한국경제 | 개인은 반토막 나는데 거래소는 ‘현금 부자’… 재무제표로 본 가상자산의 민낯 - 한경매거진 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBNM2VJQ3d2V0hrWGZRcWtna3hnS245NmlsSm5aTDNNdjQ1c29xWUdINFB4X0V2MDFjUUZBZ0xlY2ZEQWd4cWhRU1B0S19IZ1MyUnRaWlpfeEt1SXl5eFNvUWl1aXBpLVVaR043LQ?oc=5 |  |
| kifrs | 매일경제 | ‘회계처리기준 위반’ 해태제과식품, 거래 재개 첫날 급락…11%대 ‘뚝’ - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE51S0dscjIzU0MxMnhMZXB0elJqR3lfNnFHTzh5QzA2UzNhbUtVX0hhVnVHTzNIU01QZzV4YVZodnJSLW1vZmktQmcxOGRkWWhPeUE?oc=5 |  |
| kifrs | 한국경제 | 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... | https://www.hankyung.com/article/202611200435r |  |
| kifrs | 매일경제 | “글로벌 투자자들, 재무제표급 ESG공시 원해” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5wb2Z4TVdNX0NsQndNU08tQldGZ2JGOFhpTmVTM2x2b0FtY2xYOEVPWGFRaFdhTWw3Rk1jQWNnRHJ3WldSa3RyV1RldHRhLXZsaVE?oc=5 |  |
| kifrs | 머니투데이 | "이런 회사는 거들떠보지도 마세요"…회계사가 경고한 재무제표 신호 \| 이대훈 회계사 - 머니투데이 | https://news.google.com/rss/articles/CBMiU0FVX3lxTE5JTkZueGtnejVfQkg5QkxUclVDUm8wVkRrVW9wamxneXp6R0lxdE9iRkpGell6N1dnTnhhTF91UlVlZ1EzQ3pIZl94MGZSbUhDcTVF?oc=5 |  |
| kifrs | 이데일리 | 이찬진 금감원장 “20년 회계 감리주기, 3~5년으로 단축할 것” - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5hOGxfUGFwSWVfS1FMTlFrd2VqSmQ4bENiSXdxSWU4YklEcXlBVXlxM0lrNFlFc2o0ZFRzbFNFdGNuMndVc011X3dqY1ZDbzFSTXBPZFRONVFfbE5hek9iRFNhaTZXWlZqV0xVbUNLY01qSjA?oc=5 |  |
| kifrs | viva100.com | 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1LcHBHTXVGWFJqamwtYVVCeWV6M3Z3a19ua2pkYXI4UmM2TlNrUjJ5Y1BJaUc1bi1aOEpwaWptdlpSc2xXM2tETV9KdHByVzBWZ29xWnpqYUtsZw?oc=5 |  |
| kifrs | etoday.co.kr | 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBwM2dRdVdadG43Sjl5bVVWTUxVa0w1aVl4WEdyaEIwYTNpU19mbkV0d1R3eVhNZ2V2c3Fsc2F5NkJSTGtpam4zZnNYaTlDeWJxMWlaTg?oc=5 |  |
| kifrs | joseplus.com | 회계기준원, IASB 위원 초청 K-IFRS 제1118호 ‘재무제표 표시와 공시’ 세미나 개최 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFBOTGZHQncyWkZkNWphSDRhUGV1S3ZSNDYxWmxtRVpVUkV4SzVxaGV0eWZ1allzUnJ1REVBTXBsY1BLcGpoVU9JblZRWjZQcy1MSFh4Ym5RWEnSAVNBVV95cUxORWdjXzk0bGwzdHhMMzJMQjNCWm5Rb0xxTWctc2lOaFZmQ215Tl9iZS1ZTGlwckpUTjBmUnVmQ2h1V0ZEdHQtUHJrOUhBZEtCUnJ5QQ?oc=5 |  |
| kifrs | news.einfomax.co.kr | 영풍·고려아연 회계감리 직전 자리 뜬 증선위원…배경은 - 연합인포맥스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE81Q05HVEl1U0M0MXlBdV9ZVGcxOVk1R0hQUFBzMUdxdGtGajVjUEZkb1I1ZGNtRzJiOVM0Y1dZaTJRWHRLYjgxV3YyaDMtZTRjbFZCd3VHTkhYZnA1bEZSOXMzNGlUZnFJc3BQOHgyczI?oc=5 |  |
| kifrs | jemin.com | 엔비디아(NVDA) 회계 리스크 확산…젠슨 황 논란에 재무제표 수정 가능성 - 제민일보 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTFBRWHczMkJ4R3FuT0trRkI3dGg3Rjg5Qm1OSkpBUUp1TlZvN1h0Q2JsYXIwTlNJNm1YVnk4b05ZdnZqSDJNYk0wbHJtcnZ5dy1GM0RrWmV5R0xYNjhzVGpER01WZGJkT0E?oc=5 |  |
| kifrs | kr.investing.com | 미국, Nvidia 범죄 아닌 사업 관계 조사…재무제표 재작성 위험도 - Investing.com 한국어 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1yZkY3Y3EzRm9xQnJUdEd4OHNrbXZrNXVkSWFKMTFIQXRCYzdzSXdTNkZhRk1JSkFKX2ZSem1MbXdFcDV1czRnQldPVFN1MkhyeGdLTzBsTzFSS2kyeWktbmJkSW14SzdxT3c?oc=5 |  |
| kifrs | besteleven.com | [오피셜] 맨시티도 공식 성명문으로 사무국 결정문에 정면 반박… “문제 된 지급 내역, EPL 규정 따라 적절히 회계 처리했다” - 베스트일레븐 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5fWkE5ZUQta1B5U0Jmb21hUVIxY2VmOFlRaEl2Rks0aHI4c0FYLWluQmNEWmlFYy1JZGxpMjZkcVdEZ1hVVGMxSjlWa2pCRHZYa0RXTV9QRGpLMFlIdXR6Y19FTGIzdlh1RlNOQWVR?oc=5 |  |
| kifrs | autodaily.co.kr | 고려아연, MBK·영풍 투자손실 주장 반박⋯“844억원 이미 재무제표 반영” - 엠투데이 | https://news.google.com/rss/articles/CBMib0FVX3lxTE15SW9ydWJTSDRJSWprU0tVRTZIeEUyNzh3dmROWE43cXpsUTFieUQyeUliOTdxQjdtVUItb1c5NDc1UVhNdFVsdGJabFB2MEU1Q3hMWndCc1Ytb3JhX0diQUNtQ2o3djFEUzRoQU1Bcw?oc=5 |  |
| kifrs | biz.newdaily.co.kr | 국제시세·회계기준 무시, 손실보전액 30%도 못 미쳐 … 석유 최고가격제 법정 공방 불가피 - 뉴데일리 경제 | https://news.google.com/rss/articles/CBMie0FVX3lxTE53OEVJRWFSQlJTMDdCNzFYNUhMZFFnMlprNldRYUdibk9TNEJkTnkzbWJiV1pjMTBDQXo3bWo4V01KVTUxZ0dzT05sWVJSclNtZXMwY0h2U1lGQUs5MzdhLUFMR0Q5ZDZQREE1VEJuMl9yVE5YQklzcUM0Z9IBgAFBVV95cUxNSVZvVVlIQVlpcVJtbGFzcWJiZURaX3JMUTk4NzNmSWFuNHFWeDJHSkotVDl1NFViOEdUTEpWQ0x3MGZGSnkweTVTMXpCSkh2bGw0SUN3bzNOV3hpZndQa0xYQ2lVdWRsQzk2aVl4UVpQQy1oNjRMeHR4ZFpicUZfcw?oc=5 |  |
| kifrs | crowe.com | K-IFRS 제1118호 영향 관련 사전 주석공시 모범사례 마련 \| 한울회계법인 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE13d18yem9ReWp0R1hMQXhJaVctcGpyTzgxRm9XSXBNOXZxcnNZaDhfZVgzajBhR0gwNm9EQnBmZElrWWhsQ01mbE05dzc5NmVWbksxVVE5STk?oc=5 |  |
| kifrs | tfmedia.co.kr | 제9대 회계기준위 상임위원에 김재호 회계기준실장 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBWdFhiU0RQekZiVE9zb1VzYWNYODdpZzVSbmE0U2pkNlc4aHlGS21FUVdpang4bHJ0TXo3d1J1ZU5BNWRqVm1xZXpETlhLLU5GYmNJV3FwaFoxbkJrTXFyZlRYTQ?oc=5 |  |
| kifrs | edata.ekn.kr | [기후경영 포럼] 윤나영 한국회계기준원 팀장 “온실가스 배출량 측정, 조직경계·산정기준부터 따져야” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9ZZ1ZfbmRGdGQ3aVVyQ2xjN3FLdlVieXNqNW85MXdCeEd6M0ZLT2ZDTUU3RnVid2xTQ2NXUVR4RDNsVGRWQUJUN3BSb0FhN3A3U0ZKbjNYd29fX19vVFE?oc=5 |  |
| kifrs | joseplus.com | 회계기준원, KSSB 공시기준 파일럿 테스트…전문가 TF 논의 착수 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE1RaUpIeDFhcmlxZnNlRzdmaGpSQlVFSmNZVW5SZEE1a3JEQVEtQzc0MGJBWlg4dVRiSF80ZmREakM4NGVqbTJYcFhQNURTVV9DZ0J5T3JBd2TSAVNBVV95cUxQVXlNZWU5R19CVWs4MUZ3S3lnTEhGRGxmTlZCcXcwM1I2RkpwMWhDN2x0TkNkTlhyaGdKZ0FoZmU1T1BxRElhZ1N3M09ZaTJqTDAzYw?oc=5 |  |
| kifrs | biz.chosun.com | [단독] 10대 그룹 CFO 내달 회동…국제회계기준 발언권 확대 논의 - Chosunbiz | https://news.google.com/rss/articles/CBMihAFBVV95cUxPbm9pdFYyUTV6YUU2ZkpEdVFVNmwyOXcyeF9TV3dMazRZdTRsMEJvYVNrSlJpSG5oODZkb2lJQ0tsRGNjbktXXzZkdlJTalNiYWJBVDhrUmktM3FUT2k0eWJ4SHJBdHNCdDVnNmUtUklSWnVsOU01X1NLcjVqQmhiRHFZNk7SAZgBQVVfeXFMTlVZMGMxWGMwdXg3SktMZ0JMSmZacFR1Z0g2WlFBZXZscVBvck9qYmdDa01qMFlJUEVCNjhaX1VIMkVKdkV0OERYYkRpWTdkQU96SDEzX0NXbFppN0hUMG9waHlEbHdwd05YQXM5UUZXV3J3cno2TzZpNjBhcG9zaUwtQ21zU05rWWdYVExsZFJlOERuQzNSSzI?oc=5 |  |
| kifrs | hidomin.com | “좋은 회사는 재무제표부터 다르다” - 경북도민일보 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9hRXJJZDlCZVBjOGMtNGpwLVY3MEdteUpzeUlFSkZJS2FodWNnckhCaXVjRWpqdDNPSnNVU2dUUExPek16TUNCRFcxcWhhZ29ldnRja1VXQVBud3hTNDdLdWNRVVdjbWZMSmc?oc=5 |  |
| kifrs | opinionnews.co.kr | 美 증권위, 엔비디아 회계 처리 방식 조사 - 오피니언뉴스 | https://news.google.com/rss/articles/CBMickFVX3lxTE9WeVlZRG8wdjhmVjFaMHYwQjNRcS1HbGhGc0RfQWF3eWJhb2FreXd2WjBtNDF6Q3pBZHdsT2Rlb1VQVWdkczF2ZDJXMkQyMzJSR0FtR1lXTkI4cmtlM090V2RMQWVBcndYX0YwcHhBb1hzQQ?oc=5 |  |
| kifrs | yna.co.kr | 올해 두나무 흑자·빗썸 적자…"배경엔 회계기준 차이" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1rOWZja2JQMExkMFlCd0diYU4temNSR2JZTllYSlZTLVYyUTdBOERMQmFXeDNEdnA5SnRWQmw1YmlfXzRsdF9ndlpSOVJPbDlrNE5MczY3ejdpZmPSAWBBVV95cUxPb3ZnTksxNlMyY1FVYzE1a3h0c3ZFRFFQUzZxek16V3RubV95TmRyN1ZrYi1GejlteFphOExpeGdHVFU5TUdmRFA3Q24yR3k0b1FJSmN3cWQzT2FTOG1uUFo?oc=5 |  |
| kifrs | cc.newdaily.co.kr | 세종교육청 예산 집행 '엉망'… 7억4천만 원 회계처리 부적정 적발 - 뉴데일리 충청세종 | https://news.google.com/rss/articles/CBMiekFVX3lxTE5EMVNURVNwdEtPSVlySjNWOWdqWnNTLWNHaGU1N2lxWVhpNUJSd0RVOEZlY0hFVmw5VDR6ZHRGOWRJY0tIay1QU21ETmprbnlNNS1RaUdWLXlBQTlZUzBkeEFtMTFmek94blRCSloyUnN6Y1JiRU5TWklR0gF_QVVfeXFMTXFsNksxTDN5a3d4bUVneFZKTTNuUG5hNHdVYU9GaWJIMS1OZ0JyMTE5QlgtRVdXLTZvR3hoMXAwd193X2VlQldDZ19lNnd5UktCbml6WUIwQVN1SHRQOGNsbEk4M0poUGwtODVsYTAzOS1rcE96MHY0TmpfdHJWWQ?oc=5 |  |
| kifrs | safetimes.co.kr | 금감원 20년 걸리는 상장사 회계감리 주기 '단축' - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBha2RUM2lwVUQ5SnFaQTFFXzdRR3o4YmpPUDlmVVI4SmE1X1g5bHY3RFBFLVFtaUloX2hZak9BWlFmVEdaYXFpNlByLVl6cWNkRm1qQW1FYzJaNGw1Tm5nUUVQNmp0TXQxSWttQ0MtVdIBc0FVX3lxTFBQbDRmNi1JeE9xeGoxSEtpZEN6b1lHUTV2QXlLUldNSDQxYmh2Njc0eXZzb1IzNWZwNzVUdjdpZXFZS3Q1NndQYi1aOVl3d0pFQkhEX1ptQTkyNmpFS1I1VllGTGZaZUdNTHZpSHNPVDRkdjQ?oc=5 |  |
| kifrs | donga.com | 차액가맹금 줄소송과 재무제표의 침묵[기고/김진욱] - 동아일보 | https://news.google.com/rss/articles/CBMidkFVX3lxTE5zUFg0OWxBNDZzdm95b19JdmhudVVOdk9zREVXam9sMkJ2NzB2bjlyTUhLUm91anJMYWZuaVFGamUwMGY0Zmk2VHBLNmcybmIzamx5eGhvRkZ0TDdTOUt6ZWVCV3NmSG9SMXlOVmNuZU8zNnVNalHSAWZBVV95cUxNazdhTXZ5aksxR3ctbTVwUklUX19CR2JMN0pyYzNXOENFSDgyN1hnZk9pR2lrZFRmZ1FKWUY2UzBobU1BdEFmRmVaYS01OElLT2RQcld6amR1UzNnVDNQR242UG5yZWc?oc=5 |  |
| kifrs | joongang.co.kr | 기준 바꾸니 27조 흑자가 적자로…새 회계기준에 지주사 ‘비상’ - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE4ybk5IZk1jY3dMRTE3a21sWnlBZ0RYcVpPYnduMW56UzJhek1fellTTEdkMmJSelc1LVBIME55clJXYko5Z0lnbkpEakVFbmVkdmdzbHB3?oc=5 |  |
| kifrs | yna.co.kr | 증선위, 해태제과에 감사인지정 등 조치…회계처리 위반 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9VYm1UdW9mM2l1SG84VFJPSnBhSHNGa1dpUzJobWpjNnJ1aXliX2RGMkhNR3FPM09rYjQtREI1d0hBTHU3V2V5aGcwRzJfUEpvaFdvc1V3WENNeVHSAWBBVV95cUxQT2JUYXQzVE5hTGZwR0dROTBxLU93YWYyUDdjMkVxbjBtaEFMYzltaWNJRzRKLVh1OG1ZLWx1ZEJTOWktcHZFRmNOR1lfZzdjZG5wdnB5YzM0M3dra0hXaDU?oc=5 |  |
| kifrs | junggi.co.kr | 상장회사 재무제표·내부회계 감사의견 동반 개선 - 중기이코노미 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBrUWtxdS00QlBvQjdDdGxaeUNqS1hwMzVlTUs5eExsVDBNOGlLWDlKUVF5clJIcHJWX2gxSlRVWk5NZ0FLZkZ6UDdHNXYwMF85Qkt0Z2dUWUFvZU5XVTlBX2YzRVVQajN0dWc?oc=5 |  |
| kifrs | safetimes.co.kr | 금융위 '회계처리 위반' 금양에 과징금 76억 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE85NENZdTJ1VVl2Zl85aFlqUnVCa2tuZ19BWk1BRWpOUkhrQXZVVzNIR1djeEh1YkVBY0hld1FkOGtiTEtlS3lUd29DcVNDdF9XSGVKMUxLeUc5RlQwUXpwbkRkWjFDNWNqb3Q4RzJKa9IBc0FVX3lxTE1MdWw3dTRUX2o2eEtKNFg1Wlgyb2tSY193eml3cUJ6M2ZoZDNRNFVoLXgxRWZZblBJN2xqZklteFExdDEtaEppU0RvZ1I1ZFFUYTExaGVteUxxSkxhOVJQMzhqTlluMGs0MFpGLVdNQ2lpQjQ?oc=5 |  |
| kifrs | yna.co.kr | 금융위, '회계처리 위반' 해태제과·관계자들에 13억 과징금 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBJYkpxaXBTcjhUQkZPcHVfay1mQnptQXRhMklhUVNBQ3VSZy1WYWpzeVp4eGdkMmF2bHhDclR6ZHMtMnNJQlNWYVFmb2tsWWxYYndaTEFrcVVHZUnSAWBBVV95cUxPelVLaldNY3hnelFDQzFqaVY0UDBDX3EwY2xkU0QzS3JBc0JBUm5STlFaVlhxRnlpN0FmbXNSQjdEd28zTXFCQWctb2JYN3JLWGZQcUZFdEM3MzJtOFhTTlk?oc=5 |  |
| kifrs | news.bizwatch.co.kr | [SFS 2.0]재무제표 밖 거래망까지 읽는다…AI가 넓힌 신용평가 - 비즈워치 | https://news.google.com/rss/articles/CBMia0FVX3lxTFBBOFR0QWktVXlHMWpfSjFlTVEzTk1kTm9QQzhjN2VTYWpOVFcwVnlMUnNxNXZ5MzRqOWJBNnY0aWlPY2JWZ2NGNWdkV3hlMXpRdmxjQmtucVc3aHVDRVgxMHlVNGJhRGtQVldr?oc=5 |  |
| kifrs | ebn.co.kr | '감독회계 포획'에 갇힌 K-IFRS17…보험사 회계 착시와 주주환원 훼손 | https://www.ebn.co.kr/news/articleView.html?idxno=1729955 |  |
| icfr | 이데일리 | 엔비디아, 분기보고서 기한 내 제출 못해…"내부통제에 중대한 취약점" - 이데일리 | https://news.google.com/rss/articles/CBMigAFBVV95cUxNbkVMM1NobzNTejFmaEVZZ3pzd1pkWG5UME5MeUptV1lUQXRFRzNaWDhJWWx3YXBrd0hlVWpzdTJ2SXh6WWM4YUYzMnZsN1lXSERwN1B5OWN6UWVyZkNfTlpELWxoc0RWc3RmdUJTYk1kTjFjNGcyRFQxZ2ZRLWhtVA?oc=5 |  |
| icfr | 파이낸셜뉴스 | "내부통제 경험 나누고 취약점 보완"…기보, 5개 공공기관과 맞손 - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5sRTdPR2RaQWozMU5mSXk0angteXYzZWU1eG9rbFhqNlRqazlDMFlNbmE5U1ZEdENoMVBRQ2RhRGxxSjd0Z2tMX3Z4VVVHeGpxR0dzcmhvWGFCUQ?oc=5 |  |
| icfr | newscenterkorea.com | 엔비디아, SEC에 "내부통제 중대한 취약점" 공시… 황 CEO 조사 속 분기보고서 제출 늦춘다 - https://www.newscenterkorea.com/ | https://news.google.com/rss/articles/CBMickFVX3lxTFBtQ05XbmxvWHZiYnliOHZQYlRrZzJPaHU3dmFsS2xfZnBGbjNzMWM4RVJPd2lFcDZXOXVZSGdVZVBXYmx0Z0pTRzVtbUpQUDVjLTRIRW9SZGNhRWZhcVgxN09NYVlubDFpSmhObjg0UzNKQQ?oc=5 |  |
| icfr | news.hada.io | Nvidia, 내부통제의 중대한 취약점으로 분기 보고서 제출 지연 - GeekNews | https://news.google.com/rss/articles/CBMiS0FVX3lxTE1veGF4VXdXNVBtUmVlRlRjTERxMmEzNW1xWlVLb0tHZGFVOTljOURpLW5ZMWg3bXQ5Y2ZoRVlFOFhNWjBEQ0E1MmtHaw?oc=5 |  |
| icfr | unite.ai | NVIDIA, 재무 보고 내부통제 취약점으로 10-Q 제출 연기 - Unite.AI | https://news.google.com/rss/articles/CBMikAFBVV95cUxQQWpRekRudzhuTUtxYjBOTHpQaXZrckxBX3V3RXVnMkN6QzVZVkVodkdhMmsxdGxOdnpuSWdHR1dYOGQtakFjZXJJWEtlYlUzcTNCaDN6T1ByOGJNX2l2S3ZxUjFPcXloT3pFdk9CNWJxM0poVmdzaHE0VEFOZm5ZNy1WaGhmTTNVWm9BQlNiQ1k?oc=5 |  |
| icfr | insjournal.co.kr | GA 검사 대응, 정도영업이 답이다...③"서류만 갖춰선 부족", 상시 내부통제로 '취약점'부터 잡아야 - 보험저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1wNE1tMXlPTk1hQXNhbzcxdm1CbkFKbHBnNzk3VGRKc3FwX1c0cU1seVVWNmlKMVA0Uzl2dGR0cllJSHZpa2w4a3hpT0Z0TzhKby0yUm9OaUtieC03aGlnU2M1WXp1NmdVdGJzNnNfTQ?oc=5 |  |
| icfr | enewstoday.co.kr | 신외감법, ‘감사 품질·투자자 보호’ 개선 효과 미비 - 이뉴스투데이 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBETExmZXlycGxuSndvSW5tRENIdmdVeFVya1RSOHZZdmlUb2lsUXVvMFVCWHpoTDJWQXEtNWF1X2htRG1fWHRuRDB3VGFxUjUyaG5La3FhMW1uYTkxZjN1YTAweFVZOHdiZ19FejdxelrSAXRBVV95cUxPOEFoSERVakpVNHBWMFc3d0VycnRMSkxoanFtSFhmUS1BTndKclpYaFlQTzhqQlZTWkkzOHcwUlNKQWhjWXJfWkJJQWxvMnh3ZmxxcTQ0dFpqQjZsc2Z4TmNyeWVXYjdsWi1lbTdhRUNPeDVOUw?oc=5 |  |
| icfr | news1.kr | 최운열 한공회장, 세계에 신외감법 성과 알려…"韓 회계투명성 껑충" - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9ITUEzOUMwcWJBVFF4cWRyT2NmZ2xKeHh1V2o0RVhVVmF6T3RkYUxzMGlCRFVtZ0pqNkdMV1hpUTdRaWpCOXVIc0lQY0Q2NUZCcHRoR3pCdnZNTkVyZFpR?oc=5 |  |
| icfr | lawtalk.co.kr | 회사 재무제표를 부풀렸는데 외감법 위반으로 처벌되나요 - 로톡 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE5SNHVGNVhqcF9pRjBSSFEtUzNPWWtJQldRYVAyY1hXZW1xaFB3ZWdKd1JHcXhXQ2YwQWU4cVBnWXNPcHZwYlhmU3NMWk9fd2M?oc=5 |  |
| icfr | tfmedia.co.kr | etaxkorea - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBuWEU3UmFjZ0VRRVdWRi1DQURQVTFHaEJmVFczbXN0Y2JRZzVxd0VqZU5QWEFtd2FiLTZMT3JDOXdEQXV6S2hQMV9tX05pRnI5T05YbE5hZy1zZUxBWEdjdg?oc=5 |  |

## excluded:other_industry_tax (36건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | jemin.com | 중소 게임사 국내 제작비 10% 세액공제 신설…2027년 세법 개정 | https://www.jemin.com/news/articleView.html?idxno=850500 |  |
| tax | newsis.com | 생산세액공제 통과됐지만…"250만원·내수한정으론 역부족" [K전기차의 ... | https://www.newsis.com/view/NISX20261203_0003895209 |  |
| tax | newsis.com | 재경부-산업부 넉 달 줄다리기…국회가 '세액공제' 카드 꺼냈다[전기차... | https://www.newsis.com/view/NISX20261204_0003896327 |  |
| tax | byline.network | 게임산업 숙원 첫발, 업계 “제작비 세액공제 환영” | https://byline.network/?p=9004111222630453 |  |
| tax | enewstoday.co.kr | 게임 제작비도 세액공제 대상에···중소 개발사 투자 부담 완화 | http://www.enewstoday.co.kr/news/articleView.html?idxno=2500403 |  |
| tax | game.dailyesports.com | 게임업계 4개 협회, 제작비 세액공제 도입 환영…“제도 안착·확대 위해... | http://game.dailyesports.com/view.php?ud=20261203172305614621ad998911_26 |  |
| tax | ziksir.com | 게임업계, 제작비 세액공제 도입 환영…지원 대상 확대 촉구 | https://www.ziksir.com/news/articleView.html?idxno=155718 |  |
| tax | asiatime.co.kr | 내년부터 게임 제작비 10% 세액공제…업계 "환영" | https://www.asiatime.co.kr/article/20261203500438 |  |
| tax | sateconomy.co.kr | 게임 제작비 세액공제 첫 도입…숙원 푼 게임업계 쌍수들어 환영 | https://sateconomy.co.kr/news/view/1065597472441212 |  |
| tax | getnews.co.kr | 게임업계 숙원 제작비 10% 세액공제…내년 1월부터 도입 | https://www.getnews.co.kr/news/articleView.html?idxno=889453 |  |
| tax | fomos.kr | 게임업계 4개 협회, 게임 제작비 세액공제 통과 환영 | https://www.fomos.kr/redirect/news_view?news_cate_id=2&entry_id=157872 |  |
| tax | theviewers.co.kr | 게임업계 “게임 콘텐츠 제작비용 세액공제 환영” | https://theviewers.co.kr/View.aspx?No=4342293 |  |
| tax | ebn.co.kr | 중소 게임사, 내년부터 국내 제작비 10% 세액공제…업계 "환영" | https://www.ebn.co.kr/news/articleView.html?idxno=1733886 |  |
| tax | gokorea.kr | 전기차 국내생산세액공제 포함, 대구 부품업계 숙원 풀렸다 | https://www.gokorea.kr/news/articleView.html?idxno=887895 |  |
| tax | ceoscoredaily.com | 게임 제작비 세액공제 국회 문턱 넘었다… 업계 “새로운 출발 환영” | https://www.ceoscoredaily.com/page/view/2026120315163402972 |  |
| tax | financialpost.co.kr | 전기차 세액공제안 국회 통과… 현대차그룹, '차값 인하' 카드 꺼낼까 | https://www.financialpost.co.kr/news/articleView.html?idxno=304861 |  |
| tax | asiaa.co.kr | 게임업계, '제작비 세액공제' 국회 통과 환영..."중소 개발사 여력 확대... | https://www.asiaa.co.kr/news/articleView.html?idxno=274367 |  |
| tax | zdnet.co.kr | 중소 게임사 제작비 10% 세액공제 신설…내년 지출분부터 적용 | https://zdnet.co.kr/view/?no=20261203151336 |  |
| tax | biz.newdaily.co.kr | 게임 4대 협회 “게임 제작비 세액공제 도입 환영 … 게임 개발에 최선... | https://biz.newdaily.co.kr/site/data/html/2026/12/03/2026120350296.html |  |
| tax | sisunnews.co.kr | 게임 제작비 세액공제 국회 통과…4개 협회 "전체 기업으로 확대" | http://www.sisunnews.co.kr/news/articleView.html?idxno=251021 |  |
| tax | industrynews.co.kr | 게임 업계 "제작비 세액공제 첫 도입…환영, 대기업·업데이트 비용 확... | https://www.industrynews.co.kr/news/articleView.html?idxno=90758 |  |
| tax | seoulfn.com | 중소 게임사 제작비 10% 세액공제···업데이트·유지보수 비용은 제외 | https://www.seoulfn.com/news/articleView.html?idxno=644817 |  |
| tax | 4th.kr | 게임 제작비 첫 세액공제..출시 뒤 업데이트 비용은 과제 | http://www.4th.kr/news/articleView.html?idxno=2123340 |  |
| tax | cstimes.com | 내년부터 중소 게임사 제작비 10% 세액공제…조특법 개정안 국회 통과 | https://www.cstimes.com/news/articleView.html?idxno=730571 |  |
| tax | worktoday.co.kr | 게임업계 4개 협회, 게임 콘텐츠 제작비 세액공제 도입 환영 | http://www.worktoday.co.kr/news/articleView.html?idxno=93148 |  |
| tax | dailian.co.kr | 게임업계 4대 협회 "제작비 세액공제 도입 환영" | https://www.dailian.co.kr/news/view/1723167/?sc=Naver |  |
| tax | chosun.com | 정의선 “생산세액공제 혜택 소비자에게 돌려 전기차 가격 낮출 것” | https://www.chosun.com/economy/auto/2026/12/03/XPYF6CP6WFFQDLF3DMKPFN4U3U/?utm_source=naver&utm_medium=referral&utm_campaign=naver-news |  |
| tax | xportsnews.com | 게임 제작비 세액공제에 업계 환영…'인건비 62%' 어디까지 인정받나 [엑... | https://www.xportsnews.com/article/2225537 |  |
| tax | 이데일리 | 게임업계 “중소기업 제작비 세액공제 환영” | https://www.edaily.co.kr/News/Read?newsId=03391526645674912&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 매일경제 | 게임업계 “제작비 세액공제 도입 ‘환영’…제도 안착·확대 ‘노력’... | https://www.mk.co.kr/article/12225148 |  |
| tax | inews24.com | 게임업계 "제작비 세액공제 도입 환영…적용 대상 확대해야" | http://www.inews24.com/view/2033505 |  |
| tax | game.donga.com | 게임업계 4개 협회, 중소 게임사 제작비 10% 세액공제 환영... 업데이트... | https://game.donga.com/125408/ |  |
| tax | wolyo.co.kr | 중소게임사에 10% 세액공제, 조특법 개정안 국회 본회의 통과 | https://www.wolyo.co.kr/news/articleView.html?idxno=321434 |  |
| tax | 조세일보 | 전기차 부품도 생산세액공제 인정… 전기차 감가상각비 상향도 | http://www.joseilbo.com/news/news_read.php?uid=580882&class=7&grp= |  |
| tax | newsis.com | 국산 전기차 배터리 리스 2년간 허용…핵심부품도 생산세액공제 | https://www.newsis.com/view/NISX20261201_0003890801 |  |
| tax | view.asiae.co.kr | 실거주 1주택 종부세 공제 14억…전기차 생산세액공제도 재경위 통과 | https://view.asiae.co.kr/article/2026113019051408016 |  |

## excluded:related_news_attached (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 | https://www.edaily.co.kr/News/Read?newsId=01207046645650968&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 관련 보도로 붙음: 2026년도 K-IFRS 제,개정 내용 설명회 개최 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE9nRjdudGFRU2U4Ung3OGVXVWFnQ0xuLWFpZjhQVWxVbV9iZWwtNURvem1KX3EzbWttUnRRYVpXZC1sZW5iLXNWdGdwSGZZbjVwODUyRFpiQnZZbkQzRjFDcHNGUQ?oc=5 | → 관련 보도로 붙음: 2027년 K-IFRS 제1118호 시행, 준비상황을 점검하세요 |

## excluded:similar_news_merged (107건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | ESG경제 | EU, 역외 기업 지속가능성 공시 초안 재검토 | https://www.esgeconomy.com/news/articleView.html?idxno=17648 | → 대표: [ESGX 이슈 5] EU, 역외기업 지속가능성 공시 완화안 재검토…공시 범위... |
| esg | edata.ekn.kr | ESG 공시 의무화법 여야 접점 찾아…연내 처리 가능성↑[김연지의 ESG 오답노트] - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9OQmhVTlVGWlpiU1NzRHhoS0J3aTNvejBiSXFHc2J1aDVPSURBWVFqaTVXZXFoVThVLU8yd05mcWJHMmo5bXBnQ3pXWlduQ21EbVhIbFlOR1VNS0M3bkE?oc=5 | → 대표: ESG 공시 의무화법, 8일 국회 소위 처리 가능성 [ESG 뉴스 5] |
| esg | ekn.kr | ESG 공시 의무화법 여야 접점 찾아…연내 처리 가능성↑[김연지의 ESG 오... | https://www.ekn.kr/web/view.php?key=20261207024159729 | → 대표: ESG 공시 의무화법, 8일 국회 소위 처리 가능성 [ESG 뉴스 5] |
| esg | econovill.com | 국회 금융입법 속도…해킹 과징금·ESG 공시·디지털자산법 처리 '주목' | https://www.econovill.com/news/articleView.html?idxno=759734 | → 대표: ESG 공시 의무화법, 8일 국회 소위 처리 가능성 [ESG 뉴스 5] |
| esg | 이데일리 | ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5RU3E5Sy1HWThETU15X0xDOC1lRWxRekFqTkNkcTZCaWdSVUhOcFl3Q0IyN25TREtMVGxQNWUwZ0haU0lOWG9fVmF4TG9YWUZmbC1udmtibzNVU05KNVZmMlpnT1lISEtwOS1ocXE5dmNiVVU?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | hankookilbo.com | 2028년 ESG 공시 의무화… 기업들 탄소 관리·법적 리스크 대비해야 - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE0wLXdUWE9raFJpckwtOEVyTGpQenBUNXZDWW16UzdCTmJXeEZJemZZZmgtSF9mdkd0YWx4VVliNXRWeXg0NXEwYzFJSE5ZbFFlc05XaXl0X040ckdIVGdOSVJpU3d3eVdiX3dfem9B0gFzQVVfeXFMT2gwblVWcWk3dXVRN1lDY2w1Qy0wZFcxd0F6UUxFclhsYkJzTW11eDlxNjZ3TF9xWnNQSlZFeHZFWmptRlQ0bnFvcFhzMnNETG4taEtWVkFaZGVWSEVkMmxhVF81U19pV29uWFZYWExpM3BtZw?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | m.viva100.com | 1년 남은 ‘ESG 공시’ 의무화⋯ “법적 리스크 점검 서둘러야” - 브릿지경제 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE1jVEV4V0s5SUtFQVhFUUZsM0hnWXlFSnhDVmNkVjJjQlZReGJ5QV9ULWVYcTE3N0dpc0FfR3ViSzU0RXdiREMzZmlKdHpySEJ2Z3RpUzg5MA?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | dailian.co.kr | ESG 공시 의무화 1년 앞…기업들 "탄소 데이터·법적 리스크 지금 대비해... | https://www.dailian.co.kr/news/view/1721438/?sc=Naver | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | g-enews.com | 1년 남은 ESG 공시 의무화…"데이터 체계·법적 리스크 점검 서둘러야" | https://www.g-enews.com/view.php?ud=20261130083639310427fa31d75c_1 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | worktoday.co.kr | ESG 공시 의무화 1년 앞두고 기업 대응 본격화 … "탄소 데이터·법적 리... | http://www.worktoday.co.kr/news/articleView.html?idxno=92902 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | m.ekn.kr | ESG 공시 의무화 코앞으로…기업별 데이터 관리 ‘제각각’ - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9Gay1aWXhnS3ZmaXhNRlRvTkR6NkhYeDFnTVJhM1RLSjlzb2NWVHhzWkJEZ0VBbVpteGJONXdkMHYtcVRfd2hMYUZTc2lyLVIwVkJjV3cxX2dDc28?oc=5 | → 대표: 정일택 금호타이어 사장 "ESG 공시 의무화 선제 대응…데이터 관리 고도화" - 파이낸셜뉴스 |
| esg | ppss.kr | 국회, 금융사 해킹 과징금 '최대 매출 3%' 추진…ESG 공시·디지털자산법... | https://www.ppss.kr/news/articleView.html?idxno=325097 | → 대표: 금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화 |
| esg | mediapen.com | 산업부, EU와 공급망 실사지침 설명회…국내 기업 대응 지원 | https://www.mediapen.com/news/view/1142855 | → 대표: 산업부, EU 집행위와 공급망 실사지침 설명회…"가이드라인에 우리 기업... |
| esg | news1.kr | 산업부, EU 법무총국과 '공급망 실사 지침' 기업 설명회 개최 | https://www.news1.kr/economy/idustry-trade/6378087 | → 대표: 산업부, EU 집행위와 공급망 실사지침 설명회…"가이드라인에 우리 기업... |
| esg | energydaily.co.kr | [분석] EU 공급망 실사지침 2029년 시행…인권·환경 관리가 글로벌 수출... | https://www.energydaily.co.kr/news/articleView.html?idxno=205889 | → 대표: EU 공급망 실사 의무화…정부, EU와 기업 대응 논의 |
| esg | betanews.net | EU 공급망 실사, 브뤼셀에 직접 묻는다…산업부, 기업 설명회 개최 | https://www.betanews.net/article/view/beta202612070009 | → 대표: EU 공급망 실사 의무화…정부, EU와 기업 대응 논의 |
| esg | etoday.co.kr | 국내 기업 7곳, EU에 협력사 점검 범위 물었다⋯2029년 공급망 실사 대비 | https://www.etoday.co.kr/news/view/2657514 | → 대표: EU 공급망 실사 의무화…정부, EU와 기업 대응 논의 |
| esg | e-platform.net | EU 공급망 실사지침 대응...국내 기업 의견 반영 추진 | http://www.e-platform.net/news/articleView.html?idxno=107640 | → 대표: EU 공급망 실사 의무화…정부, EU와 기업 대응 논의 |
| esg | dt.co.kr | 공급망 실사지침, EU에 직접 묻는다…“우리 기업들 의견 적극 반영” | https://www.dt.co.kr/article/12099243?ref=naver | → 대표: 공급망 실사지침, EU에 직접 질문…산업부, 설명회 마련 |
| esg | newsis.com | 산업부, EU공급망 실사지침 대응책 모색…불확실성 해소 | https://www.newsis.com/view/NISX20261207_0003897879 | → 대표: 공급망 실사지침, EU에 직접 질문…산업부, 설명회 마련 |
| tax | 매일경제 | "전입신고 늦어도 실거주땐 취득세 감면" | https://www.mk.co.kr/article/12214810 | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | news1.kr | 조세심판원 "첫 집 전입신고 111일 만에 마쳤어도 취득세 감면 인정" | https://www.news1.kr/politics/president/6360765 | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | biz.sbs.co.kr | 조세심판원 "전입신고 늦어도 실거주 땐 취득세 감면 유효" | https://biz.sbs.co.kr/article_hub/20000347776?division=NAVER | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | yonhapnewstv.co.kr | 조세심판원 "전입신고 늦어도 실거주 땐 취득세 감면" | http://www.yonhapnewstv.co.kr/news/AKR20261120103447oGO | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | yna.co.kr | 조세심판원 "전입신고 지연돼도 실거주 확인시 취득세 감면" | https://www.yna.co.kr/view/AKR20261119156700001?input=1195m | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | taxwatch.co.kr | 111일 만에 전입신고…취득세 감면 인정된 이유 | https://www.taxwatch.co.kr/article/tax/2026/11/19/0002/naver | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | journal25.com | 용인 JTX, 부가세 영세율 적용 길 열려…세법개정안 국회 상임위 통과 - 저널25방송 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5tU0lkREc0RGlLWEVzS2U1T2VQd0FxeHdGaVlqVmhlUlhTbjkwb3MzaWY0MTVIMzhUWk9KUXBnNHhTNWtoTkZvRENpMUt0WVFNcnZQNHd2UlhGcGdDSFU1ck0xYkxKUW9TOHptMQ?oc=5 | → 대표: 임종득 의원 대표발의 '조세특례제한법 개정안' 국회 본회의 통과 |
| tax | sejungilbo.com | 26 본회의 통과-법인세법] 비사업용 토지 추가과세 20% 상향…자사주 처분이익은 비과세 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBfRTJCem5RdVlYMVE3ZXc0bnQtR051N1ZSMjAyNkpUamMtRWhzWGVkNEtGZzJWQ2VhVkVWNERsaVVjY3M5TTJSUHVKRHlCcDA1THV3YlQ5V0h1MTNpdmZRNmpIRzlPb0ZxSHpsSA?oc=5 | → 대표: 임종득 의원 대표발의 '조세특례제한법 개정안' 국회 본회의 통과 |
| tax | dongbangilbo.co.kr | 용인시 JTX '부가세 영세율' 길 열렸다…세법개정안 국회 상임위 통과 - 동방일보 | https://news.google.com/rss/articles/CBMic0FVX3lxTE53X3JWMzVwa0U2XzZQMkVXLXRoS2hkdG1NemlMNzd4WUNILUp4LVI3a0loOThvM0FnRW95akZ6RDJYMHlOVXdKMUgwZ0hiZTNHYXllT29VSFRYdmU5UFM1VHdVbEh2bWhqYlVtYnZYYVFwSjA?oc=5 | → 대표: 임종득 의원 대표발의 '조세특례제한법 개정안' 국회 본회의 통과 |
| tax | nbnnews.co.kr | 용인시, JTX 사업 부가세 영세율 확대 세법개정안 국회 상임위 통과 - 내외뉴스통신 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9DX1NEZTZOajV6TldrN0x5cllJN0F4TlRyMlZkYWRQOWo2SFQxYTFnOG5jWUpVa3F5ZmxKMG9kSklkZTN0Z2FtMTlUOC1Zd1N0bU1GMENyZF95aFhFdWM5Yl85RDdYZFlSWDVuV9IBcEFVX3lxTE1zbUpNbEJfbm9NS0hrQWF6ajY5eWdKbnJMUDk0TzdudkxoNUE3UUFlb01BUmNVeVUtS3h5Mk83WTRLdmVHU2pWUzcyc1lvbDkyTG81UEo4ekNWMm4xLUJrN21qNFVVemZyOWR6UG1vQ3E?oc=5 | → 대표: 임종득 의원 대표발의 '조세특례제한법 개정안' 국회 본회의 통과 |
| tax | gukjenews.com | 임종득 대표발의 조세특례제한법 개정안 2건 본회의 통과…농업·지방소... | https://www.gukjenews.com/news/articleView.html?idxno=3771889 | → 대표: 임종득 의원 대표발의 '조세특례제한법 개정안' 국회 본회의 통과 |
| tax | newsian.co.kr | 서삼석 의원 대표발의 면세유 지원법 국회 통과…어업·섬 여객선 면세... | https://www.newsian.co.kr/news/articleView.html?idxno=102564 | → 대표: 임종득 의원 대표발의 '조세특례제한법 개정안' 국회 본회의 통과 |
| tax | newspim.com | 경남도 "SMR 세액공제 법안 통과 환영…제작지원센터 착공" | https://www.newspim.com/news/view/20261204001001 | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | dailian.co.kr | 소공연, 카드매출 세액공제 연장 환영…“상시화해야” | https://www.dailian.co.kr/news/view/1723305/?sc=Naver | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | pinpointnews.co.kr | 소공연, 신용카드 매출 세액공제 1년 연장 '환영'...상시화 촉구 | https://www.pinpointnews.co.kr/news/articleView.html?idxno=510975 | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | m-i.kr | 소공연, 신용카드 매출 세액공제 1년 연장 환영 | https://www.m-i.kr/news/articleView.html?idxno=2026977 | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | yna.co.kr | 소공연 "신용카드 매출 세액공제 우대 연장 환영…상시화해야" | https://www.yna.co.kr/view/AKR20261203168500030?input=1195m | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | sentv.co.kr | 소공연, 신용카드 매출 세액공제 1년 연장 환영…“상시화 필요” | https://www.sentv.co.kr/article/view/sentv202612030233 | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | biz.chosun.com | 소공연, 카드 매출 세액공제 연장 환영…상시화 요구 | https://biz.chosun.com/industry/business-venture/2026/12/03/DR57XIADWJHALELDTLL2DDDOEI/?utm_source=naver&utm_medium=original&utm_campaign=biz | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | newsis.com | "카드 매출 세액공제 유지에 안도…항구화 해야" | https://www.newsis.com/view/NISX20261203_0003894504 | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | sejungilbo.com | [`26 본회의 통과-부가세법] 음식점 의제매입·신용카드 세액공제 특례... | https://www.sejungilbo.com/news/articleView.html?idxno=61417 | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | pointe.co.kr | 부산시, 지목변경 취득세 숨은 세원 찾아 400억 세수 효과 | https://www.pointe.co.kr/news/articleView.html?idxno=88951 | → 대표: 부산시, 취득세 과세기법 개발… 400억 원 숨은 세원 발굴 |
| tax | koscaj.com | 국회 재경위, 세법개정안 15건 의결···도시철도 건설용역 영세율 대상... | https://www.koscaj.com/news/articleView.html?idxno=327758 | → 대표: [세법개정안 재경위 통과] ‘도시철도 영세율’ 경과조치 대상 확대로 ... |
| tax | newspim.com | "'용인특례시 JTX 사업' 영세율 적용 확대"…세법개정안 상임위 통과 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9kM00wTHZPRVlZVEhJX3c5Q1dGdUtSNDZBR3pNMURNNFNoT1ZuSlpFNTFMQjdoUm1hVlFKRkRrSVl4Tnk4b1pUOGJxOVFFMlpGTG9lSThqd0h5RWZj?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | hanaronews.kr | 용인 JTX, 철도용역 부가세 영세율 적용 길 열려…세법개정안 상임위 통과 - 팔당유역신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1TU2N3bm9VNHBqLS01UVJETzJCQTR0S0ZpcGVtQUlyZnFvQ3JwMW9zcll4ZkJiaHpVVWFZazZtT0RBNDNkOXNKMkpWeUxGNFlhZTNQc2NVYjlGVm1NVkhsZ1BJVmFrUmVNNlZF?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | asiatoday.co.kr | 용인시, 중부권광역급행철도 사업 ‘청신호’…부가세 영세율 적용 세법개정안 상임위 통과 - 아시아투데이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5sUS00a0JkZnhWREFEVmZOVEhXWHRlWnB5X2V4NGlmcVFPZDJIS0loX3RtRWY1WldvMzZZR1ZjN2ktODI0Q0FRWGlDVmRkUExSc2UxbThGZl91R3BTZHdJY1RNMFJxVmdPOGhoT0tB?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | wide-news.kr | 용인시 건의,철도건설용역 "영세율" 적용개정안 국회재경위통과 - 광역행정신문 | https://news.google.com/rss/articles/CBMiREFVX3lxTE8wS24tenRuZDg1Rmw1cEVnQ0h5eEtiQTgzTzRSbGdDYXUzcVI5VVJvblRuNktJNVdlTkRGTDVwYk9oejdn?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | etnews.com | 이상일 용인시장 건의한 'JTX 영세율 확대'…세법 개정안 상임위 통과 | https://www.etnews.com/20261201000453 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | news1.kr | [속보] '전기차 국내생산세액공제' 등 세법개정안, 野퇴장 속 재경위 통과 - 뉴스1 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5CbDBsY3YwWVZWTG52QmVQcWp3Z1dzTlNJVDRkcktYM3ZrOExhZjdNUDFSSllEaVY4MTVGb3I4NFhCWnd3a1ppemVVbU8zWFdja3VqUVhUc2dGZw?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | e-newsp.com | 용인특례시, 중부권광역급행철도(JTX) 사업 ‘청신호’…부가세 영세율 적용 받도록 세법개정 - 세계환경신문 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE4tdGR0Zld6akRvRHlyVmZlLWlXMndRQjZwTVYyVUU1QXItQ1RSVFBscElfVG1hOTRlTGV5TXZBYTlFdVo2QTRuOGNhcGJqS01iMmM1dzN3Tnh5TjMxc3F3?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | thereport.co.kr | 용인 지나는 JTX, 건설비 부가세 0% 적용 길 열려 | https://www.thereport.co.kr/news/articleView.html?idxno=93985 | → 대표: JTX 부가세 부담 완화 길 열려…진천군, 7000억 절감 기대 |
| tax | etoday.co.kr | JTX 부가세 '최대 9000억' 피할 길 열렸다…이상일 건의 9일만에 상임위... | https://www.etoday.co.kr/news/view/2655461 | → 대표: JTX 부가세 부담 완화 길 열려…진천군, 7000억 절감 기대 |
| tax | news.ifm.kr | 추미애 지사 '지방세제 개편안' 국회로…지방소비세율 25.3%→40.3% - 경인방송 뉴스 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE0yTlpFX243TktMVXNrRWxyUGF4ZjVRNUMzQ1J6Vm5JTFhYM3BLR04zNjFGWkVMeXp5SG9JTE90WHZnajloQkRXNjB6dl82eC1tWURISjV5d3BjYXM2c1FWNVdON0vSAWhBVV95cUxNNWdtNnZSYW0wN0hDR2QzUFRuNFVVOE1WeFBlTXZnSDNjRVRKa2ZaWW5pNHZkbnNkLXZ1b3B6UXRNc0N6NGJWTWpPYXR6RFFXdTllcUNYVFVPMWlJeVhoZmxRT1FXenhNZg?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| tax | suwon.com | 추미애 지사 제안한 지방세제 구조 개편안 국회 입법 절차 돌입 - 수원신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE0wNzAwdTRPSEJuYmlseURxMU1ZcTdCNHBWNURCTmF6NHJwVlhHNnBaT0RTMlREZkNRZ0V1VHh0XzFDa1BrMDRtanRnbU42TmI5QWpqRnBDNzFyNXR1dUtEUjRfSFNCdw?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 | https://www.intn.co.kr/news/articleView.html?idxno=3000418 | → 대표: 한국회계기준원, 투자자 전문위원회 확대 - intn.co.kr |
| kifrs | greened.kr | 새출발기금, 회계처리 오류로 과거 손실 600억 늘어…재무제표 다시 작성 - 녹색경제신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5VWExRb21kWUZMSWk4d0NUUVpqQ3UzQXdtOHZzY3QybEJ1Vk9NbDhVQ2RaWVlISUY2bE9tQkg4clltVEVfLWFvcm9PMDNicHdvdV9FNzIybVZoN3JtdXlTemRHZmxzc1Z1?oc=5 | → 대표: "재무제표 정정 또는 고의·중과실로 손실 내면 이미 지급한 성과보수 환수" - 한국세정신문 |
| kifrs | dailymedi.com | 셀바스헬스케어, 회계기준 위반…외부감사인 2년 - 데일리메디 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE4xaVlFekdIcGhMSndrR09HejgtSUlJY2ZodnRYRFpUTjhZRi11Q0JSbVBnUTA4RHhFNF9BQThOQVh4b0R4VE5qUVliV3hFVmItRUJadHZnLXZfX1N1b01Xd0hfdjF3QWpI?oc=5 | → 대표: '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - CPA뉴스 |
| kifrs | newspim.com | 증선위, 셀바스헬스케어·대우산업개발 회계처리 위반 제재 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE5xVHFZUm5oMzU2dGxzZ1ltTnpaS0pOQl90cm9vRGh1Q0NGTzFRVVhpSVlhWkZMaGlxZ1NENzVSRkZ2Ykt5WEtzYUdmZVZ4TkFCS0Y3OHlXOG9EZWsy?oc=5 | → 대표: '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - CPA뉴스 |
| kifrs | yna.co.kr | '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBlWi1sVUpRM1UyVkI4d0pnT1VOb2JFQ3V4NlE3SnExYU9DelBONXhGcHMtdUNSaklsTGs2d3Fhb3k5VmIxSlNZVFpjbUJYclJGRlhmcVREcHFlMFnSAWBBVV95cUxNNW9pWS1jTjF5WWIxYXFySEh2NlFuaFVfdVE0S2RBVWhFU0gya0RGRE55dlR3WnNXUTJCQThVMlF0UzJtR2Q0QUJPd2o5c2FHQzUwLTFsdFBMMnJuOV85QkI?oc=5 | → 대표: '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - CPA뉴스 |
| kifrs | 한국경제 | 화우, 장석일 전 금감원 전문심의위원 영입…회계·감리 대응 강화 [로앤비즈 브리핑] - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBCVW1xY0w0Z3V6ZmNNdl95dVl0cXpURnV6SnlaVkpmMGdoM3VFbEk0VGZjN0NsMTBTdGxTYlRKNl9aZHg5Rmd4d0JQNkRtam51RTJabFE3dUc4Zw?oc=5 | → 대표: 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 |
| kifrs | view.asiae.co.kr | 화우, 장석일 전 금감원 전문심의위원 영입…회계감리 대응 강화 | https://view.asiae.co.kr/article/2026112613375378875 | → 대표: 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 |
| kifrs | 한국경제 | "PRS는 대출"…25조 자금조달 시장 막히나 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBjRnJoYWNhZFdCZ25CTEpCS3hJVEZuY2RPYkxaUktpWUtoaUUyQUM5VVRjR29KMnVtNDg1anBqR0tHQ0Z6Z2RzZE9hWjdZc3Q5dnpyQmk4eU44dw?oc=5 | → 대표: "PRS는 대출" 금융당국, 회계처리 기준 손본다...기업은 자금조달 '비상' - 머니투데이 |
| kifrs | srtimes.kr | 금감원, 상반기 회계심사·감리 지적사례 11건 공개 | http://www.srtimes.kr/news/articleView.html?idxno=219278 | → 대표: 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 - 매일경제 마켓 |
| kifrs | yna.co.kr | 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 | https://www.yna.co.kr/view/AKR20261202067000002?input=1195m | → 대표: 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 - 매일경제 마켓 |
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9GMHBZckNJOUZLY1BaaDBFWGxDWVpLV2hiUjB0WElHb2UxX3lnZGRyeDlFTFdaSFJOSmdIWHRlWWZDc0QtNF9SaTRmaGlQMHppMk1QX0Ywazc2Xzk4VzdlM2llbVlSRlNqVFFTZDJaWTVDZFU?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | ajunews.com | 금감원, 내년 새 회계기준 시행 앞두고 K-IFRS 설명회 개최 | https://www.ajunews.com/view/20261130073816481 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | ajunews.com | 금감원, 내년 새 회계기준 시행 앞두고 K-IFRS 설명회 개최 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBSWUhzU094bmMyaHd6Q0tUUWYyZ1gwVkVFRkRHOVRGa1ROYWFjdGVjbGpyb3oxZU8xajV2Q1dhSUM5b3NMeVFHNUN0SFQtdmw1SVlTQ19hLS1DQdIBWEFVX3lxTFBQbnkwYS10LXE3Wk1YalRUbTA5ZnZreEN3eVpEaFhXX1lQVzFUMVBQMnRnN29FNmxQQXFuUFpiVFZnVWNvN3RWZ3RiZXJtTTdaY1VRUU9OckI?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | dailian.co.kr | 실무사례까지…금감원, K-IFRS 제·개정 내용 설명회 개최 | https://www.dailian.co.kr/news/view/1720784/?sc=Naver | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | yna.co.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 | https://www.yna.co.kr/view/AKR20261128054000002?input=1195m | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | view.asiae.co.kr | 금감원, 내달 K-IFRS 제·개정 설명회…선착순 각 350명 | https://view.asiae.co.kr/article/2026112716555610618 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | econovill.com | "내년 회계기준, 어떻게 달라지나"…금감원, 내달 K-IFRS 설명회 | https://www.econovill.com/news/articleView.html?idxno=758832 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 | https://www.newsis.com/view/NISX20261128_0003887122 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1OV0dfRDczcDMwdGljSGJHd0JmRWp6d1U3SzZfMHhaTGM1c1IxV0phY0JES0J2THVlVGpoSUU0REotUW41RTBnS1phOEdOT0U5Z1pPbGxENHFuY1dncWtNYtIBeEFVX3lxTE9OZE1oLUU0R1RQcjEzdWxfNXFzQlh0SlU5czdEMHJqOFVWZUhIcWtvRXM4QjhETEVvbXVzNEZyT0VINXh6TkRDd29zWlhxUElCSEM2cUJRMF9lLXBmSGkwdWZ6TzBWcVd0LWpSSGxpeTByaW9sOUt1Tw?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | pointdaily.co.kr | 새 'K-IFRS' 도입 대비…금감원, 내달 제·개정 설명회 연다 | https://www.pointdaily.co.kr/news/articleView.html?idxno=327957 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | asiatime.co.kr | 금감원, 내달 회계기준 개정 설명회…실무 대응 지원 | https://www.asiatime.co.kr/article/20261127500383 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | news1.kr | 금감원, 내달 K-IFRS 개정 설명회…기업 회계 실무자 등 대상 | https://www.news1.kr/finance/financial-policy/6369594 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | koreancenter.or.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 - 연합뉴스 한민족센터 | https://news.google.com/rss/articles/CBMidEFVX3lxTE5xMFVZVDFfek5PeXZlUWVmMDdqQmd6U2tPSS1yX09ORE1kRFVNNUpSQ01BWEJOYXFRQ2djTVd3ODJ1QU9UUEJtMWRxeTAyN1ptbVlDYW92SDFpVlEzaGlYNEkzaXJXdGxnb1V5NmhjQ1RTV1Rj?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | news1.kr | 금감원, 내달 K-IFRS 개정 설명회…기업 회계 실무자 등 대상 - 뉴스1 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBxU3lva0d3WDJRcHlZSXlHNXlWSlZjY3hxRGZaZ0ltUVEtWm5IUjZZbi03X0JwOHk4V2NoX1U4TmVNX1ctUFNRTE5uc1B6RjBOVHl3MGNGTkdXN080Nl9oeEExUQ?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | etoday.co.kr | 금감원, 내년 새 국제회계기준 시행 앞두고 기업·감사인 설명회 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE0tenNoWWpQV1pCTkEzR09lU1MtdUlkcFR0Q21xVndvOW9lNV9mWklja3pBd0liVEFDNzc0Mkczc3VWQm5rMV9xeUw2WTBGVnpfV0lDSQ?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | joseplus.com | 회계기준원, 투자자 전문위원회 12인으로 3인 확대. - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFBIaHFndzBsVnRHVzdQV1VGLU5QRjdIQWhfYVFmdkdmeHN5eDVISTNPcTcwZ0kwRnM4MkhVU2U3c0pJQUp4T3hTdVFSVlhfa2hvcW9XR3BiZkzSAVNBVV95cUxPUUwzT3BBMUs4SXl3UGVheW11Rmlad25HcEpRMnpBZFU2aE8tZEtkdUhWMlF3Umt0Rm1ySXpJVHFzWjhHc3gtWHdTeGtfS1Q3M25POA?oc=5 | → 대표: 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... |
| kifrs | 이데일리 | 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5ld2NBM0dGUjlxX25jVjFiQmV3cVdPQ0FLYzFUQU8yX2lqUEItQ0JJZ0hEdVBVai1rNmlrZXc5b2stUHhoYWdkdDZpQTAyTWdBM3ZnQUNYX3ZMMjI0cXNKUjBRcjN0UjJXYWNkYkdvSzNOT2c?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | yna.co.kr | 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9HdzNlalNOQ0Z1V1Bvc3htT0dPUTdRUG9xQWtTZmx4Ty1YdGRVNHEwZHM1RmZnMDNNYy1ta3k4Rkp4c1c5ak5abFRaemlkMVJxSndadFVYbXBWV2PSAWBBVV95cUxNMmJYczY2eWxWNlcybDIyMGlQbFJleWNWRUZJMi1Sb0V5d2EyTzlWcm5mbER2WXdzOGpRQ0JHREtubElCVl9PV3ZtN1I0N0JYTmpfY19YYjhPZkQxelRwM0o?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | insnews.co.kr | 금감원, 내년 새 회계기준 시행… 기업 준비상황 점검 당부 - 한국보험신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5PTnlLYzlLQklteE1MaW50MjZwRV9RQkRtZDAyal9rdVpCc1pvNXk0M2tCS2hLOVpFa18tVDFmd0VQTDh6bmVBZGR3dkdIU1VFR0ZrWWFrOFpRRkZ1a0Z1eUxsNG9UOG5ncjZF0gFvQVVfeXFMT3dydTBxd2xRSzI3ekVzdF9GVEdtakV1TURuT0VTOEFSbkloTURQV0UzX0F2NWk2MVFqYVBFaDdZN0M2V2xTOGhwR3N1RTB6QnNWUlhNLU9RNkVEbUpmZk12cXlUb3NXUmJJc2dWcFFn?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | dhdaily.co.kr | 내년 K-IFRS 제1118호 도입 앞두고 기업 혼선 - 대한데일리 | https://news.google.com/rss/articles/CBMia0FVX3lxTE0wM3RhZzFMWlZuajAxa0kzU29yekNKVU9yZVNKeXR0Z2p2STZlRDgwQkFOVDBndGg1Y2FFSExwRHdRcWpIeVNxUnJsSV8wenJNWktTVTk4MWlOTEU4ZWl0S194ejhHYjlhalBz?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | g-enews.com | 금감원 "내년 K-IFRS 제1118호 본격 적용…기업들, 점검 철저히" | https://www.g-enews.com/view.php?ud=202610130814147179923c501012_1 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | news.bizwatch.co.kr | 상장사 회계감리 20년에 한 번꼴...이찬진 금감원장 "획기적으로 줄일 것" - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE05dWV0Ul9JcGNYOFN2b1drODJqNzNLNnRfMGNXYngzODk3d0I0eS10dTJJWHZ1VEZzZDRqRDRVOXFOM3M4RGFaRnlURGV0c3NwZDFsMnIxZUQ4U0RKMVVTZ2tlUjBBbHZPeFE?oc=5 | → 대표: 이찬진 금감원장 “20년 회계 감리주기, 3~5년으로 단축할 것” - 마켓인 |
| kifrs | newsfc.co.kr | 이찬진 "회계 감리주기 단축 추진…고의 분식회계 무관용 제재" - 금융소비자뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBFeTBXbnppVWZjMjFvakZqTVo5QU9XTC1mU2lxaFN4RjBGX18waGhEN2swclR4SG1uenltVXBTMUt2cXZrMk4xLUxoMEVVVkpFTGs4ckhGY2lka3ZkdlhUZW94TlpCUVdpSEE?oc=5 | → 대표: 이찬진 금감원장 “20년 회계 감리주기, 3~5년으로 단축할 것” - 마켓인 |
| kifrs | viva100.com | 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 | https://www.viva100.com/article/20261202500859 | → 대표: 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 |
| kifrs | mediapen.com | 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 | https://www.mediapen.com/news/view/1141837 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | etoday.co.kr | 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공... | https://www.etoday.co.kr/news/view/2655696 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | g-enews.com | “상장 유지하려 매출 뻥튀기”…금감원, 회계심사·감리 지적사례 11건 적발 - 글로벌이코노믹 | https://news.google.com/rss/articles/CBMihwFBVV95cUxNZ0JiZW9mTnJyNWZLQWpTT0pDcjY1dTdCOTFFb2daQWRtbGloWVNjZjNibU9sazk5OWpTUmc2Z29WNzBYQVN4UWtYZ3lZLXRvTE42MDdoUl9XT0RtUTlaQWUtTHhHcU1vMWN0NzhvY3JpV1R1RnBkc3NLQmlZYWk2YVJrUmhqRXc?oc=5 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | g-enews.com | “상장 유지하려 매출 뻥튀기”…금감원, 회계심사·감리 지적사례 11건... | https://www.g-enews.com/view.php?ud=20261202151400494923c501012_1 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | news1.kr | 관리종목 피하려 매출 뻥튀기…회계심사·감리 지적사례 공개 | https://www.news1.kr/finance/financial-policy/6373458 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | dt.co.kr | 관리종목 피하려 매출 부풀리기…상반기 회계·감리 지적 사례 공개 | https://www.dt.co.kr/article/12098433?ref=naver | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | pointe.co.kr | "연결서 손상처리하고 별도선 누락"…금감원, 2026년 상반기 회계감리 ... | https://www.pointe.co.kr/news/articleView.html?idxno=88755 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | view.asiae.co.kr | "매출 부풀리고 재고 수량 조작" 금감원, 회계감리 위반 사례 11건 공개 | https://view.asiae.co.kr/article/2026120209124294393 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 | https://www.tfmedia.co.kr/news/article.html?no=208000 | → 대표: 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 |
| kifrs | es.tradingview.com | 소식통에 따르면 엔비디아의 회계 처리 방식이 미국 증권거래위원회(SEC)의 조사 대상이라고 한다 - TradingView | https://news.google.com/rss/articles/CBMid0FVX3lxTE5fZWpaWGRVU1k0eThXWjJRMW5OZDBINlR2cDUwbTFVbE1Fek1idzloU2txRDlFa2xuS19BUXdUTk91TFpPRGR0b0JJYjJ3bWJ6SVBEOFphVjl5d1ljbXVNa1VIYVBKazRMWDhUTkhkOGk1bk1lSkdz?oc=5 | → 대표: 美 증권위, 엔비디아 회계 처리 방식 조사 - 오피니언뉴스 |
| kifrs | industrynews.co.kr | 두나무·빗썸 실적 '희비'…가상자산 평가손실 '회계기준'이 좌우해 - 인더스트리뉴스 | https://news.google.com/rss/articles/CBMickFVX3lxTFBfTndtNzZCY2tiYk1BWjdCX1EzSnN0ZkVrX1F5WF9oQVVlcE5QOHVQU19QQVNIZkE0T0k0T2RUM3lfREhHY0VLYk9qbnF3T1FRVl9lMVdJRnBsazltSWlyaUYtcEJVZU80Y0lBenFYZ25UQQ?oc=5 | → 대표: 올해 두나무 흑자·빗썸 적자…"배경엔 회계기준 차이" - 연합뉴스 |
| kifrs | tfmedia.co.kr | 금융위, '회계처리 위반' 해태제과에 9억 과징금·감사인지정 3년 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE1nVW9jUjhaYTVIc1p6ZjFubzYwSEFsUDl4Zkw3dkpKN2hoeHJoUHFBVDFVa3kwZm5XSEpwM0lXcUd3ZjRiZkhVcThYYlNRa0dfOFZCdUFENUpLVGFWclp2UTNvcw?oc=5 | → 대표: 금융위, '회계처리 위반' 해태제과·관계자들에 13억 과징금 - 연합뉴스 |
| icfr | tokenpost.kr | 엔비디아($NVDA), 내부통제 취약점에 분기보고서 지연 - 토큰포스트 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFA2QXFSak9Sb205bVI4cnlXZE0tR2FYVUU4WU9kMzM3ZFhUYlRITXRZUjJIaEtUNjBtM19FT2tVbHNoVExxMVE1V3B1Y29leWNwSjdVZERKRHXSAV5BVV95cUxOWHdUa2JCNmpkQUloT0JUR0RtTnhSOUpITEhrZi13NkVxWExXUVRnTllZOTBfWUh0T1poMDRuN0dMR3BrNlFQYUlnSDdqdHFzSHJIRkdxRW5XazRJZThB?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | tokenpost.kr | 엔비디아, 분기 보고서 지연…내부통제 취약점 공개 - 토큰포스트 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9RRUJTd052cTRrcExpZU1BMTRLeFpxYVdZQl9aTU85Y1VlOVo4bzJBbHpCTm4wT05kdkVnSEZLblJ4b1RJX2V6U3NaZUpJYmtfVTlfY19aNE_SAV5BVV95cUxQbWtva2t6cDJwQnlFbjR0WVdid3JjbFhESm95cWpXbDZoUWRZTkxpeXVfRWl3dEVNWVN6UFFEMDBzcXhzcWw0SnNZMjl6X3dfcmJRTEpSRERJSkhGWTBR?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | tokenpost.kr | 엔비디아, 내부통제 취약점…중대 재무 오류 가능성 - 토큰포스트 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5wZXhiaUozaVp5azdKcXNfR0NLS2xZaDBfenFnOUU3OVM1a2I5dHM0cFgyVmFLX3JoWEcwenZNcm5LQUFFNjNiZnVkZWF6ZDZZeU8ydTBmQ0vSAV5BVV95cUxNRi1iZFJVbUJYTENYeXZicHd1LUQxa3NlRFlmOWVVWW9tSHhWLW5jeGZLMUhmNloyTGZUUllRdHdCV3BwcDBoVkhOSWRqVzR5QjBlempnZ0lKYmVxY0V3?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | newsquest.co.kr | [굿모닝! 글로벌 뉴욕증시] 엔비디아 회계 내부통제 부실 확인…나스닥... | https://www.newsquest.co.kr/news/articleView.html?idxno=306580 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | slist.kr | 엔비디아, 분기보고서 제출 지연…재무 내부통제 '중대 취약점' 발견 - 싱글리스트 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE52NXNERnF3WGVnT0h4SVJ6VUhzMEUydFpwb2VLN3ZQRjdyTjFKeWVQUHVEYkdxeXNuSGUzWlBWMU54cUt2RjVrX2toOEJUWG51M01TZF9MOFVxT3dYSTJzd1F2czVkUQ?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | g-enews.com | 엔비디아, 내부통제 중대 결함 공시…수출통제 위반 조사 확대에 분기보... | https://www.g-enews.com/view.php?ud=2026120519224811522bd56fbc3c_1 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | 4th.kr | 엔비디아, 회계 내부통제 중대 결함…AI주 폭락 나스닥 2.37%↓ | http://www.4th.kr/news/articleView.html?idxno=2123487 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |

## excluded:smb_only (10건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 한국채택국제회계기준과 일반기업회계기준 개정 공표 | https://www.kasb.or.kr/front/board/comm010View.do?seq=2217 |  |
| kifrs | joseplus.com | 한국회계기준원, 한국채택국제회계기준 및 일반기업회계기준 개정 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5IUkF2LVh4RTlPQUVZMlFkOE0zYWRGVXd5ZUJJYVFCSDhvV0Y2cnFPUnZvcHZFb0ZESzg2aFRmVzJBTUY4MUc5RGg1UktTLXV6TkJ4MkVVN0HSAVNBVV95cUxPTGNVUnIyNEVNeVBmR0JscnR0SmlkcFZERFN2cVNhc3VGS3FUNEF3cXZaajNaNVFUVXd5bGVzT3pGSEd2X3pKc3JaWWR5TXAtM0cxWQ?oc=5 |  |
| kifrs | popcornnews.net | 회계기준원, 국제·일반기업회계기준 개정…내년부터 시행 - 팝콘뉴스 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5wVmxzSWpXSldkUnlGY1F6WEI5QWVuRG1jTTVoclNvbk11LWJmeEsxVVFVV3BoOFg4ZW9sUDI2TnVzZW02WWNwLXV0TWxsTWVZRlFNc3BBVkk1UFNEUlFoR01CaVZ5SjlTdEFEOUhB0gFyQVVfeXFMUDM4ZjlWekk2LUZaZktWdThjalJYQjM4Uk5EdmNqSGE0OWlBUEh5bnpmb1UxMW5RWUhyTGFjMVRKbmVmYmU2OEs0ak95RHVhWVVFZjZNODVhakQ4dkVSVzA0akczUDRRbkZUdkMxanhzWTV3?oc=5 |  |
| kifrs | popcornnews.net | 회계기준원, 국제·일반기업회계기준 개정…내년부터 시행 | http://www.popcornnews.net/news/articleView.html?idxno=142495 |  |
| tax | ajunews.com | 중소기업 졸업해도 세제 혜택 3년 더…소상공인 카드매출 부가세 우대 ... | https://www.ajunews.com/view/20261203143231823 |  |
| tax | naeil.com | 소상공인 카드매출 세액공제 1년 연장 | https://www.naeil.com/news/read/611235?ref=naver |  |
| tax | etnews.com | 소상공인연합회, 카드 매출 세액공제 1년 연장 '환영'…상시화 촉구 | https://www.etnews.com/20261203000340 |  |
| tax | biz.heraldcorp.com | 소상공인 근로장려금 최대 360만원…카드매출 세액공제 1년 연장 | https://biz.heraldcorp.com/article/10958210?ref=naver |  |
| tax | newsis.com | 카드결제 보편화됐는데…소상공인 3조원대 세액공제 못 줄인 이유 | https://www.newsis.com/view/NISX20261202_0003892714 |  |
| tax | imaeil.com | 부동산 중개수수료 요율표는 상한…부가세 10%, 간이과세 중개업소는 4... | https://www.imaeil.com/page/view/2026101018554473359 |  |

## excluded:standard_setter_governance (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 한국회계기준원 | 2026년 제9회 지속가능성기준위원회(IFRS 재단 정관 개정 공개초안에 대한 검토의견) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1133 |  |

## collect:event_announcement (29건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융감독원 | 금융감독원, 대출성상품 판매대리,중개법인 내부통제 강화를 위한 워크숍 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250340&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원-한국은행-기상청 공동 기후금융 컨퍼런스 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250339&menuNo=200218 |  |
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
|  | 금융위원회 | 금융위원회 인사보도(사무처장) | https://www.fsc.go.kr/no010101/88313?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
| kifrs | 머니투데이 | 상장협, 코스피 회계담당자 워크숍…K-IFRS 1118호 대비 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5xekt1ZklkaEpObnJKV2FodzNpM3llSkhNZGRlLUwtVkVadjRYTklkdUw5dXlJT2hlcmVmbWlrQXNLRWtISmxhTkptNEFta0xwME5TYzJHaXJvS3BJUENQVEZhTXB5TWd40gFuQVVfeXFMTTMwUzJUVEhQd3hReUl6d3otd2wzdVMyUUZLNERKdl9hRHN2SmU0aXZ0N1pyMjhmc05tSlp1UExpVy1HclJJR1BCcG00dTlRLTJ6RXNiSzVEYzFEdWhndXRNWHlxTVVTUVhQWmkzR3c?oc=5 |  |
| esg | knpp.co.kr | 한국ESG교육원·윤리준법경영인증원, ESG 공시 의무화 대비 ‘ISO/UNDP 53001’ 무료 웨비나 8일 개최 - 한국공공정책신문 | https://news.google.com/rss/articles/CBMiQ0FVX3lxTE43dHY4Wk51cVZaUGk2NzhLakhtbE9yWEtGSkFVbHZ1UERFcHVjczd5SGRRVERvellETXVVM1BRWVViRzQ?oc=5 |  |
| esg | gosiweek.com | 한국준법진흥원, ‘2027 준법·지속가능경영 ISO·ESG·CP 워크숍’ 1월 ... | https://www.gosiweek.com/article/1065595857670447 |  |
| esg | thepublic.kr | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 강화 | https://www.thepublic.kr/news/articleView.html?idxno=328481 |  |
| esg | news1.kr | "ESG 공시 정교화"…KCC, 지속가능성보고서 12년 연속 수상 | https://www.news1.kr/industry/sb-founded/6366089 |  |
| esg | smartbizn.com | 한샘, ESG 공시 기준 선제 반영···지속가능성보고서상 2년 연속 수상 | https://www.smartbizn.com/news/articleView.html?idxno=160624 |  |
| esg | thefirstmedia.net | 한샘, 지속가능성보고서상 2년 연속 수상…글로벌 ESG 공시 기준 반영 | http://www.thefirstmedia.net/news/articleView.html?idxno=214622 |  |
| esg | thefirstmedia.net | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 고도화 | http://www.thefirstmedia.net/news/articleView.html?idxno=214593 |  |
| esg | the-pr.co.kr | KCC, 지속가능경영 12년 내공…보고서상 연속 수상 | https://www.the-pr.co.kr/news/articleView.html?idxno=63488 |  |
| esg | bizwnews.com | KCC, '12년 연속 우수보고서상' 수상…"지속가능경영 경쟁력 입증" | http://www.bizwnews.com/news/articleView.html?idxno=153071 |  |
| esg | newslock.co.kr | 한샘, 지속가능성보고서상 2년 연속 수상…ESG 공시 기준 반영 | http://www.newslock.co.kr/news/articleView.html?idxno=140912 |  |
| esg | ziksir.com | HLB, 2년 연속 '마이클 포터상' ESG 공시우수성 부문 수상 | https://www.ziksir.com/news/articleView.html?idxno=155625 |  |
| esg | news2day.co.kr | HK이노엔, ESG 우수기업·HLB, 공시 체계 고도화 수상...지속가능경영 성... | https://www.news2day.co.kr/article/20261203500144 |  |

## collect:incident (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | shinkim.com | 금융감독원이 회계심사에서 회계감리로 전환한 사건을 무혐의 종결로 이끌어낸 사례 - 법무법인 세종 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1ZRFdYcmtFb3ZBcVo4Ykh1QTdwOEpVNTUwUmVURUVPMkNsenJzUWJMeGdFVWFWWDVNdURvbDNJWk91elBXWjFXTWkyYzFKTXF2VEhURHV3?oc=5 |  |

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

## collect:no_category (291건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융감독원 | 금융감독원은 대부업자의 준법의식 제고 및 개인채무자 보호 강화를 위해 대부업자 대상 전국 순회 설명회를 개최합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250363&menuNo=200218 |  |
|  | 금융감독원 | 보험약관, 내가 가입한 것만 담아 얇아지고 쉬워집니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250359&menuNo=200218 |  |
|  | 금융감독원 | 新산업 창업지원, 모태펀드 등 정책성펀드 면책으로 생산적 금융 및 청년 창업 지원 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250361&menuNo=200218 |  |
|  | 금융감독원 | 'OO증권 최이사입니다. 오늘의 추천 종목은..' 금융회사를 사칭한 가짜 주식거래 앱을 조심하세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250360&menuNo=200218 |  |
|  | 금융감독원 | 정보교류차단(Chinese Wall) 제도 정비를 통해 자본시장의 공정성과 투명성을 강화하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250358&menuNo=200218 |  |
|  | 금융감독원 | 금융과 경제생활 과목 관련 겨울방학 금융과목 교사 연수를 실시합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250351&menuNo=200218 |  |
|  | 금융감독원 | 2026년 3분기 자산운용회사 영업실적(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250350&menuNo=200218 |  |
|  | 금융감독원 | 경기도 특사경 등 지자체와 대부중개사이트 공동점검 결과, 파악된 소비자 유의사항을 안내드립니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250348&menuNo=200218 |  |
|  | 금융감독원 | FSS 어린이 금융스쿨 8기 참가자를 모집합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250326&menuNo=200218 |  |
|  | 금융감독원 | 2026년 3분기 증권, 선물회사 영업실적 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250325&menuNo=200218 |  |
|  | 금융감독원 | 금융권 장애인 고용 JOB아라 아이디어 챌린지 시상식 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250319&menuNo=200218 |  |
|  | 금융감독원 | 실손보험 백서 정책 토론회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250317&menuNo=200218 |  |
|  | 금융감독원 | 2026년 가계금융복지조사 결과 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250315&menuNo=200218 |  |
|  | 금융감독원 | 퇴직연금 IRP, 개설방식에 따라 수수료가 달라질 수 있습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250314&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 해외 금융감독당국과 감독자협의체 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250303&menuNo=200218 |  |
|  | 금융감독원 | 2026년 회계법인, 감사반 회계현안 설명회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250299&menuNo=200218 |  |
|  | 금융감독원 | 전자금융업자의 결제수수료 공시 현황 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250298&menuNo=200218 |  |
|  | 금융감독원 | 주가수익스왑(PRS) 회계처리 논의 진행경과를 알려드립니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250286&menuNo=200218 |  |
|  | 금융감독원 | 가상자산시장 시세조종 혐의자 수사기관 통보 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250285&menuNo=200218 |  |
|  | 금융감독원 | 2026년 상반기 회계심사, 감리 주요 지적사례(11건)를 공개합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250284&menuNo=200218 |  |
|  | 금융감독원 | 합동대응단, 미공개 M&A정보 이용 수백억대 부당이득 취득집단 적발 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250269&menuNo=200218 |  |
|  | 금융감독원 | 26.4분기 찾아가는 기업공시 설명회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250230&menuNo=200218 |  |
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
|  | 재정경제부 | 2026년 12월 물가연동국고채 종목별 연동계수 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080159&menuNo=4010100 |  |
|  | 재정경제부 | 국제탄소시장 투자포럼에서 온실가스 감축사업 발굴과 투자 기회 모색 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080152&menuNo=4010100 |  |
|  | 재정경제부 | AI 활용 부정행위 방지 가이드라인 배포,  공공기관 채용시험 대응 강화 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080158&menuNo=4010100 |  |
|  | 재정경제부 | [보도참고] 경제협력개발기구, 12월 경제전망 발표 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080151&menuNo=4010100 |  |
|  | 재정경제부 | 교실·지역 현장에서 빛난 교육 우수사례 선정, '2026 대한민국 경제교육대상' 시상 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080139&menuNo=4010100 |  |
|  | 재정경제부 | 2027 재정경제부 소관 예산 39.0조원 확정 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080143&menuNo=4010100 |  |
|  | 재정경제부 | 범부처 민생안정지원단, 소공인 지원 현장 방문 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080125&menuNo=4010100 |  |
|  | 재정경제부 | [보도참고] 중소기업 및 소상공인 관련 달라지는 조세제도 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080140&menuNo=4010100 |  |
|  | 재정경제부 | [보도참고] 2026년 가계금융복지조사 주요내용 및 시사점 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080133&menuNo=4010100 |  |
|  | 재정경제부 | 「외국환거래법」 일부개정법률 등 시행 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080120&menuNo=4010100 |  |
|  | 금융위원회 | 新산업 창업지원·모태펀드 등 정책성펀드 면책으로 생산적 금융 및 청년 창업 지원. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88318?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 대전환위 보도참고 > > 다올투자증권 지분거래 관련 자본시장대전환위원회 입장. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88317?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 청년미래적금 2차 가입기간 운영 결과 - 2차 가입기간 신청자 68.8만명 중 41.4만명 최종 계좌 개설 | https://www.fsc.go.kr/no010101/88309?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 2027회계연도 금융위원회 소관 예산 9.6조원 수준 확정 | https://www.fsc.go.kr/no010101/88308?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 대전환위 보도참고 > > 자본시장 대전환위원회 출범, 글로벌 스탠더드에 부합하고 우리 경제 위상에 걸맞는 자본시장 도약 계기 마련 | https://www.fsc.go.kr/no010101/88306?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 한국형 녹색채권 지침서(가이드라인) 개정,  발행 여건 개선하고 투자자 신뢰도 높인다 | https://www.fsc.go.kr/no010101/88304?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | ‘청년 모두를 위한 재무상담’의  금융권 상담 지점 수를 대폭 확대합니다. | https://www.fsc.go.kr/no010101/88302?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 가상자산시장 시세조종 혐의자 수사기관 통보 - 제21차 금융위원회 정례회의(‘26.12.2.) 의결 | https://www.fsc.go.kr/no010101/88297?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 12.2일부터 여전업권 최초로  사잇돌대출이 출시됩니다. | https://www.fsc.go.kr/no010101/88295?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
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
|  | 정책브리핑(금융위원회) | 대전환위 보도참고 > > 다올투자증권 지분거래 관련 자본시장대전환위원회 입장 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792501&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | 新산업 창업지원·모태펀드 등 정책성펀드 면책으로 생산적 금융 및 청년 창업 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792574&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국세청) | 국세청이 선정한 올해의 우리 대표 술 13종, 현대백화점에서 소비자와 처음 만난다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792397&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |

## collect:noise_keyword (3건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | tfmedia.co.kr | 회계기준원, 공시분석이 주가형성에 미치는 효과…기관은 유용, 개인은 미흡 - 조세금융신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5taF9ONk9TcXpNbWFfcklJcWtvdjNDTG1ERWNtUDMwRjRNRFRjdmlJeTNhMUpHaUxDNzhaR2VCTjhzc0FjZFZyLWc4clcxTkJ5a3VmeDNJS1BDYm9RdXBMcGd3STROQQ?oc=5 |  |
| tax | etoday.co.kr | “악재는 주가에 선반영”…세액공제·대미 수출 업고 반등 노리는 자동... | https://www.etoday.co.kr/news/view/2656948 |  |
| tax | 일간NTN | 주가 누르기 상장주식 평가제도 2028년 시행…2026 세법개정안 재경위 통... | https://www.intn.co.kr/news/articleView.html?idxno=3000629 |  |

## collect:non_kifrs (33건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 종전기업회계기준과 일반기업회계기준 질의회신 비교표 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40533&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 일반기업회계기준 질의회신 정비목록 24-1 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40531&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 일반기업회계기준 질의회신 정비목록 21-1 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40530&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 일반기업회계기준 질의회신 정비목록 20-1 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40529&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 일반기업회계기준 질의회신 정비목록 19-1 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40528&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 일반기업회계기준 질의회신 정비목록 17-1 | https://www.kasb.or.kr/front/board/View016009.do?siteCd=002000000000000&seq=40527&ctgCd=016009&replySummary=Y |  |
| kifrs | 한국회계기준원 | 2026년 제10회 회계기준위원회(일반기업회계기준 개정안 – 제4장 연결재무제표 등) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1130 |  |
|  | 한국회계기준원 | [일반기업회계기준] 2026년 제4장 연결재무제표 | https://www.kasb.or.kr/front/board/List2006.do |  |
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
| kifrs | 금융감독원 | 재고자산 과대계상 (FSS/2612-06) — 관련 기준서: 일반기업회계기준 제7장 | https://www.fss.or.kr/fss/bbs/B0000135/view.do?nttId=250308&menuNo=200448 |  |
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

## collect:out_of_scope (208건)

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
|  | 정책브리핑(법무부) | 대한민국 관광은 공항 입국장에서부터 시작,  신속·정확한 출입국심사로 관광 활성화 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792631&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 국제법 미래세대의 도전, 외교부가 응원한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792629&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 국립산림과학원, '제29회 농림축산식품과학기술대상' 장관상 3명 쾌거 - 산림바이오·기후변화 대응 등 현장 중심 실용 연구 성과 인정받아 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792628&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부, 제주지역 우박 농업피해  신속조사 실시 및 수급 상황 점검 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792625&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부, 농업 분야 통상현안 대응 민관협의체 전체 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792623&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | '세계의 시선이 대한민국으로, 여행의 발길이 지역으로', 2028년 방한객 3천만 명 시대 연다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792622&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 스마트농업 솔루션 5,729호누적 보급·확산 가속화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792621&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 2026년 12월 물가연동국고채 종목별 연동계수 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792620&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 금강소나무림 보호 위한 산림재난 특별관리 TF 본격 가동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792617&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 전국 보호수 1,786그루 소나무재선충병 선제적 방제 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792615&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국가기후위기대응위원회) | 산업부문 저탄소 전환정책 포럼(3차) 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792618&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 기후대응위, 제3차 산업부문 저탄소 전환정책 포럼 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792613&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 제6차 한-오만 경제협력위원회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792609&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 제4회 국민 공공외교 우수사례 시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792607&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | '세계의 시선이 대한민국으로, 여행의 발길이 지역으로', 2028년 방한객 3천만 명 시대 연다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792605&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 'NEXT-G, 의약품 심사의 미래를 설계하다' 주제로 워크숍 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792606&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 서해 조업질서 확립 및 불법조업 근절을 위한 대응 방안 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792601&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | K-주소! 아프리카 대륙의 남북을 잇다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792604&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | '세계의 시선이 대한민국으로, 여행의 발길이 지역으로', 2028년 방한객 3천만 명 시대 연다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792600&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정중심복합도시건설청) | 카자흐스탄 알라타우 신도시에 행복도시 건설 경험 공유 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792602&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 「노동감독관 직무집행법」 시행으로,중앙과 지방이 함께 노동이 존중받고 안전한 일터를 만들어 나가겠습니다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792599&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청, '국민이 신뢰하는 인권경찰' 비전 선포 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792596&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | 해경청_ '해상 마약 밀반입·투약' 원천차단 전면전 실행 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792595&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | 국경 없는 해상 마약범죄 원천 차단... 해경청, 필리핀 마약단속청과 국제 공조 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792594&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | "해양주권 단단하게, 국민바다 안전하게"... 해양경찰청, 2027년 예산 2조 2,506억원 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792593&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 주말 호우·강풍에 전국 소방 총력 대응… 국민 생활안전 확보에 앞장 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792630&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 북부지방산림청, 2027년 강원권역 국가방제벨트 구축을 위한 실무협의회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792592&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 변화하는 자살 위험에 선제 대응, 지역 중심 자살예방사업 발전 방향 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792590&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | [방위사업청·법제처 공동] 국방반도체산업 생태계 조성을 위한좋은 입법 함께 만들어 간다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792589&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | 민간 혁신기술에서 국방의 미래를 찾는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792588&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | 한-미 방산협력, 실질적 성과 창출의 새로운 단계로 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792587&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(법제처) | 법제처, 제4회 특별성과 포상 수여 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792583&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | K-푸드와 함께 국민 일상 속으로... 방위사업청, 청년다방과 홍보 협력 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792582&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 새만금 국가산업단지, 겨울철 선제적 제설 대응체계 가동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792584&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 국제탄소시장 투자포럼에서 온실가스 감축사업 발굴과 투자 기회 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792581&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 학교 안전 강화 방안 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792626&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 국가데이터처, 2026년 적극행정 우수공무원 및 우수부서 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792580&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 재생에너지 100GW, 지역이 함께 뛴다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792579&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청, 2027년 예산 15조 460억 원 편성 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792576&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 기업의 고민, 고등학생의 아이디어로 풀어내다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792573&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 해외로 나가는 우리 기업의 기술·지식재산을 지킨다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792572&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 정부 기술 창업기업, 인공지능으로 공공 현장 바꾼다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792608&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 내년부터 유럽연합 탄소국경조정제도 비용 부담… 정부, 기업지원 위해 제14차 합동 설명회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792571&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 2026 초.중등 진로교육 현황조사 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792561&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 남북한 유엔 동시가입부터 서민 주거정책까지 역대 대통령 기록물 원문 7만 1천 건 공개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792569&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 경북·경남·울산 산불 피해 추가지원 항목 마련, 피해자 의견 듣는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792567&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 지방규제의 고리를 풀어 지역의 내일을 엮다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792565&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 프리랜서·노무제공자를 위한 정부 혜택을 '정부24 혜택알리미'에서 확인하세요 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792563&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 국가데이터처, 겨울방학 실용·인공지능(AI) 통계교육 교사 연수 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792560&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 섬진강의 아름다운 자연과 생태를 사진 속에 담다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792559&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 녹색제품 시장 확대, 산업의 녹색전환과 국민의 녹색생활 이끈다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792558&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 내년부터 유럽연합 탄소국경조정제도 비용 부담… 정부, 기업지원 위해 제14차 합동 설명회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792557&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농림축산식품 과학기술 발전 유공자 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792555&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 공정위, 경제협력개발기구(OECD) 경쟁위원회 12월 정기회의 참석 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792554&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 전동 모션데스크 7종 품질 비교정보 제공 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792553&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(통일부) | 과장급 인사발령(2026.12.7.자) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792552&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 국립산림품종관리센터, 임업인 대상 찾아가는 규제혁신 현장지원센터 운영 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792549&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 공급망 실사지침, EU에 직접 묻는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792547&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 특허심판원, 올해의 판례연구논문 6편 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792545&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(통일부) | 「2026 국제 한반도 포럼」 미국세미나 개최(12.8.) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792546&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 한·중·일 지식재산 협력, 인공지능 공동 대응, 아세안 공동 협력 확대하기로! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792544&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 한국과 세계가 함께 만드는 문화예술,  '코리아라운드 컬처' 2027년도 공모 시작 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792542&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 화장품 용기까지 '메이드 인 코리아', K-미용용품 특허등록 세계 1위 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792543&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 새만금위원회 민간위원장 위촉 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792541&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 노사발전재단, 택배노동자의 따뜻하고  안전한 겨울나기 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792540&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 노동존중 사회 실현의 첫걸음 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792539&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 류제명 제2차관, 폴란드 하원 인공지능 및 알고리즘 투명성 상설소위원회 의원단 면담 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792530&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 국토부, 도심항공교통 상용화 준비 본격화... 서비스 예정 노선에서 실증한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792536&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 도시재생 신규사업 선정부터 내년도 공모까지 지역의 변화 이어간다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792535&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 국민 눈높이에서 철도 안전의 답을 찾다 … 제9회 철도안전 혁신대회 성료 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792534&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | '제12회 섬 여행 영상공모전' 수상작 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792533&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 북태평양 어장 개척한 원양 산업 1세대 한성기업, '제20회 장보고대상' 대통령상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792532&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 백화점·기차역·편의점에서부터  유명 맛집까지 우리술 더 가까이 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792531&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기본사회위원회) | 기본사회위원회-제주특별자치도  제주형 기본사회 실현 맞손 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792537&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청장·교육부장관 직무대행,  학교 찾아 안전망 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792527&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 초고령사회 고령층 통신 이용자 보호, 미리 점검하고 대비한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792523&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 관세청, 물가안정 품목 매점매석 차단을 위한 세부지침 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792526&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 2026년 관세 고액·상습 체납자 258명 명단공개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792520&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 교육부 장관 직무대행-경찰청장 학교 현장 안전점검 실시 및 간담회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792522&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | K-보건의료 빅데이터 정책 노하우 아세안 10개국으로 확산 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792516&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 거동 불편 장기요양 어르신, 집에서 '자립훈련' 받고 건강한 일상 생활하세요 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792515&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(개인정보보호위원회) | 내 개인정보는 내 뜻대로, 내년 2월부터 본인전송요구권 민간 전 분야 본격 시행! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792519&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국가보훈부) | 권오을 장관, 독립유공자 후손 미국 알래스카 주지사 당선인에 축하 서한 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792513&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 녹색사회로의 전환과 국민안전에 기여한 우수성과 11건에 3차 특별포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792521&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | '제2우주센터 건립지' 관련, 우주청은 확정에 필요한 행정절차를 진행 중입니다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792525&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 전자상거래 등에서의 상품 등의 정보제공에 관한 고시｣ 개정안 행정예고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792512&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 복숭아밭 부녀 이야기부터 식탁 위 농업까지, 국민이 전하는 농업·농촌의 가치 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792508&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 조달청, 따뜻한 동행으로 다문화가정 겨울나기 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792514&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 겨울철 불청객 가축전염병 주의…한파 전 '방역 빈틈' 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792506&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 새만금수목원 관리-운영계획 수립 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792511&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 조달청, 2027년도 예산 3,749억원 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792505&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 2027년 산림청 예산 3조 3,035억원 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792504&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 12월 '이달의 임업인'에 전북 순창에서 피칸을 재배하는 고봉주 임업인 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792497&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰대학·협성대 과학수사 신기법 연구, 최상위권 국제학술지 게재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792500&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, EU 산림전용방지법(EUDR) 시행 앞두고 업계와 소통하며 준비 상황 살펴 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792495&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청, 평온한 연말연시 위한  4주간 특별 치안활동 전개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792499&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 영덕국유림관리소, 가을철 소나무류 이동 특별단속 막바지 박차 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792493&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 이동통신 무선국 통신환경 정비로  안전하고 쾌적한 통신서비스 기반 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792624&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 현장의 아이디어가 인공지능(AI)을 만나  재난안전의 미래를 바꾸다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792491&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행안부, 세계은행과 함께 개발도상국을 위한 공공부문 인공지능(AI) 부트캠프 연다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792489&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 재난안전관리본부장, 방재전문인력 인증시험 부정행위 방지대책 현장점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792487&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 국민이 개발한 재난관리 인공지능(AI) 전환 해법, 우수작 3점 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792485&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 국가재난안전교육원, '재난상황통합대응훈련장' 건립공사 예산 확보! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792483&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(감사원) | 감사제보에 담긴 국민의 감사수요를 분석하여 내년도 감사계획 수립 등에 활용 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792570&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 수출 장벽 해외인증, 이제 한 곳에서 해결한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792481&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 한-아세안 자유무역협정 개선 제3차 공식 협상 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792480&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | 윤리경영 자율준수 프로그램 설문조사로 현장 목소리 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792475&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "휴어기라 쉬었을 뿐인데 퇴사 처리라니"… 외국인근로자의 고용관계와 체류기간 '바로잡아' | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792474&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 의사 필수연수 교육에 '의약품 부작용 피해구제' 과정 신설 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792473&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 수험생 여러분, 마약 예방 공연 보러 오세요 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792472&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 전국 의용소방대, 겨울철 한파 대비 화재취약계층 화재예방 점검 및 돌봄활동까지 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792498&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 국립생물자원관, 자생생물 연구성과로 양조 산업에 활력 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792471&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 현장의 목소리를 정책으로, 동물복지를 위한 소통은 계속된다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792478&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(재외동포청) | 재외동포 장학생 80여 명, 모국 역사 배우며 교류 넓힌다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792528&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(재외동포청) | 세계 15개국 동포 청년 115명, 대한민국 인재로 키운다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792586&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(성평등가족부) | 성평등가족부, 「2026년 청소년상담복지사업 성과보고대회」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792517&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | AI 활용 부정행위 방지 가이드라인 배포,  공공기관 채용시험 대응 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792619&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | "산재노동자의 회복과 일터복귀를 함께한 21년" 근로복지공단 순천병원 박지연 물리치료사, 2026년 대한민국 산재 보건의료 대상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792470&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 국민 아이디어로 더 안전한 건설현장 만든다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792469&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 북부지방산림청, 막바지 산불 예방 계도·단속 및 화목보일러 점검 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792468&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부, 겨울철 호우·우박 등 피해 및 대비상황 긴급점검 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792445&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 유엔 물 회의서 물 외교의 지평 넓히고, 중동 녹색산업 수주 지원도 함께 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792443&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 화성 불법매립 '구속 송치' 이어 연천도 적발… 업체 관계자 등 8명 추가 송치 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792442&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 섬마을 물 걱정 덜어줄 덕적도 지하수저류댐, 시범운영 시작 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792441&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 8일 광역교통 기본·시행계획 공청회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792438&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 국민 아이디어로 더 안전한 건설현장 만든다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792439&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 협력으로 열어가는 북극의 미래, '2026 북극협력주간' 부산에서 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792440&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 협력으로 열어가는 북극의 미래, '2026 북극협력주간' 부산에서 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792437&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 보리·밀 늦파종 땐 종자량 20~30% 더... 정부보급종 124.5톤 추가 공급 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792477&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(교육부) | "학생 마음건강, 예방부터 위기 지원까지" 「2026년 학생 마음건강 사업 성과공유회」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792436&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 대학생, 내년부터 구독료 부담 없이 인공지능(AI) 활용한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792435&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 참다랑어 더 잡을 수 있게 되었다. 대형 참다랑어 어획 쿼터 75.8% 추가 확보 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792434&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부 장관, '지역재원창출형*(산천어축제 수익)' 농어촌 기본소득 현장인 화천군 방문 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792479&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 식량농업기구(FAO) 11월 세계식량가격지수  전월 대비 1.3% 하락 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792476&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | (참고자료)남미 거대 시장의 문을 다시 두드린다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792433&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 제21차 유네스코 무형유산보호협약 정부간위원회 폐막 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792431&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 제21차 유네스코 무형유산보호협약 정부간위원회 폐막 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792430&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | (참고) 상생과 신뢰로 여는 K-반도체 도약, 「리노공업 노사 상생협약」 체결 김영훈 장관, 창립 48년 만에 첫 단협 및 노사 상생협약 체결한 리노공업 방문 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792428&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 제8차 ｢재외공관 경제안보담당관 회의｣ 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792420&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 2026년도 재외공관장회의 '다자외교' 중점의제 전략회의 개최(12.4.) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792419&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 글로벌 보건 위기,  협력으로 잇고 혁신으로 풀다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792418&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 2026년도 재외공관장회의 계기 문화·공공외교 심층토의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792417&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리 주재 공공누리집 UI/UX 위원회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792407&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 어디서나 안심하고 치료받는 공공보건의료체계 구축 위한 중장기 계획 수립 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792402&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 현장이 묻고, AI가 답하다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792401&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 외교부-유엔군축연구소(UNIDIR), 우주안보 분야 도상훈련 공동 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792398&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행안부, 2027년 업무 계획에 청년 아이디어 담는 '2030청년자문단 워크숍' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792396&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부 차관, 충북 찾아 겨울철 가축전염병 대응상황 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792390&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | (참고) 「(약칭) 초광역특구법 관련 원포인트 사회적 대화」 제13차 실무협의체 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792389&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 무신고 소분·판매한 과·채가공품 회수 조치 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792388&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 부산에서 「지역 청년의 내일을 그리다」 타운홀미팅 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792387&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 변화에 능동적으로 대응하고  국민을 위해 봉사하는 신임 외교관 배출 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792386&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리, 사랑의 열매 전달식 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792385&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 제5차 공공갈등 공론화운영위원회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792384&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 한-캐나다 시청각 공동제작 협정 발효 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792383&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정중심복합도시건설청) | 행복청, 2027년 예산 5,741억 원 확정, 올해보다 2배 가까이(97.7%) 늘어 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792380&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | [관계부처 합동] 한-캐나다 시청각 공동제작 협정 발효 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792381&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 새만금청, 유관기관·입주기업과 합동 헌혈 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792377&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 새만금개발청, 22개국 해외공무원에 새만금 개발 경험 공유 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792375&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 제11기 새만금 정책기자단 「새만금 스포일러」 해단식 성료 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792373&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 관세청 미래성장혁신위원회 출범 1주년, 민간전문가 참여 확대 및 관세행정 혁신 박차 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792370&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(법무부) | "브로커 개입에 따른 외국인근로자 인권침해,  범정부가 함께 막는다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792369&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | 식약처, GMO 완전표시제 2026년 12월 31일부터 시행 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792368&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(원자력안전위원회) | 원안위, 방사성폐기물 처분 현안 관계기관과 함께 푼다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792367&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 북부지방산림청 철원남북산림협력센터, 직접 키운 콩으로 이웃사랑 실천 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792364&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청, 「제9회 전국동시지방선거」 수사 종결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792366&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 자율형 인공지능 생태계 조성,  국민이 체감하는 서비스로 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792362&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, 인공지능 대리인 사업자 및 이음터·통신사와 간담회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792404&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 한계도전 연구개발, 내년도 신규 혁신·도전적 연구 추진을 위한 연구주제 공개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792406&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 인공지능 활용 지역문화 소재 방송프로그램 선봬 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792371&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기상청) | 기상청·한국은행·금융감독원 금융권 기후리스크 관리를 위한 업무협약 체결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792365&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 관세청, 최초 무도 경채 마약수사관  15명 일선 현장 배치 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792359&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 의료서비스 이용 기록 없는 6세 이하 아동 61,701명 조사 완료 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792358&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 캄보디아 재활의료서비스 기반 강화 위한 국내 역량 전수, 작업·언어재활까지 영역 넓혔다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792357&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 크리스마스 씰 증정식 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792356&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 2026년 제55차 위원회 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792353&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 방송사업자 재허가·재승인 이렇게 바뀐다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792351&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행안부, 자원봉사주간 맞아  연말연시 나눔 활성화에 박차 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792350&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 중남미 우주항공 민관사절단 파견으로 멕시코·브라질 현지 공략 본격화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792348&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | 차세대발사체의 심장, '80톤급 메탄 엔진' 개발 가속 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792392&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | 중남미 우주항공 민관사절단 파견으로 멕시코·브라질 현지 공략 본격화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792391&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 학교에서 대학까지, 교육부·과기정통부가 인공지능 인재양성을 뒷받침합니다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792347&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 초·중등학교에서 대학까지, 과기정통부·교육부가 인공지능 인재양성을 뒷받침합니다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792405&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 2026년도 재외공관장회의  지역별 분임토론 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792344&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 지식재산처가 키운 차세대 영재들, 창업 전면에 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792346&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 2027년 지식재산처 예산 역대 최대 규모 7,084억원 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792345&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(통일부) | 『2026 통일백서』 영문판 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792337&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(통일부) | 「2026 북한경제연구포럼」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792336&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 정부와 10대 그룹, 청년의 더 큰 내일을 위해 힘 모은다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792343&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 산업부, 플랜트 업계와 새로운 수주 기회 모색한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792342&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 미래의 식량 배양육에 도전한 7년 성과, 이제부터 시장으로 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792341&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 수출 호조 잇는 K-전력기기, 세계시장서 더 큰 도약 준비한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792340&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 제63회 무역의 날 행사 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792339&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(기상청) | 기상측기 검정 통합 관리, 기상관측자료의 신뢰도 높인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792334&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 희귀질환자의 더 나은 내일을 위한 걸음, 「2026 희귀질환관리 심포지엄」 개최(12.4.금) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792331&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | [참고]  GTX A·B·C 연장사업  '원인자 부담'으로 차질 없이 추진 중 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792328&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 새만금개발청, ㈜이엠엘과 800억 원 규모 투자협약 체결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792329&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-07&endDate=2026-12-07&srchWord=&period= |  |

## collect:out_of_window (212건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융위원회 | 「자본시장특별사법경찰 집무규칙」일부개정훈령안 행정예고 (게시 2026-09-04) | https://www.fsc.go.kr/po040301/view?noticeId=4170 |  |
|  | 금융위원회 | 「자본시장조사 업무규정」일부개정고시안 행정예고 (게시 2026-09-04) | https://www.fsc.go.kr/po040301/view?noticeId=4169 |  |
|  | 금융위원회 | 「단기매매차익 반환 및 불공정거래 조사·신고 등에 관한 규정」일부개정고시안 행정예고 (게시 2026-09-04) | https://www.fsc.go.kr/po040301/view?noticeId=4168 |  |
|  | 금융위원회 | 「전기통신금융사기 신고포상금에 관한 규정」일부개정고시안 규정변경예고 (게시 2026-09-03) | https://www.fsc.go.kr/po040301/view?noticeId=4167 |  |
|  | 금융위원회 | 「전기통신금융사기 피해 방지에 관한 규정」일부개정고시안 규정변경예고 (게시 2026-09-03) | https://www.fsc.go.kr/po040301/view?noticeId=4166 |  |
|  | 금융위원회 | 「대부업등 감독규정」 일부개정고시안 규정변경예고 (게시 2026-08-27) | https://www.fsc.go.kr/po040301/view?noticeId=4165 |  |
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
| kifrs | tfmedia.co.kr | 회계기준원 ‘비외감 종속기업 연결면제’…신속 질의회신 요약 10건 공개 - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5hQk9XSWNsdnFLTlVOSzUxQ2oxWWVFS2R4SGdGSXRfVVV1eWtmVDNIU0lMSEl4LUdMa0xFcFh6U0R1Nmg1VVlvNFgxTG5xa1A2ZUloWGN2X2pUbnJfSVJ2dA?oc=5 |  |
| kifrs | news.bizwatch.co.kr | 회계감리 중징계 영풍…내부통제 시스템 허점 논란 - 비즈워치 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5aNFQ0V2JXaVMtOVBoRVNNV2RZNE1GYS1mcE1Gd0J2NDA2YnhGaUV3cFJmZldxRDh3eUdNdkxvRktUNEFkQ1NkMVFCaVpBZG9TenNBYVR0Y09KUkZnS0poeUxQNjhEaXhKVVVSVg?oc=5 |  |
| kifrs | lawtimes.co.kr | 「2026년 재무제표에 대한 중점심사 회계이슈 사전예고」 발표 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBfbVVSbWFCOXVUa0JiekQyWVFwNmx3UWtJa1ViUGRteU1GQWZVM05ld2FKaUg5VkpKZEhMRk5lQ2JHTThUcnhEV0haQVYtMTMxd2tHeWlJYjlNa1Q5dHcyTzIzYzZFVzlIcE40aUtB0gFyQVVfeXFMUHlsUnhFOFZVRUlnSzJaeDVXWWhqaldGNlVTZ2xud25WdEdWVUM0Q3Y1WkZ6MHVZZTVUXzhleE82UU1UbENkam4xQzE4WUZWbmEwU3RrTzRaaHZFbk9mVjRveU1kcFFrb2lXZXBrWnRld1FB?oc=5 |  |
| kifrs | PwC | GAAP 2026.06 - PwC | https://news.google.com/rss/articles/CBMiYkFVX3lxTE10WnRURVJhbE95UUxFdUVuVnlWakhCaEhMaXVxczhhdjlnbzJXQ251by1aUEd5NlpHTG9mbkZyMlBGREppZk9xYXNpVDRBc25ZdkhOVFgxQlBidTVIR3J4UzdR?oc=5 |  |
| kifrs | news.kbs.co.kr | 금양, 회계처리 위반…“행정소송 맞대응” - KBS 뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE8yTHV4QVF4ODRCdkZraVFaV0ljWkV1Wk5QOFVQRUF3SEZRaXhrNll0bU9ONkxuZTBzaHhNOUtLTDRXVFR5bFZMWWlTM21YSHRrOVJaTHlabWphRzg?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑥] 두 개의 영업이익 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5FRUxaZW9oYmNpYTBhR3h5d0VOQ0NtQmxKU0NHTTFsc3ltYkhTQURmNmV6TGMwNnBtOE85QjFvT1l5Sk9zRHpUX1lwZUYycTVsY1NYRW9seGpuN0QxaDZqdVZLeGczMk1i?oc=5 |  |
| kifrs | joongang.co.kr | 법무법인 지평, ‘AI회계감리대응센터’ 확대 개편 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE9vMHpYaEZibllYVUpNMThST2MxRi1ZelNUd3BBWG5qbVM4M2lSNEttSDRzRG5Vd3NrWGxyTFp0VHpBajV3Qll6ZmJIU3dtT2x3OGlpdU5n?oc=5 |  |
| kifrs | CPA뉴스 | 한국공인회계사회, 『공익법인회계기준 실무사례와 해설』 발간 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFB1T0FfdnRKR0ExSkF3WmpfeE04WFlIc0Y2bFNSOGRxS3g1Um1uUjJycWgwUHk4a3hsd01DZnM1SzI1NGlmd3dQQk5TT3ktQklMWFg4aEd5OEZZbzdIVExsdUdsWTFfaFVl?oc=5 |  |
| kifrs | 매일경제 | 한국회계기준원 “지속가능성 공시 이행지원 강화”…2028년 법정공시 논의 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTFAwLTNLemxMVlBZa2kwOTN2RHc3WmR4TTEwM0JHbmN1eXVJdkxJZGFjcl9xQTlEalI4YkVXVHh2QmpuTDZxWXNTZHBiTWJhTTJSdFE?oc=5 |  |
| kifrs | yna.co.kr | 감사 전 재무제표 제출 위반 76건…전년보다 24건↑ - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9lODhfd3R3TUpXOFZneW5tMjJ0OEVEeXBMWExHS1F1MzNOdExVUlNsdTFwYVpFZTRxLXNTZzZoZzRmQnhhYW5ZZlhtUjJJM1M4YXA0ZWNCbU5ubzjSAWBBVV95cUxNUWMwYlBCMlpvS2R1a2dOaVdCYkRqcE04YXNwb0JCSC0xb3NSc05OM194Z2dCcVhiSFU1elMzQklVZHNCc2dtRG1wMk5kSTJmMW1rVWZWdDFQcjZrZFVRTno?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈- ②] 손익계산서, 이렇게 달라진다 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5IdHFEOXBDenRyV1dVZ1loZ3FhZWMzSG5WOU1VZTZMNm9mYmRETU50U2I4NS1NME50eW9MYkJ6UUhkQk5HbDQ4Ym9IZk1fVHJZWTFvRTcxSEJJbDhZUXVxVVFjZDZpalE2?oc=5 |  |
| kifrs | yna.co.kr | 증선위, '회계기준 위반' 금양에 감사인지정·과징금 조치(종합2보) - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE84VG44Qzl6Wm1UcmV6LUVNNWFhXzNSdXlDLXE0bmhrLXBLSWpCQldRYy1uTkxMY1V1WWVmRFdLcmxnZUZGdHRXU3hVTzY1akhNbGFGUXVhM0Z5dWvSAWBBVV95cUxQT0RISWQycmFQX2pXQXZtN3g2Wk9xYm12OURoVXduNk1zUmNmUllsRGV0cG14bFJxU1c4bGFIQy1QNGZzZjJMQ180b1BoSHBJT2d6NGliMUJvS1N4dnRpRHc?oc=5 |  |
| kifrs | CPA뉴스 | 한국공인회계사회, '2025년 학교법인 회계감사 감리 지적사례' 게시 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBxWHI0MWNTaThpUmtDaHFQOWUyQ1UwQXpab0lxaXF2blgtTmNuaVZNZVRNcHZuNEJwLUlrcHoyV0pnXzBFZzhoVGN0b0t6ZUZsWEc1ZjgtRzMwVThxYnJRZ0VHMTg0SWZR?oc=5 |  |
| kifrs | news.einfomax.co.kr | 금융당국, '상폐 위기' 금양 검찰 고발…회계기준 위반 - 연합인포맥스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE4tV2cwN0F0UnBSSEg1N2FxSnlKY2JBSk5URk1SelBmemVXOHRwdllqZXFObW1RV002dUczNjI2UHMxMFdZcl9fNFNtSk5QM090ck5MNnBRdjJTcVJyUXFXU2c5eWUtSllrdTZwbmdQNjU?oc=5 |  |
| icfr | 한국경제 | 외감법은 경찰, 자본법은 중수청…분식회계 수사 차질 불가피 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8wOF91b3FKNTlVV3FUM3J2amdHek9VS29CTHZ1N3d3NFJiOWtOakNkRVRPSzhFd3ZKMHM3RkRmcW9QeE9hRFV4NHNhbmQ5Q0RSNUpIbEYyOG9zUQ?oc=5 |  |
| icfr | mediapen.com | 신외감법 후 외부감사 기업 증가…지난해 4만 2891사 - 미디어펜 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1scWRLWExwNnFZVlItbzk2QnhHMGo4VkdGc0Y5Y2dseDMtOGFxNDB0LWhTalFDV3J2ODNudEFnTllWZS1odGEweG52dU0zVGlLRFpNVdIBWEFVX3lxTE9KMnZUVy1CTWIybHRmSFFvZ1lqWkJibTIyNzN5eWg2V3lVeVRlLWhYaXJ2VnRKSmVOMXR4b1FxQVpnTnFya3kzV2tLbEh3OUJ4X2hSUVhiTEI?oc=5 |  |
| icfr | news.koreanbar.or.kr | ‘통과 목전’ 비밀유지권부터 외감법까지… 변협 추진 입법, 어디까지 왔나 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9rRC1majFwY1RhWm1sblJhbnFmcXppU2owcjhmRmZOcmxNb3drX3MwWTNPR0Q5VjFUTGNLWXRaOC1ZZmJNWVhTT2VlV3UySWh0UmVXQTRmMTg1bXRxVlo2S0g5VWZ4Y0xJdC1oY201VQ?oc=5 |  |
| icfr | 매일경제 | 내부회계관리제도 모범규준 규정화된다 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE5jbEMtcmhHcFdSd2lSYU9xbWtFY21HVnI2bTNwcXcxUnVSUmZJaktVSzZzelZEM2xYOUgxZVNkbkZkNU9yU0t6emU3NnJvdDhr?oc=5 |  |
| icfr | safetimes.co.kr | '한국판 삭스법' 완화될까 … '신외감법' 5년만 누더기 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1TSjE4VU1MTkcybmtWUFhvYTM4U0tJS19EZlhWMy12Y2FhLTZJRnRHcy1uQkVaNUZqMDJkLWRnVm4yWEYwWGpvSkhYN1FkOTdQTGRkU3JoYUhDd3JmVFhHREpqWFZWaDFlTm8xejNIZ9IBc0FVX3lxTE9YYUxEcFBCLW1xZ19RcTEwX1hzamVlY0QySi1yQ2RrOHNWVGNjbUdJYTg2eEtkd0N0Y2RDT1lUVEI1ckZ2Q0tvM2FBTVBMYV93NnVQSWNVcXNXejg3VWdtNWR5SFE0aFlDbGJSVnFBVmQ4LTQ?oc=5 |  |
| icfr | dealsite.co.kr | 여전업권, 금융사고 사라지나…'내부통제 모범규준' 시행 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE01R0VBYjlSdExiWjN3MUE3NFFaUU5zSEJFck1fTUFfZG16WVk1WmZYYXNGRkxSOVlpdWNxV21YSDU0aE80R0RvNVRfbjhTclE?oc=5 |  |
| icfr | 한국세정신문 | 회계사회장 후보 3人 "신외감법 유지, 강한 회계사회, 선발인원 축소" - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9QRlJacHRzOGxrbld4TDlxWTN4RW1xMFYwV1ZHaHd2c1VVWGtIZmVhSjM0ZzZsdnFXd3VZdXptWDRhcnVxV01TYnFCQ1hMUTJsMmJobUMtVEthcFlqbnl2RE90X0s?oc=5 |  |
| icfr | news.koreanbar.or.kr | 서울변회 “외감법 개정안 발의 환영… 국회 조속한 통과 필요” - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5MdnZCcEdDV09IaWw1VTFJcGVzMlUwMjl5X0V1cm5FMUF6V1VTSnhVZkRZS0NOS2NnUmRlOWtmNTN2Ql9pX3g5RUJRMjhFVlRlcURfbGRNbTF1NlRZdGRaSDV6M2d2MVJlMjl6TXY0MA?oc=5 |  |
| icfr | lawtimes.co.kr | 유한회사에 대한 외감법 적용 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1FLUo3c1YzSlVQbVNDSHZZUFdfUDVyZ1FqZm93dzl3MFpUbVhXZTY1YXdBYjB4WFF2cjlFU2pVbHNIdlcwdGtOYzJrYUVwcGxOSEM1OXVsUXBiTi02M0E0dFN5ZEVIUGx5cWx2YXVn?oc=5 |  |
| icfr | news.bizwatch.co.kr | '신외감법 아버지' 최운열, 한공회 회장 당선 - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1ETWIzSm5ORHhWOFBHZ3BCYmt2N1laVVVIQXRPaDJVWmEyYXNYc1B5RmJYSUhZaWdwdDFnV2dmekY1bG9aQjZzazQ0Q1NEY1BNM0h1dlVoMnVEVkdhVzhXTUtyaDJsNDNtNkE?oc=5 |  |
| icfr | news.koreanbar.or.kr | “기업 외부 감사인에 변호사 반드시 포함”… 이정문 의원, 외감법 발의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5ET254R1JIeWVNLWFKNlBVTUNJdkdzdHJqSTVKTURkeVZMYkxpc2RxZzlSU0p2a3pXbWxCNFQ0U0tRbVpaWk9zajZEYWZwSW5UQmY1ZFlnSmxpUFdqT2YxWFI3Wkp2R2RsUFljS2FDYw?oc=5 |  |
| icfr | dealsite.co.kr | 더코디, 회계조작 정황에 외감법 위반 의혹까지 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE1lVFFZeTZTYjczY0ZEWURUMHlDT1U3UjE5Mk1UVUExaDg1bDFJektIZDdwY25iRGxVWEliRWo1NEphSzRNYmdNdWdCQUpjQlU?oc=5 |  |
| icfr | joongang.co.kr | "5년 간 감사비용만 2배" '신외감법', 정부는 "일부만 보완" 왜 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1CWGlXei1TcmFmakl1RUhIbmh0R3pJS2xIWmY4cFh4V3ppT2tvOHUtcjdLaTl0VDBuUTBhWENyX3dFcVhtTE92VDU0RmVWT3NBWE9IakVR?oc=5 |  |
| icfr | 매일경제 | "신외감법 시행 3년…외국인 투자자도 기업 투명성 개선 인정" - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE4wVlVodXJlT256M0hxZEJESVQtX1J0S0I2aUk5b3VNUlFscHZ4NEhzcU1XQnhxcmlIczFkeVRyalo3X1h0MGNlRV9YS3B4b0k?oc=5 |  |
| icfr | EY한영 | EY한영 설문조사, 국내 기업들 신외감법 도입 효과 확연… 83% 회계투명성 개선 체감 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE1SVm4xNGFDcVUzcDBKZWVPb09fd05NcFB5RmpuOW9jeVVrVXMtTjhOQU80MHZEWHJCUVh5VE9pMGJBeU1QYk1UWU1DZVBnUjQ4ZGNvTDhvb1V5ZkRiTDZ5ZnBVT2FtWFdGOEc3dE5VN09mLWZVbmQ4aXZLdVE1ZDQ?oc=5 |  |
| icfr | 한국경제 | 新외감법 4년 만에…회계사 몸값, 상장사보다 더 뛰어 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8tT01TR29FZkUtcHpOSmVST2VFZEV5RUh4d2tFT3hQcTktMUFfRnFwbUF4dnpLQTNKODRXUEI3QTVGbW5OMWVXRkliR3huY09CTEVneHZId3VaZw?oc=5 |  |
| icfr | lawtimes.co.kr | 주식회사 등의 외부감사에 관한 법률 시행 및 시행령/시행규칙 개정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5YczBOSVZJRVJMTGtyQkRxaXF0Vm01ZlR0Y01HZ25hakVXOWhoUWJRLXhfV3Ftc3ZNNWZsSldQaURSUUliZW56dmd6eDZ6aGdmelFqWkt1U0xMbHkwYUJzQzRvUGF1UlJpaTh4Z0Rn0gFyQVVfeXFMT3BKcmdfUEJVc3dmRjVzZFhPQzAyNEdUMEtMNW1MZmdTeUZaRkYtYVVneDJwbzViS3l5NEdvaW9mUVBoRFNCck9XZDM2aDhuWTB5RG1tOE9vQ010MXlqV2c4RGQ5UG9BODN1YkFzT3BYell3?oc=5 |  |
| icfr | ESG경제 | 공인회계사회 새 회장에 최운열 전 의원 당선..."신외감법 유지해야" - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5wczU3VWVubFMtUTdpOUI4Sm5XQUozYW9mVjRwQVY5TlEtRE5heC1nSnZrWV8waWZjNktsX2MxZk14TC1sRTdCdUxhbDdtZldlQkhsRElIVFBya25mLW5PLUFMd2xpR3c0X3VV?oc=5 |  |
| icfr | 매일경제 | 윤훈수 삼일회계 “외감법 3년 기업 회계 투명성 제고 기여” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTFA4VjhHOTRoUnJKU1JHaE1pY2ZsY2IxRFJ3b2hqVmJwUU1pV3JTTXNLeFJ5dmwzVnRTQWw4ZWxvZVBqc0pScUpicnp2TW9xRGc?oc=5 |  |
| icfr | 이데일리 | 국내 기업들 83% "회계투명성 개선 체감"...신외감법 도입 효과적 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE01cF9QZC1aZEw0WDJzWTNlNmJ5eXFwZU13dW9ndmFOMHRtWTR0NFlrbzJFTTRacVhEZUM3Nms0NmtsdFl5MlFQN3BnU2lTSlZMWF9YeW96RENNLXAwbU1mRUVhWDRoNll0XzZ0SHo5RDdwUUU?oc=5 |  |
| icfr | skkuw.com | 양날의 검 신외감법, 좋게 쓰려면 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9pb05fYnpsS1lVRWNJcEdocHRMdDF2LVc3ODVrOFp5YWttRHVEdDYyV1FwSERlZzcxUEFLQnF0emhvNnFpYW11U1hROWlEM0VwMGR1Um1pa0xRajlxSVktM0VEQ2rSAWhBVV95cUxNOTN1dzB0OG02SEJDY2J2WHVaVGF1eHdyVnBEYS1jN3JORE1kbUhSbW8zbTUzT09xWm5zVDRXdU1UZ0V0T0YxcVRXZXV3Nm04elpZRE9obzVLM3BmZkxtUFNzd3NYSDN0Vw?oc=5 |  |
| icfr | skkuw.com | 신외감법, 얼룩진 회계부정 지울 수 있을까 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBQUkRSQWdfMzd6aHpxOG84TDhqYXFyeVNJUzJnYjQ5eF8wc2pPdU9Pa0hFVC1sbTIzWnZhd3NiWGl5T1hzbGhlUmtaLTEwX29rLUZRaXV6eDhfbjhRS3Y1SUo2ckTSAWhBVV95cUxQc2tHUFNoSWM1U2c4ZzF0WkZuTU5JVlZPbEJHaGxqQ1BvNDhZMk9qU1o1SjFnT0M3YTRPbEJiZS0wcHlRNTNZU1p4a0tKZ3FoOWNWd0I1czNiRHZqVm80aklhZjdYbEg3aw?oc=5 |  |
| icfr | hitnews.co.kr | 新외감법, 연말 ‘밀어내기’ 잘못하면 포렌식 당한다 - 히트뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1SdW1ibmVsdHg0UGZIX2NnQmlWM0hEWUlBZHRMQXdPQzlDQzdnOXA0eHhKOVFsTFVZWGlLTnBlZmZsV3E5TlNrYWZBZS1MTW1OVi1MWjNFYVU2X3FmVEUyZ25mZzZtY3JDMHc?oc=5 |  |
| icfr | m.ekn.kr | 코스닥협회 ``신외감법 시행으로 상장사 규제비용 15년간 124% 증가`` - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1IR3cyN2t5c0NGQWRqM0k5dnRWSWxyd1VJZDgxQUp0X1FmMjlTb0tiXy0tajI1MWZTNjFabk53Mnl6Z2lJeHdRazRCOXQ5T1ROMVc1RUdGNXNVclU?oc=5 |  |
| icfr | m.ekn.kr | 금융당국, 여전사 내부통제 모범규준 시행...동일부서 5년 초과근무 금지 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzUkZ2RFlzUjE5OUZ4b3ZxOURwN3ZORVo1UWFXTDBrckdQREVSMmVpbUFkU0VqQzlHNkVVVjBvLWRPUURzenpUNkVjZXBrTlpMblpmMDdmWXFjcnc?oc=5 |  |
| icfr | newspim.com | '신외감법 도입' 회계사 인력난 가속도...시간제 고용도 나와 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9jN0V1bGFpbDFpcGJOcTRFR0JOR0lCT0ZKUy0yS21MQ1NQYVUwbHY0RWFKRUs4M0cwUVJsZEhuR2tGUjlLUlBDeU4zRjlWRFhpUjg5Ukc0VGY5UzNX?oc=5 |  |
| icfr | lec.co.kr | 서울변호사회 “주식회사의 투명한 통제 위한 외감법 개정안 환영” - 법률저널 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE93X2E3MGZnZXpIZHBVRVVaT2d0MGxkU0pBbVJGd3k1c3RPazliZ1NnMGJYLWNZTXQ1Z3JJR3FTN2pRSFYzNDFFMlYxZG5KNjB5VG5BLWhxYmd5aWIwT0xOVkM3bktxdw?oc=5 |  |
| icfr | lawtimes.co.kr | 「주식회사등의 외부감사에 관한 법률 시행령」 개정안 입법예고 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1GUXd1R3FkbUJ2eU9BWTVIT1ZDZ2x6dHdOa3JVWmZ1VkxQby03V0dXeVJ3NzNCR1JaV2tjaTEyUTN2ZG5LdmozYUNQYXBjRlhSeHRJTWJmRUVpU09MV1dyWTZBX0RWOU5iLVdlNUJn0gFyQVVfeXFMUEdsbDB4aXg5dWhKMERoOS1NcVh4S3FBT3NRTXc0X0VieXpWZ1VKcWpSMTM4QlBTa24zQTRYSFZmVm1scFhwU1FOYkNSb0gwaWdZLW5sVVB5NlRiYk5NOXlWRk1tWXpBTl9uaFhVd2RPUS13?oc=5 |  |
| icfr | tfmedia.co.kr | 기업 재무담당자 70% 이상, 신외감법 ‘긍정적’…회계투명성 대폭 개선 - 조세금융신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5BeFRkTl9qUGNmOTNkX1R6UlcwYXZzYTFIc3NHdklsRGZ1N2NUd00yRjVmYUI5TDdNSVRwZlhxY0gxMHhqWjlnbk9NUWJqeG1UZU1uYThRSlM5R014YlJBRjB6N0lXUQ?oc=5 |  |
| icfr | businesspost.co.kr | 카드사 준법감시조직 확대, '여전업권 내부통제 모범규준' 시행 앞두고 긴장 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9XcUxKY1p0b2VRblVXa2txOXp6OHpwcmRtVXQwMXpqNzI3a25KMFVaeVRqNFhiRWFBd3ZsX19rV0tJQmJDN3l6cHUtN3h4OGhhZVc2N3VKZDQwRjI1MU5fN1NMTjdXaUp0d1ZNdTVOY25IQTA?oc=5 |  |
| icfr | 머니투데이 | 신외감법 주도했던 회계전문가…'회계기본법' 제정까지 힘 싣는다 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9zZ2tGSkR1eU54TFk4RnYyTUlzcFhjbWNDdlpuTHkxNUppQnVQdHhQcjRtY1RsT2JkT0xudVpxdlVHSG9MSW9nWDhNa3FvRS1pUl9qTFlRcUtQMkRUY3hqSHphMTNRN0Yz0gFuQVVfeXFMTTlSZmpjcWZ5eDdQZTVwRjZPQzBmSXFScEN0bFlyanVlLUlTdGN2Mi10alpTZTd5ckVxei0zTGxWLUNPQTVISTNhb05PeUpXaFFwcXRHTzdUYm1xRG5zSDRLcUxsUXlVcy14LUhqQUE?oc=5 |  |
| icfr | crowe.com | 신외감법 시행 이후 과징금 부과현황 및 시사점입니다. - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ONmp6d3VTVEVzdFBQUUprMEFZaXh3SzJ1Wml1dHdHWV9DR2NBQVpsZHJhMU5PSUtWOEwwN1RDbEthcnBYTGcxTHo1Q3hnOXFKeHZIclhiTEE?oc=5 |  |
| icfr | fortunekorea.co.kr | 글로벌 기업 깜깜이 실적 드러날까… 금융위 외감법 개선 검토 - 포춘코리아 | https://news.google.com/rss/articles/CBMickFVX3lxTE9GQnJfSm5OMk5pOWVUUC14aFBrQUJUZEJuMnVzLS01MU0tM3M5UzA5RzNPTnVfS21iUzI1QzZxNmU0a09iUG1RU0ZEY1hPdUtzNEFDME9pS1JqdmlFZkhULXUyWXh6ejZ5WU8xWTRmMFhYUdIBdkFVX3lxTE1Md0FkSEpRTmxlZENOUXBSRmtDMzBoZjl6dE1xTi1QcmtsN0d0OTR0NXhyVjdGUGpGSlc3dXpoRnNBQldzcWlzU2NzRlhsdlJieGhUS3o0ZUtFcnFTLWdCdmtDbmdaOVVIR0RRMU10LURKRXBIUlE?oc=5 |  |
| icfr | newsis.com | 초유의 오스템임플란트 횡령, '신 외감법 무용론' 번지나 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SR1lOd2VmanJnVW9FQXRwSVJYUlIzSkNnRndGNEcyRmlxUGxiUUE4VHkyZUwxbFZOMk1wMWZ0dXh3QUlkOXlUWHNvYlh2Qm80QlhOMGlydTJvTXNyQVF3N9IBeEFVX3lxTE1CUVJtSHR0MHpJa2JOZ1dtODNsZUp4ZlEtZ0g0ZEFpNDVzNHM5RlZndGdpS2xoc3hDcUVuOUsybGxVQUotSzJmdlRadEdPX1lhMlVMTzN2RzJaakNuWmJrZko3ajBfbmVNVXZ6eWpOemh4ZVNrOWEzcQ?oc=5 |  |
| icfr | crowe.com | 내부회계관리제도 위반에 대한 점검결과 및 유의사항 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ER3ZUdU1Wb1FkYjhrSWhCSUtWOWZ5dHllWU5tMHpPQ3NXSlRRNi1PM3BnNDliZjY0TXEtNkZNdHlyRFM4SVB6M3RMRFpvendjN241alBNc2M?oc=5 |  |
| icfr | news.kbs.co.kr | [자막뉴스] MBN 회계부정, 증선위 “외감법 위반·검찰 고발” 결정 - KBS 뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9MLXBSSGdScURicHhvZXNONHh4Z2NlSmI2S1hmR2o2NTk4RVpEcm1DWVVLTnMxRkdzcnFmZnJVVXc4VENWWVVYNXQxNEFDZk1vNDdCSzBtaTg1WHM?oc=5 |  |
| icfr | 한국경제 | 新외감법 5년간 감사보수 급증…"중소기업 회계비용 부담 심각" - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5ieTJMTTF5dmsteU5Vbk9DTWR0LXI2REVHb1lTZTF0aDVPMVIydTN5bGV4RU9hRDFOeE5jejVaNkF6NlRaVXpuY0s4eWZmN25lY2pyeUpxZmIwZw?oc=5 |  |
| icfr | core.asiae.co.kr | [Why&Next]‘회계사의 꽃’ 파트너 승진, 신외감법 도입 후 최저수준 전락 - 아시아경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE1GQ0paYVh4cms0bTZZVFotNGI5OUI2cnpILU9TVi1qZmZ1MHFlbnRrZnhRNUJ6Y280OGl4TFV0QkpTOGtOV0UtM2Y2Q1JvdmVJTmxLLUxobk9jLV9CM3locm1B?oc=5 |  |
| icfr | etoday.co.kr | 여전사도 준법감시 인원 의무화된다…내부통제 모범규준 시행 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE5FQjRaZWtNTGJlSnBSUm5rRU9GczQ5cnVuVEtkeDRKaU4tVVduUUNmVFhxRENMV2FJMkRaZkZOVVJ5aGtYY194TGI5NzNKSXR3T2Zzdg?oc=5 |  |
| icfr | 한국경제 | 회계기준 위반 내부감사에 과징금…외감법 개정 후 첫사례 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5lQlUwNGVxRFhSVUUzSlRnemExbzQ2M0Zka3ZMS0pna0RFOFZVODRiLWJwN1Z1dF8ydS1JaEdFdXhHeVlUM3c3UHpXZ05oamt6a0NBY000a1NEdw?oc=5 |  |
| icfr | 매일경제 | “외부감사 대상인지도 모르는데”…감사인 선임부터 하라는 외감법 - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBfb3RIa3ZJZXVfMGlqNXVPSzh1bXhyMDdxRXY5Zm9tM2xselczNFhncmwwWGk3VE1McW5RZ1cwY0tydHBEdW5oRWpfUm9JMEVINFdhUg?oc=5 |  |
| icfr | asiae.co.kr | [단독]기업 부담만 키운 신외감법.."4년간 감사보수 84.1% 올랐지만 품질은 '미미" - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5RMHZERGlUd2hxZmhqQjV6X3VTcjBBb1c5RG9UU3E3MldUd3VKTUxtTFBMdUt0YXFoYVFmSkJUZU1PdGpUemtDQktTWlpLUnktaEgtM1VPa3lvdUVkejJNbQ?oc=5 |  |
| icfr | biztribune.co.kr | 금감원-여신금융협회, 금융사고 예방 '여전업권 내부통제 모범규준' 시행 - 비즈트리뷴 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1lVGxvUjhBejhNT0I0M1R1QkY2czc3VUxBWWFoZjAyeEJycXJtNGxIMFdHaFppOVlSX3RrU3lqOUdtYkE0cGZmRlNJaVBIZW10ZVB3VnJQTFRYOU5WYkZ0WDlSN1pPRDBmVEJoVEZDdVQ?oc=5 |  |
| icfr | 한국세정신문 | 금감원, 상장사 내부회계관리제도 평가·보고기준 마련 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBvVVdNMHBLV3hMUzBpZTRsejB5VEp5d0w0UkhLbkxObXJGVk5mN3lDYW8tNUYzdlQ1UDd0cmZQZWsyczRXSWkyMXRINXc1VUQ1djJhODBHaGtoeC01eVE5eVFQS2g?oc=5 |  |
| icfr | outsourcing.co.kr | 신외감법에 기업 긴장감 고조..연말정산처럼 준비해야할 때 - 아웃소싱타임스 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBJell4UFFaM2s3SHhlekY3cVM4RlF5a1hoM05oSzNWVkwwN3RUVENnRHBJRUR2ZTR4SnM3ZmVVQlpTT2E5LXlPN1dyT0tuNHpkNjNVQkwtaEY5UmMxanlTLW5SWldacVhVUjVBdW91eUY?oc=5 |  |
| icfr | ceoscoredaily.com | 금감원, ‘여전업권 내부통제 모범규준’ 마련 - CEO스코어데일리 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5uT1g3UWpVTlBNRkRaZ0lXdFpDT1RuekF3QmIwVlE2NFJaTTJYRmZSaU5fRERFUWdoaldUc3BYZ05pU3h6RldDSFA3cUxpME1nMzRtMG1QWmdrNU1jcUgzRDM2WmdnZw?oc=5 |  |
| icfr | 매일경제 | 삼일PwC 윤훈수 대표 연임 신외감법 회계품질 강화 성과 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE83a3Z3OEV1NUlXYkduTHJ6SkRldDk1V0JyaVBXdTNqdlFJUnNhVkZybkdRekhNTHFUOVFNWGVvNTVyZzRwOVh6b1dxZU9jM0xQ?oc=5 |  |
| icfr | khan.co.kr | 은행권, 내부통제 모범규준 마련...고위험 비예금상품 판매시 손실위험 정확히 설명해야 - 경향신문 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBUQ0l5TDdIX0ZNeVBKcWROYW9vZ0liZWJ1bzNGaVZhdHlDdUdYWm1xSWMtWkhQSUJ2LVMyOWQ3NU4xRWhCQ3R3VVBsMWJhMklxYUpJTEhaZ2d0d9IBX0FVX3lxTFA5X21XQUxJSnI1Um9ZaGNScHFsOFYtQ2xRQjMwa0hUQjJoeU5NeWtpVURONTVnSkd0cTYtN2ZZSFpmd0RLTWRRa2NpSzdSdmFzbU9IMG1TT0dzYU9CT3Fz?oc=5 |  |
| icfr | ajunews.com | [경계불문 DX] 신외감법 시행에 ERP 회사 더존비즈온 바빠졌다 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5DUVhuQ0cyWmN2YmtERDB3aWRYTmVGMGlfek8yQ3lQTVpkTFdMLTZKVkpqZDN6RnhpQUhLcTVUa19CdlROS25TdUdkcU9rc0IyNkRYMUhKM2tIQdIBWEFVX3lxTE5NT1pQdWFtT0RrNS1SbG1Fdmx1SmhJYlVMcjQzSmpMenpNbFhtUWVNZldfc3FyekduZTkyakl0YTlHZ0R4MkZxN002Zy02cWV4cTlGMGlfR1Y?oc=5 |  |
| icfr | byline.network | ‘신외감법’ 적용받는 유한회사 – 글로벌 빅테크 기업들 - 바이라인네트워크 | https://news.google.com/rss/articles/CBMiTEFVX3lxTFA5WXBCTzF6LXIyb3R6MDNzazViYWVBNzVjOHVCMlJncXdyUTdxQmdmMTFPNVpNckVFYXBlTVp5TkFZY0MxcWROUy1NdDk?oc=5 |  |
| icfr | 한국경제 | 新외감법 2년…감사비용 70% 폭등 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFB4QXhYMUZqYl9YcTdnR0xGbW1YaDE4b0FHWjhTQ1c1M2FrU0dhNm8tZHRmWmlfY3Q5Q1otUEJQUFB0dmh6MTQ2MENOT2lVS2tMak1XQ2hYUUthUQ?oc=5 |  |
| icfr | news.imbc.com | 헌재 "이익 비례 벌금형에 상한 안 만든 외감법, 헌법불합치" - MBC 뉴스 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1TTXNDMDRGbEk2QlZGR3lRdGl3MFpfbGZvaUxrOTFGajRpMjcxUVBNT0hHbmI0aTJ0Q29pSU1QM3JEVVJPT28zWm11dU5zZ2FFblpxT2JoREgzWUdSWXE1UHNGa1NpbUc1VHV6MDZzOGFsbjRa0gF3QVVfeXFMTTBUWHhsMmxqODduNzVrSHRYVzFwd1BwV1F5YUgtUm1UOU1VTFJIaWZnWTNwTTZKY2lpSjlQX0xNX0p4SjZKRW41LVZlQks1Tmo2MS12b1RqYnlOTEhEN3JPU0ZmZ0JIaWhGRlZJYXNjanNVczA4cGs?oc=5 |  |
| icfr | 매일경제 | 신외감법 적용으로 2020년 달라지는 규정. - 매일경제 | https://news.google.com/rss/articles/CBMiU0FVX3lxTFBXT3J2cVgzODYtbnFFZkVxcHVsNHYtd0R5LU54SmRyWXFBTy1UWnU1dHJQYUpoSW5tUlRUTGM2SHc3b0dtN3JPSnBxQUNTSUVwcXhR?oc=5 |  |
| icfr | 서울경제 | 카드·캐피탈사 순환근무 강화…금감원 내부통제 모범규준 정비 - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5yMmlfZHJmeGF0N3BFaW0tS1NmZUZXM2dEQXBCUmM5NHV5aEJwcXNCN0Z4bG5ZWlhsaGpuU3FGUDgwQlZ3NTRWM3R4QVRVUUcyVHfSAVNBVV95cUxPZ2JSaTVKelZ2S2NNQTQtNzRyaHQzODQ2THVqOWFOVHhVaEltN3NpdmRfR3VIaG9WZzRXanRaOWdndkJHYUFMWDRXUWh4NS1HWVFoTQ?oc=5 |  |
| icfr | lawtimes.co.kr | 「주식회사의 외부감사에 관한 법률」 개정안 통과 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5VcnM5cm1mZGRlZkhFV2xUaUJmRjdpb09IRGFtRE5pcG1rOXFSaVVUT1dhd1oyNW5wUktXMG9UQ0Z5X1lkMDZzcWVaSFFlQ3VPSzFyZDlkZVljT0UxV0J3VUlsaDNENGpxSWZjdmNB0gFyQVVfeXFMTTJWRGVWNGVHdVB4VFhieFZsRmxXZ2c3Xy1DYldEN3NzbHBXRm9GS0J6dm4xRHpfcmZheHA0NFdmUHU5Vk5hZ21HUjVGdTNhcnVnUEh1STBxRzJkRTBuUVI0UUw4TUNMOTZUUm5iTUN5RWdR?oc=5 |  |
| icfr | etnews.com | 씨에이에스, 新외감법 대응 위한 내부회계관리시스템 'ControlWare' 재출시 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE03bTFIY0VhM3FDbE83bncta3kwdFFMNHFpY1NVb0lZV3drZWpOWUViNzZSekhXM0VxVmJCZ0VPSmdHQTlocUdkY3IzNlNTQQ?oc=5 |  |
| icfr | sentv.co.kr | 한국거래소 코스닥 상장법인 회계지원으로 新외감법 대응 돕는다 - 서울경제TV | https://news.google.com/rss/articles/CBMia0FVX3lxTE8yYVhXZ1F0cTN4OWY4ckhBUWFuZHBoT2E1c29Zdmo4WWtYUDE5OWhONUc0TVlNT3lvbzgzcjNLWGNMd1k3ZVl3VVJDOXkxRU1qRFJXQ0tpYU1VRUR6LVVZZG9YMFJ6LVl1Tzlj?oc=5 |  |
| icfr | newspim.com | '비외감법인' 데이터도 공개..."비상장기업 투자에 적극 활용" - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9RN0FQbk5JNG55OWZCTXN1bi1XLXNPUHR4WWJiUnZNSHl5eFk0M04yRGlYaTQ2Njd3bE5MbnRRenBIUm1RUGxGaVljRXNUWVZQVThxQVNhdk9FOUdP?oc=5 |  |
| icfr | joseplus.com | 더존비즈온, 내부회계관리제도 시스템 ‘DICS’ 출시 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5YdU02NTVNcUpacFpVMVJmT1YxZnR5amRUOFk4Q1hXM2VuZ25MZUc4U2ItbEc4ZGpUVmlFZTQxZ2tDclQxaFlTakp5eVptTHdkQThsanc0TFjSAVNBVV95cUxNSTNmUGJpUVlGTXlxODlYR0h4RXJ5eVdwV3cyMVdTN1A5WllFcVQyMEVmZ2FJZFpqVWRpNUlQcjJpb0tnVWk1RktqdEdxMDd1aU81dw?oc=5 |  |
| icfr | news2day.co.kr | “新 외감법, 부담 가중” 경제인 앓는 소리 진짜였다… 감사 보수액, 4년새 2배 '훌쩍' - 뉴스투데이 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5Jd2hPSnlTb2h1bmhZbXFvSmI4d1JrZEQwTzV3eFZfX0V5c201YWF6Nlk3YmdhQjlnejN1UjB5TDQ4V1Nfc0R0aUdUTjludGN0QzF5MW9OTl96ZUhtWGc?oc=5 |  |
| icfr | businessplus.kr | BNK부산은행, '내부통제 혁신리더' 발대식 개최... 금융사고 취약점 개선 나서 - 비즈니스플러스 | https://news.google.com/rss/articles/CBMibkFVX3lxTE0wZ19BQmRPX2I5dDk1TkcxWHNBUjlDeWE3OUpZYkhFeWJUVnlveTh3QXR6ZW4tRm5yRlQ0VXZYTU1DeEljbUZlOWt5SXkwMnpiazVGbk84YmJGWGVTRDJ2RHB6c1NqcF9tQXVvblln?oc=5 |  |
| icfr | investchosun.com | 두산에너빌리티, 회계 논란…신 외감법 이후 강화한 제재에 치열한 공방전 예고 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPd3hmMGM1TkJ4dFQwVkt5a3hmYmdZbmctQy1GYnpoR2JyUGN1MURsVWFyUWhtVENCaF9wUk1wZW5sYWhXSmp2OTBLeHFQN0pPRk5ESnZHTndNXzJzbmFjc1E4aTlzcXJOLUNKV3I0UVhhNXdFVS1wbUMtYmR3TElGVTRCMA?oc=5 |  |
| icfr | zdnet.co.kr | "중견·중소기업도 '신외부감사법' 곧 적용...미리 준비해야" - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE94ODR2UVJKYTdMMjEwVWZRRW9vUlFQdkc0enB5RFBiVTgxRjBKUENtLTFUeXpneU5nZ1k5THlfa05PZWdZZTAyZFFVZFBmaEt6MFlJY2h3?oc=5 |  |
| icfr | paxetv.com | [1분 영상] 최운열 신임 공인회계사회장 "회계투명성 높이려면 신외감법 유지해야...감사 비용은 투자" - 팍스경제TV | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9tWWdmYkxZY2dXTDVBV2xJeFUtLXU0S213RklleTJDZUlCd0ZSQTFyc0FPdjVhYXBGZjBQTXNaUHNsYXpGMzZlMWNMNGMyVlZSNWc2WEd6c0NtX0VibnVjVXphVmdpbldj?oc=5 |  |
| icfr | sejungilbo.com | [재계리포트] 新외감법 ‘그룹 연결회계관리’ 비상…더존비즈온 ‘EFIS 10’ 주목 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFAwMkJtZHdlX3lNSUxIMWRMMkNZb0tRbjJkNHF2Sm0zbm5GeFdjeGE0R2RRRFhyX3FSbXJRTXpPVmpBSHlKR0R2NzVPTGtES1pTZjhhd1hkbjNzQ0dXZGFxWVZ4dnZaelltNnZ1Zg?oc=5 |  |
| icfr | newsis.com | 외부감사인 선임 45일내로 단축…'新외감법'시행 본격화 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE9oc0dCbXI4OXR0SU9FSVdXM0ZQOXgxSHZNRGplVFhZX1pUZms0ZFpWWWZnX2RFbEVnWGlIWnBNc0JNUU9KOUxBS1EtczhhTGlOZnFQcEIyUTJkMWM5eTRtNNIBeEFVX3lxTFA3ZXU1SVRsUU4tMDd6ZzcxZnRYU0tIaEJWeUFZclVKVlpUT19HM0Q2QTBxbnRicjJQRHo3ajlxYWx3V3FLMnlrTWRUZS15T0dfTmtqc3NRazdnSGVrMUNPUm9LSWVBQ004TGNpRTZpY05abGpuWExWeA?oc=5 |  |
| icfr | crowe.com | 외감법 시행령 개정안(금융위, 2014.3.24.) - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5VTm1YRW9LcGZYRnJXLWNYcGhVeTZDemhhU2J4c1dBQ3NEeGZsaVNwYkxxNEZNS1lzNDlRNTFPamhNY3Y0T3RvdWlhdmRIWjVsOHZMTlB1RUE?oc=5 |  |
| icfr | 서울경제 | 신외감법의 힘…韓 회계투명성 또 9계단 '점프' - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE91YWN4Y0JacHlWUWZsQ3BYS0U0THhjWGlCZTR0UlVpM2lLTXZoMVp4N040emliUVRBS1dCNFpRaloxNDBHU1dLU1ctbnNNTlNDZXfSAVNBVV95cUxPeWx1UmYzZnVmOEVFYllZc2NuZTQ5MFZ2MTNmSjROeml0cFk1OEVQMzdlT3ozell3c0JLanlBTkpQS3ZuYlJ5Wmc2anFfWjVRb25pcw?oc=5 |  |
| icfr | crowe.com | 감사전 재무제표의 제출 시행 안내(외감법, 2013.12.30 개정) - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTFB3dVdRS2NNTTdZdXQwam9iZ2JmU1ZBcENOMGhER2c1ajh3WWZtZUUtdjg5ckdaZVdJRlNGc1RycGQ4NHBjdHMyOFd6QThCMDRqNkxjd2d4RS0?oc=5 |  |
| icfr | fntimes.com | [프로필] 최운열 한국공인회계사회 회장…신외감법 주도한 전문가 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE4wWUZmaWJVbHVCRHNmQng0VFYxZG9kTGVuQmhqSmtlekt4MEZtODRIWTU0ZjhYczd1dzZIaWlCTzJBNURnWVJqRmp3ejA3end6ZUZMTzZtbkxYMmV6b2dCQWJKVGRjc2QxV2dUVUdSSWNydy1YdndvbzBZTWg?oc=5 |  |
| icfr | zdnet.co.kr | 더존비즈온, 내부회계관리제도 시스템 'DICS' 출시 - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE5ZWDVfQU95b2dIdy1LZE1MZWxXRUNPY3gzTUxjLUNMdDVjU0draEpfMWZJOEJzN1gtb05BVUZiNE1xODV3LW5TTmR0VnA1YnJYV1ZhbEZB?oc=5 |  |
| icfr | investchosun.com | 올해 외감법 전면 시행, 표준감사시간제 도입 등 실무적용 진통 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPU094cWNReEdYMkZncmkzdVR4eXkyX1BITTU2RXlEZzhBdDc3eVRSM3B0LUJ3VW85dzFZVF93NHBIVEdXc1ZqdFRXUGN2R0VlQUFadkw4V0ktTVE5N2t0clhDZ0NneUxWa3diWWExT0FhV21GVmpiZkxtN3JmSmo3MnZiRQ?oc=5 |  |
| icfr | donga.com | 카드사 고위험업무 5년 초과 근무 못한다…여전업권 ‘내부통제 모범규준’ 시행 - 동아일보 | https://news.google.com/rss/articles/CBMidkFVX3lxTFB0NUVYMHh1RFBxTUpQTG9IbGVXRkRKRGQzcFdBanRCWUZsbkFlU0c2ZTVhYTdCWDZwRURKYkIyN1hIY1JtYjJyVnVBaW5VMWdteFNvZldWQkhlTHdrdVgyQlgzb1IzcW9uZlRtSGZXaXBkcnd4MFHSAWZBVV95cUxNMVltbFQybjRZSU5tN2w1X2ZOeWFnZ3gyVVFrTkJZTUNiU2NIZjQzc0JOYm40VlNibDVjYXZhTVNZRlgtMU1kWG05WUMzWVR2VXdoRk51QS1nc1JNR19MX3BEV0V5cGc?oc=5 |  |
| icfr | fntimes.com | 신외감법 시행 4년차…감사인 선임제도 위반 기업 전년비 177%↑ - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE1scHBINWVyT3R0NmVEdzNYeVAyLW9qaEJic2JFSjlJc1ZHTHdydzlYOHJQRXh3X3Rqa1RqcVlVM0tYREQ5UjBhMUNVbFAzQ3JyTU1obGlkeVRSM0tzV0NSMkcySy1vZlM4TWwyQUplTWNOcWo2aWg0NC1DcVE?oc=5 |  |
| icfr | fntimes.com | 금융당국 '회계개혁 평가·개선 추진단' 구성…"외감법 개선안 연내 도출" - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTFBGUXkzSDVpRXVnTXJFYk9nNmtHc0g5d2N1THZHNlJfYUpzTk1iLWlOR2ZQUWRjOW9GMFNnMXpZdVZuLTREd3htelFCd0JhZ0FOZjdwNE5fS1RBaktzcEJWZS0waUIzS0U0MUp0ZTk0VGg5OGRQaGQxbktwcTE?oc=5 |  |
| icfr | 파이낸셜뉴스 | [인터뷰] 채이배 의원 "외감법 개정의 주역이 회계개혁 완수해야" - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE9wdUF6OXdLMktRWk9RTlBNaEIybnUzb1NaYmgzTkZ6Q3VLcndXNmRCQlhzeFhyTWFBZnU5WXVIVl9aQWplZFdnT3ZReGkzaDJDMTNVUkJhTXhndw?oc=5 |  |
| icfr | 매일경제 | ‘新외감법’으로 상장사 회계법인 교체 쓰나미-삼성전자 감사인 누가?…빅4 판도(삼일·삼정·한영·안진) ‘흔들’ - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFA5cno2VzNKMGd0UlJ4UjI1Q3hSamxObEItQWNqYThZcElJYm4tR25UZGVOYkhVNUhYcXBMNlpGV1hLQ0hOQUZnck1jdFBHWXlLcXk4Vw?oc=5 |  |
| icfr | mdtoday.co.kr | 새 외감법 시행으로 상장폐지사유 발생 기업 증가 - 메디컬투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Ial8wQ3JZWnhiVWprVkhOMV9JUTNyZXk5Q01CMWFsbXBReURBN1pJd2xsX0VhY2JmMEN2QzFVZlJIc040bTZkLTEtVzJ6UzYtdWFuTlhsOHlHUlR1Y2l5R1QwdGh5bURtLU5MdQ?oc=5 |  |
| icfr | etoday.co.kr | 28개사 ‘내부회계관리’ 비적정…“내년엔 더 문제” - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBMOW1idWYtTDJmTzJCazdzXzF6dVRNbzRsYklQaHFSRkc1Zm1MVFRiX0hwZ1ltNHVJTFM4Y0JZYTh1OHc4Zmp5MnkwR2tSYUdYMmo2SA?oc=5 |  |
| icfr | investchosun.com | 외감법 개정에 연봉 공개하라는데…'발끈'하는 회계법인 임원들 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPR09HalljVnVnT25LS1EyYWQ4b3R5emJ0aUoyUnlTNUFISUNKWlVkc2x6ckl0MkFTbmNFSTJ2Zk5hQkhub0tsNFh6SW5ERGNDb290dEVNdVJUdFI2UWdublRUd0x4a294eFVjeHZReGJZdXRndFh4NFNRajR5RTdmdnVuSQ?oc=5 |  |
| icfr | ajunews.com | [기업쇄신]최종만 부회장 “신외감법으로 회계부정 어려울 것 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE04aDRvZjFQWkc5Tl94eFpxYmRaWFczbG5VdHBGREhIN0JaSy1MRnBqZ3hTdlpodmItZHhrR2lsRmpWRTdWdTZkQ0FYUFZkcndwNDF3QnRPbUY3d9IBWEFVX3lxTE8zdlk3LWJBOFZWZzVRbmtsWjhUNU1Sci0wazNJRVZtNDA4VXEySXBzWXhPcWVibmhGb1FDc2hBQjFpSm5PTU5BR2o2VlAzU1F4c1Y5YWtZYUQ?oc=5 |  |
| icfr | fntimes.com | 삼성 등 금융그룹, 내부통제 구축·통합 공시 도입…감독 모범규준 5월 시행 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE5GRTk0ekFOakRta0tINzdwNTFSQU1yb3hzNkRKbHN4dkxVSkwwWXRHa3l6UVBSdFdBV2JxT2JGV2tlbzQ2RU1nUGRIdDVYVTNPWmh6eFJZT2ZaUEJVWGduZXdOOXhiOFFCaWJhQmktelFFcjJ0U3FJS2lpQ2Q?oc=5 |  |
| icfr | itdaily.kr | 더존비즈온, 내부회계관리제도 시스템 ‘DICS’ 출시 - 아이티데일리 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE1CODVGNXBKQjRGMjhVY1pUU3JiQXIwU25Ga2NkeU9IR0xaVzlwYXVxdkZSeFVWWG00WXprcHlIRlM4R0ljbFhvWmFMeGRPTlRnbm1uT19JWHdrS1FzdFhTbTJjZEU2QQ?oc=5 |  |
| esg | PwC | 지속가능성(ESG) 공시 제도화 확정 - PwC | https://news.google.com/rss/articles/CBMiqgFBVV95cUxQZFhyeXl2dTMtUEhMSDJRNHlmWGhZVFNuVGt2SzBTYnRzNTJhQ21NVlAzRHk3Ym9ESl9MbWZibnh4aG15V1lnLUdId0ZBY2RqR2VZd25QbjNhSlB5M19wQk5JcXdGVEdpRkFSYjZvRDFRSzRlNVNjSWtQQkV5UUlfSWJoVGFlVTh0MUsxYVZoQmp4MWhDTWxuX0c0V1EyV3B5SHBjX0dZRGNWZw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 미뤄졌던 ESG 공시 의무화, 2028년부터 단계적 시행 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1BdXB6anZGSm9NNDRObEsyRjJJbGJlOUxnWk8yOFVUVXRsLTAxU0FMUDMwMXo1TXZzakNuanlEeHBaWnpFLXRWR3lXZ0ZJemhIcEo1MDVDX3JONFNvN20w?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 또 연기…국회 일정에 당정 협의 보류 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE10b2lHcFJxSk1ZN0ZNMUZFLUxzajM4XzktSUZzU1NaQ1B2WDNGX194UF9EUnVOZTJPcjBjTC1FbDI2R0xGSWFQTUc5d01xZ2NVRWZQVEwzcXlQQXM0aFFUYTJmS09iSGZjX2c?oc=5 |  |
| esg | ESG경제 | 정부·여당 ESG 공시 입법안 나왔다…제3자 인증 의무화 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE44WUtnTkREZjU4RzdtSFZIcG1PcUo2czNDX0RKdWFITEVsZXppZDk1QU5aS0JMdHRfTVFXOGR3WjVNc3R4eVNKZU9GeXVuNVplZkFIdjhwRmhTcGVxazZxeTNDSzRZbjQ4MUZmOQ?oc=5 |  |
| esg | KPMG | 지속가능성 의무공시 시대, 기업의 공시는 어떻게 달라지는가? - kpmg.com | https://news.google.com/rss/articles/CBMibkFVX3lxTE1qWkg4MnRXWGhoQ0RHdFdwMlJOUTg4bm1FSWtobWw4X1JNdE0tTUlndWJ6QmktSHFidGgxVUFxQVBQeUhNbE9VTFdvcTV1OXVWYTdObFhLdElZYTg0NkQ0MUwwN0ZabGlVU3hMeWFR?oc=5 |  |
| esg | lawtimes.co.kr | 금융위, 지속가능성(ESG) 공시 로드맵을 통한 제도화 방안 확정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9HODdkYURIX08xRXZZWV80VG1LOExsYUlhYnhpbUlFWlJ6enFCM3ExRUdkekhEY180Sk9OS3lqenJhQmZ0WHRuVENaVWEyWTZQQ1lUTTkyUFgyT2pxdC01ek1JRXpOWm1hZXhPNTBn0gFyQVVfeXFMUFdFT2FsVlNLc1UyZHRRQUdzOGgzN2FXSWs4dnpXdncxVlMwbUlvRThTNi1OZldobktzSkVvS01PUk1IRHNHWVFXdXh2WXVHZHBMaUlRb1RkeGFBbjJnOVFhZk5pNmloSXp4OFBIdlZpTFV3?oc=5 |  |
| esg | samsungsds.com | 2026년 ESG 공시 의무화 동향과 시사점 고찰 \| 인사이트리포트 \| 삼성SDS - Samsung SDS | https://news.google.com/rss/articles/CBMiigFBVV95cUxPUUJ2WkFSOUN6N25YS1RjUTRlWS1EeWx6MUdhSVlVdjdMeWV2NHNyRTFwTVpuWDRvUElPVm43ZXJXQ3pLQ0M4NFlLdTJyZURiOTYwb3VXTHRBUnJQMFFTU3ZMYjRUcUF2OXZsWHlrYWhWSmJIWHV1WWJpOGFoTGc0VWNmdnl4NnBXYkE?oc=5 |  |
| esg | lawtimes.co.kr | 지속가능성(ESG) 공시 제도화 방안 확정에 따른 기업의 대응 전략 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFB2aGRwZ0x1V05meG5NY3I0ZFUtSmQ5bkZQSFN2c19wbzAxNjVZVzRNRElMSDdhWjJPeXdPRUd5Q2RBcWhwVWtQbkxka3FjQW1NOE9IR1dFeGtta3N3YVdOSDZzcTB3NFZjbVd3NHdn0gFyQVVfeXFMT1hzSVFtUURPX2hWY1VYeXYxS1I5OHUxQzE4enl0eFhLOGlFek5tdGxIUWRMNkpyYUdISm5mbmRXQ0V4WXJmT2xmR1J5eno3YW9pamo4MnpoVlkwZmVtLXh6WFRGRjJkd29iRVdJNzAyckRR?oc=5 |  |
| esg | 임팩트온 | 한정애 의원, ESG 공시 의무화 법안 발의…사업보고서 공시·제3자 인증 의무화 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBvTG5aUFpieFNTQTRBMzNjcWk3X0tjQWlmYWdtT3A3SkhwcUhNZzdqLU5LLXBTeVllZk1IMkNEMGNyanRQNFh6cDlRZmNBZG9GX3RTUk0xZWprZG9icUk2MjBzOWZTMDhQcnc?oc=5 |  |
| esg | joongang.co.kr | 2028년부터 자산 10조 상장사 ESG공시 의무화…재계선 “기업 부담 가중" - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE00a0pwNnpEYU9UbzdhYUVGWThwVlY3OUlmRzVLaFM0azBDVkpHMGtDMVpPODZuZGJIbTJ4ZEI0XzRiMnV3aXpLbmk0T0QtcU95UXUyVWln?oc=5 |  |
| esg | 임팩트온 | 이웅희 위원, "ESG 공시 로드맵, 당정청 조율 단계"...상반기 발표 목표 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1FSV9UekJiTzFXSUd6SWYxOWpyY3RIMkFSajZFVC1GYWJhRjYtd3JCTTBkbEpQMWJkcWNpRjN3LV9HSDBCWnFlUE1BbTJpQTdGZDBfV2pwZV85SWN2YXJNN3Q1WmhaODlYYUE?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 확정, 사업보고서 공시로 시작...2029년 3171개사 영향권 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9iV29YRzlVTjJNb1JmalR6LTZLOXJlajZQeDdUN016eU1SSGNFZm9pWWVLYVhZcEk4OC1WejFaODdFZzFxVlF4aXpwd3pONHVncXp1UlBBQnlZanV6S3NJR19VQk5RQjZkbHc?oc=5 |  |
| esg | electimes.com | ESG 공시 로드맵 확정…10조 이상 코스피 상장사부터 의무화 - 전기신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5XUnhUekpXVlVFZEFuR0ZtdldTYlhvX1A4Yk84UVZqc0xCLTVYQVlTT2wwLWZRUkNGb0FpWTZaeEJzUFNXWVpwYlFJQUhvTmR3aEtOS0FKeFVvQzBiVGJObkF4X3phc1VScmJMQdIBcEFVX3lxTE5HcHpjSzJTMnQyakNLT190LUVLX3ZGNXM0LWJKVzA1cXlHcjhVc1dWY1V4OGFrcG42REdfMWJRVmlXVUcwZ2JYTXE5ZE1BamduRllrbGZReTBqbjRUeWVQZUl2cEdfZ09CRVFRemlvS3Q?oc=5 |  |
| esg | 한국경제 | 자산 10조 넘으면 ESG 공시 의무화…상장사 부담 더 커졌다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBwMjd4R2ZGNDZMejN3dFVaVy0td3k4LVRyMVBjZGw4RV9Bd1pGNWprbk1XVERmUnlYc2toaEZtUVNVRXg2T1BuQVFqZFpGdXRNWWgzQmJ4QnFEQQ?oc=5 |  |
| esg | joongang.co.kr | [사설] ESG 공시 의무화…기업에 부담 떠안겨선 안 된다 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1hOUU4ajk1NHRSRnpIR2FqQ3FvWjNqOEJFc2kzZW40bjljbzVTdGg5d29zNkpQcTQtSWRMVkhsXzc0V1RWc1VsRWllN000NmtwS0NHT1Vn?oc=5 |  |
| esg | 임팩트온 | ISSB, 자연공시 의무화 대신 '권고' 택했다...10월 초안 공개 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE94NlVxeGhCUm9GM21Gc1Jibm1HWlN0dHVMb2ROYlJHSS1KbHFzNEtmT2JYc1lxS0ZGV3hFblc3cUFZUTBwZG5mMGRNY3YwYTJjMXVYa3ltbkxnSzR2XzNuMkJGcjJ6cUVVNkE?oc=5 |  |
| esg | 한국경제 | ESG 공시 의무화 시대, '데이터'가 수익률 가른다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1ETFBnRTJ0eEttX3pfeU9UeE9CSHl0UnQzX3lhenlxVWllRGVQUnV4RDZLZ3BZTzg2WlNTLXNUSHJoWTl1eUl1NjBYd2pPVnc3SzhuTXlNaGZUdw?oc=5 |  |
| esg | 임팩트온 | KSSB ‘2030년 병목’ 우려…“인증 앞당기고 스코프3 유예 분산해야” - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9hN1YtS0x6aXE5Y0xKZDRWM3AwTmpISnhXQWExOG5nTGdDbXhjT3pIRnduUTB0cl9wd1gxNzhmWFF6cDJ1VzNyWm9oLW52NG9Gbk12SjQ1Wnd2LVlRcE1ncEY1RTAwZFpuaFE?oc=5 |  |
| esg | ccej.or.kr | [공동기자회견] 금융위원회는 반쪽짜리 ESG 공시 로드맵을 즉각 폐기하고 국제 기준에 부합하는 법정 공시 체계로 전환하라 - 경제정의실천시민연합 | https://news.google.com/rss/articles/CBMiR0FVX3lxTE1LQk5PUE9HQUtOM3pKNFFYRlY2OHdpSWt3LUpCajlNdl9xY2ZWdDVBUENEaEdOSmV2eV9FS1BWbFNlVUp4T2xr?oc=5 |  |
| esg | ESG경제 | ESG 공시 로드맵, 첫술에 배부를 순 없다 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBPX2hhTW1EMXNjREQ0VUNMX1JwMmNuWERxcm5QQ25RMkNvM0VaTXR6aGwwVmtvcXF1YnY3aWYtUGtsNW1ibFJ3QUtETlVEZ3AxU3lwU0tIam1XaHdvd3pTcXVBQ1BOYUktaWs4VA?oc=5 |  |
| esg | edata.ekn.kr | 2028년 ESG 공시 의무화…10조 이상 기업부터 적용 - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9JT2doTTBTd2habVdUZVAwSWx6bWZnS0txQnF3SzF2U0ViU3d6TFMzOHBWa2FzMVBoUDY2cF9BRk1RQnZPekpZN2ZDMjdMYnNxcFg0ZjhFVElIY1FtbGc?oc=5 |  |
| esg | ESG경제 | ESG공시 로드맵 확정 막판 진통...발표 5월 초로 연기 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Sd0U3WnpadDd3RUJXbGhrb001NW03SWZPYXI5SUlrX3VtVjBucGJDN1lYUU4taEpNSFZEVjVLaDJwRzNOcUwzSTBsV3JzVWoyZ01BeUp4ajhGbmxJVE9kOVB0NmpIa3RkZE1SQw?oc=5 |  |
| esg | yna.co.kr | 이억원 "연결자산 10조 이상 코스피 상장사부터 ESG 공시의무화" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBoQnh0am0tSlNDaGp3WlZvdHV6LUYyOWZYOXVkcEN4clo0S2dCYUJ4bmxROWJCZU1Sc2NQa2Jtd0hic0txM1NRaHo0dXlOSmxvWU9hWF9pR2VTZWPSAWBBVV95cUxQeGtfQmVIWGQ3ZVlhV2VRM19SbVRMWlUyWHBYMnFVLWlfbTdlaEE0VHpCQlR4dFI4VkxPV3BCNkNWWHlkeWgyTjdDQmtjclBfMWRDbmJETHQ0Q25YbkRJWks?oc=5 |  |
| esg | 이데일리 | ESG 공시 의무화, 10조 이상 상장사로 확대…제도 안착 시험대 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9fZ280ZEZXcEFOWWxXV3Z5X2JXcGczQTRPcUNvTXVDdW5hQmlhZEVLTVhJZ0VRYnpJTHQ3cHdlMjg5QmlYZnBWN1BDU2hWZDlRMW5ub1lpMmk4QVFoODZpcndnVE1PcHU5Qmhsbmw1eU5iWHM?oc=5 |  |
| esg | hydrogennews.co.kr | ESG 공시 의무화 앞두고 '양극화'…중소 제조기업 지원 관건 - 수소신문 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5kdXpRWlJQTVRseXpxamJseDlTZ0NHOFNmRm0tYjFnMVhVcVc5RXR4SFRMUHVZZ3dLajYyX0pQMHBCWFlkS1FITkFHWmlxZlZ1eEljVWQza2Z0QjU0V2s2NXIxSF85RWtOSEdOMW9SU3XSAXRBVV95cUxPQi1BNnFqNThPQXhiQnp1SVlNTWJuYkhDMnBjTlJGYXJVX195V2hkbkpQSFpsQ1hLQlBsUTlRZHVJeE5jNElZY3NUTzhNT0pLeXl5d0F5R09rcG1INE56dE8xbnk0aXZqZFRnYkRBLXlSdjhmSQ?oc=5 |  |
| esg | busan.com | 코스피 10조 이상 상장사, 내후년부터 ESG 공시 의무화 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1SUzNES21YX3JvS0hjM2RrSDRLMWY3T0VWOVBVV2k0UGZiM1NhalJ5MVltcHBPYmNqYlhPZzBuTDBPdDhBVmZOalo2cm5VVWV4SG5za3pieXg0c0J5OTRyMWp6NS1vOW0tS3V5NWM2ckNBeDhu?oc=5 |  |
| esg | 한국경제 | ESG 의무공시 본격화, 기업 밸류업 골든타임 왔다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBMMkdOYi1ka3NqWVdLWHZPalRkcWplcUhuOWw2ODJwSTF3SUtUd3AwTlhhc2ZQZElaczlkdjRwSnotLVFyLWtHaDRIdG9RcW12VDB0UlRNNFk5QQ?oc=5 |  |
| esg | ESG경제 | [해외브리핑] 싱가포르, ESG 공시기준 초안 공개...스코프1·2 먼저 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFB2d2RieWdDdXRHVU1aY2VlSkVIX1hQS2gtencwUkFZWVJwY094Yk0tcFlTZjliWVZ5YUhodU1McW5veTBNN0JRNTgtcDVqMG0tdjI2d0FzdGtUa1ZHTFNJeGt4eVhkaWdRQUV3cA?oc=5 |  |
| esg | m.ekn.kr | ESG 공시 의무화 충돌…“글로벌 기준에 맞춰” vs “기업 부담 적게” - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9EWXdPc0xMbjZHaDlIS3JCaHlveDRwUXV4d0Qzenpud0gzdjRabWQzQW5zMmxyTVJzZmVqUTZYazRfb3h1dlcyaDJTNHJydGpNYnZsY3ZBQnhtVkk?oc=5 |  |
| esg | etnews.com | '자산 10조' ESG 공시 의무화…상장사 부담 커진다 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTFAxclQ0TTYtZDdKc1VBMVhrVlhhZ0oycmdLU21rTHUwWk1UNTV0aUZzREZQa1FscWRVQU4yc0dFajJ4QVFpV1ZEUldBeW5YZw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 2028년부터 본격화되는 지속가능성 공시제도, 지금 무엇을 준비할 것인가 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFBjZ0hCNjdsZ18ySnhycVRpbW5jZk1CVkZrZzVVMnQwdUtNRW1PTjZEMjZDSGZCbXJEQTh6cWhfUmkyNWI5cHFNejczel9GVFpaMkhQWm5sN2l1RnRhemdR?oc=5 |  |
| esg | ESG경제 | 이억원 금융위원장, "ESG공시 일본보다 적극적인 안으로 확정" - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE83TWVDTHh5Y091YkphbVBfemk1R01QbXE2RXh3dWowb3JvTDBZdnhJVTZWZnZFWC1Ld2tXcUFnc2o1b0pXQmlFN2lNZlJGRS1LTUpfdW9kN1dvVVd2OHI0bnFNaU1GUTZINHdYVw?oc=5 |  |
| esg | 임팩트온 | 【단독】청와대, 국민연금 CIO 긴급면담…ESG 공시로드맵 전면 수정하나 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5EZEpERUZyWFJJZUd1dDY4blhENWMwajk3SU9kcGVzeDlsUzRLOG5PVkdRUTJEVnZITHNZcXZtNm1RN0l2aXpuZHQ5a25BRkExOVhMODV6czRtNjJDb2htbFJHQ3lrb214Umc?oc=5 |  |
| esg | ESG경제 | [ESG 신간] 'KSSB 법정공시 전환 2026' 실전 가이드북 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBrUzRGU3pWdmpXamtLdlFab3psaXNSNWQ4UzVhTm12SDlsNkt1U2xxVFY0VFVGY2JScGxPX1o3cGRaY2JqSlJWT2QxRURKSGItTWVyLW4zY2h6bTNRYy1EOS1YUE9wUWJxamd5ZA?oc=5 |  |
| esg | lawtimes.co.kr | 금융위원회, 지속가능성 공시 로드맵 발표: ESG 공시 제도화의 본격 개막과 시사점 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVEVSX2pWYkx2QUFiakxBejZKeEE4R2NSUTdZTklmaDdSSzBldDd2ampaUnBadjlfWEgtU3FPcHBKNGc1SEM3b2tROFU4NWNZUzVpXzRvNEY1V1oyaHNfZnNIQy1IZjVoZHpHc3l30gFyQVVfeXFMTS1NcDE3Sm5xZVFlbjJ2ajJqVGNpWmRUVFM2X0tjM0tIdE9NSHp2NmtyNEcwc1JPU1o4MXdEVXJVWnJfdmJLN090T1JRU3JEai1aejhxMVhxQXpGdVJvY0xGSTA1NlJIcElPTUoyVlZnUFpR?oc=5 |  |
| esg | energydaily.co.kr | ESG 공시 '법정 의무화' 추진… 지속가능보고서 제출·검증 의무 강화 - 에너지데일리 | https://news.google.com/rss/articles/CBMickFVX3lxTE41X1hTNERSeFU0a3VfQ3duWjBQVTROSGxxcVFYem9MbVVnaTRfb3JtNGpNSmR2dk1RTmdOd0FPZGJkX2lPaWRnS203R2lYVUw4ZmFPc3JRVEtJUXk1RHVSNGI2YTRnZ3dNc0F3QUoyaW5NQQ?oc=5 |  |
| esg | greened.kr | ESG 공시 2028년 의무화…건설사 4곳 첫 대상 예상 - 녹색경제신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1nVjVuUEFfNndhRDNqdndTXy1VWHVwc05Xbk1zVFpCaHo4SjItamNJeWlpZE5faTVwOWlSb09iV2ROYVFHMHV4U3JzVlAwVDNiT0dVcWUwMkFVMldHY0dRQm92Y1V5ZWZn?oc=5 |  |
| esg | 한국경제 | ESG 공시 로드맵 확정…10조 이상 기업부터 첫 적용 - 한경매거진 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBNSi1jOHJWMGZBWlJGbFEtODYxLUptaVliMWI1THFGNjhEU2NEYWpta0FtRlFieFN4MkpjcWp2RHFYcmcxQks0VUN2TWxpdFp0eHJ1cXdkS2FRaFBFZTU4UFBfWG5aR1BLSGRlZg?oc=5 |  |
| esg | 임팩트온 | 스코프3 추정치 줄인다…에코바디스, 공급업체 실데이터 연동 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE80VVdfcHFzTXVLN1JTb0pZNk44cXQybm1wZ1UyeEluSEx3TzBabG0zUmhfTFd3T2hNQlJoS05PZXFBb3Q0UzV0Vl94Q1VkTjhFbEh6TVcxTE5WbkRTRldMM0VLcEhtWUdJZmc?oc=5 |  |
| esg | socialimpactnews.net | 경제·환경 단체, ESG 공시 로드맵 '실효성 논란’ 제기…"국제 표준 준수해야” - 소셜임팩트뉴스 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5MWWUxdDB2Zm1PSWJWYUJ5aWZnc1pYWE1iVUJ5ekppZ1NrNUJBT3p2bzFFYUF1X0RCMl9hQ3JXSE5sT0V0alA3TnhTa1F2MVRFWldOckNVbzcyRWZYY1phcmthR3ZKeEN2ZmJraGI3eUU5bk0?oc=5 |  |
| esg | ESG경제 | [단독] ESG 공시 2028년 법정공시·2029년 검인증 의무화 법안 발의 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5IMl8tNnVMY0FDVnRMSDRSYkEwX29od3lMeXg5Q0tVX0pVbEx0VW42Z0d4TUF5elRZaG12UC1qTUlqeXB0QmFHTEs4LXpnNjluMUNPcnRERDYyQ1l5UjNLZG1DM05aTk84OC1ocQ?oc=5 |  |
| esg | ESG경제 | 국회 정무위서 지속가능성 공시 로드맵 후퇴 지적 나와 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1GcHI4QTVOSEY0VUcxaXJEZzNSWW1wU2VRaEZYNXpwMkZ5Zk41aGpVWm1nSmJQLWdtRDU5dlpaZkwtTG9xNEdjaV80azh6Y09NOGZTbEp2UkRqZ2VLaUk5VzNRSkU2ZlA4c3pXOQ?oc=5 |  |
| esg | ESG경제 | 금융위, 지속가능성 공시 로드맵 이달 발표 목표 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBIM3YtSXZjVkl3M0Rya2hPZWNjUlNTUGFDR0FXbTlfOG9aVkljRE1fUzJtMUxGb0c0UW1wUFpkbDJGME43MTQyU1V2Q2hpcXRRMUd6ZDUwb3doM0FxdzRPaGlUYlcwajhOZktSSg?oc=5 |  |
| esg | biz.newdaily.co.kr | 'ESG 공시' 2028년부터 의무화 … 10조 이상 코스피 상장사부터 즉시 법정공시 - 뉴데일리 경제 | https://news.google.com/rss/articles/CBMie0FVX3lxTFBELUcwTnlJR2FLSEEzMURnNm1KQVVUNER1QjlWMG5oWURwaEVvTGw3UEJaU0dXMzN2UzNJSWxuM0h4ZmZVQnZibXZvOTRVTEpwencwSFhPQ201S21WYmJidTlLQmZDUWlxby04bkZrTzhnQ3h4dnh0WFVFUdIBgAFBVV95cUxQZndDcUlqNzdqaHo5N2otUUxDTV9yNTFfNVZVUG5wTzFnY0lweUZoUWIwYmtySVE4SkVUd0p6RjhtQU1xZzVqMUE3VzdJeWNmejJaSnlUUkxWRUxJQVFmNHBxVHdDV2Vkckx1MlRld25NMVl0eXNhTFVhdy00Wnpabg?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] ESG 경영의 주객전도, 보고서가 아닌 운영체계가 필요하다 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9tWktmcTYyVFQ0LXlXN01SNUFBUFB1S1MtY0NVaXVNMUpxd0d6aGFvd0EycU95Z0JzQW93Ul9OQllDRFBTcDFsUjdYZzhfLUVreE92LWFwSmtwd2tpaHJB?oc=5 |  |
| esg | peoplepower21.org | [기자회견] 반쪽짜리 ESG 공시 로드맵 즉각 폐기하고 법정 공시 체계로 전환하라 - 참여연대 | https://news.google.com/rss/articles/CBMiU0FVX3lxTE9ZcW5FS2FNNVFac3l4ajRCb2EyLW9tLUhEY2Q5cUp4TzBZN1ZRTk5LTDhYTGNGWUhlODFETXlDUktGeTBDQlg5bHpXSkFsTUVIRGNN?oc=5 |  |
| esg | greenpostkorea.co.kr | 4대 금융지주 ‘2025 ESG보고서’ … KSSB 도입 등 "업계 최초" 경쟁 치열 - 그린포스트코리아 | https://news.google.com/rss/articles/CBMidkFVX3lxTFBYTkk4Si1fYThuZk9xdnBYeEE1MG1TTVhQS1RSdTR0Rk9SdVhGYlZvT3E2R2ZXSjlreDR2RTVNZkpvV1BZRGZlMDJIX293RElqM1lieUZrYVZjRER3SWctai0wT19uQTVoTFd5a2NDYzI3aTBmanfSAXpBVV95cUxNZE9FRGVwd1pjMENfc1FlbXZSdVB1aHF5TmppaUpzOXdlVjZkNG9ZVDJfVDczSGhrV1NUMmREM3RYT0VCZGpvMkhzcXNOSnJPWVJ5T1ZqMDRJeTdHa1BjYWxjQ2MteWZ3ekJRX2tzS3ZRYURHUS1zb1lXUQ?oc=5 |  |
| esg | ESG경제 | [단독] 민주당, 금융위에 ESG공시 로드맵 강화 요구...“법정공시·대상확대 해야” - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5rZXVmOFVQTFhmcThaV25oRm55UGxUalllN1gzenVUVnh1NjJpTlljZ3FYZ2h4MWpGd0dsM1dyRXpudUdnWTJuX0VoU3lfODdwN2V2NjQ3OF8xa1lFWlRYQ2d0UkhMMVliWE9peQ?oc=5 |  |
| esg | 한국경제 | "ESG 공시 의무화 대응, DX·AX 기반 공급망 관리가 생존 열쇠 - 한경매거진 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5MS2VReV9GWXFmVy1nc0RaSE12R3BUR05heUZUVzlxMmlkX0dIZW9qVER6ZGJNNDRPdVFWSGxxaG81N19CQjV3TnBxU21yd3NpVFVzd2ZRQkdnbnhTSnZCRU44ZXJidTJrUDllNQ?oc=5 |  |
| esg | 임팩트온 | 【클릭ESG】 “3월엔 추정치, 6월엔 정정?”…ESG 공시에 IR 부서가 난색 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9oay01YjlVajVfZ3NoS0V6OHJTbVZaZHJIaTlqQlZzZkhNeWRaeEpQU0tET1l4VVNDdlE1Zm1QM2k4NjdvcGtjbFFtRndwUUtyaFdVdzU4MXlOY2tqMmtkeE1WelRiNVBYTlE?oc=5 |  |
| esg | newstree.kr | 'ESG 공시' 2028년 전격 도입...'자산 10조 이상 상장사' 의무화 - 뉴스;트리 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE54SllKYmtLZ0JmSEMydXBsTmNZVExUSm9wU0JpeUl6bnNCZXg5S1JQdWduMTJ0WjhRbHBxOV9HYVhQbDZRX1dfZTF5YjVESkhaOGR3LVdwaE11ZjlL?oc=5 |  |
| esg | hellot.net | ESG 공시 3년 유예에 안심? “지금이 공급망 데이터 준비 골든타임” - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE5iaGx6SGNQX1VPUDZ1cEJqcmg2T3FjM2JoRnV0d2hHWVRuYm8xaEhDd0FnVTItSHphSzVsWmpxd3djTVN5dWtGS0RtajZhTU9IT0ZySFFSbDh2R3pPLVFv?oc=5 |  |
| esg | seconomy.kr | ESG 공시 2028년 의무화···자산 10조 기업부터 ‘탄소 성적표’ 공개 - 공유경제신문 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9qMnQ5d3NHZXBuaEV3TV9nbUVLaW4zQ0VvN2owejZfcW1ZVHM5WmRVSVlJaV9XcEJFQzBXSE1TTmRjQzA0S1o3bDRkaUQzWnIwcTBXbFhMUTdCRG9lLVhfbG5tb3FqY3RmMUE?oc=5 |  |
| esg | newsfc.co.kr | '자산 10조' 코스피 상장사부터 ESG공시 의무화 - 금융소비자뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5renNiRTJnemsyc0NGTFdta0M4N1NiY0ZfZDcwbHY1dzJYSXRjaHRxMkpOZXVtT24wdXRYQ0NpVWxLTmdoSllyVFE0REc4cnNqQ0Z5RG5xUnZGMktCUk5McFVkd2hiRnBJekE?oc=5 |  |
| esg | hankookilbo.com | 당정 "2028년 '10조 이상' 코스피 상장사부터 ESG 공시 의무화" - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE4yWXJVNm9pOHdLemdOMlZvX0VpRmJUUVREaXhUR1RNamVHRHY5YS1HRGtkT25yQWprbk5EUVZJdVFHcDdYRnk1M2hEUkIyemtPc2cxR2hJTDdZWld4YXpKdFE5RTRQLXdLWC1EMkZn?oc=5 |  |
| esg | dailyenews.co.kr | 2028년부터 연결자산 10조원 이상 코스피 상장사 ‘ESG 공시’ 의무화 - 데일리e뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5hMk8zYmhVcnF2ZkJsNjF3NDNJbkc1emcydW81Z0FyNGN5RmROVkgxanVqTjVuQ1l5WDNxTHNQRDBoYUlTbEJLWFVJcDBUXzFRYmtXeU40RndrZ3ZnaGtHUV9IU2hXLWJPMTVRemk0OA?oc=5 |  |
| esg | 임팩트온 | 일본, ISSB 개정 반영해 공시 기준 수정…스코프3 금융배출 완화 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5aN0pJdnhuTXBDSWxScHBxQnhlN0ozcC1YRmlqbGVQOWFyVFItTVR5bW1sN1lqSWQwTDF4OTctVUVJUEhXZ3hkZUtUOHJ3alN5eFB2MFNYNEprdUM2SkJiNjhPLUszU0RnUmc?oc=5 |  |
| esg | ddaily.co.kr | ESG 공시 2028년부터 의무화…자산 10조 이상 코스피 상장사부터 적용 - 디지털데일리 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1YUXNzRnlKOTl2ZEl1M2ZZaUE3UzFEUDdzM1hpTS0wOVZmZU04OGc1LTFLRkFyTHI3VVlVa2VHVm1CMnByMHF1d3htY3lmZXhsN0k5M01aRWVmQ1hDWEsxVzJlU3U?oc=5 |  |
| esg | news.mtn.co.kr | ESG 공시 의무화 본궤도…기후·거버넌스 대응 주목 - MTN 머니투데이방송 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1ZYjdkVUM3UXFLc1I4MndSOGxjVlBTLVdzQUUtcEdaaU9JSUU3ZVNIY1RuSHRlX0JCMGZYa2NLQUNISG02UmlCWEYxRnBZblB2ZnJVZHhpcHJZejlDcl9TM2Z1QW0?oc=5 |  |
| esg | cenews.kr | 롯데건설, 글로벌 ESG 공시 기준 담은 지속가능경영보고서 발간 - 건설이코노미뉴스 | https://news.google.com/rss/articles/CBMiZkFVX3lxTFA2MHZhNXlOZncwT2hiUEYzeHUyeUhsci1lQTlLTmxHRzliR21Hc284ck8yaVgxSmJQT2ttRnZncGRJc3pOM0FwQWlpTUhGOXNXeU5OWVNQM2tFempCS25rQ1JINEhrZw?oc=5 |  |
| esg | lawtimes.co.kr | ESG 공시 제도화 관련 이슈리포트 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5EMkpMWHJyY2VNTVVVNmtTY3kwZWZYWVZiVUJJckppUG1jVXVKNTgtVVNNUUR3ZjhRM1ZET1lVQjhsRVZsRUhiSUdkSTg4Zk1zbURTVWRoYXNrc0hzMjFmNFI0RDhqSDlZNWU5NGFR0gFyQVVfeXFMTjVFZ25veU9tNzdSeXRNRmFEc0t5MlY0ZVBOaV9mUTctZW1JeG5DNnA4amE4TmZRVEFxa2FfN1RDNkN2ZmkzVXNpeWk4V21FOXdYaURLWmc5eTZ2SE9nV3dScVFzM3JmTVNsUWlvSjZkZTNn?oc=5 |  |
| esg | 임팩트온 | 【칼럼】기후 공시 의무화, 그 다음은? TISFD로 보는 사회 공시의 미래 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9zZ3BvOTJGbXQ1YVZSZF96elB5RUV0NGVkYzdNS25reW9teVhZbnk1dzE1RlFKdGdRQm9VSWxiTGNqSmw5Z3NBZzJlWjlrcEhVTDU3SVF3cFdveF9ZbGpFWWJxV25xSkZCeGc?oc=5 |  |
| esg | energyprosumer.info | ESG 공시 의무화 대응 전문인력 양성과정 확대 편성 - 에너지프로슈머 | https://news.google.com/rss/articles/CBMiTEFVX3lxTE96QmpoQXJwVXRPcnlwN2VrRFZZZHpzSVZ1RzZiV2haajRTRmxDZklkRGVkVFhmRWszWmM0eE1JLUR1T1JqOTlVSHc3dmM?oc=5 |  |
| esg | 임팩트온 | 【기획】국내 대기업 99개사 KSSB 전수 분석⑤ - 현대모비스 97점 1위…재무·경영 연계서 격차 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9rTS05cDJWUENMM20tVGJLcDd6Z21Wd3p6TTFFRGZ1YVdzRlh4and5andCSThBQy1wNHFRT3VpMDUzNDBPNUhYb21vb2xLMENKZXlsTWRUeG5sV3BfWXcycWtwNmJFdGtEN2c?oc=5 |  |
| esg | kbthink.com | "ESG 공시, 홍보가 아니라 책임"…2028년 의무화에 재계 '긴장' - KB Think | https://news.google.com/rss/articles/CBMickFVX3lxTE5abVIyYkJSajVjMEhXZ21uVFl3WThTNXlhVDlobDBIWVBZeDBiVzdDTWRzOU4xVFktVFdpWm9WVHJ2WXVZclRKUjNZX3B6NEgyUnhrR0VWZUdwTmZsSWVydEdxU0s5V0ZxNUZUR2ppdGMzQQ?oc=5 |  |
| esg | ESG경제 | ICGN, 한국 ESG공시 로드맵 환영…“다른 시장에 모범사례로 소개” - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBTLTY2U1hGTkZOWWYteWlnNWR0enZjQUY4YVdIb1hYNEZubmhNaGIyX2NUR2NPZUtsTjdCbVNzYmhmODdjUV9PWGpiQWxHVVNmOGJta0VSbzNmRHFxMV9HcXYxWUNjUzFXZlNtZg?oc=5 |  |
| esg | todayenergy.kr | 당정, ESG공시 법정 의무화...2028년부터 10조원 이상 코스피 상장사 대상 - 투데이에너지 | https://news.google.com/rss/articles/CBMibkFVX3lxTE95dVFuS3o4NUg1X2pQRGhTU0RyaVRCZXpkN0RldjJwb2hwOFhUVkU5TGFaQ0tGMVFCclVuaXFnVzN2UHBqenNoZlNFekhLYUw0dFltVm5wdWxMUklZWWpyOWtUZ3NSWTdDWUlkRUVn?oc=5 |  |
| esg | ESG경제 | 민병덕 의원 법정공시 직행' ESG공시 의무화 법안 발의…통과 가능성은? - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9aLWtTa1F3RjZ1UWphYWFycHlndlRVaUV6TEVjOEJhWl9NUGwyTTBHU2Z3QldleDVwT3c3aHUtV2JuV01ibndwZ21oRGdwODZySWc1Q1V2VzBoVGQwRjlTMUNZMmNEcHBaRG1nQg?oc=5 |  |
| esg | 한국경제 | ESG 공시 로드맵 초안 공개...쟁점과 과제 남겼다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5fUHhtNHpadHZiaHFKSWx1V2Rkd19hZzhkUkp1b1dIUGpMc1ZFWnZMMzhtcjg4cjhTeTNnNlpsYzhRZFNUMzlhN25mbURURVhjT2JvcVVqZUV0Zw?oc=5 |  |
| esg | busan.com | 금융위 ‘ESG 공시 로드맵’ 후퇴·실효성 논란…시민단체, 폐기 촉구 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTE5LNFdnakxYVG1Qc0tzeUFfdjk1T2Z4TWFoWS01V2FtUlVYX0Q2TkFhNUloVUt0M0RWcFlKZWpTOUpzamVtUDQyVGZORW9PLVFhZnVLQm5sWjh5WlJSOFA5Vk5vZ3A5azBOc2RRRFJ5bFZWdkxm?oc=5 |  |
| esg | netzeronews.kr | 닻 올린 'KSSB 법정공시 전환' 실전 나침반 "눈길" - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1XdmdXS2VwaGRQaGI0Zi16Zm40bkZYOHZYX1A0VDJmQkYxUEFhUVpkRHFocDdfaDAwTUNmd3AzWEFhMVEzdExpZzUxbVFjdlhNcmVwOXhjYUplUno0V2UwOWRqVUJBUWNNYlE?oc=5 |  |
| esg | netzeronews.kr | 한정애 의원, 'ESG 공시 의무화' 법안 발의 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE53MnVvandUR3lCRjExelB4MUhjVTBtRHU1eXlvVWcxTTFwQndfNzAwbHZXcUJscWN6QTY2VXEzbWpjQXlST3Q5ZkFNVlY1TjNHZEloQ0s0N1daOUtfVVRic1RYTG10ZjEwMFHSAW5BVV95cUxPTnl3czhTNWJlaWxSd0lYV1hJUW5CblZyV0ZfNDhNeGwxYkxGYTBPdnQxV2RUeFFMQ0V1dmgwN1hMOS0yVjh2MVZJMWEzRW0zVC1CZFNmUFlia19reFpQSm5lck5tS3RaM1ppaHU4Zw?oc=5 |  |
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

## collect:tax_subject (61건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | news.koreanbar.or.kr | [국회단상] 세법개정안과 ‘거주’의 정의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBYUmhtbTZ0UFVnckgyalZVakZIbTR6b0RoY0ZkckN0N2RvYzZYVDU4cUVpOGtKT1loUXB1aXhaSUFXMnZmeGw0YjQzbTJpR1NZUXRKVmlsQUl3N1dyemVwckk0eDdMQmV5ZmR6dDdTaw?oc=5 |  |
| tax | yna.co.kr | 野의원모임 "부동산 세법개정안 수정해야…총선 연계 안돼" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzdXhCa01adXlFOGFCRVBMUkJIZW9EU2I3M0JjXzRsZ19Ka0tyQzlhdXhSS0NVSWR2akJlbEFkdUR3V1d6bXhqSlUtN28yTmZ0ZEJpZFRXTzdueDDSAWBBVV95cUxOT3hOTTBjTDFveG83VGYtWFdUZHRXU2Yzbk5FT0tlbUxranYxQXZnOG9nWXQ4cFMxY2Q5Vmk3Sm93aV9HVnFUY0VHWUg2cEU0V0FYd2tsajhxNEFIc3VsaEY?oc=5 |  |
| tax | opengo.center | 2027 새해 이렇게 달라집니다 — 제도·세법개정 총정리 - 열린정책뉴스 | https://news.google.com/rss/articles/CBMia0FVX3lxTFBzSVB4MWpKVjQyLVRfbElFOVVPaVNiRjBvSVZXTnZ3XzdKRWxxZkZQUUowRnZWNENMN1d3dm5lN1J0TVhnbW5nWFBZdHNYVUpLQ2xKNVRLblBkdFZ5bmUteXptUk5ta1VtbWlN?oc=5 |  |
| tax | lawtimes.co.kr | 2026년 정부 세제개편안 – 가업승계 관련 개정사항 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBBNGJIZVlYa0tTNmc1NF9hYUZBVzVIcFRDc21aV0NUOTdtbmF1Ukw0VDQxNUY2T3k3b0ZQbTMwNGROTGpSTFdrTHZpT0JmTGR6NS1IQmQtYzF1cEpLLUdEY2h2WWFmdzk3UmJKX2930gFyQVVfeXFMTzNRUzY1VTZGZ091OHFLRzluTTJVQ2RLQmZENTVQNl9uZlJpdk5abXI0a2VmRlc1d05sUUduZ2d2akdfbTUwUUNCWW5hdGYwUnd6YmtGZGpVLXcwZGsydGhjMzlQdDlkS3pLT3kzeHhNZnhR?oc=5 |  |
| tax | daenews.co.kr | 정부 세법개정안, 세수 얼마나 바뀌나…국회서 여야·전문가 토론:동아경제신문 & daenews.co.kr - 동아경제 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE9FcWU2RXNFenNRUnYyVUVzdFVjZHdvWGJhbEw2c2VWc0NmaWh2RHV5T29iRUlyVGtseHMyRHkxRlN3RG84QlHSAWJBVV95cUxNc2phRE9Fem1ZUUdTTndwOTlpNlBXNGpwVW1MTEhDeFhiR1hpNWVFU3pkVzFaUEh2UTNSLVJxSjhXdHBHTXNGRGF4TkZTVnVSc2pGSVBSeG9ZeERnNnd5QlBSUQ?oc=5 |  |
| tax | 한국세정신문 | 한국조세법학회·국회입법조사처, 30일 '세법개정안 쟁점' 추계학술대회 - 한국세정신문 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9ick41SlRLc2VZTzd0ZE9aU2pHa2ZZeGpTQ3hpUWcwQ0doSE8zQWVveFhaWm9oX0hySHh2MnBNLUlpdHo5QXNqU2lPLVY2VEIzRlB1R3dfZDJkd3JjZWNr?oc=5 |  |
| tax | everynews.co.kr | 국힘·개혁신당 '수도권 주거 혁신포럼' 의원들 "부동산 세법개정안 전면 수정하라" - 에브리뉴스 EveryNews | https://news.google.com/rss/articles/CBMibkFVX3lxTFBFN2ZhWEk2ZTZqcnNhTWdaY0g3WDl5V09BWkkzZ0EzOWFWdVJPWDlPd1ZNUDZoUGhVSHpnSE41b3c5eWhfVUdESFlzNGhZdzh1QVJLUlk0aVF3cmZJSHNVV3c5Z3hsTnBSbWV6YmxB?oc=5 |  |
| tax | busan.com | 국세청, 재경부에 건의한 세법개정안, 반영률 18.7% 그쳐 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTFBKVUtHdkhVdjJxdHpONlM0VVhvQ0dDRktsMWh3UVdOMk0xbG9ZZjVpUUhYdk9LM0M3V3ZsZmtkV000Zm1XTEtybzJGem12bXUyTkVaQ3h4UGU1SXhGMWxiODl1N18zWmx1TWotSUpFWXppYXNK?oc=5 |  |
| tax | edata.ekn.kr | 실거주 1주택 종부세 공제 14억원으로…오세훈 “1주택자 노후 사다리 걷어차” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5xUndqSndoajhCaHhQS0YtNXFndFBfZmtqTjg4WElmdFNlTGFwR3BCMmlTcmdnUjVDdFFfYU00VkJOTUpwNXk4anIzMnptcGdhVHlQMGR4YWotWkRQbWc?oc=5 |  |
| tax | yonhapnewstv.co.kr | [속보] 조정지역 일시적 2주택 처분기한 3년→2년 - 연합뉴스TV | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE9rcmtUNUlhbDJrbW9LMUQ5N1M3cDAwWDNDS0RIZHYzUmh2YlcxNVh0OGlhQlZhM0JqaThvUVhKb2Q2dEdtUnA0b2pacDVXNjcydEZfOEJ3WGVjVDRnd0hpb2hhQjVvX1k?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 수정 요구안 전달 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9idkNrVVNVTWE1OWktdkc0M3Y5SW4tUUJnNXVNZ0UyakNlalR2RENhNTREMzNMZmVVU0Y3dGhNRm0tNlNCb19KOU5iSXQ5Q0pGa3gycmhka0tFa1HSAWBBVV95cUxNM0NYSlpORG9NNnpPNzFIRGJ6TndjTWh5TXZJVkU2YktXS285N1llWk4tSWhPSngyeU9KeFI3ZGM2UGs3WVNKd1hTWUxkb3M2Q3BwUG5FQmNjZjRMSG53VkE?oc=5 |  |
| tax | sejungilbo.com | [칼럼] 판례 80건을 해부하며 본 ‘세법 책’의 변화 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5tMFlsREN2MC01T09YUEYyOGVwTmNfRUdCc1gzSjJzSHZtUFdJNjlETjYwRGZHRnVFeUNiNm9IbkNlSXluMXZoRFkyU3FsX1NqVFNCOGo1eW1oRTkwb0VocGM5cTFJeUZPX2lzZw?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 수정 요구안 전달 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFAwUWVzQmFieGFSZUNxTEkteDhXSHdaMXEwN2tjX0o1TWFqaGt0VnlTQmNIX1YwRnNVbk1DVEk5UTZUZUtNSkFvVDBDdUZWVHZoN0V5cTVxc2FMS0XSAWBBVV95cUxPVF9HUnBTR25hQm1GdXFCMHk3Y3RydVgyZW9PRjAwakRfLWRYTlV5LUhWMDlOU2MwektHV0U4S1BxYUs3MUdyZm1WazdJNFVNR2xsTFNsYUdUMzVkWlpybEQ?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 관련 입장발표 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9WeXlSSUIwZUVTUEg2amFnNWJqbTRLa0prcFBodkozdVpGRzVTMW44YkVoS0haLU43TDc1Vnh1T2hQdFhCN0JtbENmRl9iNjNHYVJrLTI2Ukt4QkXSAWBBVV95cUxPM3ducDJrU2lIdTJELXlCSk5SSi1xMUx2M1dYODU4NUF3UWR6STF0d21RbWkzTjFoYlVyc2xiNE5aS28wSmczTjVuWldkM0NXWjBRMWgwRGFVUnVvbHVzTE4?oc=5 |  |
| tax | lawtimes.co.kr | (사)한국세법학회, 학회창립 40주년 기념행사 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVy1RLVBsSlYyTTVYYVFHc3Azb0xMYzQ3T3FmQ2wwU2IxcnlnYks0Nzd0UktwRjB5azVtbmNPYlR4Z1JHV0t5T3BiTkNDSVNubjNpRzFib2huVmdfeDE2YU9kcURXTFlaZzVKOU1R0gFyQVVfeXFMTTRtSVVZbW1zM0NlamJIMmJ6UlNyREZsWlctVW15SmdIaHpyakItMXV2el93cFRJc21CYUZ3VnRkU0pwQUlENFE3ZkZ1YXBlU1VuLUdyT3M2VWktUGphVGNrLUNIRXJTTlRGZndkRHNxY0lB?oc=5 |  |
| tax | mobile.newsis.com | 수도권 주거혁신포럼 이재명정부의 세법개정안 수정요구 - 뉴시스 | https://news.google.com/rss/articles/CBMieEFVX3lxTFBiSVUyc2NvLTVlX3YwaU90ZTh5Wm56c1RENnRzOUZnYVpzblZwbE5BcWRaOVRmdjdIeERIV0dsdHBIZFNsWUpjdGI1ckZpUE5iNE5wWUJVcDc3d05xLVJ2NC15QkdjTEJnUVhGUXZYQUR5VXpaYkdwSdIBeEFVX3lxTFBiSVUyc2NvLTVlX3YwaU90ZTh5Wm56c1RENnRzOUZnYVpzblZwbE5BcWRaOVRmdjdIeERIV0dsdHBIZFNsWUpjdGI1ckZpUE5iNE5wWUJVcDc3d05xLVJ2NC15QkdjTEJnUVhGUXZYQUR5VXpaYkdwSQ?oc=5 |  |
| tax | news.jtbc.co.kr | 실거주 1주택자 종부세 공제 14억원으로…세법 개정안 재경위 통과 - JTBC | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1GekRQcVJEU2ZoUW1rcmFnOE54S1FJb2pZZ2lzU1U5QTB4T20zWW1xc01XU09ycnYwRE42MlFDM2ZpSTZqdjdiSzhxT3g0aGdhVkZzdQ?oc=5 |  |
| tax | m.ignnews.kr | 고동진 의원, 부동산 세제개편안에 강남구민 의견 반영 촉구 - 강남포스트 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE5xU0FuX2xzZWJrSHU3a3dQampWd0ZkeVpCSG83eGVodnJSbmdlb0dJSFdQcVU3T1VydGEzTllRMWg4Rk1FcDNEYjEyY21BclR0MGoxNWZrbW5WUHZLVzFhcjhjTQ?oc=5 |  |
| tax | sejungilbo.com | 국회예산정책처, 오는 9일 `26 세법개정안 토론회 개최 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5RRXJZOHc1RzlVakJaMnltS2VRVExTb3l2UHFpeGctSGR2SFJXdFBrWHY1dzAtVW1ob0doeDFBRmo1QWFTRDFwajU4YU1PcVctb1V6YzZNVV9wY2pBYi1VOXROWFRna1UxMllfTQ?oc=5 |  |
| tax | wikileaks-kr.org | 국회 예산정책처, 9일 ‘2026년 세법개정안 토론회’ 개최 - 위키리크스한국 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBHVm1IeTZrc0NYZTluU2tjakR2d2Z4WEFrRzRtVzg1bnVkNlNKRTZobnhlV1BCY1VDc1ZSMDkwU0JXRWJUUGpYRFNUN01zYWM2dC1VVGdFbTB5Mk4zQjlHMklBRDYyNFU3MGNZZlE3Qzc?oc=5 |  |
| tax | news33.net | 국회예산정책처, 9일 2026년 세법개정안 토론회 개최…세수효과·세부담 쟁점 논의 - 창업일보 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9idnJUV05GRGV0LXQtZU1sM3lDTUdGeWJnek1HRFE1M2RVV2ktdUZaVWRZSFpoa1hBR0NINmg4ZFVkbTZmYXpic01PSEtIZlNxTVdBVU5oN244SWVTZ2JMVzhqb0Nqb0Zn?oc=5 |  |
| tax | newsis.com | 세법개정안 입장문 전달하는 수도권 주거혁신포럼 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE05VUJaOGpjX1pnNnJ2aHRNS1JucXpaUlI2SjhFUzBsR3YzM3VqR0REeFhpQU1rTEdhT2NDcWdsOUs4UGtIZHRRSUE3bk90WVpzOE5pdkhKMEozQU5nUFBfVA?oc=5 |  |
| tax | yna.co.kr | "국세청 세법 개정 건의에 재경부 80% 퇴짜…재탕 174건"(종합) - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFB6UUFHY0dqdE41eEpQMml4TE1fRDI3aVcwMG5IMTlmZGxyWTJrQUdPVURyLWFkRHo2WXQzUjFaZzZYYnFLS0I4UHZRS1VwVDQyeXUxUmRlYk1sQzDSAWBBVV95cUxOeDlrTWJMLVFFUHdRdGFKSnZYenV2UWl2UnZxTUtyamE4YUNfSjVfSzNHY2U4eEQ1X096RGc2aE9BN3dMUGlnaE56N1I2c2c0bkZkVTR0a1lJR1pUQWxUSGk?oc=5 |  |
| tax | hankookilbo.com | 13조 증세라더니 중앙정부 쓸 세수는 '마이너스'… 재정안정성 위협 [2027 나라 살림 대해부] - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9TdWplb0NzVmZMT2lGZU9nZVg2aVVPaEtsVTJHcmdIMU10M3hWR3pYWE0wa01NdllJM2xGYXlKM2dtNlVRd2xwc3BoYmphVkZCSlRCMGFlYURwODJQb3VET1RKYkstMmJKbEFsVkxn0gFzQVVfeXFMUHIzT3RoT1cyd3ZBcTZyX3JSdkFCRkhJRGk2TDVEQ3lPSHBUNy1VU1dsbEFYNVk2VlFlRlBaTGtqQUNVbkJ5WlU2UGY1NFFHazN4Q2MwQUJOdU8wbnRVeHRVZ2otSFRaVTNhQVlHc3llNnBFbw?oc=5 |  |
| tax | sejungilbo.com | 국민의힘·개혁신당 수도권 의원 모임 “정부 세법 개정안, 국민 이사 발목 잡아…4대 원칙·8대 수정 요구” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1GWWZObzhTMTA5b2lQbjdNQkFZNTQ1cmlDeVVWbEZHWVk3Y3JjNmk2Nl9MbTFyOG5UcTdNYm9pd3V2TWQ5TklVRVhRTzBhaVZ0b2J4RTl5TGczWVJJcUwxQWEtSFRvcVNCaXBVUg?oc=5 |  |
| tax | nodongilbo.com | 국회예산정책처, 2026년 세법개정안 토론회 개최 - 노동일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5Sc2Zjd0pLdFN1WVVVVUtkSUMwRXgyOGNUd3hsU0tsT1ZzY181TmlFb2hGSFRNekNBYmVNYWQ3NVROZUtUbG11X09WMW40cFJCRXpzTmszR0dVMEFNQnB2UXVQRzFISUZqalNRY3p3?oc=5 |  |
| tax | newsnjoy.or.kr | "법 지키고 싶은데 방법 모르겠다"…개정 세법 앞 해외 선교 현장 고민들 - 뉴스앤조이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9hU3p2LTdMRW9YcTVfbkxPV1BnUlJORUt6V0ZySFFtT1dJUXBZbGFwbkNCVGJIbGNMc2NvX2h1b3VTYzlCcWFMamo5Rk9iNFRGQ2VvSThsS05MSFktV05ma0U1LU5LOVFRSWVMUlp3?oc=5 |  |
| tax | remagazine.co.kr | 전자서명동의서를 사용한 조합 설립 동의 - 도시정비 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBlVUk3QjdjZUZSbVBoMkV1aGdPb1BEYXNXTHBXN05qajVobUtMZlVPUDFJbW1XMVlPRGtFM05SZVZYMm54RXhkdEdzM0NVTk02ZTRhUUh1Vkwxel9xQTM0c2FhQ2tKWmRGQ3lHLTZn0gFyQVVfeXFMT0VDRUxCSk9MSWNmbFJlODBzWXZnanZhQWZVbElXN1lYVjRLSnI0SDR0ZHVrazFhczA2U0hyTXZLSl9CRGZHSzlVUVJ4NGxwbTAtSGdSMmo2OFA2RmpuM3dtby1NMzVGUzlWOXB4X1h4Znd3?oc=5 |  |
| tax | nongaek.com | [논평] 내년도 예산안·세법개정안, 공평과세 외면하고 복지지출 미흡 - 논객닷컴 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE80b05USlEyX1ZjUzIxS2RCRWxVVV95UkRWMFpkRmhlOTNyY3FfTEMtZ3pxZXcybUJmTDM1UDRxT1UyX20xUUlPZVdzRWFIUVpTR2NyVHhxdW5ndERhdnFSOFlVR1dUalHSAWtBVV95cUxQRHg2TS1nUk1sMV9QYUFfSUNTbGZXUHIwc1ladllUSW45THhURmN0RC1qZFpZVjBmZGNrc202bVZUTXdHQTA4U0FHWmVQYWdkVTdUSExwc0xvN3Zmb0tqamJZSGZhakxOSGtIVQ?oc=5 |  |
| tax | newsis.com | 이재명 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFAyMk85NzNCbUEzZlpNM01laHVPdlk3OUFwcVRWODVIOGRiN2wtUmFPdEk1cjZRdTJzbUZPa2RFVTBjbmdoYXRLQ2FDSTJkNHZQWFYxeVNkVXlpTFF0SzNMTw?oc=5 |  |
| tax | hankookilbo.com | 野, 이재명 정부 세법 개정안 비판 "다음 총선은 부동산 심판 선거" - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9vNWpPeUZmQTVWTEhvMDBWY1REc0FuU2w2c3BVRWdqZi1hTnY1LS1nUVdPYU9XcjlSanJTd0l6TjNOZDlfQ0g3b2ZzR0FFZGI2V1Z0bEwyZThNU2xmalp0UzlfQkZ2QXZDRkZNaHVn?oc=5 |  |
| tax | news.skbroadband.com | JTX 사업비 절감 '기대'…세법 개정안 국회 상임위 통과 - SK브로드밴드 회사소개 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5YN19KTEVreE9Za0xsSHRfSU5lUUJZTnY2MDdpeUZmX3hFcVZ2UkpLblljQTR5cnJ5Z2NmR2o1R1dfdGNGWVhZY1JxNzZjY29Ld0xGYjVGXzRMb0ZZSmNaTUh5UXVjcFpPZDlsbGMtSEs?oc=5 |  |
| tax | newsis.com | 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1zNnNhTXowZld5c2o2bEpDNkNPaDctSjVqb2MyMmlIdl9PTDJRQml6SXA0X3dHdW8ybmRpdUpoY1FtNG8wajlpME52bEp1UU82bUp2ZDJJU3djc2dSWTJVVQ?oc=5 |  |
| tax | ignnews.co.kr | 고동진 국회의원, 세제개편안 보완 촉구 - 강남내일신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE54XzItSHlHS3phcWJ5cDVhaGxZNWVBdVhVNzRyRHRnYTZXZEtTMkFTeXUtV1lraC16bUJqaURfMUhycjhNM3daWjNNUkVpd3dUV0VweUZTeWZieUxyMXlqNkQtMUtlWnVCX0p3?oc=5 |  |
| tax | 머니투데이 | "빌라 전셋값 1억 뛰었다"...실거주 중심 '세제 개편', 與도 추가 수정론 - 머니투데이 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5SNnMzY1RuWWgzd3NvN3A3RkgyQWZLblNvQnVJNjltNWdSOWt0Y3dsMS0wSnhwT1hneG1zaGxMa0ZaaURrMkRNdnNCemI4UWJPWTNnaktGakJrYko2T25GWU8zYUEzR08wX2Vj0gFwQVVfeXFMUDFGck1ybVJSVWxRTUpwa1NpVzJqM0Nka3VmNHhrNDhZVkRUbURXbUVzNkZGSnVwUUdneEtRNTg2NWFsMTdtU2lsbmtEZU9jWXpjWFN0R1JVYl9reDFTT2tfVjNZVDdWbldPb1doMWJRdw?oc=5 |  |
| tax | jejusori.net | 미래기금 이어 세제개편...제주 세입 낙수효과 혼돈 - 제주의소리 | https://news.google.com/rss/articles/CBMia0FVX3lxTE9sMjYzMlVwSzJRMFhCSjFaZGxIZlp5cDFYVjNrbE9UVmdCQ1BiQlV3eDhzcEdyWTh3S3FqenhiaWNGRWctYTJwb0lmWkcxQU0xd3VQUFFpT2pOZUkycDRPMnlVWXZ2aW5BMmdZ?oc=5 |  |
| tax | christiandaily.co.kr | 샬롬나비, 세법 시행령 개정에 “해외 선교비 과세 우려” - 기독일보 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE5rYk12WWY2QzY2SktqY0s4UDYwTnc4azhpcXBpRDhienBKS1E3Zkprc2VwUklIal9pRGRKcW1CdmRSLU5BTUE2UmdFUjYwYjlHbVo0VWhBWdIBXEFVX3lxTE1QNE5tWFA0cWJLaEdOa19PbzVFNDQ0ejhuTzdXLUdWVTlaSm9YejZtV0hJb0E5ZkdBeEY5TC1QN2ozOE1YRFhWdjJUMUxGMll2WVpLV0cwcWNFSWZi?oc=5 |  |
| tax | news1.kr | 수도권 주거혁신포럼, '정부 세법개정안 수정 요청' - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTE91YzhUMk9HQ2VaSkRfTTJNZVZvT0Z5Y0JuaGhXdXkyQTc0bWxyMkZCRnZpX05vUzV0dzdNZnZ0Q1dVdV82cTFoWjN4OA?oc=5 |  |
| tax | onseoul.net | 고동진 의원, 이재명 정부의 부동산 세제개편안 관련 강남구민 의견 국회에 전달 - 서울자치신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1BWW9URzFQSURrQ3RaRGVXWE1XeUM3LXhqTXZVNDB3WHRkaUxNMURkNnNHczh5ei1yU0VNU2FHYjNwQWRjN2pEQnV1Q3dDWll4Vjh4czlhLU1ZZndIdXpfQTNaTkU1ZXdH?oc=5 |  |
| tax | kmcdaily.com | "해외 선교비에 증여세?···한교총, 개정 세법 시행령 대응 공청회 개최 - 웨슬리안타임즈 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBJVHdOa3Z2WUNPOHhINmE5UWg4aEU4UVBPTUlTTnJYNXk0VDhhRURFVjdidjJsVzVsc3o1WWdvUUxZMHVTQ0poeExoeGYtTDBGRnJCM0VrbkVaNWRvSkkzX1dCOXozZ0x5R1E?oc=5 |  |
| tax | sisajournal.com | 등록임대 내년까지 팔아야 중과 피한다…상생임대 특례 종료 - 시사저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5xbG0tS1lZTEVaVWpVdTlTSWpKRlBpdlZMTGwtbGpXRWMyUWkyYU5PU3BneEg3QWxhRmlMaGdFRzJZaDZrbHJLQmtObHdqdk42WU95NkFCVHhLSjNzVTNIZHNlZXB2eXNaR3JpVWhMRdIBc0FVX3lxTE1uSXJUSXhxckp1ZkJwT1FUaGJ5bkE1UHd6NzZQMGQxd0ozSHRuYmVJRDdLWE05MHZXamxEWEpWZmxDVERBMTFTeTJwTVJ4cWVCUlJWSHJhQ2xFYk52Zml1QnhSbExPMFBOQVhrbXoxUnZPTDg?oc=5 |  |
| tax | it.chosun.com | 교보생명 지주전환 늦추나… 세법 개정에 시간 벌수도 - IT조선 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1qcy16Tk5wQlBhNF9NbHc5TF9Gbk0tdGFTbVdWajZIQ3lBaTdlQ2M3LUpjQ1JQa2hVdFhoZ0x1MzdPeEgxRlB5dG9mdk1jVlFQVEx5OWRiRDlGVW1aSWQ1LXJSMzdhV1NjNENPMFpEQmrSAXRBVV95cUxQdEliQTlXb1JZb3FHYXZCMFlIVWxmQjJLXzZyM3BtS2ZXWkRlN0hJRU5jY1F4ZzF6ekNsalFfVEJBakpsc0gxYnBBakFWT2VORVlSZkltQ21jbXNwV3ZJbUFFMFZ1c2tLN05VOUlPZlZJX05meA?oc=5 |  |
| tax | etaxnews.com | [국회 세법심사] 국세청, 세무플랫폼 행정지도 근거 신설…세무사 세무대리는 제외 - 이택스뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1INXpzcXNia1BUMDVzWHFuakRtUkoyUlZvQkZrZzZicW1BWkZqd0ZONVlMTmZ1RDNycUs2NDNkM1VDandFMmNEU1lXMDdMS294Y3htSDFqWUljcFRPbG5UOHZuWXFkVEJlREE?oc=5 |  |
| tax | sportsseoul.com | 국회예산정책처, ‘2026년 세법개정안 토론회’ 성료 - 스포츠서울 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFAxY2luMmRVY3NUUEZNdkVZQzVPUURuSXZYRW1uU3EtLTFRcXRDUGp6WTgxX0o2NzNaamducGdHbENLYlY4bU1iOUZHNThXUnNaMGMtNHU1S2U?oc=5 |  |
| tax | sidae.com | 용인시 건의 세법개정안 통과…JTX 9000억 절감 전망 - www.sidae.com | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9BZkhadlREWHNNV29RYmI3ZGgwSlF2ZEVjeWVKbzVXS0VDVXgwRUNHYmNoZEIzZG1raW1RcV9xUWFHR1d3TTJyV1RiaWpub3BGUkptRld2RGhtTXlaM2c?oc=5 |  |
| tax | sejungilbo.com | 세무사회 "국회 통과 세제개편안 민생 개선 환영…장특공 폐지 세부담 ... | https://www.sejungilbo.com/news/articleView.html?idxno=61453 |  |
| tax | dkilbo.com | 임이자 대표발의 세법 개정안 5건 국회 통과…서민·농어민 부담 완화 | https://www.dkilbo.com/news/articleView.html?idxno=563253 |  |
| tax | 일간NTN | 임이자 국민의힘 정책위의장, 대표발의 세법 개정안 5건 국회 본회의 통... | https://www.intn.co.kr/news/articleView.html?idxno=3000711 |  |
| tax | 일간NTN | 세법개정안 국회 본회의 통과…실거주 1주택 종부세 공제 14억원 | https://www.intn.co.kr/news/articleView.html?idxno=3000709 |  |
| tax | breaknews.com | 국회 본회의 825조 예산안·세법 개정안 의결…2년 연속 법정시한 준수 | http://www.breaknews.com/1256283 |  |
| tax | 한국세정신문 | 올해 세제개편안·내년 예산안 국회 통과 | https://www.taxtimes.co.kr/news/article.html?no=278078 |  |
| tax | etoday.co.kr | 종부세 다주택 중과 폐지·실거주 14억 공제…세법 개정안 국회 통과 | https://www.etoday.co.kr/news/view/2656105 |  |
| tax | ekoreanews.co.kr | '비거주' 종부세 공제 결국 12억, 재경위 통과 세제개편안 주요 내용 정... | https://www.ekoreanews.co.kr/news/articleView.html?idxno=89465 |  |
| tax | sejungilbo.com | 2026 세제개편안 국회 재경위 전체회의 통과 주요내용 | https://www.sejungilbo.com/news/articleView.html?idxno=61372 |  |
| tax | 한국세정신문 | 세제개편안 재경위 통과…가상자산 과세 2년 유예, 국세청 세무플랫폼 ... | https://www.taxtimes.co.kr/news/article.html?no=278017 |  |
| tax | 매일경제 | [매경이코노미스트] 부동산세제 개편의 부작용 | https://www.mk.co.kr/article/12228010 |  |
| tax | 머니투데이 | "세법 전쟁 안 끝났다" 세법 통과됐는데, 정해진 게 없다... 왜? | https://www.mt.co.kr/economy/2026/12/07/2026120620011652446 |  |
| tax | 머니투데이 | [사설]법보다 시행령 우선된 누더기 세법 | https://www.mt.co.kr/opinion/2026/12/07/2026120616094174755 |  |
| tax | 머니투데이 | 공제액부터 과세 예외까지…시행령 권한 커진 세제 개편안 | https://www.mt.co.kr/economy/2026/12/07/2026120510113121094 |  |
| tax | 조세일보 | 채권최고액, 순자산가액 부채로 볼 수 있을까 [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575604&class=7&grp= |  |
| tax | 조세일보 | 父 먼저 살던 임대주택에 자녀 전입…특례 기간은? [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575258&class=7&grp= |  |

