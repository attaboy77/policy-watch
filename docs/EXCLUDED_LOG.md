# 필터 제외 목록 (EXCLUDED_LOG)

생성 시각: 2026-12-02 17:06:35 +0900

이번 수집 실행에서 필터에 걸려 빠진 항목 전부다(2026-10-29부터 — 규칙과 사유 코드는
`docs/FILTER_RULES.md`). `excluded:…`는 정제 파이프라인(`main.build_data_json`),
`collect:…`는 수집 단계(각 어댑터)에서 빠진 것이다. 여기 없는데 안 보이면 필터가
아니라 메일·화면 표시 조건이거나, 그 소스가 실패해 전일 캐시를 쓴 경우다.
**과다 필터링 점검용**: 실제로는 우리에게 적용되는 항목이 있으면(오제외)
`sources/_config.py`의 해당 키워드를 빼거나 예외 조건을 추가할 것.

- 금감원 심사·감리지적사례 중 FSS/24xx 이전·공개번호 없는 행: 178건 (제목은 남기지 않음)
- 네이버 검색 결과 중 카테고리 미분류: 1369건 (제목은 남기지 않음)

| 사유 | 건수 |
|---|---|
| excluded:company_event | 2 |
| excluded:company_self_activity | 7 |
| excluded:corporate_pr | 4 |
| excluded:doc_variant_merged | 1 |
| excluded:duplicate_exact | 4 |
| excluded:financial | 1 |
| excluded:foreign_news | 2 |
| excluded:foreign_tax | 18 |
| excluded:google_url_unresolved | 3 |
| excluded:industry_specific | 9 |
| excluded:manual_id | 2 |
| excluded:no_regulatory_signal | 88 |
| excluded:nonprofit | 1 |
| excluded:other_industry_tax | 44 |
| excluded:related_news_attached | 1 |
| excluded:similar_news_merged | 130 |
| excluded:smb_only | 6 |
| excluded:standard_setter_governance | 1 |
| collect:event_announcement | 28 |
| collect:incident | 1 |
| collect:law_name_mismatch | 7 |
| collect:no_category | 292 |
| collect:noise_keyword | 5 |
| collect:non_kifrs | 31 |
| collect:old_year | 8 |
| collect:out_of_scope | 205 |
| collect:out_of_window | 180 |
| collect:tax_subject | 47 |

## excluded:company_event (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | yna.co.kr | 금융위, '회계기준 위반' 금양에 76억3천만원 과징금 의결 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFA3ZXAtQlFZQjUwUV9rbDZDZ0dodTF2MGw1MG9NS09xRUFJekhCQlcxVk4wWkJmZVRoYlkwR2xNdGJEbmVrdU5LRV9qZXpzbkNXVVVNeXlDc3BRZ0XSAWBBVV95cUxQVjBoZ29XNWttV2hfYkFPTG1KWjRuTXRadFBtQnhON29lekYyck5PelV1b3hnbHZVa291TmpZQmdRak1FNmhKLTFTWkZsOGJSZnBUQV91eG9kNXNiV0sxcHE?oc=5 |  |
| tax | financialreview.co.kr | [강동형 칼럼] 대손세액공제, 부도보다 대손확정일이 가른다 | http://www.financialreview.co.kr/news/articleView.html?idxno=46483 |  |

## excluded:company_self_activity (7건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국경제 | 화우, 장석일 전 금감원 전문심의위원 영입…회계·감리 대응 강화 [로앤비즈 브리핑] - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBCVW1xY0w0Z3V6ZmNNdl95dVl0cXpURnV6SnlaVkpmMGdoM3VFbEk0VGZjN0NsMTBTdGxTYlRKNl9aZHg5Rmd4d0JQNkRtam51RTJabFE3dUc4Zw?oc=5 |  |
| kifrs | futurechosun.com | 회계기준은 제각각, 보고는 중복…‘회계기본법’ 제정 목소리 나와 - 더나은미래 | https://news.google.com/rss/articles/CBMiUkFVX3lxTFBhZ3dNVjNHQldlUXYzVlltVzgwTGtmb1ZMWlh1SHZwNDBhemYtTkF6c1dPVmxyNHE1dlVuSTg1ck1yUHB4MzVqdlRjQ3R5R296RXc?oc=5 |  |
| tax | 한국세정신문 | 장상록 한국지방세연구학회장, '재개발·재건축 취득세 실무' 발간 | https://www.taxtimes.co.kr/news/article.html?no=277994 |  |
| tax | lawandp.com | 광장, 2026년 세법개정안 국제조세 쟁점 정리…CFC 15%·자사주 의제배당 포함 - 아주로앤피 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1MY1JPRzFiZi1za3hBNHItdmF6ODB1MDdFaUw1ZUpmZ3M1c1RaUmJUemV5SV85TFNZSDBORE10OE1NWjVqTnRxbWxuSjlFZTJoV21FT3FLS0UxQQ?oc=5 |  |
| esg | ESG경제 | TNFD, ISSB에 자연 관련 공시 기준서 도입 촉구 | https://www.esgeconomy.com/news/articleView.html?idxno=17565 |  |
| esg | econonews.co.kr | 대한상의, 2028년 ESG 공시 의무화 앞두고 기업 대응방안 모색 - 이코노뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1oa0dFSXdCZmRFSE1ndjY2S0tNR3FqUFdPakZ6QUM5QnV2SmtWWXFfR2t3RXl1ZEtyRUJELWFuMXZvVDJfV0RueXNrVVl6OFFEZUxwVllFT09hMnpyekFEWThkeHVOd3dNc1Z2SHVtaw?oc=5 |  |
| esg | joongdo.co.kr | 인천항만공사, '2025 지속가능경영보고서' 발간…5개년 ESG 정량 성과 공... | https://www.joongdo.co.kr/web/view.php?key=20261130010010289 |  |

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

## excluded:foreign_news (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 임팩트온 | EU 배터리 공급망 실사 완화…면제기준 5배 확대, 대기업 협력사 관리 의... | https://www.impacton.net/news/articleView.html?idxno=30929 |  |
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

## excluded:google_url_unresolved (3건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | CPA뉴스 | 한국공인회계사회, 3분기 재무제표 회계투명성·감사품질 강화 유의사항 안내 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9mMXZVM1JHVkNJaTdGQnNzcUhEX25ZLThBYmtLMXlzenF1X1gxLUlKVGdUejd6MUhqREQxX2VmclNVeklGWTN6TlpmZW1VRFFWT0RabENkRFlLQWpiT3RTNVJDRFNiY0NW?oc=5 |  |
| kifrs | 서울경제 | 국제 회계기준 개정에 韓 목소리↑…자문기구에 삼성 부사장 합류 - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE9XcmlVc1ZOLUNEZjhVaGFqcmkwOWVTZE94T2J2Q3VWS09QUGQxUDNxQm5qQy1rVzhlMlg1cEtHSFh0SGJPcDFqd3ZlaEVrY1dLb1HSAVNBVV95cUxPQlZLNlZfTXdsSnRvdEZGcnVfY3A5UEVaaVctdV9BMmtSV1dBMVduUnpxTWJWdV9nX1U3S1lPOU8zN05TZHZiZk5LWXJYN1pnbkp6aw?oc=5 |  |
| kifrs | crowe.com | 2027 K-IFRS 제 1118호 시행, 준비상황을 점검하세요 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTFBpVlhvZndKRlNqZE9hZzFIUDFBVDV5MTVWaVlQWjVBV0kxWk9nNXVSN09QNlV2ejNubXFPX2w4TGZvckM0MWg1bnN2dXdiekt1TUFGa0FXckI?oc=5 |  |

## excluded:industry_specific (9건)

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
| kifrs | gukjenews.com | 전남광주특별시교육청, 학교회계 기준 통합 본격화…운영비 산정체계 일원화 - 국제뉴스 | https://news.google.com/rss/articles/CBMibkFVX3lxTFAxQjRhdlZLaC1KYngycFgtODZHdXE2ZXpqNy1YUzhoWHMyX2M5T1B3cmdxakRyY3FzS2ZRcFhxaEFpRzhfVW1mR2Y4OHhpOGhIZU8zYjNvV2F3Y1VQdW42aTl5dEM5d3pXdHB5cURB?oc=5 |  |

## excluded:manual_id (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 공정한 표시와 IFRS 회계기준서의 준수 IAS 1 ‘재무제표 표시’[IAS 8 ‘재무제표의 작성 기준’] | https://www.kasb.or.kr/front/board/View016002.do?siteCd=002000000000000&seq=40688&ctgCd=016002&replySummary=Y | 결론이 '별도 기준 제정 없이 현행 규정으로 충분' — 바뀌는 게 없음 (KASB 질의회신 '공정한 표시와 IFRS 회계기준서의 준수', 10/30) |
| tax | 일간NTN | [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는? "사실판단 해... | http://www.intn.co.kr/news/articleView.html?idxno=2053355 | 주거용 오피스텔 임대·양도 부가세 — 제조업 법인과 무관 (일간NTN [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는?, 11/20) |

## excluded:no_regulatory_signal (88건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | 한국세정신문 | 연결내부회계관리제도, 2029년부터 자산 5천억 이상 상장사로 확대 | https://www.taxtimes.co.kr/news/article.html?no=278058 |  |
| icfr | 일간NTN | 금융감독원, 내부회계관리제도 관련 법규 적용에 유의 | https://www.intn.co.kr/news/articleView.html?idxno=3000646 |  |
| icfr | 파이낸셜뉴스 | 연결 내부회계 의무, 2029년 자산 5000억 이상 상장 지배회사로 확대 | https://www.fnnews.com/news/202612011044218988 |  |
| icfr | segyebiz.com | 금감원, 내부회계관리제도 관련 법규 적용 유의 | http://www.segyebiz.com/newsView/20261201510533?OutUrl=naver |  |
| icfr | datatooza.com | 아메리칸 리소시스, 2025년 정정 사업보고서 제출…내부통제 중대한 취약점 추가 식별 - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTE1meDZRVzdyVzZSNTNublp1QkhlTkZNVjMxdXR0M2pqY1FRME5MZS1XdUlLdnRMNXlISUlYVkwybHVpRjlSQTNMcWRidUpNRTJjYjFPV1p4STF4OUg0YkhZVE9CUWRyN3RpWVc5Z0o5U2loZVk?oc=5 |  |
| icfr | enewstoday.co.kr | 신외감법, ‘감사 품질·투자자 보호’ 개선 효과 미비 - 이뉴스투데이 | https://news.google.com/rss/articles/CBMidEFVX3lxTE84QWhIRFVqSlU0cFYwVzd3RXJydExKTGhqcW1IWGZRLUFOd0pyWlhoWVBPOGpCVlNaSTM4dzBSU0pBaGNZcl9aQklBbG8yeHdmbHFxNDR0WmpCNmxzZnhOY3J5ZVdiN2xaLWVtN2FFQ094NU5T0gF0QVVfeXFMTzhBaEhEVWpKVTRwVjBXN3dFcnJ0TEpMaGpxbUhYZlEtQU53SnJaWGhZUE84akJWU1pJMzh3MFJTSkFoY1lyX1pCSUFsbzJ4d2ZscXE0NHRaakI2bHNmeE5jcnllV2I3bFotZW03YUVDT3g1TlM?oc=5 |  |
| icfr | insjournal.co.kr | GA 검사 대응, 정도영업이 답이다...③"서류만 갖춰선 부족", 상시 내부통제로 '취약점'부터 잡아야 - 보험저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1wNE1tMXlPTk1hQXNhbzcxdm1CbkFKbHBnNzk3VGRKc3FwX1c0cU1seVVWNmlKMVA0Uzl2dGR0cllJSHZpa2w4a3hpT0Z0TzhKby0yUm9OaUtieC03aGlnU2M1WXp1NmdVdGJzNnNfTQ?oc=5 |  |
| icfr | news1.kr | 최운열 한공회장, 세계에 신외감법 성과 알려…"韓 회계투명성 껑충" - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9ITUEzOUMwcWJBVFF4cWRyT2NmZ2xKeHh1V2o0RVhVVmF6T3RkYUxzMGlCRFVtZ0pqNkdMV1hpUTdRaWpCOXVIc0lQY0Q2NUZCcHRoR3pCdnZNTkVyZFpR?oc=5 |  |
| icfr | lawtalk.co.kr | 회사 재무제표를 부풀렸는데 외감법 위반으로 처벌되나요 - 로톡 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE5SNHVGNVhqcF9pRjBSSFEtUzNPWWtJQldRYVAyY1hXZW1xaFB3ZWdKd1JHcXhXQ2YwQWU4cVBnWXNPcHZwYlhmU3NMWk9fd2M?oc=5 |  |
| kifrs | 일간NTN | 한국회계기준원, 제9대 회계기준위원회 상임위원 선임 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTFBxNGhCdE9jdjB1WWp4WGdJd3BHNmxpVVRkMHBoaWdlc1NSbHlydTJIR0JyR0pLanJlVEtlcndHTmFkSjEyWnhiM2pnOHVLeUxPam04T1pNNUgycW9vREx1VklyREJ0WmdDT0E?oc=5 |  |
| kifrs | CPA뉴스 | [재무제표 수다떨기] 중소기업 결산 부담 덜어주는 '회계처리 특례' 핵심 정리 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBKelZUejQ5TnZobWNMcmZGbWZ3YU1Yd2toSHI1VDUtanM1aW9pWjY5YU1QZFo3amNMZzk3Sk1PTlNDYWx4MWo5cWJwbFgzYjFmS05mNGZtM2pJVTJzdXVNRThfbzR0c1Jh?oc=5 |  |
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTFBzeU9rNU1EdHUxZlZPOGFLOFljdWxrLXE5bDlVS0xod0kxUXl1dm5TNXRFTzVVYVlpNUtfaFpzdERFNkxYdmIxTm5vdFZTUm5GWnJvQVM5SDBfaDhid29DXzk2YWJLRllWeEE?oc=5 |  |
| kifrs | 한국세정신문 | 한국회계기준원, KSSB 비상임위원에 김정일 대한상의 상근부회장 선임 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1QQkdfaGlxSmJXLWJ6ZWxsbmxpZVhYZHJHRWl4V0VIalhpZEJEYXJIUy1CSFQ1MzF3TEM5Y1JWdkxvVmkzZDNQSUpyVTNFSExWS2t6Q01Qem9VTkM1TzVheWpUS3Y?oc=5 |  |
| kifrs | 한국세정신문 | "재무제표 정정 또는 고의·중과실로 손실 내면 이미 지급한 성과보수 환수" - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5yN0FYRC1aQ3dWWHFDanRvN3pudVRibXBrYk42bDVpZ3hrZnkwMGlGYkZFWXpGZlQzNGpYQTZYeXJnSnZ1ZkRsdHZaMEpkS0ZMRUg3Y1F6ZnRlSGtDQ284MmVMTTE?oc=5 |  |
| kifrs | 조세일보 | 감리지적사례-매출채권 허위계상 [재무회계] 회계부정 적발과 분식회계... | http://www.joseilbo.com/news/news_read.php?uid=576157&class=18&grp= |  |
| kifrs | CPA뉴스 | 올해 두나무 흑자·빗썸 적자…"배경엔 회계기준 차이" - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBhb0pfTlJhZGpvaGhqaEtfYi16OV9tRWh3OXU0NTJ2clBRa0hLaFNWbkJoZUhPWmlaSVlvZjFWbV9uTk5zeVo3VlNUNnYwQkk4Wm1JUkY5cl8xMHhjM1RsYkYxN25lR2w4?oc=5 |  |
| kifrs | CPA뉴스 | '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBIQTJ0X1JOSU9ma2J1MTBkVG5aVVo5bmtPUF9PVy0tT3R4NFN1NE5CcndSOE9EQjgtVUNydXJXak9UcFpTZTFydUxzdnhnY1pqdy10U21mdVVSbVNNT0I2NEVocnhURmw4?oc=5 |  |
| kifrs | EY한영 | EY한영 설문조사, K-IFRS 제1118호 준비 완료 기업 16%에 불과 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE93b0lTOVNRRHk3am03YUdVT0hoVWQ4WHZfWTI4NFRZVmVidDV3Y2hJNEtneTBIMnFOb2w5WEItT0ZtT1BjMW14U2psY0xqcWd2d19feUs1cUNncnl5Ukg3N180U05ad1FlWGo2TXo4UzcyVVdub2pZSzlxNUdBdzg?oc=5 |  |
| kifrs | 머니투데이 | "PRS는 대출" 금융당국, 회계처리 기준 손본다...기업은 자금조달 '비상' - 머니투데이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5INmpxMTJ5bUQzanQybmZzb3hsczNBU1FuVGJHTWRud2FVeGRXWkhrTHB0MFMxODNuX0FwU04xSWFUX2JzaTgzNDU4QUt0a2pqVVFlUEtkX2R0dmFoWTdKck9kU0ZaTl9iUExYOWNB0gFuQVVfeXFMTkg2anExMnltRDNqdDJuZnNveGxzM0FTUW5UYkdNZG53YVV4ZFdaSGtMcHQwUzE4M25fQXBTTjFJYVRfYnNpODM0NThBS3RrampVUWVQS2RfZHR2YWhZN0pyT2RTRlpOX2JQTFg5Y0E?oc=5 |  |
| kifrs | 한국경제 | 관광객 2000만 시대, 낙수효과 계산서 [재무제표 AI 독해] - 한경매거진 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBmMDVaNmMwUTF4S08zTEU5M1JfRm4xSnk3ZXVYdnNmSVR6OVdZR0dGQXVnS1BEV0g4WklRUklGRVZCdER5Z2tYWlJoVXA5NTd5dFBYZkFLTE41LWZtVF80LXlnU0lSTU9jXzNybg?oc=5 |  |
| kifrs | 한국경제 | 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... | https://www.hankyung.com/article/202611200435r |  |
| kifrs | 매일경제 | ‘회계처리기준 위반’ 해태제과식품, 거래 재개 첫날 급락…11%대 ‘뚝’ - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE51S0dscjIzU0MxMnhMZXB0elJqR3lfNnFHTzh5QzA2UzNhbUtVX0hhVnVHTzNIU01QZzV4YVZodnJSLW1vZmktQmcxOGRkWWhPeUE?oc=5 |  |
| kifrs | 머니투데이 | "삼성전자 700조 저평가, 손절 말고 버티세요"…재무제표 뜯어보니[부꾸미] - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9pRkMzckl3eFF6Q3dvZEpsMUF3SnBMY0VuM08wR25IdFlIUVJJNV9jOUFSckVGbUdWck52QmZ2cER6SWZZblozbkhhNkNFc1ExTDFxOVlJYzY5ZEQ0X2Rpcmltenhta2t00gFuQVVfeXFMUFpSSDdnYlpoZWNObVJTdkVCYUVsSS1NXy1GZDUzUl9iV1BmRTJqOUFuejBWUkw0a01yeEo0SlYzT0pWaWVlcThWRWF4dVlRNlFrUHdUUkZjeVlaeFpxVDNUanpHTDdmbHZWMzJwUkE?oc=5 |  |
| kifrs | 매일경제 | “글로벌 투자자들, 재무제표급 ESG공시 원해” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5wb2Z4TVdNX0NsQndNU08tQldGZ2JGOFhpTmVTM2x2b0FtY2xYOEVPWGFRaFdhTWw3Rk1jQWNnRHJ3WldSa3RyV1RldHRhLXZsaVE?oc=5 |  |
| kifrs | 이데일리 | 이찬진 금감원장 “20년 회계 감리주기, 3~5년으로 단축할 것” - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5hOGxfUGFwSWVfS1FMTlFrd2VqSmQ4bENiSXdxSWU4YklEcXlBVXlxM0lrNFlFc2o0ZFRzbFNFdGNuMndVc011X3dqY1ZDbzFSTXBPZFRONVFfbE5hek9iRFNhaTZXWlZqV0xVbUNLY01qSjA?oc=5 |  |
| kifrs | 머니투데이 | "이런 회사는 거들떠보지도 마세요"…회계사가 경고한 재무제표 신호 \| 이대훈 회계사 - 머니투데이 | https://news.google.com/rss/articles/CBMiU0FVX3lxTE5JTkZueGtnejVfQkg5QkxUclVDUm8wVkRrVW9wamxneXp6R0lxdE9iRkpGell6N1dnTnhhTF91UlVlZ1EzQ3pIZl94MGZSbUhDcTVF?oc=5 |  |
| kifrs | 파이낸셜뉴스 | IFRS18부터 PRS까지… 재무제표 바꿀 변수 쏟아진다 - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1qMmQyTGZyUUpzOFBMOVF0Z1I4WHNUcUFZLUo5ODRlMkdOMGNqZ2pvSXJGODl1eUFYT1lDanRka29kdkRuWEJPNGRYdWNxWHBXZlA1ZGFqMGJJZw?oc=5 |  |
| kifrs | viva100.com | 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1LcHBHTXVGWFJqamwtYVVCeWV6M3Z3a19ua2pkYXI4UmM2TlNrUjJ5Y1BJaUc1bi1aOEpwaWptdlpSc2xXM2tETV9KdHByVzBWZ29xWnpqYUtsZw?oc=5 |  |
| kifrs | etoday.co.kr | 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBwM2dRdVdadG43Sjl5bVVWTUxVa0w1aVl4WEdyaEIwYTNpU19mbkV0d1R3eVhNZ2V2c3Fsc2F5NkJSTGtpam4zZnNYaTlDeWJxMWlaTg?oc=5 |  |
| kifrs | joseplus.com | 회계기준원, 회계기준위원회 상임위원에 김재호 회계기준실장 선임 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE02WFRCZnBNZXhhQVJLT2hKd0U2Slk3T1djSGZNdmY3bHRkM2lhU0xYVDdiVE8zdkp0WWxiSmFrdWhNbDJ3SVNTLUl0SEd4Unh0b2JJVlF2a2TSAVNBVV95cUxOVWdYS09ETTh0STZDbnJmb05fcjVUUWg2ZTZEelpHOXcxaU5DNWdGNDNFLWNROG52MWcwYXRMUTJtdmZTckhJMm5NbUhhaWdqbTBPZw?oc=5 |  |
| kifrs | biz.newdaily.co.kr | 국제시세·회계기준 무시, 손실보전액 30%도 못 미쳐 … 석유 최고가격제 법정 공방 불가피 - 뉴데일리 경제 | https://news.google.com/rss/articles/CBMie0FVX3lxTE53OEVJRWFSQlJTMDdCNzFYNUhMZFFnMlprNldRYUdibk9TNEJkTnkzbWJiV1pjMTBDQXo3bWo4V01KVTUxZ0dzT05sWVJSclNtZXMwY0h2U1lGQUs5MzdhLUFMR0Q5ZDZQREE1VEJuMl9yVE5YQklzcUM0Z9IBgAFBVV95cUxNSVZvVVlIQVlpcVJtbGFzcWJiZURaX3JMUTk4NzNmSWFuNHFWeDJHSkotVDl1NFViOEdUTEpWQ0x3MGZGSnkweTVTMXpCSkh2bGw0SUN3bzNOV3hpZndQa0xYQ2lVdWRsQzk2aVl4UVpQQy1oNjRMeHR4ZFpicUZfcw?oc=5 |  |
| kifrs | livebiz.today | [재무제표 이야기] LG화학, 체질 개선 끝에 기대되는 ‘2027년 모멘텀’ - 생생비즈플러스 | https://news.google.com/rss/articles/CBMibEFVX3lxTFB2V2xobHJnVmg2UVdOVjlER3k1T1ZDU2F3NlY5M0ZZdTlEN2NGaEdsaE15N0FrbXFYMXJSdTBkZDlpSlJWejBDSEFFbDh6UW9qLUd4RXEwWFp6ZldRN2xjbTIwX2RYM3RySk92eg?oc=5 |  |
| kifrs | tfmedia.co.kr | 제9대 회계기준위 상임위원에 김재호 회계기준실장 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBWdFhiU0RQekZiVE9zb1VzYWNYODdpZzVSbmE0U2pkNlc4aHlGS21FUVdpang4bHJ0TXo3d1J1ZU5BNWRqVm1xZXpETlhLLU5GYmNJV3FwaFoxbkJrTXFyZlRYTQ?oc=5 |  |
| kifrs | biz.chosun.com | [단독] 10대 그룹 CFO 내달 회동…국제회계기준 발언권 확대 논의 - Chosunbiz | https://news.google.com/rss/articles/CBMihAFBVV95cUxPbm9pdFYyUTV6YUU2ZkpEdVFVNmwyOXcyeF9TV3dMazRZdTRsMEJvYVNrSlJpSG5oODZkb2lJQ0tsRGNjbktXXzZkdlJTalNiYWJBVDhrUmktM3FUT2k0eWJ4SHJBdHNCdDVnNmUtUklSWnVsOU01X1NLcjVqQmhiRHFZNk7SAZgBQVVfeXFMTlVZMGMxWGMwdXg3SktMZ0JMSmZacFR1Z0g2WlFBZXZscVBvck9qYmdDa01qMFlJUEVCNjhaX1VIMkVKdkV0OERYYkRpWTdkQU96SDEzX0NXbFppN0hUMG9waHlEbHdwd05YQXM5UUZXV3J3cno2TzZpNjBhcG9zaUwtQ21zU05rWWdYVExsZFJlOERuQzNSSzI?oc=5 |  |
| kifrs | crowe.com | K-IFRS 제1118호 영향 관련 사전 주석공시 모범사례 마련 \| 한울회계법인 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE13d18yem9ReWp0R1hMQXhJaVctcGpyTzgxRm9XSXBNOXZxcnNZaDhfZVgzajBhR0gwNm9EQnBmZElrWWhsQ01mbE05dzc5NmVWbksxVVE5STk?oc=5 |  |
| kifrs | asiatoday.co.kr | 밀양시, 내년 예산 ‘일반회계’ 기준 1조원 시대 개막 - 아시아투데이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE02S0pLVk1XNmQxZkt1M2lsRngtMWZFaFJxQmEtdmdPUWFWOEt0c01jdDVzZGdWNDQ0dlphdDlxOHlMa3MtOEIwcFlsa0c5c1d5eWxEeU9sVDBuaDBMcTZMQVpONlk4ZlF4NVd1RWVB?oc=5 |  |
| kifrs | ntoday.co.kr | 영업이익의 재정의…15년 만에 바뀌는 기업 성적표 - 투데이신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE9BdG9oM2NYdjRkZ2hCei1KdS1jcmtfbWI5TDU4SXVTenRVV1kzdkZIVFh1VWN6aGpWTEhRWWNGQ3VoT2tEeFN6cmNUWXhkd3hkd0d5NFpiZGJjR21tMkswMEdfWjVzTzdibV9V0gFvQVVfeXFMTUhOdGRDLTZTVGZPbHBEdDZJZUhhWVFRVl9QZmxDZ3d5YTFhSHlCczFuTEx6RklFcUV0aXVGVHpIZ0xkU2JaaDhCXzlMdFNMU0RoZHViYmJhZmlBOWNnYnhYSDltOGE3VDdhdkwzMDdZ?oc=5 |  |
| kifrs | joseplus.com | 회계기준원, KSSB 공시기준 파일럿 테스트…전문가 TF 논의 착수 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE1RaUpIeDFhcmlxZnNlRzdmaGpSQlVFSmNZVW5SZEE1a3JEQVEtQzc0MGJBWlg4dVRiSF80ZmREakM4NGVqbTJYcFhQNURTVV9DZ0J5T3JBd2TSAVNBVV95cUxQVXlNZWU5R19CVWs4MUZ3S3lnTEhGRGxmTlZCcXcwM1I2RkpwMWhDN2x0TkNkTlhyaGdKZ0FoZmU1T1BxRElhZ1N3M09ZaTJqTDAzYw?oc=5 |  |
| kifrs | edata.ekn.kr | [기후경영 포럼] 윤나영 한국회계기준원 팀장 “온실가스 배출량 측정, 조직경계·산정기준부터 따져야” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9ZZ1ZfbmRGdGQ3aVVyQ2xjN3FLdlVieXNqNW85MXdCeEd6M0ZLT2ZDTUU3RnVid2xTQ2NXUVR4RDNsVGRWQUJUN3BSb0FhN3A3U0ZKbjNYd29fX19vVFE?oc=5 |  |
| kifrs | opinionnews.co.kr | 美 증권위, 엔비디아 회계 처리 방식 조사 - 오피니언뉴스 | https://news.google.com/rss/articles/CBMickFVX3lxTE9WeVlZRG8wdjhmVjFaMHYwQjNRcS1HbGhGc0RfQWF3eWJhb2FreXd2WjBtNDF6Q3pBZHdsT2Rlb1VQVWdkczF2ZDJXMkQyMzJSR0FtR1lXTkI4cmtlM090V2RMQWVBcndYX0YwcHhBb1hzQQ?oc=5 |  |
| kifrs | donga.com | 차액가맹금 줄소송과 재무제표의 침묵[기고/김진욱] - 동아일보 | https://news.google.com/rss/articles/CBMidkFVX3lxTE5zUFg0OWxBNDZzdm95b19JdmhudVVOdk9zREVXam9sMkJ2NzB2bjlyTUhLUm91anJMYWZuaVFGamUwMGY0Zmk2VHBLNmcybmIzamx5eGhvRkZ0TDdTOUt6ZWVCV3NmSG9SMXlOVmNuZU8zNnVNalHSAWZBVV95cUxNazdhTXZ5aksxR3ctbTVwUklUX19CR2JMN0pyYzNXOENFSDgyN1hnZk9pR2lrZFRmZ1FKWUY2UzBobU1BdEFmRmVaYS01OElLT2RQcld6amR1UzNnVDNQR242UG5yZWc?oc=5 |  |
| kifrs | yna.co.kr | 금융위, '회계처리 위반' 해태제과·관계자들에 13억 과징금 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBJYkpxaXBTcjhUQkZPcHVfay1mQnptQXRhMklhUVNBQ3VSZy1WYWpzeVp4eGdkMmF2bHhDclR6ZHMtMnNJQlNWYVFmb2tsWWxYYndaTEFrcVVHZUnSAWBBVV95cUxPelVLaldNY3hnelFDQzFqaVY0UDBDX3EwY2xkU0QzS3JBc0JBUm5STlFaVlhxRnlpN0FmbXNSQjdEd28zTXFCQWctb2JYN3JLWGZQcUZFdEM3MzJtOFhTTlk?oc=5 |  |
| kifrs | safetimes.co.kr | 금감원 20년 걸리는 상장사 회계감리 주기 '단축' - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBha2RUM2lwVUQ5SnFaQTFFXzdRR3o4YmpPUDlmVVI4SmE1X1g5bHY3RFBFLVFtaUloX2hZak9BWlFmVEdaYXFpNlByLVl6cWNkRm1qQW1FYzJaNGw1Tm5nUUVQNmp0TXQxSWttQ0MtVdIBc0FVX3lxTFBQbDRmNi1JeE9xeGoxSEtpZEN6b1lHUTV2QXlLUldNSDQxYmh2Njc0eXZzb1IzNWZwNzVUdjdpZXFZS3Q1NndQYi1aOVl3d0pFQkhEX1ptQTkyNmpFS1I1VllGTGZaZUdNTHZpSHNPVDRkdjQ?oc=5 |  |
| kifrs | joongang.co.kr | 기준 바꾸니 27조 흑자가 적자로…새 회계기준에 지주사 ‘비상’ - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE4ybk5IZk1jY3dMRTE3a21sWnlBZ0RYcVpPYnduMW56UzJhek1fellTTEdkMmJSelc1LVBIME55clJXYko5Z0lnbkpEakVFbmVkdmdzbHB3?oc=5 |  |
| kifrs | snmnews.com | [현대제철 IR] 3분기 요약 별도·별도재무제표 - 철강금속신문 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBOWWEyWll4OHFHeG9MWHUyNUdYbksxcnRhZ09jQlFBdE9RUkJnRDk3d0RoWWtQSWhQcGpXU0gyNmJqZF9sUEpORjNDWVhKNkRQZnltamhiVXQzeUFjVDRXZzVvLUlCeEVkZnc?oc=5 |  |
| kifrs | yna.co.kr | 감사 전 재무제표 제출 위반 76건…전년보다 24건↑ - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9lODhfd3R3TUpXOFZneW5tMjJ0OEVEeXBMWExHS1F1MzNOdExVUlNsdTFwYVpFZTRxLXNTZzZoZzRmQnhhYW5ZZlhtUjJJM1M4YXA0ZWNCbU5ubzjSAWBBVV95cUxNUWMwYlBCMlpvS2R1a2dOaVdCYkRqcE04YXNwb0JCSC0xb3NSc05OM194Z2dCcVhiSFU1elMzQklVZHNCc2dtRG1wMk5kSTJmMW1rVWZWdDFQcjZrZFVRTno?oc=5 |  |
| kifrs | ebn.co.kr | '감독회계 포획'에 갇힌 K-IFRS17…보험사 회계 착시와 주주환원 훼손 | https://www.ebn.co.kr/news/articleView.html?idxno=1729955 |  |
| tax | 한국세정신문 | 세무사회 "카드 매출 세액공제 현행 유지…전자신고 세액공제 원상회복... | https://www.taxtimes.co.kr/news/article.html?no=278009 |  |
| tax | 한국세정신문 | 조세심판원 "재산세 납부 의무자가 반드시 종부세 납세의무자는 아냐" | https://www.taxtimes.co.kr/news/article.html?no=277875 |  |
| tax | 한국세정신문 | 111일 만에 전입신고…실거주 확인 땐 취득세 감면 | https://www.taxtimes.co.kr/news/article.html?no=277876 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(67) 대도시 내 부동산 취득세 중과, '형식' 아닌... | https://www.intn.co.kr/news/articleView.html?idxno=3000354 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(64) 토지의 무상사용과 재산세 비과세의 실질 | http://www.intn.co.kr/news/articleView.html?idxno=2054488 |  |
| tax | 매일경제 | 내년부터 중소개발사 게임제작비 세액공제 | https://www.mk.co.kr/article/12222826 |  |
| tax | 매일경제 | 분식회계와 법인세 환급 [이창희의 국가, 기업, 조세] | https://www.mk.co.kr/article/12222128 |  |
| tax | 이데일리 | “형 집이 왜 내 집이야?”…잠깐 얹혀살았을 뿐인데 '재산세 2배'[세금... | https://www.edaily.co.kr/News/Read?newsId=01079126645650312&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 서울경제 | 승용차 개소세 보전 예산 ‘0원’…국내 생산 세액공제도 공회전 | https://www.sedaily.com/article/20119059?ref=naver |  |
| tax | 서울경제 | 與, SK ‘트리니티팹’ 지원 기업 법인세 감면 추진 | https://www.sedaily.com/article/20118946?ref=naver |  |
| tax | sejungilbo.com | [법인세법] 정부안 대비 주요 수정내용 상세본 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1ucXhPYy1mZkxZcm1NQ0lpMXpkRGtDemY1bElpc1paanVhOFJqaTUxYjFxcFNOUHFYWXcwQjBpV1Q4a0doNmlXZGR2MkhNNUtXcXh2a2FhaEsyb01ZZmo3ejlUbzRqSHhkMXpSMw?oc=5 |  |
| tax | newsis.com | [단독]적자기업도 생산세액공제 혜택 받나…정부 "직접환급·제3자 양도... | https://www.newsis.com/view/NISX20261202_0003892498 |  |
| tax | dailypop.kr | [알쓸신잡] 청년미래적금 비과세 변경…월세 세액공제 1400만원으로 확대 | http://www.dailypop.kr/news/articleView.html?idxno=105226 |  |
| tax | news1.kr | 증안펀드 손실 나면 법인세 깎아주나…재경부 "금융권 요청 땐 검토" | https://www.news1.kr/economy/trend/6371691 |  |
| tax | taxwatch.co.kr | 작년엔 안 됐는데 올해는 된다?…연말정산 체크포인트 | https://www.taxwatch.co.kr/article/tax/2026/11/27/0001/naver |  |
| tax | news.tf.co.kr | 다가오는 LG家 윤관 '법인세 불복' 2심…'세금 회피 검머외' 꼬리표 뗄까 | https://news.tf.co.kr/read/economy/2395881.htm |  |
| tax | e-platform.net | 국내생산세액공제 대상에 전기자동차 추가 | http://www.e-platform.net/news/articleView.html?idxno=107467 |  |
| tax | sejungilbo.com | 이건태, 도시철도건설용역 부가세 영세율 2030년까지 4년 연장 추진 | https://www.sejungilbo.com/news/articleView.html?idxno=61246 |  |
| tax | koscaj.com | "하도급받은 공사액보다 더 큰 세금계산서는 가공거래" | https://www.koscaj.com/news/articleView.html?idxno=327682 |  |
| tax | sejungilbo.com | 사무장에게 상호 빌려주고 세금계산서 발급한 회계법인…심판원 "가산세... | https://www.sejungilbo.com/news/articleView.html?idxno=61223 |  |
| tax | fieldnews.kr | [단독] 국세청 조사대로 법인세 낸 인천공항공사, 4년치 환급 거부 뒤집... | http://www.fieldnews.kr/news/articleView.html?idxno=33316 |  |
| tax | updownnews.co.kr | 기아, 현대카드 포인트 부담분 부가세 환급 불발…"결정 존중·소송 취하... | https://www.updownnews.co.kr/news/articleView.html?idxno=319665 |  |
| tax | dnews.co.kr | 도시철도 영세율 연장 입법 ‘잰걸음’…JTX·수도권서남부선 세 부담 ... | https://www.dnews.co.kr/uhtml/view.jsp?idxno=202611181437550170654 |  |
| tax | sejungilbo.com | [판세] 과세기간이 다른 여러 국가의 소득, 외국납부세액공제 계산방식... | https://www.sejungilbo.com/news/articleView.html?idxno=60678 |  |
| tax | sejungilbo.com | [판세] 사업 관련성 없는 지출의 매입세액공제 여부와 부가세법상 '수입... | https://www.sejungilbo.com/news/articleView.html?idxno=60677 |  |
| tax | sejungilbo.com | [절세톡톡] 일시적2주택 취득세, 용도변경도 종전주택처분일까요? | https://www.sejungilbo.com/news/articleView.html?idxno=61088 |  |
| tax | kyeonggi.com | 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9VUkZjcmNGVThXaXFwdlpfS0pUVjVMQXJMYUJ4YnF5TVo0SjRHcXZiekNScnkzeWhaT25kWkhFTlhabGZZdmxnSllpU2YwWG53YjFfT3lzUWlSMkE?oc=5 |  |
| tax | contents.premium.naver.com | [2026 세제개편] 지금 안 팔면 세금만 4.5억 더 냅니다. 등록임대 아파트 매도 골든타임 총정리 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMiigFBVV95cUxQWDlDRG51cXFJa0EzNEE4QzMwY1RIQ0IyanVjZ1V2ZG14Qzd5a2x1Z3lZRnU1b1Y2N3Mtakx0eUFHTVhnODNXNWlJYzVrVml3aFJmUzhiMmJSLTNJRjZCblBkRmZhekwyTjBtM1NOTkplVU01QkZ6NnBucnBZTnNrXzZ4Z3E3TktILUE?oc=5 |  |
| tax | news.tf.co.kr | 추미애표 지방세 개편 시동…4년간 14조1000억 원 재원 확보 입법화 - 더팩트 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE5SUHhJNDhtLW90RXdYQ1BHN0FJeE5ZX3BvV2MwTjBpQjFjNklDcWJLNVozb3lVZi1ySkhaYzVMMDY5a05LY2dwaU1XVm9ZeUVrdF96Y0VwVTQtT2_SAVZBVV95cUxOVWlaanZoOGhvOHJ3aWhjbWNfb2lqR1lpNWpXZFNiWmdpTTByRG8wN2dkeGZmMi15T05xMUN3NnFubFlVM1pDcmdpRkdZSnJYR3FkUHExQQ?oc=5 |  |
| tax | sejungilbo.com | [절세톡톡] 매매계약에 따라 상가로 용도변경후 양도한 경우 부가가치세... | https://www.sejungilbo.com/news/articleView.html?idxno=59962 |  |
| tax | the-today.com | 미국 보수 세액공제 막힌 구본성…쟁점은 근무지... 왜? | https://www.the-today.com/news/articleView.html?idxno=93441 |  |
| esg | ESG경제 | ESG 공시 확대 요구한 국민연금…정작 투자 활용 기준은 불투명 | https://www.esgeconomy.com/news/articleView.html?idxno=17621 |  |
| esg | 한국경제 | ESG 공시 표류와 RE100 위기…한국 경제 골든타임은 지금[기고] | https://magazine.hankyung.com/business/article/202611172333b |  |
| esg | biz.chosun.com | [2026 ESG] 선우희연 교수 “지속가능성 공시 인증, 국제기준 기반한 ‘... | https://biz.chosun.com/stock/stock_general/2026/12/02/43IWLCRWZBDO3KLQLYO6ONHA4U/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| esg | fetv.co.kr | 하나금융, CDP 기후변화 대응 '리더십 A'…탄소중립·ESG 공시 선제 대응 | https://www.fetv.co.kr/news/articleView.html?idxno=314620 |  |
| esg | biz.chosun.com | [2026 ESG] “기업들 ESG 공시 준비 막막…내년 상반기까지 인증기준 확... | https://biz.chosun.com/stock/stock_general/2026/12/02/R2VXKC7IVBE6RAMERDOLRXUN2Q/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| esg | m-i.kr | 정년연장에 ESG 공시·산안법까지…재계, 규제 부담 커진다 | https://www.m-i.kr/news/articleView.html?idxno=2025619 |  |
| esg | netzeronews.kr | ISSB, 스코프3·금융배출량 디지털 공시체계 개편 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5maUMwMVNPaE1tN2tMRVlnUDQxMk5JVmhTNjFxVVVLRk80cVlhb0M5NlNMWkVPTVNucmhZQzZra3p3YWVEUGZMYzFRNTkxOWpSVVpiLTJab2JONUUtckJBV2oybXd3U2FSZmfSAW5BVV95cUxPeTk2RGtlRWlNb1QyT0pZUFBKTjItWXlUNGVKaW8xRUlYSmY5NWp1N1ZVQ0RkR0tqWmxndHctRS1EbXRwdndjcTF4cTBwdWJiU3VnNUdkeWlIQjFTLTBobWJNOENnZzJYNWpQT1VhQQ?oc=5 |  |
| esg | kpenews.com | [ESG전략] 사회공헌 프로젝트 인정 한화호텔·최신 ESG 공시 기준 적용 ... | https://kpenews.com/View.aspx?No=4328948 |  |
| esg | hansbiz.co.kr | ESG 공시 입법 지연…2028년 거래소 의무공시 대안 부상 | http://www.hansbiz.co.kr/news/articleView.html?idxno=887652 |  |
| esg | energydaily.co.kr | [초점] 환경정보 공개가 '기업 경쟁력'…ESG 공시·EU 공급망 규제 대응... | https://www.energydaily.co.kr/news/articleView.html?idxno=205428 |  |

## excluded:nonprofit (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | CPA뉴스 | 한국공인회계사회, 『공익법인회계기준 실무사례와 해설』 발간 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFB1T0FfdnRKR0ExSkF3WmpfeE04WFlIc0Y2bFNSOGRxS3g1Um1uUjJycWgwUHk4a3hsd01DZnM1SzI1NGlmd3dQQk5TT3ktQklMWFg4aEd5OEZZbzdIVExsdUdsWTFfaFVl?oc=5 |  |

## excluded:other_industry_tax (44건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | khan.co.kr | 전기차 세액공제 ‘수출분 제외’…소비자가 체감할 가격 정책이 관건 | https://www.khan.co.kr/article/202612021630011 |  |
| tax | lawtv.kr | 중국산 공세 막으려 서두른 전기차 세액공제... 통상 분쟁 불씨 가능성... | https://www.lawtv.kr/news/articleView.html?idxno=61581 |  |
| tax | newstomato.com | 전기차 생산세액공제 시동…공제액·외국산 배터리 변수 | http://www.newstomato.com/ReadNews.aspx?no=1322651&inflow=N |  |
| tax | news.bizwatch.co.kr | 국산 전기차 세액공제 가시화에도…여전히 복잡한 셈법 | https://news.bizwatch.co.kr/article/industry/2026/12/02/0007 |  |
| tax | ilovepc.co.kr | 대당 250만원? 400만원?... 국내산 전기차 세액공제, 첫 단추 뀄다 | https://www.ilovepc.co.kr/news/articleView.html?idxno=61531 |  |
| tax | 한국경제 | “국산 전기차 점유율 추락” 세액공제 승부수 | https://magazine.hankyung.com/business/article/202612023466b |  |
| tax | newsis.com | 국산 전기차 배터리 리스 2년간 허용…핵심부품도 생산세액공제 | https://www.newsis.com/view/NISX20261201_0003890801 |  |
| tax | sidae.com | 중국 전기차 거센 공세, 250만원 생산세액공제로는 못 막아 | https://www.sidae.com/article/2026120109073982670 |  |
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
| tax | 조세일보 | 전기차 부품도 생산세액공제 인정… 전기차 감가상각비 상향도 | http://www.joseilbo.com/news/news_read.php?uid=580882&class=7&grp= |  |
| tax | view.asiae.co.kr | 실거주 1주택 종부세 공제 14억…전기차 생산세액공제도 재경위 통과 | https://view.asiae.co.kr/article/2026113019051408016 |  |
| tax | biz.chosun.com | 전기차도 국내생산 세액공제… 가상자산 과세는 2년 유예 | https://biz.chosun.com/policy/policy_sub/2026/11/30/47WJOP4KXZDATNLKJA7WY7FXIA/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| tax | kbmaeil.com | 추경호 시장, 車부품업계 건의에 중앙부처 직접 설득…전기차 세액공제... | https://www.kbmaeil.com/article/20261202500617 |  |
| tax | srtimes.kr | 정부, 전기차 살리기 총력…배터리 리스·세액공제 도입 | http://www.srtimes.kr/news/articleView.html?idxno=219286 |  |
| tax | news.tvchosun.com | 전기차에 생산세액공제·배터리 리스제 도입…중국차 공세에 '가격 방어... | https://news.tvchosun.com/site/data/html_dir/2026/12/02/2026120290123.html |  |
| tax | fieldnews.kr | 정부, 전기차·핵심부품 생산세액공제 적용…배터리 리스제 한시적 허용 | http://www.fieldnews.kr/news/articleView.html?idxno=33598 |  |
| tax | delighti.co.kr | 정부, 전기차·핵심부품에 생산세액공제…배터리 리스제 한시 허용 | https://www.delighti.co.kr/news/articleView.html?idxno=126031 |  |
| tax | seouleconews.com | 정부, 전기차 지원 생산까지 확대…세액공제 신설·배터리 리스 도입 | http://www.seouleconews.com/news/articleView.html?idxno=95388 |  |
| tax | view.asiae.co.kr | 中 저가 공세에 밀린 K전기차…정부 세액공제·배터리 구독으로 반격(종... | https://view.asiae.co.kr/article/2026120210120790788 |  |
| tax | financialpost.co.kr | 세액공제·배터리 리스·보조금 재강화…국산 전기차 49% 점유율 반등할... | https://www.financialpost.co.kr/news/articleView.html?idxno=304473 |  |
| tax | livebiz.today | 전기차·부품 생산세액공제 도입하고 배터리 리스제 허용...정부, 산업 ... | https://www.livebiz.today/news/articleView.html?idxno=207143 |  |
| tax | ddaily.co.kr | 정부, 국산 전기차·배터리 '생산세액공제' 도입… 2000대 배터리 리스 ... | https://www.ddaily.co.kr/page/view/2026120209155129871 |  |
| tax | cstimes.com | 정부, 2030년 전기차 200만대 생산 목표…생산세액공제·데이터 규제 완... | https://www.cstimes.com/news/articleView.html?idxno=730293 |  |
| tax | m-economynews.com | 전기차·핵심부품 생산세액공제...배터리 리스제 도입 | https://www.m-economynews.com/news/article.html?no=73864 |  |
| tax | ohmynews.com | 국산 전기차 살리기 나선 정부... 국내 생산엔 세액공제, 소비자엔 배터... | https://www.ohmynews.com/NWS_Web/View/at_pg.aspx?CNTN_CD=A0003290411&CMPT_CD=P0010&utm_source=naver&utm_medium=newsearch&utm_campaign=naver_news |  |
| tax | ziksir.com | 정부, K전기차 경쟁력 회복 총력…세액공제·배터리 리스·자율주행 규... | https://www.ziksir.com/news/articleView.html?idxno=155423 |  |
| tax | biz.newdaily.co.kr | 국산 전기차 점유율 50% 붕괴 … 생산세액공제·배터리 구독으로 반전 ... | https://biz.newdaily.co.kr/site/data/html/2026/12/01/2026120150413.html |  |
| tax | yna.co.kr | 전기차·핵심부품 생산세액공제…배터리 리스제 도입 | https://www.yna.co.kr/view/AKR20261201187000002?input=1195m |  |

## excluded:related_news_attached (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 | https://www.edaily.co.kr/News/Read?newsId=01207046645650968&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 관련 보도로 붙음: 2026년도 K-IFRS 제,개정 내용 설명회 개최 |

## excluded:similar_news_merged (130건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | mediapen.com | 2029년부터 연결내부회계관리 자산 5000억 이상 상장사로 확대 | https://www.mediapen.com/news/view/1141513 | → 대표: 연결내부회계관리제도, 2029년부터 자산 5천억 이상 상장사로 확대 |
| icfr | 이데일리 | 금감원, "내년부터 자금부정통제 공시 전면 시행"…기업 내부회계 관리... | https://www.edaily.co.kr/News/Read?newsId=02981526645674256&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 대표: 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 |
| icfr | seoulfn.com | 금감원, 내부회계관리제도 적용 확대···자금부정통제 공시 전면 시행 | https://www.seoulfn.com/news/articleView.html?idxno=644461 | → 대표: 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 |
| icfr | srtimes.kr | 금감원, 자금부정통제 공시 전면 시행…연결내부회계 적용도 확대 | http://www.srtimes.kr/news/articleView.html?idxno=219153 | → 대표: 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 |
| icfr | view.asiae.co.kr | 연결내부회계 확대·자금부정통제 의무화…금감원, 내부회계제도 유의... | https://view.asiae.co.kr/article/2026120110525828354 | → 대표: 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 |
| icfr | newsfc.co.kr | 금감원, "자금부정통제 공시 전면 시행"…기업 내부회계 관리 강화 | http://www.newsfc.co.kr/news/articleView.html?idxno=82873 | → 대표: 자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용 |
| icfr | dailian.co.kr | 2029년 연결내부회계관리제도 확대…자산 5000억원 이상 상장사 대상 | https://www.dailian.co.kr/news/view/1721808/?sc=Naver | → 대표: 연결 내부회계 의무, 2029년 자산 5000억 이상 상장 지배회사로 확대 |
| icfr | hansbiz.co.kr | 2029년 연결내부회계관리 확대…자산 5천억원 이상 상장사 대상 | http://www.hansbiz.co.kr/news/articleView.html?idxno=889148 | → 대표: 연결 내부회계 의무, 2029년 자산 5000억 이상 상장 지배회사로 확대 |
| icfr | sateconomy.co.kr | 상장폐지해도 내부회계관리 의무 남는다…자산 규모 따라 적용 기준 달... | https://sateconomy.co.kr/news/view/1065585630008907 | → 대표: 연결 내부회계 의무, 2029년 자산 5000억 이상 상장 지배회사로 확대 |
| icfr | pointdaily.co.kr | 금감원, 내년부터 횡령 예방 내부통제 공시 전면 확대 | https://www.pointdaily.co.kr/news/articleView.html?idxno=328176 | → 대표: “횡령 방지 내부통제 공시 확대”…금감원, 기업 회계관리 강화 |
| icfr | newspim.com | 금감원, 기업 횡령 방지 위한 내부통제 공시 전면 시행 | https://www.newspim.com/news/view/20261201000369 | → 대표: “횡령 방지 내부통제 공시 확대”…금감원, 기업 회계관리 강화 |
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 | https://www.intn.co.kr/news/articleView.html?idxno=3000418 | → 대표: 한국회계기준원, 투자자 전문위원회 확대 - intn.co.kr |
| kifrs | greened.kr | 새출발기금, 회계처리 오류로 과거 손실 600억 늘어…재무제표 다시 작성 - 녹색경제신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5VWExRb21kWUZMSWk4d0NUUVpqQ3UzQXdtOHZzY3QybEJ1Vk9NbDhVQ2RaWVlISUY2bE9tQkg4clltVEVfLWFvcm9PMDNicHdvdV9FNzIybVZoN3JtdXlTemRHZmxzc1Z1?oc=5 | → 대표: "재무제표 정정 또는 고의·중과실로 손실 내면 이미 지급한 성과보수 환수" - 한국세정신문 |
| kifrs | koreancenter.or.kr | 올해 두나무 흑자·빗썸 적자…"배경엔 회계기준 차이" - 연합뉴스 한민족센터 | https://news.google.com/rss/articles/CBMidEFVX3lxTE83blp1VndyUEJCa05jNlVoSUdtRU1OYlFKaUt1WmppdDZyRGlyTi1qakJncnloR3NFWGE1ek9tTm00Y3NxOHlHWEZJQUk5WG1XNzR6eHJlaXJWQjd1VVBScHh5YmpLU1NNVGlpYUhmdnlPdmRz?oc=5 | → 대표: 올해 두나무 흑자·빗썸 적자…"배경엔 회계기준 차이" - CPA뉴스 |
| kifrs | 일간NTN | 증선위, 셀바스헬스케어·대우산업개발 회계기준 위반 적발 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE9tQmxSTkNsdGZjelBnMlcyWUpmYWszeEtOdThRZmlyeXl5cUJERjd3WEx2WGpIRWxSZEl1bXNLYTV0R0c4VnRtR0xIN2sxZTh0QzY5bVdkd2RaQnFZTzRNdmZ2RHNwZmx1WXc?oc=5 | → 대표: '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - CPA뉴스 |
| kifrs | dailymedi.com | 셀바스헬스케어, 회계기준 위반…외부감사인 2년 - 데일리메디 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE4xaVlFekdIcGhMSndrR09HejgtSUlJY2ZodnRYRFpUTjhZRi11Q0JSbVBnUTA4RHhFNF9BQThOQVh4b0R4VE5qUVliV3hFVmItRUJadHZnLXZfX1N1b01Xd0hfdjF3QWpI?oc=5 | → 대표: '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - CPA뉴스 |
| kifrs | newspim.com | 증선위, 셀바스헬스케어·대우산업개발 회계처리 위반 제재 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE5xVHFZUm5oMzU2dGxzZ1ltTnpaS0pOQl90cm9vRGh1Q0NGTzFRVVhpSVlhWkZMaGlxZ1NENzVSRkZ2Ykt5WEtzYUdmZVZ4TkFCS0Y3OHlXOG9EZWsy?oc=5 | → 대표: '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - CPA뉴스 |
| kifrs | yna.co.kr | '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBlWi1sVUpRM1UyVkI4d0pnT1VOb2JFQ3V4NlE3SnExYU9DelBONXhGcHMtdUNSaklsTGs2d3Fhb3k5VmIxSlNZVFpjbUJYclJGRlhmcVREcHFlMFnSAWBBVV95cUxNNW9pWS1jTjF5WWIxYXFySEh2NlFuaFVfdVE0S2RBVWhFU0gya0RGRE55dlR3WnNXUTJCQThVMlF0UzJtR2Q0QUJPd2o5c2FHQzUwLTFsdFBMMnJuOV85QkI?oc=5 | → 대표: '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - CPA뉴스 |
| kifrs | 머니투데이 | [단독]IFRS "PRS는 한국만의 문제"…당국, 파생상품→대출 변경 속도 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE0waVgzWVE4aTVUSEY3b2I5azFxQU9WMzItdFlUdEc0ZnVKUkVCWkV6a01jUlVVSUFVOWR6SHNvdjR1dW96NlpGOXNMcGdvM3p0d3l6Ty1fY25LOHRkd1U0QlU1ZlVudmUt0gFuQVVfeXFMT0E1QnpKUzA0TVZzWmF0dmdGa00tSEJ4TFFpS0JlWDIwLVVkNmU0MWNyRElNVWZEUXhaT3NaVmdxYXdxSElNMkhUQUZxeU01R0duS1JZY2pRSkNBT044Yzk2VEptUDRBNzlRMW56bkE?oc=5 | → 대표: "PRS는 대출" 금융당국, 회계처리 기준 손본다...기업은 자금조달 '비상' - 머니투데이 |
| kifrs | asiae.co.kr | IFRS, PRS 회계처리 판단 보류…금융당국 기준 정립 예정 - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE9qR0lJOW5aYXN4Uk9LXzVwR1NYZFJaSFBCYjZDeWRnbi1BNVQ3OWh4ek4zNFlIelotdThfZ3BGVUF4WV9UU1VaaUkxUmVIV0c3bi1TbmJFQmZBeXNFRlZsNg?oc=5 | → 대표: "PRS는 대출" 금융당국, 회계처리 기준 손본다...기업은 자금조달 '비상' - 머니투데이 |
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - 이데일리 | https://news.google.com/rss/articles/CBMigAFBVV95cUxQNWxObDM0QWZ5cW5EbS1oVXFjTnVDaUF2SXljLVNvaGw3TDBzekI2X1VibEcydm8wdGZaYkU4aTVGMHhGOER6NEh6YWc2aTBnQ1I1eXVNSXNjYjN1U1FEU0RSSlBGMTRONzh6S01SZzFKRExBak5SLTIzT0xxeG0wcw?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | ajunews.com | 금감원, 내년 새 회계기준 시행 앞두고 K-IFRS 설명회 개최 | https://www.ajunews.com/view/20261130073816481 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | ajunews.com | 금감원, 내년 새 회계기준 시행 앞두고 K-IFRS 설명회 개최 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBSWUhzU094bmMyaHd6Q0tUUWYyZ1gwVkVFRkRHOVRGa1ROYWFjdGVjbGpyb3oxZU8xajV2Q1dhSUM5b3NMeVFHNUN0SFQtdmw1SVlTQ19hLS1DQdIBWEFVX3lxTFBQbnkwYS10LXE3Wk1YalRUbTA5ZnZreEN3eVpEaFhXX1lQVzFUMVBQMnRnN29FNmxQQXFuUFpiVFZnVWNvN3RWZ3RiZXJtTTdaY1VRUU9OckI?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | jeonpa.co.kr | 금감원, 회계기준 제·개정 설명회 - 전파신문 | https://news.google.com/rss/articles/CBMiakFVX3lxTE84bFRpYTU3b1duQzQ5X1NBUWxCcXBuNG9fV05odkRSekxkQmE0T25hc1Z0QXVTMmZNZ0YzaFRJTFd5azVMOFZwVHdoZGNYM216YndsVFNjX1ZpZm9wcG83N3FnWmk3d3kyckE?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | dailian.co.kr | 실무사례까지…금감원, K-IFRS 제·개정 내용 설명회 개최 | https://www.dailian.co.kr/news/view/1720784/?sc=Naver | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | yna.co.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 | https://www.yna.co.kr/view/AKR20261128054000002?input=1195m | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | view.asiae.co.kr | 금감원, 내달 K-IFRS 제·개정 설명회…선착순 각 350명 | https://view.asiae.co.kr/article/2026112716555610618 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | asiae.co.kr | 금감원, 내달 K-IFRS 제·개정 설명회…선착순 각 350명 - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1aVkV0UmNheFNlVjdRUFkwa0F5bzJfZnJCZDlrSEJwZHp5WjN6cENMN1RidFhuQ19KVTBYVDV3SjlwNzF5NkdkOVc2SFR5SW9wcVNiU1JVdFpLZndra3VpMA?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | dailian.co.kr | 실무사례까지…금감원, K-IFRS 제·개정 내용 설명회 개최 - 데일리안 | https://news.google.com/rss/articles/CBMi-AFBVV95cUxPa1loaFFPVjBZZmxoSk5KclJDZUxSeTJrMFdnTGVpaHRxNUZiMzhKNk5HVHdMcHl3cmRGZWRLc2lsdXNYQTZ6VUpWVmRPQWh2elM0eWV6eGx6cUJqX2J1VFpJYmhZSWRpWTFuTi1kY0VvVjd4Unl3ZmNyVjdHRUEtNXlWUzZfR19kWGtpYjEyUnZCdWppSGJFMkYxcUl3ZldybHM1YmNEcXp0d2JSOUZ0Y3hBNnoyWHFybGpkRTc3VGZWSGVCNnhKbHlGVl94UmRpRWJUTERrQmZvRGdZelJwa05mMUQtLUlMYlRFSlF3ZUtyV09xRGxxWA?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | econovill.com | “내년 회계기준, 어떻게 달라지나”…금감원, 내달 K-IFRS 설명회 - ER 이코노믹리뷰 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5yYlRNMEZRampHZjFkSHBMd0dybVlsY0d6SFV6TlFSSmtTTFl2OV9kSWk1NVZsejFmT250RC1hOWNIY2N2dVdodDRVV01RRnlXZHdDNG50QVRwRDd5c0g4UFdDSWNIT2dFQ3J2Zg?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | econovill.com | "내년 회계기준, 어떻게 달라지나"…금감원, 내달 K-IFRS 설명회 | https://www.econovill.com/news/articleView.html?idxno=758832 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 | https://www.newsis.com/view/NISX20261128_0003887122 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | 2news.co.kr | 금융감독원, 내년 K-IFRS 제1118호 시행 대비 12월 7일·14일 회계기준 설명회 개최 - https://www.2news.co.kr/ | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9BLXB0cXMtTmVuYXRYTHZCWFM0X29teW5ObkxPeW14SzE3Y3pMTkdxWmhoM2l5ZFZ0XzZWTTdkemc1VWNJOXg3QWZ2djdEaktZbE4tckc4YXY4U0xPQTRzV1NVMXdCRmps?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1OV0dfRDczcDMwdGljSGJHd0JmRWp6d1U3SzZfMHhaTGM1c1IxV0phY0JES0J2THVlVGpoSUU0REotUW41RTBnS1phOEdOT0U5Z1pPbGxENHFuY1dncWtNYtIBeEFVX3lxTE9OZE1oLUU0R1RQcjEzdWxfNXFzQlh0SlU5czdEMHJqOFVWZUhIcWtvRXM4QjhETEVvbXVzNEZyT0VINXh6TkRDd29zWlhxUElCSEM2cUJRMF9lLXBmSGkwdWZ6TzBWcVd0LWpSSGxpeTByaW9sOUt1Tw?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | pointdaily.co.kr | 새 'K-IFRS' 도입 대비…금감원, 내달 제·개정 설명회 연다 - 포인트데일리 | https://news.google.com/rss/articles/CBMicEFVX3lxTFAySDhGdWZHcmIzSG5Gb2ZDN0dzMFNHLVNsWC1iUENvQmlXeWJhM2lGOHZsV1Z6NkMwMVlLaFpTaEJXQlVaRjhIMl9ONG9yc1MxeDV1WktQRVdzYnBkamFWTWNwcUxfQ202QkxEQkxpM2vSAXRBVV95cUxNcXVOdzlST3ZMVXoxd2QwZ1ZjYnQwSVpOZWNveXAtUjQxVW5DYWZoZlVFSndiV1NsS0J2MER0SHp1dnNEYTNDblZGOXlSaFlnWkphZlM5Z3hFTHJwN2RuVlk0aHJZQTQ1d3FEaXlCeUsybjVOWQ?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | tradersunion.com | 금융감독원, 2026년도 K-IFRS 개정 설명회 개최 - Traders Union | https://news.google.com/rss/articles/CBMilAFBVV95cUxQNlJ5RjJTaXJrOV9feXNCRUNiRGxPaEtkdy1RaFFXR2w2a2xLcmo2WGxWZDVRWTAyRmxGalgzVGM1OWxBY3VGRkVzencyYjA1MldnZ29pQ1RzekJVSFFxNzZHTjdRRGQwdUh5cUZKVFVlVVlTTkx6RGctUFNhLU1YNlRPSm84VGdGbXFZaUdwU3JORnZJ?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | pointdaily.co.kr | 새 'K-IFRS' 도입 대비…금감원, 내달 제·개정 설명회 연다 | https://www.pointdaily.co.kr/news/articleView.html?idxno=327957 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | asiatime.co.kr | 금감원, 내달 회계기준 개정 설명회…실무 대응 지원 | https://www.asiatime.co.kr/article/20261127500383 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | news1.kr | 금감원, 내달 K-IFRS 개정 설명회…기업 회계 실무자 등 대상 | https://www.news1.kr/finance/financial-policy/6369594 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | news1.kr | 금감원, 내달 K-IFRS 개정 설명회…기업 회계 실무자 등 대상 - 뉴스1 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBxU3lva0d3WDJRcHlZSXlHNXlWSlZjY3hxRGZaZ0ltUVEtWm5IUjZZbi03X0JwOHk4V2NoX1U4TmVNX1ctUFNRTE5uc1B6RjBOVHl3MGNGTkdXN080Nl9oeEExUQ?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | asiatime.co.kr | 금감원, 내달 회계기준 개정 설명회…실무 대응 지원 - 아시아타임즈 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE50NjJXOU02Y05zWWRsR2VwTHFLUmJvYi12Wk1fMUtCTURzQWNheVNkeGNjdFdjNllvZVBrX291VWtXTl9iMzhLLWFFUmpmVjd1MG9tcjNBODFBYUJnVmc?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | mediapen.com | 금감원, 내년 새 회계기준 시행 대비 설명회 개최 - 미디어펜 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE80dGNxVlhWZnZzWC1RRkVqbzROekU5MjM2Qi1FZnQ0Q1V1cTZjSVhCcVpZSW1QakJrcUV4cVdEYVNrblJoTjBRVFZmYTh4OUhYVTF3RtIBWEFVX3lxTE13ejNXVnNXOTZxT0xIR19sZHZRcXU5OHdDMkdjTHdYMmliM0xKdkh3a1hqRTVtT3NsV1hRY2JHeWFSUjltWVhVSVNVbkw0OUtxNzNGaXJaQ3Q?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | etnews.com | 금감원, 2027년 새 회계기준 시행 앞두고 설명회 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE9qQUZNQldEb2hZX2RCblF2QUxCSlRuRC12Z0JRNTV5V1JkMTRaaWdSQnVNcEctZkp0RktKcS1ZcHlqSXFZSG9LR2dfcXJZZw?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | etoday.co.kr | 금감원, 내년 새 국제회계기준 시행 앞두고 기업·감사인 설명회 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE0tenNoWWpQV1pCTkEzR09lU1MtdUlkcFR0Q21xVndvOW9lNV9mWklja3pBd0liVEFDNzc0Mkczc3VWQm5rMV9xeUw2WTBGVnpfV0lDSQ?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | joseplus.com | 회계기준원, 투자자 전문위원회 12인으로 3인 확대. - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFBIaHFndzBsVnRHVzdQV1VGLU5QRjdIQWhfYVFmdkdmeHN5eDVISTNPcTcwZ0kwRnM4MkhVU2U3c0pJQUp4T3hTdVFSVlhfa2hvcW9XR3BiZkzSAVNBVV95cUxPUUwzT3BBMUs4SXl3UGVheW11Rmlad25HcEpRMnpBZFU2aE8tZEtkdUhWMlF3Umt0Rm1ySXpJVHFzWjhHc3gtWHdTeGtfS1Q3M25POA?oc=5 | → 대표: 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... |
| kifrs | view.asiae.co.kr | 화우, 장석일 전 금감원 전문심의위원 영입…회계감리 대응 강화 | https://view.asiae.co.kr/article/2026112613375378875 | → 대표: 화우, 장석일 전 금감원 전문심의위원 영입…회계·감리 대응 강화 [로앤비즈 브리핑] - 한국경제 |
| kifrs | news.bizwatch.co.kr | 상장사 회계감리 20년에 한 번꼴...이찬진 금감원장 "획기적으로 줄일 것" - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE05dWV0Ul9JcGNYOFN2b1drODJqNzNLNnRfMGNXYngzODk3d0I0eS10dTJJWHZ1VEZzZDRqRDRVOXFOM3M4RGFaRnlURGV0c3NwZDFsMnIxZUQ4U0RKMVVTZ2tlUjBBbHZPeFE?oc=5 | → 대표: 이찬진 금감원장 “20년 회계 감리주기, 3~5년으로 단축할 것” - 마켓인 |
| kifrs | newspim.com | 이찬진 금감원장 "회계 감리주기 단축 추진…고의 분식회계 무관용 제재" - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE5idmFUaEJWUEF0bEdzNWl3dDVETFREdHFUdTVkNHBYeGFiSm0xSVhQYWh6MGlzd1JtUmNsTWJfNWRnYVdMUm04aTNuZ3dHNjNWNkF4OC1MVVZ2eVBa?oc=5 | → 대표: 이찬진 금감원장 “20년 회계 감리주기, 3~5년으로 단축할 것” - 마켓인 |
| kifrs | newsfc.co.kr | 이찬진 "회계 감리주기 단축 추진…고의 분식회계 무관용 제재" - 금융소비자뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBFeTBXbnppVWZjMjFvakZqTVo5QU9XTC1mU2lxaFN4RjBGX18waGhEN2swclR4SG1uenltVXBTMUt2cXZrMk4xLUxoMEVVVkpFTGs4ckhGY2lka3ZkdlhUZW94TlpCUVdpSEE?oc=5 | → 대표: 이찬진 금감원장 “20년 회계 감리주기, 3~5년으로 단축할 것” - 마켓인 |
| kifrs | dnews.co.kr | 이찬진 금감원장 "상장사 회계감리 주기, 20년→ 美3년·英5년 수준으로 단축" - 대한경제 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1fbUk5RzFyejJNVjBxbGxhVHB3Z01UczUzTFZ1YlUxZXlwVEc3VzVaVHNuQ2FfT1BwaVRRNVVOV2hGeGF0ZWwydDNXWVNtRk5SeEFWc3hZd29QY1VxTHdZQno2cXpQZDRZZmtZVVZvSFIybWdf?oc=5 | → 대표: 이찬진 금감원장 “20년 회계 감리주기, 3~5년으로 단축할 것” - 마켓인 |
| kifrs | joseplus.com | 회계기준원, IASB 위원 초청 K-IFRS 제1118호 ‘재무제표 표시와 공시’ 세미나 개최 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFBOTGZHQncyWkZkNWphSDRhUGV1S3ZSNDYxWmxtRVpVUkV4SzVxaGV0eWZ1allzUnJ1REVBTXBsY1BLcGpoVU9JblZRWjZQcy1MSFh4Ym5RWEnSAVNBVV95cUxORWdjXzk0bGwzdHhMMzJMQjNCWm5Rb0xxTWctc2lOaFZmQ215Tl9iZS1ZTGlwckpUTjBmUnVmQ2h1V0ZEdHQtUHJrOUhBZEtCUnJ5QQ?oc=5 | → 대표: 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE9nRjdudGFRU2U4Ung3OGVXVWFnQ0xuLWFpZjhQVWxVbV9iZWwtNURvem1KX3EzbWttUnRRYVpXZC1sZW5iLXNWdGdwSGZZbjVwODUyRFpiQnZZbkQzRjFDcHNGUQ?oc=5 | → 대표: 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 | https://www.tfmedia.co.kr/news/article.html?no=208000 | → 대표: 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 |
| kifrs | biz.chosun.com | 내년부터 K-IFRS 1118호 도입…금감원, 기업에 사전준비 주문 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxPem92cmstLVM2NjhYa25fWHlES3J3TUVqeVhTY3NLQll6UzlHZEdXQmpEaExhNjNyVnN6b1ZBX3h4cVpxZGdoXzdjTzZpUGRITTg0SUE2YzZzX1EwX0MwYkkybTNXM3N2dHVXZE4zaklpTTRpQlVSdUxMbmtVZE5HVlJPTmVlQ0Jv0gGcAUFVX3lxTE9DSDQzaEs3Uy1kRTEtZ0QwdWRwMzVPdXpWMTdlT1JpaGVrejNyMlIwZXg3cFdGTGlqb0lZVmhMZkl3djNuNy1BbE5FTVRxRmYwdGdveHY1X3hRSVFLSFdDVmVJaEE2TE5YX3lpZ2lPTFdpZWN2YTIyT1JIUWwzOVpVRU54RDRFa0Q2OWYtZWZlQ0VzMC1saXZlRUNUTA?oc=5 | → 대표: 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 |
| kifrs | yna.co.kr | 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9HdzNlalNOQ0Z1V1Bvc3htT0dPUTdRUG9xQWtTZmx4Ty1YdGRVNHEwZHM1RmZnMDNNYy1ta3k4Rkp4c1c5ak5abFRaemlkMVJxSndadFVYbXBWV2PSAWBBVV95cUxNMmJYczY2eWxWNlcybDIyMGlQbFJleWNWRUZJMi1Sb0V5d2EyTzlWcm5mbER2WXdzOGpRQ0JHREtubElCVl9PV3ZtN1I0N0JYTmpfY19YYjhPZkQxelRwM0o?oc=5 | → 대표: 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 |
| kifrs | insnews.co.kr | 금감원, 내년 새 회계기준 시행… 기업 준비상황 점검 당부 - 한국보험신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5PTnlLYzlLQklteE1MaW50MjZwRV9RQkRtZDAyal9rdVpCc1pvNXk0M2tCS2hLOVpFa18tVDFmd0VQTDh6bmVBZGR3dkdIU1VFR0ZrWWFrOFpRRkZ1a0Z1eUxsNG9UOG5ncjZF0gFvQVVfeXFMT3dydTBxd2xRSzI3ekVzdF9GVEdtakV1TURuT0VTOEFSbkloTURQV0UzX0F2NWk2MVFqYVBFaDdZN0M2V2xTOGhwR3N1RTB6QnNWUlhNLU9RNkVEbUpmZk12cXlUb3NXUmJJc2dWcFFn?oc=5 | → 대표: 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 |
| kifrs | dhdaily.co.kr | 내년 K-IFRS 제1118호 도입 앞두고 기업 혼선 - 대한데일리 | https://news.google.com/rss/articles/CBMia0FVX3lxTE0wM3RhZzFMWlZuajAxa0kzU29yekNKVU9yZVNKeXR0Z2p2STZlRDgwQkFOVDBndGg1Y2FFSExwRHdRcWpIeVNxUnJsSV8wenJNWktTVTk4MWlOTEU4ZWl0S194ejhHYjlhalBz?oc=5 | → 대표: 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 |
| kifrs | g-enews.com | 금감원 "내년 K-IFRS 제1118호 본격 적용…기업들, 점검 철저히" | https://www.g-enews.com/view.php?ud=202610130814147179923c501012_1 | → 대표: 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 |
| kifrs | viva100.com | 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 | https://www.viva100.com/article/20261202500859 | → 대표: 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 |
| kifrs | yna.co.kr | 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 - 연합뉴스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1RRUxnaDhnRDVEcmpfT3NIa3pFOTBVQzFrV09id0x2andEakxzbGF5S0N1NGhjaUFHN1hWQ1A5aklyTEctc0dKZ0s1WE9QbHJDVmpRUGJfeVpTbmVhSWNBQ9IBYEFVX3lxTE1RRUxnaDhnRDVEcmpfT3NIa3pFOTBVQzFrV09id0x2andEakxzbGF5S0N1NGhjaUFHN1hWQ1A5aklyTEctc0dKZ0s1WE9QbHJDVmpRUGJfeVpTbmVhSWNBQw?oc=5 | → 대표: 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 |
| kifrs | yna.co.kr | 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 | https://www.yna.co.kr/view/AKR20261202067000002?input=1195m | → 대표: 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 |
| kifrs | mediapen.com | 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 | https://www.mediapen.com/news/view/1141837 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | etoday.co.kr | 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공... | https://www.etoday.co.kr/news/view/2655696 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | g-enews.com | “상장 유지하려 매출 뻥튀기”…금감원, 회계심사·감리 지적사례 11건 적발 - 글로벌이코노믹 | https://news.google.com/rss/articles/CBMihwFBVV95cUxNZ0JiZW9mTnJyNWZLQWpTT0pDcjY1dTdCOTFFb2daQWRtbGloWVNjZjNibU9sazk5OWpTUmc2Z29WNzBYQVN4UWtYZ3lZLXRvTE42MDdoUl9XT0RtUTlaQWUtTHhHcU1vMWN0NzhvY3JpV1R1RnBkc3NLQmlZYWk2YVJrUmhqRXc?oc=5 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | news1.kr | 관리종목 피하려 매출 뻥튀기…회계심사·감리 지적사례 공개 - 뉴스1 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBSVHV4U1hPNEgta0RWOHZ0ejVqU21KVVZ1RmZWc2U0S2xMX19rVkpXYllSOGNzcjNkMHNNaVV2cFZjMW91el80NWREWHJZeXZZM0dXdllMelduVkFwT29rek5aOA?oc=5 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | srtimes.kr | 금감원, 상반기 회계심사·감리 지적사례 11건 공개 - SR타임스 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTFBFR1hnWEotcFNaZkFZMTJSNkw2bWR5ODJkeG1YZ2tZaVViZzRiWElfS0ZfOHhSdEhMSEthc2c1UDZxcEVFTkJPd1FSX3hzM1RNdHV4M1hoQUZWWW1iaXhneDA1M2JsT2fSAWtBVV95cUxPeURKRnpYSmZfTm1JVW9mM1lkWFN2bktTWjdod1BiWlNQUmw2eTUwdFZEUy1JcVVXNkRPaHNsREdzb0ZKYWZSNHBBdEJ5dlFPd0Q2eklZZ3hjUlprUEoybkpSb3NNS1pVdkdPMA?oc=5 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | g-enews.com | “상장 유지하려 매출 뻥튀기”…금감원, 회계심사·감리 지적사례 11건... | https://www.g-enews.com/view.php?ud=20261202151400494923c501012_1 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | news1.kr | 관리종목 피하려 매출 뻥튀기…회계심사·감리 지적사례 공개 | https://www.news1.kr/finance/financial-policy/6373458 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | srtimes.kr | 금감원, 상반기 회계심사·감리 지적사례 11건 공개 | http://www.srtimes.kr/news/articleView.html?idxno=219278 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | dt.co.kr | 관리종목 피하려 매출 부풀리기…상반기 회계·감리 지적 사례 공개 | https://www.dt.co.kr/article/12098433?ref=naver | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | asiae.co.kr | "매출 부풀리고 재고 수량 조작" 금감원, 회계감리 위반 사례 11건 공개 - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SQy1nVi01ZVVhZlRoZTV3MlFJLXZfR2MwQkNBZDVLMzZSQ1plUldGZVpuVVZDLVJ0MXBmYVQ0WDJFdnUybGdtZERSMjlGSzlnOFFlQTUzYnVrTFhNQTVzYg?oc=5 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | pointe.co.kr | "연결서 손상처리하고 별도선 누락"…금감원, 2026년 상반기 회계감리 ... | https://www.pointe.co.kr/news/articleView.html?idxno=88755 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | view.asiae.co.kr | "매출 부풀리고 재고 수량 조작" 금감원, 회계감리 위반 사례 11건 공개 | https://view.asiae.co.kr/article/2026120209124294393 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | news1.kr | 회계기준원, 김재호 회계기준위원회 상임위원 선임 - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9jNF96eUhmdy1yQzZuUmJkd3E5anQxVmQ0YW1LVFlWbVE5aHdfeDdLYml5M3RfaFhvbEhHZWRpM09ySlZvcFhRMHEwazdVSmNFSmdlRTR1MEFBclZER2E4?oc=5 | → 대표: 회계기준원, 회계기준위원회 상임위원에 김재호 회계기준실장 선임 - 조세플러스 |
| kifrs | futurechosun.com | 회계기준은 제각각, 보고는 중복…‘회계기본법’ 제정 목소리 나와 | https://futurechosun.com/?p=163501 | → 대표: 회계기준은 제각각, 보고는 중복…‘회계기본법’ 제정 목소리 나와 - 더나은미래 |
| tax | naeil.com | 세무사회 “신용카드 매출 세액공제 현행 유지해야” | https://www.naeil.com/news/read/610811?ref=naver | → 대표: 세무사회 "카드 매출 세액공제 현행 유지…전자신고 세액공제 원상회복... |
| tax | dailypharm.com | 매약 비중 큰 약국 세부담 피했다…카드세액공제 현행 유지 | https://www.dailypharm.com/user/news/345217?REFERER=NP | → 대표: 세무사회 "카드 매출 세액공제 현행 유지…전자신고 세액공제 원상회복... |
| tax | 매일경제 | "전입신고 늦어도 실거주땐 취득세 감면" | https://www.mk.co.kr/article/12214810 | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | news1.kr | 조세심판원 "첫 집 전입신고 111일 만에 마쳤어도 취득세 감면 인정" | https://www.news1.kr/politics/president/6360765 | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | biz.sbs.co.kr | 조세심판원 "전입신고 늦어도 실거주 땐 취득세 감면 유효" | https://biz.sbs.co.kr/article_hub/20000347776?division=NAVER | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | yonhapnewstv.co.kr | 조세심판원 "전입신고 늦어도 실거주 땐 취득세 감면" | http://www.yonhapnewstv.co.kr/news/AKR20261120103447oGO | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | yna.co.kr | 조세심판원 "전입신고 지연돼도 실거주 확인시 취득세 감면" | https://www.yna.co.kr/view/AKR20261119156700001?input=1195m | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | taxwatch.co.kr | 111일 만에 전입신고…취득세 감면 인정된 이유 | https://www.taxwatch.co.kr/article/tax/2026/11/19/0002/naver | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | 이데일리 | "세액공제 한도·고가 1주택 세율 뒷전…기본공제 14억만 부각" | https://www.edaily.co.kr/News/Read?newsId=03660486645674584&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 대표: 가상자산 과세 2029년으로 2년 유예…월세 세액공제 한도 1400만원 |
| tax | smedaily.co.kr | 내년부터 중소 게임업체 세액공제 | http://www.smedaily.co.kr/news/articleView.html?idxno=366916 | → 대표: 내년부터 중소개발사 게임제작비 세액공제 |
| tax | gametoc.co.kr | 중소게임사 제작비 10% 내년부터 세액공제 받는다 | https://www.gametoc.co.kr/news/articleView.html?idxno=113616 | → 대표: 내년부터 중소개발사 게임제작비 세액공제 |
| tax | it.chosun.com | 내년부터 중소 게임사 제작비 10% 세액공제… 국회 상임위 통과 | https://it.chosun.com/news/articleView.html?idxno=3000000002301 | → 대표: 내년부터 중소개발사 게임제작비 세액공제 |
| tax | techm.kr | [테크M 이슈] K콘텐츠 수출 주역 '게임' 세액공제 길 열렸다...내년부터... | https://www.techm.kr/news/articleView.html?idxno=157963 | → 대표: 내년부터 중소개발사 게임제작비 세액공제 |
| tax | tfmedia.co.kr | '자사주 소각 주주환원 인정' 조특법 개정안 국회 통과 여부에 증권가 ... | https://www.tfmedia.co.kr/news/article.html?no=209418 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | koscaj.com | 국회 재경위, 세법개정안 15건 의결···도시철도 건설용역 영세율 대상... | https://www.koscaj.com/news/articleView.html?idxno=327758 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | newstomato.com | 게임 제작비 세액공제 첫 발…투자 부담 완화는 미지수 | http://www.newstomato.com/ReadNews.aspx?no=1322705&inflow=N | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | gamemeca.com | 게임 제작비 10% 세액공제, 중소업체부터 물꼬 텄다 | https://www.gamemeca.com/mv.php?inflow=naver_s&gid=1784600 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | kpenews.com | 중소 게임사 개발비 부담 낮춘다..제작비 10% 세액공제 국회 문턱 넘어 | https://kpenews.com/View.aspx?No=4338257 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | dailian.co.kr | 게임업계 숙원 '제작비 세액공제' 첫발…국회 상임위 의결 | https://www.dailian.co.kr/news/view/1722153/?sc=Naver | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | thisisgame.com | 게임도 제작비 세액공제 받는다… 중소 게임사 10%, 2027년부터 적용 | https://www.thisisgame.com/articles/433662 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | tleaves.co.kr | [기획] 게임콘텐츠 제작비용 세액공제 첫 도입 물꼬…중소 개발사 숨통... | https://www.tleaves.co.kr/news/articleView.html?idxno=10233 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | news1.kr | 게임업계 숙원 '제작비 세액공제' 첫발…중소 게임사 10% 공제 | https://www.news1.kr/it-science/game-review/6372315 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | game.donga.com | 게임 제작비 10% 세액공제안 상임위 통과…2027년 중소 게임사 대상 | https://game.donga.com/125366/ | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | etoday.co.kr | 중소 게임사 제작비 10% 세액공제…국회 상임위 통과 | https://www.etoday.co.kr/news/view/2655434 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | zdnet.co.kr | 게임 제작비 세액공제 길 열렸다…중소기업 10% 공제안 상임위 통과 | https://zdnet.co.kr/view/?no=20261201152223 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | digitaltoday.co.kr | 게임 제작비 세액공제 첫발…중소 게임사 10% 공제 추진 | https://www.digitaltoday.co.kr/news/articleView.html?idxno=719650 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | theviewers.co.kr | 게임 제작비도 세액공제 받는다…중소 게임사 개발 부담 완화 | https://theviewers.co.kr/View.aspx?No=4338193 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | sateconomy.co.kr | 중소 게임사 제작비 10% 세액공제…모비릭스·썸에이지 등 주목 | http://sateconomy.co.kr/news/view/1065620590472970 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | ajunews.com | 전기차 세액공제 신설·종부세 공제 14억원…세제개편안 재경위 통과 | https://www.ajunews.com/view/20261130190020203 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | etnews.com | 중고휴대폰 세액공제, 국회 상임위 넘었다…2028년 시범 적용 | https://www.etnews.com/20261130000318 | → 대표: 중소 게임사 국내 제작비 10% 세액공제…조특법 개정안, 국회 재경위 통... |
| tax | newspim.com | "'용인특례시 JTX 사업' 영세율 적용 확대"…세법개정안 상임위 통과 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9kM00wTHZPRVlZVEhJX3c5Q1dGdUtSNDZBR3pNMURNNFNoT1ZuSlpFNTFMQjdoUm1hVlFKRkRrSVl4Tnk4b1pUOGJxOVFFMlpGTG9lSThqd0h5RWZj?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | hanaronews.kr | 용인 JTX, 철도용역 부가세 영세율 적용 길 열려…세법개정안 상임위 통과 - 팔당유역신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1TU2N3bm9VNHBqLS01UVJETzJCQTR0S0ZpcGVtQUlyZnFvQ3JwMW9zcll4ZkJiaHpVVWFZazZtT0RBNDNkOXNKMkpWeUxGNFlhZTNQc2NVYjlGVm1NVkhsZ1BJVmFrUmVNNlZF?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | dongbangilbo.co.kr | 용인시 JTX '부가세 영세율' 길 열렸다…세법개정안 국회 상임위 통과 - 동방일보 | https://news.google.com/rss/articles/CBMic0FVX3lxTE53X3JWMzVwa0U2XzZQMkVXLXRoS2hkdG1NemlMNzd4WUNILUp4LVI3a0loOThvM0FnRW95akZ6RDJYMHlOVXdKMUgwZ0hiZTNHYXllT29VSFRYdmU5UFM1VHdVbEh2bWhqYlVtYnZYYVFwSjA?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | asiatoday.co.kr | 용인시, 중부권광역급행철도 사업 ‘청신호’…부가세 영세율 적용 세법개정안 상임위 통과 - 아시아투데이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5sUS00a0JkZnhWREFEVmZOVEhXWHRlWnB5X2V4NGlmcVFPZDJIS0loX3RtRWY1WldvMzZZR1ZjN2ktODI0Q0FRWGlDVmRkUExSc2UxbThGZl91R3BTZHdJY1RNMFJxVmdPOGhoT0tB?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | nbnnews.co.kr | 용인시, JTX 사업 부가세 영세율 확대 세법개정안 국회 상임위 통과 - 내외뉴스통신 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9DX1NEZTZOajV6TldrN0x5cllJN0F4TlRyMlZkYWRQOWo2SFQxYTFnOG5jWUpVa3F5ZmxKMG9kSklkZTN0Z2FtMTlUOC1Zd1N0bU1GMENyZF95aFhFdWM5Yl85RDdYZFlSWDVuV9IBcEFVX3lxTE1zbUpNbEJfbm9NS0hrQWF6ajY5eWdKbnJMUDk0TzdudkxoNUE3UUFlb01BUmNVeVUtS3h5Mk83WTRLdmVHU2pWUzcyc1lvbDkyTG81UEo4ekNWMm4xLUJrN21qNFVVemZyOWR6UG1vQ3E?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | etnews.com | 이상일 용인시장 건의한 'JTX 영세율 확대'…세법 개정안 상임위 통과 | https://www.etnews.com/20261201000453 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | news1.kr | [속보] '전기차 국내생산세액공제' 등 세법개정안, 野퇴장 속 재경위 통과 - 뉴스1 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5CbDBsY3YwWVZWTG52QmVQcWp3Z1dzTlNJVDRkcktYM3ZrOExhZjdNUDFSSllEaVY4MTVGb3I4NFhCWnd3a1ppemVVbU8zWFdja3VqUVhUc2dGZw?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | thebestnews.kr | 용인특례시, 중부권광역급행철도(JTX) 사업 ‘청신호’…부가세 영세율 적용 받도록 세법개정 - 더최고신문 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5OdGNNRVlCN2FEM19zM2ZPanZuaUxkZUJ2RExzanRKZDhkQ09XVTVsU2pCNnVwdWNRc3VfZFhuZ1YtWDVWdWNoNWlWWENUY0RwWk1sbmNYbDgydUNXSUxVZjhjMGd3T0puRlZ0aUJLb2PSAXBBVV95cUxOTnRjTUVZQjdhRDNfczNmT2p2bmlMZGVCdkRMc2p0SmQ4ZENPV1U1bFNqQjZ1cHVjUXN1X2RYbmdWLVg1VnVjaDVpVlhDVGNEcFpNbG5jWGw4MnVDV0lMVWY4YzBnd09KbkZWdGlCS29j?oc=5 | → 대표: 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 |
| tax | biz.chosun.com | [단독] 세액공제 못 받는 적자 K-배터리…정부, 직접환급·보조금 검토키... | https://biz.chosun.com/industry/company/2026/12/02/CTWR25SWCRBBHNOGKLPJ2FFKAU/?utm_source=naver&utm_medium=original&utm_campaign=biz | → 대표: [단독]적자기업도 생산세액공제 혜택 받나…정부 "직접환급·제3자 양도... |
| tax | etoday.co.kr | JTX 부가세 '최대 9000억' 피할 길 열렸다…이상일 건의 9일만에 상임위... | https://www.etoday.co.kr/news/view/2655461 | → 대표: JTX 부가세 부담 완화 길 열려…진천군, 7000억 절감 기대 |
| tax | news.ifm.kr | 추미애 지사 '지방세제 개편안' 국회로…지방소비세율 25.3%→40.3% - 경인방송 뉴스 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE0yTlpFX243TktMVXNrRWxyUGF4ZjVRNUMzQ1J6Vm5JTFhYM3BLR04zNjFGWkVMeXp5SG9JTE90WHZnajloQkRXNjB6dl82eC1tWURISjV5d3BjYXM2c1FWNVdON0vSAWhBVV95cUxNNWdtNnZSYW0wN0hDR2QzUFRuNFVVOE1WeFBlTXZnSDNjRVRKa2ZaWW5pNHZkbnNkLXZ1b3B6UXRNc0N6NGJWTWpPYXR6RFFXdTllcUNYVFVPMWlJeVhoZmxRT1FXenhNZg?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| tax | suwon.com | 추미애 지사 제안한 지방세제 구조 개편안 국회 입법 절차 돌입 - 수원신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE0wNzAwdTRPSEJuYmlseURxMU1ZcTdCNHBWNURCTmF6NHJwVlhHNnBaT0RTMlREZkNRZ0V1VHh0XzFDa1BrMDRtanRnbU42TmI5QWpqRnBDNzFyNXR1dUtEUjRfSFNCdw?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| esg | 임팩트온 | 美 강제노동 규제 따르다 中서 제재받을 수도…공급망 실사 딜레마 | https://www.impacton.net/news/articleView.html?idxno=30917 | → 대표: EU 배터리 공급망 실사 완화…면제기준 5배 확대, 대기업 협력사 관리 의... |
| esg | 이데일리 | ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5RU3E5Sy1HWThETU15X0xDOC1lRWxRekFqTkNkcTZCaWdSVUhOcFl3Q0IyN25TREtMVGxQNWUwZ0haU0lOWG9fVmF4TG9YWUZmbC1udmtibzNVU05KNVZmMlpnT1lISEtwOS1ocXE5dmNiVVU?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | amenews.kr | “ESG 공시 의무화 대비 탄소관리·법적 리스크 대응 시급” | http://amenews.kr/news/view.php?idx=68947 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | hankookilbo.com | 2028년 ESG 공시 의무화… 기업들 탄소 관리·법적 리스크 대비해야 - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE0wLXdUWE9raFJpckwtOEVyTGpQenBUNXZDWW16UzdCTmJXeEZJemZZZmgtSF9mdkd0YWx4VVliNXRWeXg0NXEwYzFJSE5ZbFFlc05XaXl0X040ckdIVGdOSVJpU3d3eVdiX3dfem9B0gFzQVVfeXFMT2gwblVWcWk3dXVRN1lDY2w1Qy0wZFcxd0F6UUxFclhsYkJzTW11eDlxNjZ3TF9xWnNQSlZFeHZFWmptRlQ0bnFvcFhzMnNETG4taEtWVkFaZGVWSEVkMmxhVF81U19pV29uWFZYWExpM3BtZw?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | newsis.com | "ESG 공시 의무화, 법적 리스크 선제 대응해야"…대한상의 콘퍼런스 개최 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1HREZHS3JxYURCOUFFYXlEaS12STdMWlJ3dl9nemtaZmt0b3dwTk52bFhKaGpuVWVyVkg2UW1uamJRRDNjT0JtV0JJb2t3ZkhtYTdYY1VWcTI1U3JRR3NVX9IBeEFVX3lxTE5oa09FeDhNRWJsUXRHUWU2V205RGRxanlERzJidnA1Nkpfa2s3aEpaUjNINndaRWdWY1d6TmluWmJWYkUzVm4wT3d4SFpNQ1VjTFRMRm1XV0FKQ0gtVV9pQ290dkpFTlA4TVoyNGR5Z3JiRjJoNU1lTA?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | viva100.com | 1년 남은 ‘ESG 공시’ 의무화⋯ “법적 리스크 점검 서둘러야” - 브릿지경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFB0dGxDZVRaSHdaRHA2TGkyeERzR0xHTzdCUllqdzdXZDFiRXVMcm5VMVN3WV9vc3Jma0dic2NwWkhKamU2QUlZNm0xbXBZVUNvUGVya2xyZmhLZw?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | worktoday.co.kr | ESG 공시 의무화 1년 앞두고 기업 대응 본격화 … “탄소 데이터·법적 리스크 대비, 지금이 골든타임” - 워크투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1icnNKdThDejJkT0JHNXN5eU1kYjNoWTIyRHMxeWw1TmpCODBuLW1EU1hFeUFYbjc0aHZWSVRvcTNCdEQ2T1VyTnRCR2phVEgtWllhYTF3R1IyN284LWpEOEdiS19KMnNfcjFMMw?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | dailian.co.kr | ESG 공시 의무화 1년 앞…기업들 "탄소 데이터·법적 리스크 지금 대비해... | https://www.dailian.co.kr/news/view/1721438/?sc=Naver | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | worktoday.co.kr | ESG 공시 의무화 1년 앞두고 기업 대응 본격화 … "탄소 데이터·법적 리... | http://www.worktoday.co.kr/news/articleView.html?idxno=92902 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | g-enews.com | 1년 남은 ESG 공시 의무화…"데이터 체계·법적 리스크 점검 서둘러야" | https://www.g-enews.com/view.php?ud=20261130083639310427fa31d75c_1 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | efnews.co.kr | 2028년 ESG 법정공시 의무화 ... "탄소 데이터·법적 리스크 대비, 지금이 골든타임" - 파이낸셜신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTFB1YkttX1ZxZzM3VUJmRGZXYjRBUXB1S1B2WkVDNTB4TElrX0NtSzdQR1BvTGRVNl9JbnJmdWZVMEk2RTV0cS1KN19yTDJoSWZ3M1FfN2tpSXhXMDAyc2hodmZMdXNFQldOVE9Z?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | biz.chosun.com | [2026 ESG] 김이배 덕성여대 교수 “지속가능성 공시가 규제돼선 안 돼…... | https://biz.chosun.com/stock/stock_general/2026/12/02/PC52QDERRZGJBJKMHITADBLTKE/?utm_source=naver&utm_medium=original&utm_campaign=biz | → 대표: [2026 ESG] 선우희연 교수 “지속가능성 공시 인증, 국제기준 기반한 ‘... |
| esg | biz.chosun.com | [2026 ESG] 최운열 한공회장 “지속가능성 공시 인증, 재무정보 감사 체... | https://biz.chosun.com/stock/stock_general/2026/12/02/2CDQ7WO66VCUPL2FH4FWMN2UTE/?utm_source=naver&utm_medium=original&utm_campaign=biz | → 대표: [2026 ESG] 선우희연 교수 “지속가능성 공시 인증, 국제기준 기반한 ‘... |

## excluded:smb_only (6건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | newsis.com | 카드결제 보편화됐는데…소상공인 3조원대 세액공제 못 줄인 이유 | https://www.newsis.com/view/NISX20261202_0003892714 |  |
| tax | 일간NTN | "소상공인 지원 위해 '세액공제 축소 정책' 국회가 원상회복 해야" | https://www.intn.co.kr/news/articleView.html?idxno=3000613 |  |
| tax | tfmedia.co.kr | 세무사회 “소상공인 핵심 세액공제 유지·원상회복돼야” | https://www.tfmedia.co.kr/news/article.html?no=209334 |  |
| tax | 조세일보 | 세무사회 "소상공인 신용카드 매출 세액공제 유지…전자신고 세액공제... | http://www.joseilbo.com/news/news_read.php?uid=580716&class=10&grp= |  |
| tax | gnmaeil.com | 부가세 간이과세 2억원으로 상향 추진 | http://www.gnmaeil.com/news/articleView.html?idxno=598793 |  |
| tax | imaeil.com | 부동산 중개수수료 요율표는 상한…부가세 10%, 간이과세 중개업소는 4... | https://www.imaeil.com/page/view/2026101018554473359 |  |

## excluded:standard_setter_governance (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 한국회계기준원 | 2026년 제9회 지속가능성기준위원회(IFRS 재단 정관 개정 공개초안에 대한 검토의견) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1133 |  |

## collect:event_announcement (28건)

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
|  | 금융위원회 | 합병 등 기업조직개편의 공정성을 제고하기 위한  「자본시장법 시행령」 개정안 국무회의 의결(12.1) | https://www.fsc.go.kr/no010101/88283?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 정책브리핑(국세청) | 연말정산을 더 편리하게, 일괄제공 서비스 이용 안내 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791934&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
| kifrs | 머니투데이 | 상장협, 코스피 회계담당자 워크숍…K-IFRS 1118호 대비 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5xekt1ZklkaEpObnJKV2FodzNpM3llSkhNZGRlLUwtVkVadjRYTklkdUw5dXlJT2hlcmVmbWlrQXNLRWtISmxhTkptNEFta0xwME5TYzJHaXJvS3BJUENQVEZhTXB5TWd40gFuQVVfeXFMTTMwUzJUVEhQd3hReUl6d3otd2wzdVMyUUZLNERKdl9hRHN2SmU0aXZ0N1pyMjhmc05tSlp1UExpVy1HclJJR1BCcG00dTlRLTJ6RXNiSzVEYzFEdWhndXRNWHlxTVVTUVhQWmkzR3c?oc=5 |  |
| esg | cnbnews.com | 한국산업단지공단, '글로벌 탄소 규제 지속가능성 공시 컨퍼런스' 개최 | https://www.cnbnews.com/news/articleView.html?idxno=1025994 |  |
| esg | smartbizn.com | 한샘, ESG 공시 기준 선제 반영···지속가능성보고서상 2년 연속 수상 | https://www.smartbizn.com/news/articleView.html?idxno=160624 |  |
| esg | thepublic.kr | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 강화 | https://www.thepublic.kr/news/articleView.html?idxno=328481 |  |
| esg | news1.kr | "ESG 공시 정교화"…KCC, 지속가능성보고서 12년 연속 수상 | https://www.news1.kr/industry/sb-founded/6366089 |  |
| esg | thefirstmedia.net | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 고도화 | http://www.thefirstmedia.net/news/articleView.html?idxno=214593 |  |
| esg | thefirstmedia.net | 한샘, 지속가능성보고서상 2년 연속 수상…글로벌 ESG 공시 기준 반영 | http://www.thefirstmedia.net/news/articleView.html?idxno=214622 |  |
| esg | the-pr.co.kr | KCC, 지속가능경영 12년 내공…보고서상 연속 수상 | https://www.the-pr.co.kr/news/articleView.html?idxno=63488 |  |
| esg | bizwnews.com | KCC, '12년 연속 우수보고서상' 수상…"지속가능경영 경쟁력 입증" | http://www.bizwnews.com/news/articleView.html?idxno=153071 |  |
| esg | newslock.co.kr | 한샘, 지속가능성보고서상 2년 연속 수상…ESG 공시 기준 반영 | http://www.newslock.co.kr/news/articleView.html?idxno=140912 |  |
| esg | news1.kr | 한샘, ESG 공시 투명성 인정…KRCA 2년 연속 수상 | https://www.news1.kr/industry/general-industry/6365297 |  |

## collect:incident (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | digitaltoday.co.kr | 휴림로봇, 회계처리기준 위반 항소심 무죄 판결에 검찰 상고장 제출 - 디지털투데이 | https://news.google.com/rss/articles/CBMie0FVX3lxTFBUQnU5NXltRk1KMEFvVGxsdVd0blR3ZWRuRnlKZTB1STVoeFJ3aGhUSGhnMTI5R2JYZjVWVC1oUkxnZF9XdDEwTVE3Q0c0Y0lYNVR6R0ZaTkF4anc2OWFRWER0WG5lTUNocFZrYVRSdVZWb0F0ckhyRnk0dw?oc=5 |  |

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
|  | 재정경제부 | '26.11월 소비자물가 동향 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080117&menuNo=4010100 |  |
|  | 재정경제부 | 물가관계차관회의 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080113&menuNo=4010100 |  |
|  | 재정경제부 | 산업 경쟁력 강화 및 민생 안정을 위해  내년도 할당관세 추진 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080110&menuNo=4010100 |  |
|  | 재정경제부 | 비상경제장관회의 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080112&menuNo=4010100 |  |
|  | 재정경제부 | 「전기차 산업 경쟁력 강화방안」 발표 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080111&menuNo=4010100 |  |
|  | 재정경제부 | 한일 양자간 통화스왑 연장 계약 체결 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080102&menuNo=4010100 |  |
|  | 재정경제부 | 전략경제자문단 에너지분과 현장 방문 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080091&menuNo=4010100 |  |
|  | 재정경제부 | '26.10월 국세수입 동향 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080086&menuNo=4010100 |  |
|  | 재정경제부 | '26.10월 산업활동동향 및 평가 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080090&menuNo=4010100 |  |
|  | 금융위원회 | 가상자산시장 시세조종 혐의자 수사기관 통보 - 제21차 금융위원회 정례회의(‘26.12.2.) 의결. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88297?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 12.2일부터 여전업권 최초로  사잇돌대출이 출시됩니다.. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88295?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 합동대응단, 미공개 M&A정보 이용 수백억대 부당이득 취득집단 적발. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88294?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | ｢채권·자금시장 안정프로그램｣ 관련 관계기관 회의 개최. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88293?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 우리 전기차 산업의 글로벌 도약 지원. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88291?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 국민성장펀드 간접투자 부문 정책성(블라인드) 펀드의 결성이 일단락되어 투자를 본격 개시합니다.. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88289?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | AI와 금융이 서로의 성장동력이 되는선순환 구조를 만들어 나가겠습니다. - 「AI와 금융이 만드는 새로운 미래를 위한 간담회」 개최 | https://www.fsc.go.kr/no010101/88286?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 온라인을 통한 신종 미신고 가상자산 영업에 적극 대응하겠습니다. - FIU, 12.1(화) 「신종 가상자산 영업행위 대응 관련 민간 전문가 간담회」 개최 | https://www.fsc.go.kr/no010101/88280?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 몰라서 못 찾은 퇴직연금, 아직 1,710억원이 남아 있습니다! | https://www.fsc.go.kr/no010101/88279?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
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
|  | 정책브리핑(금융위원회) | ｢채권·자금시장 안정프로그램｣ 관련 관계기관 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791893&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | 국민성장펀드 간접투자 부문 정책성(블라인드) 펀드의 결성이 일단락되어 투자를 본격 개시합니다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791873&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | 12.2일부터 여전업권 최초로  사잇돌대출이 출시됩니다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791958&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | 우리 전기차 산업의 글로벌 도약 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791880&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | 합동대응단, 미공개 M&A정보 이용 수백억대 부당이득 취득집단 적발 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791914&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | 가상자산시장 시세조종 혐의자 수사기관 통보 - 제21차 금융위원회 정례회의('26.12.2.) 의결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791982&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |

## collect:noise_keyword (5건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | kyosu.net | 투자는 회사를 사는 일, 주가보다 장부 뒤 '진짜'를 먼저 보라 - 교수신문 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTFAxdHBHWGFFWTY2djVndDFtdkNRVERBbzV2NjlWR21fOG1KRVMwR3M2ajhvZkhVS2NSdVVjVl9ib3dBbXBQSFBxa21DSUxpX3FOVm1FQmU5Y05kNzl1RUp0MzdmYllMTlE?oc=5 |  |
| kifrs | tfmedia.co.kr | 회계기준원, 공시분석이 주가형성에 미치는 효과…기관은 유용, 개인은 미흡 - 조세금융신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5taF9ONk9TcXpNbWFfcklJcWtvdjNDTG1ERWNtUDMwRjRNRFRjdmlJeTNhMUpHaUxDNzhaR2VCTjhzc0FjZFZyLWc4clcxTkJ5a3VmeDNJS1BDYm9RdXBMcGd3STROQQ?oc=5 |  |
| tax | 일간NTN | 주가 누르기 상장주식 평가제도 2028년 시행…2026 세법개정안 재경위 통... | https://www.intn.co.kr/news/articleView.html?idxno=3000629 |  |
| tax | 조세일보 | '주가 누르기' 과세 2028년으로…재경위, 세법개정안 의결 | http://www.joseilbo.com/news/news_read.php?uid=580760&class=7&grp= |  |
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

## collect:out_of_scope (205건)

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
|  | 정책브리핑(산업통상부) | 장인의 기술에서 AI 혁신까지, K-패션의 미래를 열다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791998&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 김종철 경찰청장, 12·3 국민주권의 날 기념식 상황점검회의 주재, 헌법정신 내면화 각오 재다짐 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791995&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | (참고) 정부, 정년연장 특위 법안 발의 결정 존중 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791996&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 제69대 서정민 법무부차관 취임사 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791994&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 탄소 포집·활용·저장 및 제거(CCUS·CDR) 실적 배출권거래제 활용 가능해진다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791992&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 2026년 제54차 위원회 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791990&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 중요 소나무림 '이중 안전망' 구축울진·삼척부터 산림재난대응 특별관리모델 적용 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791987&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 국방부, '12·3 국민주권의 날' 앞두고 군 장성단 대상 민주주의와 헌법수호 교육 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791981&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 12월 3일부터 전기료·가스비·연료비도  납품대금 연동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791988&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, K-임산물 수출 활성화 방안 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791985&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(개인정보보호위원회) | 개인정보 분쟁조정위원장에 최경진 교수 위촉 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791980&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 고속열차 예매, 한국철도와 「모두의 인공지능」이 손잡는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791976&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | 성과·역량 중심 인사 등 공직문화 혁신 사례 공유 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791979&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 북부지방산림청, 천주교 미리내 성지 일원 소나무재선충병 선제적 방제를 위한 사전 현장 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791978&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 기술로 키운 꿈, 자격으로 빛나  미래로 이어지다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791975&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(재외동포청) | 재외동포 정책, 동포가 직접 취재하고 알린다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791974&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 안전의 눈으로, 감사의 기준을 세우다. 「Safe-9 감사혁신 얼라이언스」 공동협약 체결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791972&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 2026년 하반기 기획형 규제샌드박스 추진과제 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791970&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 국립수목원, '언어폭력 없는 기업' 인증…상호존중 노력 인정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791967&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 금융·자살예방 서비스 간 연계강화를 위한 업무 협약 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791969&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | [관계부처 합동] 차단해도 다시 살아나는 불법사이트,  인공지능으로 끝까지 찾아낸다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791993&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | "내년 2월부터 기관별 '건강안전책임관' 지정하세요" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791968&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | (국영문 동시배포) 「한지 제작의 전통 지식과 기술 및 문화적 실천」 유네스코 인류무형유산 등재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791964&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 객관적인 평가로 퇴직연금사업자의 역량을 높이고, 퇴직연금의 신뢰를 더하겠습니다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791960&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 수국 잎 추출물 천연 제초제, 대한민국 특허대전 은상 수상 - 국립산림과학원, 수국 잎 추출물에서 잡초 발아 억제 효능 입증...천연 잔디 관리 기술력 인정받아 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791962&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | '의료 AI와 인간, 공존의 조건을 묻다' 2026 ELSI 포럼 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791963&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | "의료현장에서 쌓은 연륜, 지역의료의 힘이 되다" 시니어의사 지원사업 심포지엄 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791956&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | '한지', 유네스코 인류무형문화유산 등재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791955&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 여성 과기인, 지역 과학기술 생태계 혁신의 주체로... <2026 대한민국 여성 과학기술인대회> 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791954&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | "공개 소프트웨어로 여는, 행동하는 인공지능" 「2026 공개 소프트웨어 축제」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791953&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 개정 형사소송법 시행 두 달... 새로운 형사사법체계 일선 수사현장에 안착 중 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791952&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 「한지 제작의 전통 지식과 기술 및 문화적 실천」 유네스코 인류무형유산 등재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791951&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | "대한민국 최고의 인공지능 보안인재를 가린다"  2026 인공지능 해킹방어대회(ACDC) 시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791950&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 2026년도 재외공관 업무보고 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791949&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 인공지능 시대, 인재를 다시 그리다 2026글로벌인공지능인재양성및교육토론회개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791942&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 지역이 만든 앵커 우수모델 공유, 초광역 협력으로 확산한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791941&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 교육부·농림축산식품부, 농어촌유학 활성화 토론회(포럼) 공동 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791940&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 대한민국 과학기술인상 12월 수상자 우상혁 교수 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791931&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 소하천 불법 점용, '배짱 영업' 끝낸다… 이행강제금 1천만 원 부과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791948&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행안부, "국민이 체감하는 근본적 혁신 만든다" '2026년 산하기관 경영혁신 보고회' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791946&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | '내 손안의 신분증, 일상을 바꾸다'  '모바일신분증 아이디어 공모전' 수상삭 시상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791944&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 지방정부 화학사고 대비 체계 구축… 우수사례 경진대회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791939&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 온실가스 배출권 시장 예측가능성 높인다… 한국형 시장안정화예비분 운영안 의견수렴 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791938&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 공공하수도 운영·관리 우수 지방정부 20곳 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791937&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 초미세먼지 환경기준 15→12㎍/㎥로 강화, 2030년부터 적용 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791936&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농림축산식품부·교육부,  농어촌유학 활성화 토론회(포럼) 공동 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791933&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | 민군겸용 첨단항공엔진 시험설비 부지 공모 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791935&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | (주)농협유통의 대규모유통업법 위반행위 제재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791930&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(감사원) | 과세취약분야 관리실태(재산제세를 중심으로) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791971&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, 토마토갈색주름과실바이러스 대응 점검 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791928&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | '기후 위기 대응 식량안보 강화 방안',  국회토론회에서 머리 맞대 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791926&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농업기상재해 조기경보서비스, '제주DA'와 만나 제주 지역 확대 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791924&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 한우고기 보관 상태 확인 '스마트 푸드박스' 개발 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791922&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농기계 겨울나기 "잘 보관해야 안전하게 오래 쓴다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791920&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농업·농촌 현장 목소리, 기술개발·제도 개선으로 답하다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791918&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 국민의 따뜻하고 안전한 겨울, 빈틈없는 전력수급 관리로 뒷받침 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791957&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 산업부 차관, 한수원의 체코사업 추진현황 및 체코와의 소통현황 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791917&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 장애인 통합돌봄, 성공적 지역 사례 공유해 지역별 안정적인 안착 이끈다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791916&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 화물차 바퀴이탈 사고 막는다 … 가변축 정기점검 의무화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791912&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 앞으로 10년, 대한민국 철도지도 어떻게 달라질까? | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791911&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 아세안 11개국과 미래 교통협력 논의… 필리핀 인프라 협력도 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791910&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 배달 안전관리 강화 "배달종사자와 국민 모두 더 안전하게" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791909&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | '집값 띄우기' 등 허위거래 막는다 미등기 아파트 1,518건 전수 조사 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791908&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 해수부, 선박 사이버 위협 대응을 위한 민·관·군 합동훈련을 실시한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791907&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 어촌의 성과를 나누고, 발전 기회도 함께 찾는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791906&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 민관이 함께 탄천 보 허물고, 끊긴 물길 잇는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791913&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농관원-생태원, 사료용 유전자변형생물체(LMO, 이하 'LMO') 안전관리 원스톱 협업망 구축 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791905&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 반려동물사료, 농관원이 꼼꼼히 살핍니다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791904&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | K-스마트팜의 새로운 진출무대, 이번엔 중남미 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791903&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 배달노동자의 겨울을 지키는 따뜻한 안전 동행 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791902&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 한 해 혁신의 결정체, 지식재산의 대향연 「2026 대한민국 지식재산대전」 개막 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791901&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 우수 방송콘텐츠, 싱가포르서 투자 유치에 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791899&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | '26.11월 소비자물가 동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791898&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 사기 의심 전화에 인공지능을 부른다... 27,185건 중 최고의 아이디어에 상금 1억원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791896&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "최근 3년간 동물복지 민원, 3만 건 넘어"… 동물의 생명도 '존중'하는 사회로 발전해 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791891&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 북부지방산림청, '친환경적 목재수확 우?수사례 경진대회' 최우수 기관 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791888&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 국가데이터처·인구전략위원회 업무협약 체결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791890&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | '성층권에서 재난 감시·긴급 통신까지' 태양광 무인기 실증 플랫폼 개발 본격 착수 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791889&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 교실에서 싹트는 '공정'한 미래… 한국공정거래조정원, 전국 교사 대상 연수 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791885&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | '스피드랙' 중소기업(AX) 부문 대상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791886&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 나주지역 문화유산 알리기 위해 어린이 창작자들 나섰다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791878&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(조달청) | '혁신제품이 만드는 새로운 가치, 공공조달로 지역기업의 미래를 열다' | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791872&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 물가관계차관회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791870&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 전통의 멋과 가치를 담은 전통문화상품, 국회에서 선보인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791871&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 서부지방산림청, 유관기관 합동 가을철 산불 예방 총력 대응 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791877&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 선도기술 보유 외투기업과 국내 산학연 손잡고 첨단산업 공급망 키운다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791875&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 국립과천과학관, 온 국민을 위한  겨울 추천 도서 10선 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791997&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 전국민 인공지능 서비스 「모두의 AI」로 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791892&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | 지역인재 9급 면접 응시자 전원, 금속탐지 보안 검색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791884&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | (동정) 청년의 새로운 시선으로 해양수산의 내일을 그리다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791882&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 산업 경쟁력 강화 및 민생 안정을 위해  내년도 할당관세 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791869&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 국내 페스트 유입 대비 진단검사 대응 민·관 합동훈련 실시(12.2.수) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791868&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 평가위원 명단의 사전 유출 정황은 없으며, 조달청은 법률검토를 거쳐 신속하게 계약을 추진하겠습니다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791867&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 산업 경쟁력 강화 및 민생 안정을 위해  내년도 할당관세 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791859&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 국민이 함께한 자살 예방 캠페인 <플레이리스트 109>,  '2026 대한민국 광고대상' 동상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791856&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | 국민권익위, 로비 규제방안 모색을 위해 각계 의견 듣는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791858&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 우리 전기차 산업의 글로벌 도약 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791864&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 글로벌 시장을 주도하는 '전기차 선도국' 도약 추진   - 「전기차 산업 경쟁력 강화방안」 발표 - | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791857&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | '조선시대 종친 감찰하는 종부시 박무결 이야기',  '2026 대한민국 콘텐츠 대상 스토리 부문' 대상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791855&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 패럴림픽 사격 2관왕 박진호 체육훈장 청룡장 수훈, 아시안게임 수영 3관왕 김우민 '대한민국체육상' 경기상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791851&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | '케이-콘텐츠' 저작권 보호에 힘쓴 유공자·단체 18명 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791850&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 2026년 11월 소비자물가동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791854&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 마약 제로 대한민국, 예방과 재활의 현장에서 답을 찾다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791853&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | 식약처 의약품 AI 심사 보조시스템 '심비' 첫 가동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791852&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 소방청, 「2026년 119빅데이터 분석 및 시각화」 사업 완료… 연말부터 현장 본격 활용 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791865&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 세계시민교육의 미래, 학교 현장의 경험에서 찾는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791849&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 국제 전문가 한자리에 모여 에너지 대전환과 온실가스 대응 고도화 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791848&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(성평등가족부) | 차단해도 다시 살아나는 불법사이트, AI로 끝까지 찾아낸다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791999&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 「전기차 산업 경쟁력 강화방안」 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791860&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 비상경제장관회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791866&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(인구전략위원회) | 인구위·국가데이터처, 저출산 중심의 통계 협력을 인구정책 전반으로 확대 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791897&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(인구전략위원회) | 범정부 인구정책 추진체계 본격 가동,  중앙행정기관 인구정책책임관 첫 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791989&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리 주재 교육감 간담회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791847&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 2026년도 재외공관장회의  ｢원자력 및 방산 분야 중점의제 전략회의｣ 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791846&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 2026년도 재외공관장회의  '핵심광물 공급망' 전략회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791845&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 재외국민 보호망을 더욱 촘촘하게! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791807&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 민간재해예방기관 「안전혁신 어워즈」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791806&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 새만금개발청·전북특별자치도 RE100산단 조성 청사진 제시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791804&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | 해경청, 지문감정 분야 한국인정기구(KOLAS) 국제공인시험기관 인정 획득 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791800&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 제8차 국민연금기금운용위원회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791799&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 2026년도 한미 주한미군지위협정(SOFA) 민군관계 분과위원회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791801&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(외교부) | '모두가 잘사는 균형성장', 지방민생외교에서 답을 찾다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791796&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 국방부, 2026년 「영평훈련장 갈등관리협의회」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791795&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 2027학년도 대학수학능력시험 이의신청 심사 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791792&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 국경 없는 아동성착취물 범죄,  국제공조로 정조준, 경찰청·미(美) HSI·체이널리시스 공동대응 프로젝트 가동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791798&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰, 범정부 마약범죄 전면전 최전방 선봉으로 총력 대응 선언 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791797&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 일시보호소부터 거리 현장까지, 한파 대비 노숙인 보호대책 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791794&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 국립수목원, 2017년 책임운영기관 지정 이후 첫 국무총리 표창 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791791&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 해양수산부, 해양생태과장 개방형 직위 공모 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791789&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 청년임업인 대상 국유림 공동산림사업 공모 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791783&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 국산목재 수급 안정 기반 강화…산업계와 협력방안 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791781&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(법제처) | K-City 찾은 법제처,  자율주행자동차 기술 개발 현장 의견 청취 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791784&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 『화이트햇 2026』 콘테스트 시상식 및 콘퍼런스 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791788&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 국방반도체법 하위법령 제정으로 12월 10일 본격 시행 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791787&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 벤처기업 4만개, 매출 천억원 벤처 1천개 시대가 열렸다법정행사 첫발 떼는 '2026 벤처주간' - 2026 벤처주간(12.1~12.4) 개최 - | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791779&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 1,146조원 공유재산, 중앙-지방이 함께 지역경제 성장 동력으로 키운다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791776&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 2027년 지방소멸대응기금 기초지원계정, 주민 체감도 높이고 성과에 따라 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791774&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행안부, 민관 협력으로 일상 속에서 '복지위기 도움 정보' 알린다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791772&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 호흡기세포융합바이러스(RSV) 감염증 2주간 2배 증가, 예방수칙을 지켜주세요!(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791768&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 화장품 수출 시장 동향·규제·평가 정보 AI 기반 플랫폼에서 한눈에 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791770&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | "기부로 바꾸는 행복한 내일" 연말연시 나눔에 함께해 주세요 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791769&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] '초안전사회' 모두의 안심 365 프로젝트 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791767&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 새만금개발청, 태양광 발전시설 안전사고 예방 총력 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791763&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | (참고) 「(약칭)초광역특구법 관련 원포인트 사회적 대화」 제12차 실무협의체 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791759&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | '사장님 전용 AI' 무료로 이용하세요! - 소상공인 AI 도우미 시범 운영 개시 - | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791765&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 방송미디어 인공지능 전환 촉진을 위한 학술토론회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791761&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 에볼라 국내 유입 가능성 낮지만, 철저한 대비를 위해 위기경보 '관심' 유지(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791749&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 관세평가분류원, '품목분류 연구논문 시상식' 및 '제13차 관세품목분류 정기 학술세미나' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791758&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국민통합위원회) | 통합위, 두 번째 「음악으로 만나는 국민통합」 성료 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791748&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | (참고자료)최고가격제 시행에 따른 2026년 2분기 정유사 손실보전금액 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791746&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 통신비 부담 완화와 대포폰 예방, 더 속도 낸다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791744&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 질병관리청 국립마산병원, 책임운영기관 최우수기관 선정으로 대통령표창 수상(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791740&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 가맹 생태계 체질개선 방안 대토론회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791739&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 2026년도 재외공관장회의 계기 AI·첨단기술 심층토의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791743&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 대형급 산불진화헬기 도입 지연에 대비해  산불진화 전력 보강 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791738&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 함께 여는 내일(My Job)  2026 장애인고용안정 페스타 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791736&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 차별은 지우고, 상생은 더한  공정일터 20곳 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791735&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | [국방부·방사청 공동] 국방반도체법 하위법령 제정으로   12월 10일 본격 시행! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791728&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 일하는 사람의 내일을 위한 새로운 해법, 국민과 함께 찾는다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791734&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | [기품원] 국방우주 표준화 첫 성과 공유... 국내 우주산업 도약 기반 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791727&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | 중소·벤처기업의 방산 문턱,  사업 참여 비용 보상으로 낮춘다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791726&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 법무부, 상법 개정을 통한  기업지배구조 개선 성과를 국제사회와 공유 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791715&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | 공공부문 균형인사 우수성과 기관 한자리에, 성과 확산 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791733&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 유엔환경계획과 손잡고 환경문제 인공지능 해법 찾는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791719&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 질병관리청 '말라리아 조기진단' 정책, 정부혁신 왕중왕전 국무총리상 수상(12.1.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791633&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | [12.1.행사시작(14시)이후] 에이즈 제로, 보건의료 접근성 확보가 만들어 갈 성과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791714&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 찾아가고, 함께 만들고, 지켜가는 「안전보건관리체계 구축 컨설팅 우수사례 발표대회」 시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791708&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 노동감독관 직무집행법 시행령 제정안, 근로기준법 시행령 개정안 및 사회적기업 육성법 시행령 개정안 국무회의 심의·의결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791707&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 노동복지 전문성을 나눔으로...근로복지공단, 지역사회공헌 인정기관 첫 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791706&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기획예산처) | 관계부처 합동 제18차 재정집행점검회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791709&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 정보보호 최정예 인재, 민·관이 함께 키우고 성장을 뒷받침한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791760&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 중기부, 지역 창업 생태계를 이끌  창업중심대학 6곳 신규 모집 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791705&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 2026년 팁스(TIPS) 성과공유회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791704&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청, 마약 공급 단계부터 원천차단 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791701&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 신속한 피해자 보호와 접수 부담 최소화 등 성희롱·성폭력 방지 우수사례 공유 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791702&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청, 아세아나폴과 손잡고  초국가범죄 공동대응 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791700&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | 농식품부 국립종자원장 등 19개 개방형 직위 채용 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791699&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 경기 안성 소재 돼지농장 예찰 검사에서 구제역이 확인되어 방역관리 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791698&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 국민 안전권 보장, 「생명안전기본법」 시행에 맞춰 시행령 제정·공포 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791697&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 12월 17일부터 1년 6개월간소규모 주거용건축물 양성화 시행 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791694&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 민관 협력 청소년 디지털 안전망 구축 '2026 디지털 세이프 토론회(포럼)' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791691&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 인공지능으로 식량안보 지키고 기후위기 맞선다 "책임운영기관 서비스 혁신 공유대회" 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791693&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 2026년 10월 온라인쇼핑동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791690&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 「고령자 삶의 질 2026」보고서 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791689&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 물위기 시대, 발전용댐의 새로운 역할을 논하다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791688&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 토양의 가치를 지켜온 30년을 돌아보다… 2026 세계 토양의 날 기념행사 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791687&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | [12.2.수.조간] 12월 1일 한랭질환 응급실감시체계 운영 시작 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791686&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | ㈜시몬스의 대리점법 등 위반행위 제재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791685&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 겨울철 온열피복,  안전 수칙 확인하고 따뜻하게 입으세요! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791684&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 첨단산업 국제표준 선점 성과 가시화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791682&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 한-인도 포괄적경제동반자협정(CEPA) 제14차 개선협상 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791681&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 대·중소 유통이 손잡고 국내 유통산업의 미래를 논한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791680&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 정신응급 대응부터 퇴원 후 관리까지, 정신건강 관리체계 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791679&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-02&endDate=2026-12-02&srchWord=&period= |  |

## collect:out_of_window (180건)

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
| kifrs | tfmedia.co.kr | 회계기준원 ‘비외감 종속기업 연결면제’…신속 질의회신 요약 10건 공개 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBrVHByeUZ5UURxbFBTSGFsSnJPUWVlang0Z2kwdWx2UFhpZ1NDV0dXUi1ReVRJcUNyVzNXbnZMNDA3OE42MUpxZmVHcjF5bnZQZWREMGpwU1dFRkR6MHJreml5WQ?oc=5 |  |
| kifrs | lawtimes.co.kr | 지평, ‘AI회계감리대응센터’ 확대 개편 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE05MDRqekxIcGRMRFZhMmdwVnM0OWZ3R2lMRGhka0NDWU1EblRBMFplYXc2bldHUDJvMnJtaG0tSnFaX2U3ckt1WXY1U2FxNk1zVm1yb0lUb09Mb2o5elV4S3ZNWVRfSUJPdmxvRHhR0gFyQVVfeXFMUFhvWmtXbVVXc2lzOTFnYnp6bGFkWnc3T2kzcC03bFVzam5Sb25NNWZsSmt6Q29WVmUyZ0EtYVY4SC1IVlB5QmtXTVIxR005WDVzdDYwcDhramd6dXRGOGh5eHdZRnVrTTBoYV9FNzBFbnVn?oc=5 |  |
| kifrs | lawtimes.co.kr | 「2026년 재무제표에 대한 중점심사 회계이슈 사전예고」 발표 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBfbVVSbWFCOXVUa0JiekQyWVFwNmx3UWtJa1ViUGRteU1GQWZVM05ld2FKaUg5VkpKZEhMRk5lQ2JHTThUcnhEV0haQVYtMTMxd2tHeWlJYjlNa1Q5dHcyTzIzYzZFVzlIcE40aUtB0gFyQVVfeXFMUHlsUnhFOFZVRUlnSzJaeDVXWWhqaldGNlVTZ2xud25WdEdWVUM0Q3Y1WkZ6MHVZZTVUXzhleE82UU1UbENkam4xQzE4WUZWbmEwU3RrTzRaaHZFbk9mVjRveU1kcFFrb2lXZXBrWnRld1FB?oc=5 |  |
| kifrs | PwC | GAAP 2026.06 - PwC | https://news.google.com/rss/articles/CBMiYkFVX3lxTE10WnRURVJhbE95UUxFdUVuVnlWakhCaEhMaXVxczhhdjlnbzJXQ251by1aUEd5NlpHTG9mbkZyMlBGREppZk9xYXNpVDRBc25ZdkhOVFgxQlBidTVIR3J4UzdR?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑥] 두 개의 영업이익 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5FRUxaZW9oYmNpYTBhR3h5d0VOQ0NtQmxKU0NHTTFsc3ltYkhTQURmNmV6TGMwNnBtOE85QjFvT1l5Sk9zRHpUX1lwZUYycTVsY1NYRW9seGpuN0QxaDZqdVZLeGczMk1i?oc=5 |  |
| kifrs | joongang.co.kr | 법무법인 지평, ‘AI회계감리대응센터’ 확대 개편 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE9vMHpYaEZibllYVUpNMThST2MxRi1ZelNUd3BBWG5qbVM4M2lSNEttSDRzRG5Vd3NrWGxyTFp0VHpBajV3Qll6ZmJIU3dtT2x3OGlpdU5n?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈- ②] 손익계산서, 이렇게 달라진다 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5IdHFEOXBDenRyV1dVZ1loZ3FhZWMzSG5WOU1VZTZMNm9mYmRETU50U2I4NS1NME50eW9MYkJ6UUhkQk5HbDQ4Ym9IZk1fVHJZWTFvRTcxSEJJbDhZUXVxVVFjZDZpalE2?oc=5 |  |
| icfr | 한국경제 | 외감법은 경찰, 자본법은 중수청…분식회계 수사 차질 불가피 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8wOF91b3FKNTlVV3FUM3J2amdHek9VS29CTHZ1N3d3NFJiOWtOakNkRVRPSzhFd3ZKMHM3RkRmcW9QeE9hRFV4NHNhbmQ5Q0RSNUpIbEYyOG9zUQ?oc=5 |  |
| icfr | newsroad.co.kr | "내부통제 효과적" 자평한 빗썸 경영진…감사·회계법인은 "취약점 발견" - 뉴스로드 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5Cdzl4cjBaTmg1YmMwNTFrUm16YmVUcW9lTlBfcU1YWFBXR3kzeGkzWEtibERzajFnMG92Wk9oYWh6Y3FHRTdDNEJJVkNVZWxXLVdLYWpTUm5CWThiTGV0cURIcldhZDRMYU04?oc=5 |  |
| icfr | news.koreanbar.or.kr | ‘통과 목전’ 비밀유지권부터 외감법까지… 변협 추진 입법, 어디까지 왔나 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9rRC1majFwY1RhWm1sblJhbnFmcXppU2owcjhmRmZOcmxNb3drX3MwWTNPR0Q5VjFUTGNLWXRaOC1ZZmJNWVhTT2VlV3UySWh0UmVXQTRmMTg1bXRxVlo2S0g5VWZ4Y0xJdC1oY201VQ?oc=5 |  |
| icfr | mediapen.com | 신외감법 후 외부감사 기업 증가…지난해 4만 2891사 - 미디어펜 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1scWRLWExwNnFZVlItbzk2QnhHMGo4VkdGc0Y5Y2dseDMtOGFxNDB0LWhTalFDV3J2ODNudEFnTllWZS1odGEweG52dU0zVGlLRFpNVdIBWEFVX3lxTE9KMnZUVy1CTWIybHRmSFFvZ1lqWkJibTIyNzN5eWg2V3lVeVRlLWhYaXJ2VnRKSmVOMXR4b1FxQVpnTnFya3kzV2tLbEh3OUJ4X2hSUVhiTEI?oc=5 |  |
| icfr | safetimes.co.kr | '한국판 삭스법' 완화될까 … '신외감법' 5년만 누더기 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1TSjE4VU1MTkcybmtWUFhvYTM4U0tJS19EZlhWMy12Y2FhLTZJRnRHcy1uQkVaNUZqMDJkLWRnVm4yWEYwWGpvSkhYN1FkOTdQTGRkU3JoYUhDd3JmVFhHREpqWFZWaDFlTm8xejNIZ9IBc0FVX3lxTE9YYUxEcFBCLW1xZ19RcTEwX1hzamVlY0QySi1yQ2RrOHNWVGNjbUdJYTg2eEtkd0N0Y2RDT1lUVEI1ckZ2Q0tvM2FBTVBMYV93NnVQSWNVcXNXejg3VWdtNWR5SFE0aFlDbGJSVnFBVmQ4LTQ?oc=5 |  |
| icfr | 매일경제 | 내부회계관리제도 모범규준 규정화된다 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE5jbEMtcmhHcFdSd2lSYU9xbWtFY21HVnI2bTNwcXcxUnVSUmZJaktVSzZzelZEM2xYOUgxZVNkbkZkNU9yU0t6emU3NnJvdDhr?oc=5 |  |
| icfr | joongang.co.kr | "5년 간 감사비용만 2배" '신외감법', 정부는 "일부만 보완" 왜 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1CWGlXei1TcmFmakl1RUhIbmh0R3pJS2xIWmY4cFh4V3ppT2tvOHUtcjdLaTl0VDBuUTBhWENyX3dFcVhtTE92VDU0RmVWT3NBWE9IakVR?oc=5 |  |
| icfr | dealsite.co.kr | 여전업권, 금융사고 사라지나…'내부통제 모범규준' 시행 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE01R0VBYjlSdExiWjN3MUE3NFFaUU5zSEJFck1fTUFfZG16WVk1WmZYYXNGRkxSOVlpdWNxV21YSDU0aE80R0RvNVRfbjhTclE?oc=5 |  |
| icfr | lawtimes.co.kr | 유한회사에 대한 외감법 적용 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1FLUo3c1YzSlVQbVNDSHZZUFdfUDVyZ1FqZm93dzl3MFpUbVhXZTY1YXdBYjB4WFF2cjlFU2pVbHNIdlcwdGtOYzJrYUVwcGxOSEM1OXVsUXBiTi02M0E0dFN5ZEVIUGx5cWx2YXVn0gFyQVVfeXFMTldaZG54anZ2MkVIQW81YloyNFZISUNPVUhvdUJCNXd6YnJ6aV9XdWRWOXA0Y1FMeGRPcFowb0dSWExpMG1wSTJMc1JKM1ZPMmFEUzh5MlZURV9EZVFrNExocTREQTcyMGh5TF9rVUVIc1ln?oc=5 |  |
| icfr | news.bizwatch.co.kr | '신외감법 아버지' 최운열, 한공회 회장 당선 - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1ETWIzSm5ORHhWOFBHZ3BCYmt2N1laVVVIQXRPaDJVWmEyYXNYc1B5RmJYSUhZaWdwdDFnV2dmekY1bG9aQjZzazQ0Q1NEY1BNM0h1dlVoMnVEVkdhVzhXTUtyaDJsNDNtNkE?oc=5 |  |
| icfr | EY한영 | EY한영 설문조사, 국내 기업들 신외감법 도입 효과 확연… 83% 회계투명성 개선 체감 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE1SVm4xNGFDcVUzcDBKZWVPb09fd05NcFB5RmpuOW9jeVVrVXMtTjhOQU80MHZEWHJCUVh5VE9pMGJBeU1QYk1UWU1DZVBnUjQ4ZGNvTDhvb1V5ZkRiTDZ5ZnBVT2FtWFdGOEc3dE5VN09mLWZVbmQ4aXZLdVE1ZDQ?oc=5 |  |
| icfr | dealsite.co.kr | 더코디, 회계조작 정황에 외감법 위반 의혹까지 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE1lVFFZeTZTYjczY0ZEWURUMHlDT1U3UjE5Mk1UVUExaDg1bDFJektIZDdwY25iRGxVWEliRWo1NEphSzRNYmdNdWdCQUpjQlU?oc=5 |  |
| icfr | lawtimes.co.kr | 주식회사 등의 외부감사에 관한 법률 시행 및 시행령/시행규칙 개정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5YczBOSVZJRVJMTGtyQkRxaXF0Vm01ZlR0Y01HZ25hakVXOWhoUWJRLXhfV3Ftc3ZNNWZsSldQaURSUUliZW56dmd6eDZ6aGdmelFqWkt1U0xMbHkwYUJzQzRvUGF1UlJpaTh4Z0Rn0gFyQVVfeXFMT3BKcmdfUEJVc3dmRjVzZFhPQzAyNEdUMEtMNW1MZmdTeUZaRkYtYVVneDJwbzViS3l5NEdvaW9mUVBoRFNCck9XZDM2aDhuWTB5RG1tOE9vQ010MXlqV2c4RGQ5UG9BODN1YkFzT3BYell3?oc=5 |  |
| icfr | hitnews.co.kr | 신외감법과 회계감리 리스크 관리 공유자리 마련 - 히트뉴스 | https://news.google.com/rss/articles/CBMia0FVX3lxTE52T25BXzJ6Tm5TaFNYcVdNZk9KeVZ6d09RSVp2WmNLa2owckdQMUhjSTFsZ1JXalFoUjFFT1QwQURycDZrUzlXTDFycHZ2Vko2M1lLX2J2TDlISUlac3NSc3hHRU1rVF8tamNF?oc=5 |  |
| icfr | skkuw.com | 양날의 검 신외감법, 좋게 쓰려면 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9pb05fYnpsS1lVRWNJcEdocHRMdDF2LVc3ODVrOFp5YWttRHVEdDYyV1FwSERlZzcxUEFLQnF0emhvNnFpYW11U1hROWlEM0VwMGR1Um1pa0xRajlxSVktM0VEQ2rSAWhBVV95cUxNOTN1dzB0OG02SEJDY2J2WHVaVGF1eHdyVnBEYS1jN3JORE1kbUhSbW8zbTUzT09xWm5zVDRXdU1UZ0V0T0YxcVRXZXV3Nm04elpZRE9obzVLM3BmZkxtUFNzd3NYSDN0Vw?oc=5 |  |
| icfr | 이데일리 | 국내 기업들 83% "회계투명성 개선 체감"...신외감법 도입 효과적 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE01cF9QZC1aZEw0WDJzWTNlNmJ5eXFwZU13dW9ndmFOMHRtWTR0NFlrbzJFTTRacVhEZUM3Nms0NmtsdFl5MlFQN3BnU2lTSlZMWF9YeW96RENNLXAwbU1mRUVhWDRoNll0XzZ0SHo5RDdwUUU?oc=5 |  |
| icfr | skkuw.com | 신외감법, 얼룩진 회계부정 지울 수 있을까 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBQUkRSQWdfMzd6aHpxOG84TDhqYXFyeVNJUzJnYjQ5eF8wc2pPdU9Pa0hFVC1sbTIzWnZhd3NiWGl5T1hzbGhlUmtaLTEwX29rLUZRaXV6eDhfbjhRS3Y1SUo2ckTSAWhBVV95cUxQc2tHUFNoSWM1U2c4ZzF0WkZuTU5JVlZPbEJHaGxqQ1BvNDhZMk9qU1o1SjFnT0M3YTRPbEJiZS0wcHlRNTNZU1p4a0tKZ3FoOWNWd0I1czNiRHZqVm80aklhZjdYbEg3aw?oc=5 |  |
| icfr | 한국경제 | 新외감법 4년 만에…회계사 몸값, 상장사보다 더 뛰어 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8tT01TR29FZkUtcHpOSmVST2VFZEV5RUh4d2tFT3hQcTktMUFfRnFwbUF4dnpLQTNKODRXUEI3QTVGbW5OMWVXRkliR3huY09CTEVneHZId3VaZw?oc=5 |  |
| icfr | news.koreanbar.or.kr | “기업 외부 감사인에 변호사 반드시 포함”… 이정문 의원, 외감법 발의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5ET254R1JIeWVNLWFKNlBVTUNJdkdzdHJqSTVKTURkeVZMYkxpc2RxZzlSU0p2a3pXbWxCNFQ0U0tRbVpaWk9zajZEYWZwSW5UQmY1ZFlnSmxpUFdqT2YxWFI3Wkp2R2RsUFljS2FDYw?oc=5 |  |
| icfr | hitnews.co.kr | 新외감법, 연말 ‘밀어내기’ 잘못하면 포렌식 당한다 - 히트뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1SdW1ibmVsdHg0UGZIX2NnQmlWM0hEWUlBZHRMQXdPQzlDQzdnOXA0eHhKOVFsTFVZWGlLTnBlZmZsV3E5TlNrYWZBZS1MTW1OVi1MWjNFYVU2X3FmVEUyZ25mZzZtY3JDMHc?oc=5 |  |
| icfr | 매일경제 | "신외감법 시행 3년…외국인 투자자도 기업 투명성 개선 인정" - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE4wVlVodXJlT256M0hxZEJESVQtX1J0S0I2aUk5b3VNUlFscHZ4NEhzcU1XQnhxcmlIczFkeVRyalo3X1h0MGNlRV9YS3B4b0k?oc=5 |  |
| icfr | newstomato.com | (신외감법 도입 4년④)"유례 없는 감사인지정제 폐지해야" - 뉴스토마토 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SYVZyanVjZE9LQzY5OTdsWEtDNWhDMmxFZmh4eGNyYnN5RWZkZmNhdjd4M3Rra1FrRVh5dVFwem9CUjM1WkpOUlBaSUZ2ZzBzalJnaFN2M0tFSlQzaTJFeQ?oc=5 |  |
| icfr | biz.chosun.com | 신외감법 효과 끝났나… 회계법인, 성장세 주춤 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxQUm1NS2l2eUNoQmVvMGxQTmIzdDRMRmhWcnBDRkhSMDl3MFdkVGZTNUI2cXRUVENWVkdtRGw0anhYWU1rZk5BRE9vYXhkMG8ycklqbmY1WlBRVk4wcVpPRUw2cVJWeXotSGVvZTltUHk0RFdMcHhVRzNhY3hXNF9zQ1VqZkprMVpF0gGcAUFVX3lxTFBvOXhIVjJnMVdEd2F2bVNnZnRZdkY5ZFJRZU5ESVN0cnlvMk9aYmd5cjlKbTZWTDV2TEF6dG1nTGk5a1daQi0xOE91bno4RUltazMtZUFocEk2d0NkM1h2XzBxYTZ6eHgyMTFQOFNBYW42VUpVZUF4Vlo3cUcyVTZHbWEwLUVLb0J6MDk5OW5uc0tjTVhhZzc0RmlRZg?oc=5 |  |
| icfr | ESG경제 | 공인회계사회 새 회장에 최운열 전 의원 당선..."신외감법 유지해야" - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5wczU3VWVubFMtUTdpOUI4Sm5XQUozYW9mVjRwQVY5TlEtRE5heC1nSnZrWV8waWZjNktsX2MxZk14TC1sRTdCdUxhbDdtZldlQkhsRElIVFBya25mLW5PLUFMd2xpR3c0X3VV?oc=5 |  |
| icfr | 매일경제 | 윤훈수 삼일회계 “외감법 3년 기업 회계 투명성 제고 기여” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTFA4VjhHOTRoUnJKU1JHaE1pY2ZsY2IxRFJ3b2hqVmJwUU1pV3JTTXNLeFJ5dmwzVnRTQWw4ZWxvZVBqc0pScUpicnp2TW9xRGc?oc=5 |  |
| icfr | lawtimes.co.kr | 「주식회사등의 외부감사에 관한 법률 시행령」 개정안 입법예고 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1GUXd1R3FkbUJ2eU9BWTVIT1ZDZ2x6dHdOa3JVWmZ1VkxQby03V0dXeVJ3NzNCR1JaV2tjaTEyUTN2ZG5LdmozYUNQYXBjRlhSeHRJTWJmRUVpU09MV1dyWTZBX0RWOU5iLVdlNUJn0gFyQVVfeXFMUEdsbDB4aXg5dWhKMERoOS1NcVh4S3FBT3NRTXc0X0VieXpWZ1VKcWpSMTM4QlBTa24zQTRYSFZmVm1scFhwU1FOYkNSb0gwaWdZLW5sVVB5NlRiYk5NOXlWRk1tWXpBTl9uaFhVd2RPUS13?oc=5 |  |
| icfr | newspim.com | '신외감법 도입' 회계사 인력난 가속도...시간제 고용도 나와 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9jN0V1bGFpbDFpcGJOcTRFR0JOR0lCT0ZKUy0yS21MQ1NQYVUwbHY0RWFKRUs4M0cwUVJsZEhuR2tGUjlLUlBDeU4zRjlWRFhpUjg5Ukc0VGY5UzNX?oc=5 |  |
| icfr | tfmedia.co.kr | 기업 재무담당자 70% 이상, 신외감법 ‘긍정적’…회계투명성 대폭 개선 - 조세금융신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5BeFRkTl9qUGNmOTNkX1R6UlcwYXZzYTFIc3NHdklsRGZ1N2NUd00yRjVmYUI5TDdNSVRwZlhxY0gxMHhqWjlnbk9NUWJqeG1UZU1uYThRSlM5R014YlJBRjB6N0lXUQ?oc=5 |  |
| icfr | m.ekn.kr | 금융당국, 여전사 내부통제 모범규준 시행...동일부서 5년 초과근무 금지 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzUkZ2RFlzUjE5OUZ4b3ZxOURwN3ZORVo1UWFXTDBrckdQREVSMmVpbUFkU0VqQzlHNkVVVjBvLWRPUURzenpUNkVjZXBrTlpMblpmMDdmWXFjcnc?oc=5 |  |
| icfr | crowe.com | 신외감법 시행 이후 과징금 부과현황 및 시사점입니다. - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ONmp6d3VTVEVzdFBQUUprMEFZaXh3SzJ1Wml1dHdHWV9DR2NBQVpsZHJhMU5PSUtWOEwwN1RDbEthcnBYTGcxTHo1Q3hnOXFKeHZIclhiTEE?oc=5 |  |
| icfr | crowe.com | 내부회계관리제도 위반에 대한 점검결과 및 유의사항 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ER3ZUdU1Wb1FkYjhrSWhCSUtWOWZ5dHllWU5tMHpPQ3NXSlRRNi1PM3BnNDliZjY0TXEtNkZNdHlyRFM4SVB6M3RMRFpvendjN241alBNc2M?oc=5 |  |
| icfr | 머니투데이 | 신외감법 주도했던 회계전문가…'회계기본법' 제정까지 힘 싣는다 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9zZ2tGSkR1eU54TFk4RnYyTUlzcFhjbWNDdlpuTHkxNUppQnVQdHhQcjRtY1RsT2JkT0xudVpxdlVHSG9MSW9nWDhNa3FvRS1pUl9qTFlRcUtQMkRUY3hqSHphMTNRN0Yz0gFuQVVfeXFMTTlSZmpjcWZ5eDdQZTVwRjZPQzBmSXFScEN0bFlyanVlLUlTdGN2Mi10alpTZTd5ckVxei0zTGxWLUNPQTVISTNhb05PeUpXaFFwcXRHTzdUYm1xRG5zSDRLcUxsUXlVcy14LUhqQUE?oc=5 |  |
| icfr | news.kbs.co.kr | [자막뉴스] MBN 회계부정, 증선위 “외감법 위반·검찰 고발” 결정 - KBS 뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9MLXBSSGdScURicHhvZXNONHh4Z2NlSmI2S1hmR2o2NTk4RVpEcm1DWVVLTnMxRkdzcnFmZnJVVXc4VENWWVVYNXQxNEFDZk1vNDdCSzBtaTg1WHM?oc=5 |  |
| icfr | investchosun.com | 두산에너빌리티, 회계 논란…신 외감법 이후 강화한 제재에 치열한 공방전 예고 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPd3hmMGM1TkJ4dFQwVkt5a3hmYmdZbmctQy1GYnpoR2JyUGN1MURsVWFyUWhtVENCaF9wUk1wZW5sYWhXSmp2OTBLeHFQN0pPRk5ESnZHTndNXzJzbmFjc1E4aTlzcXJOLUNKV3I0UVhhNXdFVS1wbUMtYmR3TElGVTRCMA?oc=5 |  |
| icfr | ibtomato.com | 신외감법 시대…발등에 불 떨어진 코스닥 - IB토마토 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1wTnhJTjNyNlBDcXBLejBQRm16NmxYYjlGa2htY1poZkVTTVVMcGFkNW15M2xwMUFYRDZlLUN1SEE2M3JpT1oxZ3MtYlFIai1nWHdKTTlkVDB5VFlUTVR6MnAxVFJWendn?oc=5 |  |
| icfr | core.asiae.co.kr | [Why&Next]‘회계사의 꽃’ 파트너 승진, 신외감법 도입 후 최저수준 전락 - 아시아경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE1GQ0paYVh4cms0bTZZVFotNGI5OUI2cnpILU9TVi1qZmZ1MHFlbnRrZnhRNUJ6Y280OGl4TFV0QkpTOGtOV0UtM2Y2Q1JvdmVJTmxLLUxobk9jLV9CM3locm1B?oc=5 |  |
| icfr | newsis.com | 초유의 오스템임플란트 횡령, '신 외감법 무용론' 번지나 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SR1lOd2VmanJnVW9FQXRwSVJYUlIzSkNnRndGNEcyRmlxUGxiUUE4VHkyZUwxbFZOMk1wMWZ0dXh3QUlkOXlUWHNvYlh2Qm80QlhOMGlydTJvTXNyQVF3N9IBeEFVX3lxTE1CUVJtSHR0MHpJa2JOZ1dtODNsZUp4ZlEtZ0g0ZEFpNDVzNHM5RlZndGdpS2xoc3hDcUVuOUsybGxVQUotSzJmdlRadEdPX1lhMlVMTzN2RzJaakNuWmJrZko3ajBfbmVNVXZ6eWpOemh4ZVNrOWEzcQ?oc=5 |  |
| icfr | businesspost.co.kr | 카드사 준법감시조직 확대, '여전업권 내부통제 모범규준' 시행 앞두고 긴장 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9XcUxKY1p0b2VRblVXa2txOXp6OHpwcmRtVXQwMXpqNzI3a25KMFVaeVRqNFhiRWFBd3ZsX19rV0tJQmJDN3l6cHUtN3h4OGhhZVc2N3VKZDQwRjI1MU5fN1NMTjdXaUp0d1ZNdTVOY25IQTA?oc=5 |  |
| icfr | lec.co.kr | 서울변호사회 “주식회사의 투명한 통제 위한 외감법 개정안 환영” - 법률저널 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE93X2E3MGZnZXpIZHBVRVVaT2d0MGxkU0pBbVJGd3k1c3RPazliZ1NnMGJYLWNZTXQ1Z3JJR3FTN2pRSFYzNDFFMlYxZG5KNjB5VG5BLWhxYmd5aWIwT0xOVkM3bktxdw?oc=5 |  |
| icfr | 한국세정신문 | 금감원, 상장사 내부회계관리제도 평가·보고기준 마련 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBvVVdNMHBLV3hMUzBpZTRsejB5VEp5d0w0UkhLbkxObXJGVk5mN3lDYW8tNUYzdlQ1UDd0cmZQZWsyczRXSWkyMXRINXc1VUQ1djJhODBHaGtoeC01eVE5eVFQS2g?oc=5 |  |
| icfr | khan.co.kr | 은행권, 내부통제 모범규준 마련...고위험 비예금상품 판매시 손실위험 정확히 설명해야 - 경향신문 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBUQ0l5TDdIX0ZNeVBKcWROYW9vZ0liZWJ1bzNGaVZhdHlDdUdYWm1xSWMtWkhQSUJ2LVMyOWQ3NU4xRWhCQ3R3VVBsMWJhMklxYUpJTEhaZ2d0d9IBX0FVX3lxTFA5X21XQUxJSnI1Um9ZaGNScHFsOFYtQ2xRQjMwa0hUQjJoeU5NeWtpVURONTVnSkd0cTYtN2ZZSFpmd0RLTWRRa2NpSzdSdmFzbU9IMG1TT0dzYU9CT3Fz?oc=5 |  |
| icfr | asiae.co.kr | [단독]기업 부담만 키운 신외감법.."4년간 감사보수 84.1% 올랐지만 품질은 '미미" - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5RMHZERGlUd2hxZmhqQjV6X3VTcjBBb1c5RG9UU3E3MldUd3VKTUxtTFBMdUt0YXFoYVFmSkJUZU1PdGpUemtDQktTWlpLUnktaEgtM1VPa3lvdUVkejJNbQ?oc=5 |  |
| icfr | fortunekorea.co.kr | 글로벌 기업 깜깜이 실적 드러날까… 금융위 외감법 개선 검토 - 포춘코리아 | https://news.google.com/rss/articles/CBMickFVX3lxTE9GQnJfSm5OMk5pOWVUUC14aFBrQUJUZEJuMnVzLS01MU0tM3M5UzA5RzNPTnVfS21iUzI1QzZxNmU0a09iUG1RU0ZEY1hPdUtzNEFDME9pS1JqdmlFZkhULXUyWXh6ejZ5WU8xWTRmMFhYUdIBdkFVX3lxTE1Md0FkSEpRTmxlZENOUXBSRmtDMzBoZjl6dE1xTi1QcmtsN0d0OTR0NXhyVjdGUGpGSlc3dXpoRnNBQldzcWlzU2NzRlhsdlJieGhUS3o0ZUtFcnFTLWdCdmtDbmdaOVVIR0RRMU10LURKRXBIUlE?oc=5 |  |
| icfr | ceoscoredaily.com | 금감원, ‘여전업권 내부통제 모범규준’ 마련 - CEO스코어데일리 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5uT1g3UWpVTlBNRkRaZ0lXdFpDT1RuekF3QmIwVlE2NFJaTTJYRmZSaU5fRERFUWdoaldUc3BYZ05pU3h6RldDSFA3cUxpME1nMzRtMG1QWmdrNU1jcUgzRDM2WmdnZw?oc=5 |  |
| icfr | investchosun.com | 올해 외감법 전면 시행, 표준감사시간제 도입 등 실무적용 진통 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPU094cWNReEdYMkZncmkzdVR4eXkyX1BITTU2RXlEZzhBdDc3eVRSM3B0LUJ3VW85dzFZVF93NHBIVEdXc1ZqdFRXUGN2R0VlQUFadkw4V0ktTVE5N2t0clhDZ0NneUxWa3diWWExT0FhV21GVmpiZkxtN3JmSmo3MnZiRQ?oc=5 |  |
| icfr | 한국경제 | 회계기준 위반 내부감사에 과징금…외감법 개정 후 첫사례 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5lQlUwNGVxRFhSVUUzSlRnemExbzQ2M0Zka3ZMS0pna0RFOFZVODRiLWJwN1Z1dF8ydS1JaEdFdXhHeVlUM3c3UHpXZ05oamt6a0NBY000a1NEdw?oc=5 |  |
| icfr | 한국경제 | 新외감법 5년간 감사보수 급증…"중소기업 회계비용 부담 심각" - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5ieTJMTTF5dmsteU5Vbk9DTWR0LXI2REVHb1lTZTF0aDVPMVIydTN5bGV4RU9hRDFOeE5jejVaNkF6NlRaVXpuY0s4eWZmN25lY2pyeUpxZmIwZw?oc=5 |  |
| icfr | infostockdaily.co.kr | 구글·애플도 외부감사 받는다…新외감법 국무회의 통과 - 인포스탁데일리 | https://news.google.com/rss/articles/CBMidEFVX3lxTE9Kam5CNFJQNDh2bVZEZ1E4Wk82MURsd2ozUGlwWWNjUXhHWTQ1bTV4ZVJPdGlPN1pKWTlSX2ZkS3hoUVdtbUV1LUtxWHIxcEZPZGVxZEs0TERQZkt4NnJHM3d0NTI2NTRJaVdGRm0zc19IMi05?oc=5 |  |
| icfr | 한국경제 | [한경 CFO Insight] 신외감법 2년...감사비용 70% 폭등 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBCc1VNZVE2U181NVZDQzlZYnpVM2E1MEtxdXRDS00tUGVlN0ZSTFVzNTRhWFQxc1NKUFFtYjVKWEFDUmZkZVItN21jdkJvSFphVUVVY19QNVVlUQ?oc=5 |  |
| icfr | byline.network | ‘신외감법’ 적용받는 유한회사 – 글로벌 빅테크 기업들 - 바이라인네트워크 | https://news.google.com/rss/articles/CBMiTEFVX3lxTFA5WXBCTzF6LXIyb3R6MDNzazViYWVBNzVjOHVCMlJncXdyUTdxQmdmMTFPNVpNckVFYXBlTVp5TkFZY0MxcWROUy1NdDk?oc=5 |  |
| icfr | dealsite.co.kr | 新 외감법 11월 시행…감사인 선임기한 45일로 단축 - 딜사이트 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE1NaWU4UmFfaG45YU96emctbzJraVJoTzJ1Z1pWdUJiRE1uTHFkOExPejVSMDdWZzJpRHJUbkpkMTAxT21NY0Q0Nm13ZXZZZw?oc=5 |  |
| icfr | newswell.co.kr | ‘신외감법’은 분식회계 때려잡았을까 [사자경제] - 뉴스웰 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1uanRDX2xxdzlFYkx5MHQzcGh6YlUyWFlBdEl1ZmZNbU9KVVptbzNaNEpFWUFYN3BVd2tXdGpUb29hODR5RGtuaVlsaDVhdS1xY3IzZi1wOUZxeWdrVzk3UFdab3I1MDliLVNB?oc=5 |  |
| icfr | joseplus.com | 더존비즈온, 내부회계관리제도 시스템 ‘DICS’ 출시 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5YdU02NTVNcUpacFpVMVJmT1YxZnR5amRUOFk4Q1hXM2VuZ25MZUc4U2ItbEc4ZGpUVmlFZTQxZ2tDclQxaFlTakp5eVptTHdkQThsanc0TFjSAVNBVV95cUxNSTNmUGJpUVlGTXlxODlYR0h4RXJ5eVdwV3cyMVdTN1A5WllFcVQyMEVmZ2FJZFpqVWRpNUlQcjJpb0tnVWk1RktqdEdxMDd1aU81dw?oc=5 |  |
| icfr | outsourcing.co.kr | 신외감법에 기업 긴장감 고조..연말정산처럼 준비해야할 때 - 아웃소싱타임스 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBJell4UFFaM2s3SHhlekY3cVM4RlF5a1hoM05oSzNWVkwwN3RUVENnRHBJRUR2ZTR4SnM3ZmVVQlpTT2E5LXlPN1dyT0tuNHpkNjNVQkwtaEY5UmMxanlTLW5SWldacVhVUjVBdW91eUY?oc=5 |  |
| icfr | etnews.com | 씨에이에스, 新외감법 대응 위한 내부회계관리시스템 'ControlWare' 재출시 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE03bTFIY0VhM3FDbE83bncta3kwdFFMNHFpY1NVb0lZV3drZWpOWUViNzZSekhXM0VxVmJCZ0VPSmdHQTlocUdkY3IzNlNTQQ?oc=5 |  |
| icfr | 매일경제 | “외부감사 대상인지도 모르는데”…감사인 선임부터 하라는 외감법 - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBfb3RIa3ZJZXVfMGlqNXVPSzh1bXhyMDdxRXY5Zm9tM2xselczNFhncmwwWGk3VE1McW5RZ1cwY0tydHBEdW5oRWpfUm9JMEVINFdhUg?oc=5 |  |
| icfr | newscj.com | 금감원, 여전업 내부통제 모범규준 4종 제·개정 - 천지일보 | https://news.google.com/rss/articles/CBMiakFVX3lxTFB0QTlNOVN0VHVIT0FTSjljVGVFaGkxV1BCYzRZZnFWNFpCZWMweHFnN000WExSTXhlN1FYTlhZRlZHa0xDcElIa3l2cWF5LXdITktTYjNZQVNYOWNFT3ZPbEEyaXM2MWp5R2c?oc=5 |  |
| icfr | joseplus.com | 세무사회, “외감 대상법인 확대 골자 ‘외감법 시행령 개정 재고돼야” - 조세플러스 | https://news.google.com/rss/articles/CBMiU0FVX3lxTE5OQkNBc2ZGSmhIWWNBQURUNTFsbE9rSEhmSmxKUjNJMW1kX1BLc2RHM3FHejZTdklQV285dFZaUmV5aTRuaU4zUWRfa0NCTXJ6RHI00gFTQVVfeXFMTk5CQ0FzZkZKaEhZY0FBRFQ1MWxsT2tISGZKbEpSM0kxbWRfUEtzZEczcUd6NlN2SVBXbzl0VlpSZXlpNG5pTjNRZF9rQ0JNcnpEcjQ?oc=5 |  |
| icfr | zdnet.co.kr | "중견·중소기업도 '신외부감사법' 곧 적용...미리 준비해야" - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE94ODR2UVJKYTdMMjEwVWZRRW9vUlFQdkc0enB5RFBiVTgxRjBKUENtLTFUeXpneU5nZ1k5THlfa05PZWdZZTAyZFFVZFBmaEt6MFlJY2h3?oc=5 |  |
| icfr | 매일경제 | 삼일PwC 윤훈수 대표 연임 신외감법 회계품질 강화 성과 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE83a3Z3OEV1NUlXYkduTHJ6SkRldDk1V0JyaVBXdTNqdlFJUnNhVkZybkdRekhNTHFUOVFNWGVvNTVyZzRwOVh6b1dxZU9jM0xQ?oc=5 |  |
| icfr | ajunews.com | [경계불문 DX] 신외감법 시행에 ERP 회사 더존비즈온 바빠졌다 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5DUVhuQ0cyWmN2YmtERDB3aWRYTmVGMGlfek8yQ3lQTVpkTFdMLTZKVkpqZDN6RnhpQUhLcTVUa19CdlROS25TdUdkcU9rc0IyNkRYMUhKM2tIQdIBWEFVX3lxTE5NT1pQdWFtT0RrNS1SbG1Fdmx1SmhJYlVMcjQzSmpMenpNbFhtUWVNZldfc3FyekduZTkyakl0YTlHZ0R4MkZxN002Zy02cWV4cTlGMGlfR1Y?oc=5 |  |
| icfr | crowe.com | 외감법 시행령 개정안(금융위, 2014.3.24.) - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5VTm1YRW9LcGZYRnJXLWNYcGhVeTZDemhhU2J4c1dBQ3NEeGZsaVNwYkxxNEZNS1lzNDlRNTFPamhNY3Y0T3RvdWlhdmRIWjVsOHZMTlB1RUE?oc=5 |  |
| icfr | paxetv.com | [1분 영상] 최운열 신임 공인회계사회장 "회계투명성 높이려면 신외감법 유지해야...감사 비용은 투자" - 팍스경제TV | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9tWWdmYkxZY2dXTDVBV2xJeFUtLXU0S213RklleTJDZUlCd0ZSQTFyc0FPdjVhYXBGZjBQTXNaUHNsYXpGMzZlMWNMNGMyVlZSNWc2WEd6c0NtX0VibnVjVXphVmdpbldj?oc=5 |  |
| icfr | zdnet.co.kr | 더존비즈온, 내부회계관리제도 시스템 'DICS' 출시 - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE5ZWDVfQU95b2dIdy1LZE1MZWxXRUNPY3gzTUxjLUNMdDVjU0draEpfMWZJOEJzN1gtb05BVUZiNE1xODV3LW5TTmR0VnA1YnJYV1ZhbEZB?oc=5 |  |
| icfr | biztribune.co.kr | 금감원-여신금융협회, 금융사고 예방 '여전업권 내부통제 모범규준' 시행 - 비즈트리뷴 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1lVGxvUjhBejhNT0I0M1R1QkY2czc3VUxBWWFoZjAyeEJycXJtNGxIMFdHaFppOVlSX3RrU3lqOUdtYkE0cGZmRlNJaVBIZW10ZVB3VnJQTFRYOU5WYkZ0WDlSN1pPRDBmVEJoVEZDdVQ?oc=5 |  |
| icfr | 매일경제 | 신외감법 적용으로 2020년 달라지는 규정. - 매일경제 | https://news.google.com/rss/articles/CBMiU0FVX3lxTFBXT3J2cVgzODYtbnFFZkVxcHVsNHYtd0R5LU54SmRyWXFBTy1UWnU1dHJQYUpoSW5tUlRUTGM2SHc3b0dtN3JPSnBxQUNTSUVwcXhR?oc=5 |  |
| icfr | 서울경제 | 카드·캐피탈사 순환근무 강화…금감원 내부통제 모범규준 정비 - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5yMmlfZHJmeGF0N3BFaW0tS1NmZUZXM2dEQXBCUmM5NHV5aEJwcXNCN0Z4bG5ZWlhsaGpuU3FGUDgwQlZ3NTRWM3R4QVRVUUcyVHfSAVNBVV95cUxPZ2JSaTVKelZ2S2NNQTQtNzRyaHQzODQ2THVqOWFOVHhVaEltN3NpdmRfR3VIaG9WZzRXanRaOWdndkJHYUFMWDRXUWh4NS1HWVFoTQ?oc=5 |  |
| icfr | fntimes.com | 금감원, 신외감법·K-IFRS 제·개정 내용 설명회 개최 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE51eTFBa0dYOXQ5UEt2bmF4SFUtZ0cwS0l0NjZRSUZTYlQ5d01iOGNPNHBQTTBvQTA5N2lycVJYc0s3NW16T091M2xmRjVydmRJekFheUU1TXhvZU94MXNaZVBvQUVMLWtMUXdvWkcwalR4NTZIbUpnV1JSZnA?oc=5 |  |
| icfr | news2day.co.kr | 한국캐피탈, 내부회계관리제도 고도화 나서…투명성·신뢰성 제고 - 뉴스투데이 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE1fVjl2UnRnek5jelpoRk9reU55VW5IR2ZuSGpGbkVzNkVuYllnbExVWUZlMTU0N2JLalhEdmhwSmtPcDdYQ01ua3RJTkU0dFBxUVBQdEtmdHBaOWl5Z1E?oc=5 |  |
| icfr | fntimes.com | 증선위, 외감법 위반 현대회계법인 회계사에 감사 1년 제한 조치 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE1ySlhLTlhpYk12dzAyVFdWcExWd1N1R2R2ZDdDZXpvZi1iTUEzTW1YMlZPR3FfRGxfV2p5SnJiaElfSDduUmM2VkFPNnhmQS1TbEk2WlY1TlFzRlpiTGdWNDMxeW1ERnBxNjBBREk0ZlZHQUtyanFGWFRYQVE?oc=5 |  |
| icfr | newsis.com | 금감원, '알기 쉬운 신외감법 가이드북' 개정판 발간 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBUTld5Y21uSHZJQ2lhMTlHMDRvNVBQVW1NaVRZbEtIdW5JcHppMHlEV2s4YTQxX2RYb3JrQmtWYS1DN3RZUlV4ZERXQmVuaGpqTURVQlpXbWJtS3pQTzZSddIBeEFVX3lxTE41OFRNcWhBbGlfVU02TVh6cXJnZmhCb04xTXdEaGlzNmUwYWMzNkI1MG11YkQ5TS1kTy1GaGxtdjdCTEZPV0FXeWtkVXRlai0tbmZUSDBUbFJvak03VWhqRkRENDQxOHFnSlhqbWprM21fT1J4M0MySg?oc=5 |  |
| icfr | fntimes.com | [프로필] 최운열 한국공인회계사회 회장…신외감법 주도한 전문가 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE4wWUZmaWJVbHVCRHNmQng0VFYxZG9kTGVuQmhqSmtlekt4MEZtODRIWTU0ZjhYczd1dzZIaWlCTzJBNURnWVJqRmp3ejA3end6ZUZMTzZtbkxYMmV6b2dCQWJKVGRjc2QxV2dUVUdSSWNydy1YdndvbzBZTWg?oc=5 |  |
| icfr | infostockdaily.co.kr | [人터뷰] 채이배 의원 "新외감법·채무자 회생법, 임기內 가장 큰 성과" - 인포스탁데일리 | https://news.google.com/rss/articles/CBMidEFVX3lxTFBDZjFuNmV4REJIeXBfT0ROYzZNdkxNeVBHdHlBMWE4TnVyb3B0UHFKWjRBYlZNTjlXZ0FQVzJCLU13WXppV2FGaTdLakdPVTRxd2JvWnJzM1pIQ0tzUW9mMmFEMlNLcDQwYXFodWM1eFpTblRU?oc=5 |  |
| icfr | sejungilbo.com | [재계리포트] 新외감법 ‘그룹 연결회계관리’ 비상…더존비즈온 ‘EFIS 10’ 주목 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFAwMkJtZHdlX3lNSUxIMWRMMkNZb0tRbjJkNHF2Sm0zbm5GeFdjeGE0R2RRRFhyX3FSbXJRTXpPVmpBSHlKR0R2NzVPTGtES1pTZjhhd1hkbjNzQ0dXZGFxWVZ4dnZaelltNnZ1Zg?oc=5 |  |
| icfr | 서울경제 | [시그널]삼덕 '新외감법 수혜' 업계 5위로 컸지만…허술한 내부통제로 신뢰 흠집 - 서울경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE1wcVNrS0Rqd20wX1JaekpRX09kT1NaZmRjY2xBY1RqcWQxM2NzMlJ5UVpUVGgwRHBNOVR1WWlIaHItYmdCSXp1MFk3WGRyY29xTWVZTUNpWUI5dW5jWE9LZFZR?oc=5 |  |
| icfr | fntimes.com | 신외감법 시행 4년차…감사인 선임제도 위반 기업 전년비 177%↑ - 금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE1scHBINWVyT3R0NmVEdzNYeVAyLW9qaEJic2JFSjlJc1ZHTHdydzlYOHJQRXh3X3Rqa1RqcVlVM0tYREQ5UjBhMUNVbFAzQ3JyTU1obGlkeVRSM0tzV0NSMkcySy1vZlM4TWwyQUplTWNOcWo2aWg0NC1DcVE?oc=5 |  |
| icfr | itdaily.kr | 더존비즈온, 내부회계관리제도 시스템 ‘DICS’ 출시 - 아이티데일리 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE1CODVGNXBKQjRGMjhVY1pUU3JiQXIwU25Ga2NkeU9IR0xaVzlwYXVxdkZSeFVWWG00WXprcHlIRlM4R0ljbFhvWmFMeGRPTlRnbm1uT19JWHdrS1FzdFhTbTJjZEU2QQ?oc=5 |  |
| icfr | biz.sbs.co.kr | 씨에이에스, 외감법 개정따라 내부회계관리운영 소프트웨어 재출시 - SBS Biz | https://news.google.com/rss/articles/CBMiU0FVX3lxTE9CdDhZWEJKNm1ZdWRTcDM0RndZMkY5dGo0cjZCU3RucHBFM1BVeUk3cVFzMEF6WGdMWC0yNEsycTNJRWtTYlltcXNIa0pjaTZDaHhn0gFYQVVfeXFMT3lNY1Y5VUxSOHVnU0ZiWEZyb1M1V1ZMVElxZnIyU0U4TlEtTHE5aHVwekdxU2p5amVVcDYtaWpzcHBqUl9JT3RyM0RELVpKTmJ1RzJYSGszUg?oc=5 |  |
| icfr | 파이낸셜뉴스 | [인터뷰] 채이배 의원 "외감법 개정의 주역이 회계개혁 완수해야" - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE9wdUF6OXdLMktRWk9RTlBNaEIybnUzb1NaYmgzTkZ6Q3VLcndXNmRCQlhzeFhyTWFBZnU5WXVIVl9aQWplZFdnT3ZReGkzaDJDMTNVUkJhTXhndw?oc=5 |  |
| icfr | mdtoday.co.kr | 새 외감법 시행으로 상장폐지사유 발생 기업 증가 - 메디컬투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Ial8wQ3JZWnhiVWprVkhOMV9JUTNyZXk5Q01CMWFsbXBReURBN1pJd2xsX0VhY2JmMEN2QzFVZlJIc040bTZkLTEtVzJ6UzYtdWFuTlhsOHlHUlR1Y2l5R1QwdGh5bURtLU5MdQ?oc=5 |  |
| icfr | 일간NTN | 여전업권 금융사고 예방을 위한 '여전업권 내부통제 모범규준' 시행 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE5YVW5sNE1GN19VOTFHTVd6OGxFWE04LTA1d09Id25RTVd4VVhiU2pQdlAwRGlaUklEZjRzOU5oRDZJWmdDTGJ3ckU4U3Y5Z2t5OXVEUF8tdnY1WVFHQjFaeFYzYzVxa2RjbFE?oc=5 |  |
| icfr | donga.com | 카드사 고위험업무 5년 초과 근무 못한다…여전업권 ‘내부통제 모범규준’ 시행 - 동아일보 | https://news.google.com/rss/articles/CBMidkFVX3lxTFB0NUVYMHh1RFBxTUpQTG9IbGVXRkRKRGQzcFdBanRCWUZsbkFlU0c2ZTVhYTdCWDZwRURKYkIyN1hIY1JtYjJyVnVBaW5VMWdteFNvZldWQkhlTHdrdVgyQlgzb1IzcW9uZlRtSGZXaXBkcnd4MFHSAWZBVV95cUxNMVltbFQybjRZSU5tN2w1X2ZOeWFnZ3gyVVFrTkJZTUNiU2NIZjQzc0JOYm40VlNibDVjYXZhTVNZRlgtMU1kWG05WUMzWVR2VXdoRk51QS1nc1JNR19MX3BEV0V5cGc?oc=5 |  |
| icfr | 매일경제 | ‘新외감법’으로 상장사 회계법인 교체 쓰나미-삼성전자 감사인 누가?…빅4 판도(삼일·삼정·한영·안진) ‘흔들’ - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFA5cno2VzNKMGd0UlJ4UjI1Q3hSamxObEItQWNqYThZcElJYm4tR25UZGVOYkhVNUhYcXBMNlpGV1hLQ0hOQUZnck1jdFBHWXlLcXk4Vw?oc=5 |  |
| icfr | 일간NTN | 외감법인 주주 500명 이상이면 정기공시 의무발생…"IPO 예정기업 유의해야" - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE90S3ctZnFaZkQ2T0t1VmVXRWNnS3Y4ZjUzVVJPalhHbUxuU0dtWkZiM1l0R1RHZlNsdU9SZXlMaE9hczI4al9rM2ZKazljbmhSN3lXVThzUkV1ZF9iZWpRemVPbENUa2RFd3c?oc=5 |  |
| icfr | fntimes.com | 삼성 등 금융그룹, 내부통제 구축·통합 공시 도입…감독 모범규준 5월 시행 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE5GRTk0ekFOakRta0tINzdwNTFSQU1yb3hzNkRKbHN4dkxVSkwwWXRHa3l6UVBSdFdBV2JxT2JGV2tlbzQ2RU1nUGRIdDVYVTNPWmh6eFJZT2ZaUEJVWGduZXdOOXhiOFFCaWJhQmktelFFcjJ0U3FJS2lpQ2Q?oc=5 |  |
| icfr | koreatimes.com | 뉴욕커뮤니티은행 시간외 주가급락… “내부통제 중대 취약점” - 미주한국일보 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE00RU5BZlV4WWcxME1wMkxFT1dJdG9HUFNwNW9ybFdVX01pbDYzbXcycGpKUjRkendXc0FtcmpaOEwyUnJjT0NBRDlabmEtZ2VqellSOA?oc=5 |  |
| icfr | ajunews.com | [기업쇄신]최종만 부회장 “신외감법으로 회계부정 어려울 것 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE04aDRvZjFQWkc5Tl94eFpxYmRaWFczbG5VdHBGREhIN0JaSy1MRnBqZ3hTdlpodmItZHhrR2lsRmpWRTdWdTZkQ0FYUFZkcndwNDF3QnRPbUY3d9IBWEFVX3lxTE8zdlk3LWJBOFZWZzVRbmtsWjhUNU1Sci0wazNJRVZtNDA4VXEySXBzWXhPcWVibmhGb1FDc2hBQjFpSm5PTU5BR2o2VlAzU1F4c1Y5YWtZYUQ?oc=5 |  |
| icfr | etnews.com | 더존비즈온, 내부회계관리제도 시스템 'DICS' 출시 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE1iaUMtMm55MWd3dEp4WUpqdWpyUW5qSHVTNVBPQ0dhYUF6S2xDdXlMX2ZkeU5FRE1ReTdycWMyeE9rSHc4amZrSTdnV2Jtdw?oc=5 |  |
| icfr | sejungilbo.com | 전규안, “신외감법, 기업부담으로 작용한 측면, 기저효과 영향 보수정상화 과정이다” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBsRWt5LS1Yb21JWFRMNUJGdHdJSUdrbnE4UFktTTV5cjNQZWpFN2x0aXo5VW5RdjE5NUtvSXd1UEJ4Y2lUdmtDZU5Gc25NcHZoOUt3bmg4VVZDNUIzU2w3eTE0NDNQQkhkMXdQZg?oc=5 |  |
| icfr | businessreport.kr | [Strong Small Business] 더존비즈온, 내부회계관리제도 시스템 ‘DICS’ 출시 / Durzone Bizon launches internal accounting management system 'DICS' - 비즈니스리포트 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBnOTNER2FIUXA3N3Rob2VrNWpBUTJrZUtrejZ0cUN1QWNRU2xTZ3pnRnZoX0pLSTFhbWhQMVVobE9fRXRocmZFUnNHdWZnRUViVlBySFNJRkQ1Y184MzczbmFHaHVmbzAxN1pIaDBFRQ?oc=5 |  |
| icfr | m.bikorea.net | 더존비즈온, ‘딕스’ 출시 - BI KOREA | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1oSE9NUDlTaGlDenVfdHhWYVZMcVFJSUxGUU95ZHAtNVh6Q1hQSlZSNmVFM3RZWUdDb2ZfZmFnNmpyWm96RUVGOFBWM0RBdXlISlBuSkt2QU9weEYybFZMUkF0TUE?oc=5 |  |
| icfr | sejungilbo.com | 외감법 시행령 의결…재무기준 감사인 직권지정 사유 삭제 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9PNU0zR3U2TVgyaDV2dURKYjFCUEgyeUx2NU9xV2pKaDVWejUxMXJxWXJuR2RKWFpKb1NIMndscWNnT21IWi13dEh1MHYwM2FDTnNzVGFTVHRCbG50THdrOFE4MkFkQlU3YkIzXw?oc=5 |  |
| esg | PwC | 지속가능성(ESG) 공시 제도화 확정 - PwC | https://news.google.com/rss/articles/CBMiqgFBVV95cUxQZFhyeXl2dTMtUEhMSDJRNHlmWGhZVFNuVGt2SzBTYnRzNTJhQ21NVlAzRHk3Ym9ESl9MbWZibnh4aG15V1lnLUdId0ZBY2RqR2VZd25QbjNhSlB5M19wQk5JcXdGVEdpRkFSYjZvRDFRSzRlNVNjSWtQQkV5UUlfSWJoVGFlVTh0MUsxYVZoQmp4MWhDTWxuX0c0V1EyV3B5SHBjX0dZRGNWZw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 미뤄졌던 ESG 공시 의무화, 2028년부터 단계적 시행 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1BdXB6anZGSm9NNDRObEsyRjJJbGJlOUxnWk8yOFVUVXRsLTAxU0FMUDMwMXo1TXZzakNuanlEeHBaWnpFLXRWR3lXZ0ZJemhIcEo1MDVDX3JONFNvN20w?oc=5 |  |
| esg | samsungsds.com | 2026년 ESG 공시 의무화 동향과 시사점 고찰 \| 인사이트리포트 \| 삼성SDS - Samsung SDS | https://news.google.com/rss/articles/CBMiigFBVV95cUxPUUJ2WkFSOUN6N25YS1RjUTRlWS1EeWx6MUdhSVlVdjdMeWV2NHNyRTFwTVpuWDRvUElPVm43ZXJXQ3pLQ0M4NFlLdTJyZURiOTYwb3VXTHRBUnJQMFFTU3ZMYjRUcUF2OXZsWHlrYWhWSmJIWHV1WWJpOGFoTGc0VWNmdnl4NnBXYkE?oc=5 |  |
| esg | KPMG | 지속가능성 의무공시 시대, 기업의 공시는 어떻게 달라지는가? - kpmg.com | https://news.google.com/rss/articles/CBMibkFVX3lxTE1qWkg4MnRXWGhoQ0RHdFdwMlJOUTg4bm1FSWtobWw4X1JNdE0tTUlndWJ6QmktSHFidGgxVUFxQVBQeUhNbE9VTFdvcTV1OXVWYTdObFhLdElZYTg0NkQ0MUwwN0ZabGlVU3hMeWFR?oc=5 |  |
| esg | 임팩트온 | 【종합】2028년 ESG 공시 의무화 로드맵…핵심쟁점 6가지 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9ERWRJb29XX3JMMmd4b2pLZU1SZmZoQURQOFZpdjZYeXlyandLUXhkdThRMDV1RUM5OUdLeDVYc3BDV2pWY3I3bHp2M3BLcW1SSnZuajBKRXZVQ05Qdm52MTg4OHVGcXozUXc?oc=5 |  |
| esg | ESG경제 | 정부·여당 ESG 공시 입법안 나왔다…제3자 인증 의무화 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE44WUtnTkREZjU4RzdtSFZIcG1PcUo2czNDX0RKdWFITEVsZXppZDk1QU5aS0JMdHRfTVFXOGR3WjVNc3R4eVNKZU9GeXVuNVplZkFIdjhwRmhTcGVxazZxeTNDSzRZbjQ4MUZmOQ?oc=5 |  |
| esg | lawtimes.co.kr | 금융위, 지속가능성(ESG) 공시 로드맵을 통한 제도화 방안 확정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9HODdkYURIX08xRXZZWV80VG1LOExsYUlhYnhpbUlFWlJ6enFCM3ExRUdkekhEY180Sk9OS3lqenJhQmZ0WHRuVENaVWEyWTZQQ1lUTTkyUFgyT2pxdC01ek1JRXpOWm1hZXhPNTBn0gFyQVVfeXFMUFdFT2FsVlNLc1UyZHRRQUdzOGgzN2FXSWs4dnpXdncxVlMwbUlvRThTNi1OZldobktzSkVvS01PUk1IRHNHWVFXdXh2WXVHZHBMaUlRb1RkeGFBbjJnOVFhZk5pNmloSXp4OFBIdlZpTFV3?oc=5 |  |
| esg | PwC | 지속가능성 공시 제도 로드맵 초안 및 확정 공시기준 주요 내용 - PwC | https://news.google.com/rss/articles/CBMif0FVX3lxTE1Gd29wMWxoczQwX09wRThxRzhCam43V3VTRHp6LWFzQWgyZUdjeTF5dzJBZUJoYnlLZFdYWEZlbWVmRDNEcHM5eGVpTGhPSThiUEtkNlpBTlVVb2laR1FlSnlCa2ZBeG5uWFFvaHNfdG9LeExxeFRLc1ltdXgzcmM?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 또 연기…국회 일정에 당정 협의 보류 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE10b2lHcFJxSk1ZN0ZNMUZFLUxzajM4XzktSUZzU1NaQ1B2WDNGX194UF9EUnVOZTJPcjBjTC1FbDI2R0xGSWFQTUc5d01xZ2NVRWZQVEwzcXlQQXM0aFFUYTJmS09iSGZjX2c?oc=5 |  |
| esg | lawtimes.co.kr | 지속가능성(ESG) 공시 제도화 방안 확정에 따른 기업의 대응 전략 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFB2aGRwZ0x1V05meG5NY3I0ZFUtSmQ5bkZQSFN2c19wbzAxNjVZVzRNRElMSDdhWjJPeXdPRUd5Q2RBcWhwVWtQbkxka3FjQW1NOE9IR1dFeGtta3N3YVdOSDZzcTB3NFZjbVd3NHdn0gFyQVVfeXFMT1hzSVFtUURPX2hWY1VYeXYxS1I5OHUxQzE4enl0eFhLOGlFek5tdGxIUWRMNkpyYUdISm5mbmRXQ0V4WXJmT2xmR1J5eno3YW9pamo4MnpoVlkwZmVtLXh6WFRGRjJkd29iRVdJNzAyckRR?oc=5 |  |
| esg | lawtimes.co.kr | 국내 ESG 공시 제도화 본격 시동 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5kbk1xU0x1a0cwQVljOE04dEhreG85a3BjM0t6c1FxSDlhNjlwYWFLTTY4SnV0OVNzNkhCYzBRcW00bm5BUUZTa3Mzc2MtaEZQbzljanBEeE1RaEx1bUstRDdZNHl5ZDF6dXl0Z0Rn0gFyQVVfeXFMTUVhTndvYnNDYmRtMnFfVFI4Y3FNNEotRU1jZEdyRVROb3gtdktfYUV0UTFaSWRELXZCZktPX1VqSU9mTGd3b3VoU0FyTHo5Qm5ybjkzTVNIVmVKLXRyb0F0bVp3eC1oMjVJa3lROVgycTlR?oc=5 |  |
| esg | 임팩트온 | 이웅희 위원, "ESG 공시 로드맵, 당정청 조율 단계"...상반기 발표 목표 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1FSV9UekJiTzFXSUd6SWYxOWpyY3RIMkFSajZFVC1GYWJhRjYtd3JCTTBkbEpQMWJkcWNpRjN3LV9HSDBCWnFlUE1BbTJpQTdGZDBfV2pwZV85SWN2YXJNN3Q1WmhaODlYYUE?oc=5 |  |
| esg | electimes.com | ESG 공시 로드맵 확정…10조 이상 코스피 상장사부터 의무화 - 전기신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5XUnhUekpXVlVFZEFuR0ZtdldTYlhvX1A4Yk84UVZqc0xCLTVYQVlTT2wwLWZRUkNGb0FpWTZaeEJzUFNXWVpwYlFJQUhvTmR3aEtOS0FKeFVvQzBiVGJObkF4X3phc1VScmJMQdIBcEFVX3lxTE5HcHpjSzJTMnQyakNLT190LUVLX3ZGNXM0LWJKVzA1cXlHcjhVc1dWY1V4OGFrcG42REdfMWJRVmlXVUcwZ2JYTXE5ZE1BamduRllrbGZReTBqbjRUeWVQZUl2cEdfZ09CRVFRemlvS3Q?oc=5 |  |
| esg | ESG경제 | ESG 공시 로드맵, 첫술에 배부를 순 없다 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBPX2hhTW1EMXNjREQ0VUNMX1JwMmNuWERxcm5QQ25RMkNvM0VaTXR6aGwwVmtvcXF1YnY3aWYtUGtsNW1ibFJ3QUtETlVEZ3AxU3lwU0tIam1XaHdvd3pTcXVBQ1BOYUktaWs4VA?oc=5 |  |
| esg | lawtimes.co.kr | 금융위원회, 지속가능성 공시 로드맵 발표: ESG 공시 제도화의 본격 개막과 시사점 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVEVSX2pWYkx2QUFiakxBejZKeEE4R2NSUTdZTklmaDdSSzBldDd2ampaUnBadjlfWEgtU3FPcHBKNGc1SEM3b2tROFU4NWNZUzVpXzRvNEY1V1oyaHNfZnNIQy1IZjVoZHpHc3l30gFyQVVfeXFMTS1NcDE3Sm5xZVFlbjJ2ajJqVGNpWmRUVFM2X0tjM0tIdE9NSHp2NmtyNEcwc1JPU1o4MXdEVXJVWnJfdmJLN090T1JRU3JEai1aejhxMVhxQXpGdVJvY0xGSTA1NlJIcElPTUoyVlZnUFpR?oc=5 |  |
| esg | ESG경제 | ESG공시 로드맵 확정 막판 진통...발표 5월 초로 연기 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Sd0U3WnpadDd3RUJXbGhrb001NW03SWZPYXI5SUlrX3VtVjBucGJDN1lYUU4taEpNSFZEVjVLaDJwRzNOcUwzSTBsV3JzVWoyZ01BeUp4ajhGbmxJVE9kOVB0NmpIa3RkZE1SQw?oc=5 |  |
| esg | edata.ekn.kr | ESG 공시 의무화 충돌…“글로벌 기준에 맞춰” vs “기업 부담 적게” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5ud29WMHQ5RnNleWFLbDR2TFJfSzh2UXlZWjZoWndQUnp6NHI3NWJmaUlfOFgwcXFSM1liQ1E0MEZZZWhDMXRsZjhiT0g2SW91azQybGw1aGVDSUMxZ0E?oc=5 |  |
| esg | 한국경제 | ESG 의무공시 본격화, 기업 밸류업 골든타임 왔다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBMMkdOYi1ka3NqWVdLWHZPalRkcWplcUhuOWw2ODJwSTF3SUtUd3AwTlhhc2ZQZElaczlkdjRwSnotLVFyLWtHaDRIdG9RcW12VDB0UlRNNFk5QQ?oc=5 |  |
| esg | lawtimes.co.kr | ESG 공시 제도화 관련 이슈리포트 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5EMkpMWHJyY2VNTVVVNmtTY3kwZWZYWVZiVUJJckppUG1jVXVKNTgtVVNNUUR3ZjhRM1ZET1lVQjhsRVZsRUhiSUdkSTg4Zk1zbURTVWRoYXNrc0hzMjFmNFI0RDhqSDlZNWU5NGFR0gFyQVVfeXFMTjVFZ25veU9tNzdSeXRNRmFEc0t5MlY0ZVBOaV9mUTctZW1JeG5DNnA4amE4TmZRVEFxa2FfN1RDNkN2ZmkzVXNpeWk4V21FOXdYaURLWmc5eTZ2SE9nV3dScVFzM3JmTVNsUWlvSjZkZTNn?oc=5 |  |
| esg | ESG경제 | [단독] ESG 공시 2028년 법정공시·2029년 검인증 의무화 법안 발의 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5IMl8tNnVMY0FDVnRMSDRSYkEwX29od3lMeXg5Q0tVX0pVbEx0VW42Z0d4TUF5elRZaG12UC1qTUlqeXB0QmFHTEs4LXpnNjluMUNPcnRERDYyQ1l5UjNLZG1DM05aTk84OC1ocQ?oc=5 |  |
| esg | 한국경제 | ESG 공시 로드맵 확정…10조 이상 기업부터 첫 적용 - 한경매거진 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBNSi1jOHJWMGZBWlJGbFEtODYxLUptaVliMWI1THFGNjhEU2NEYWpta0FtRlFieFN4MkpjcWp2RHFYcmcxQks0VUN2TWxpdFp0eHJ1cXdkS2FRaFBFZTU4UFBfWG5aR1BLSGRlZg?oc=5 |  |
| esg | 임팩트온 | 【단독】청와대, 국민연금 CIO 긴급면담…ESG 공시로드맵 전면 수정하나 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5EZEpERUZyWFJJZUd1dDY4blhENWMwajk3SU9kcGVzeDlsUzRLOG5PVkdRUTJEVnZITHNZcXZtNm1RN0l2aXpuZHQ5a25BRkExOVhMODV6czRtNjJDb2htbFJHQ3lrb214Umc?oc=5 |  |
| esg | hani.co.kr | 금융위 ‘ESG 공시 로드맵’ 후퇴에…시민단체, 폐기 촉구 - 한겨레 | https://news.google.com/rss/articles/CBMibEFVX3lxTE04ZHlySHlQd0VkVWdGQTRsOTdXUTJQRkpxRFQxWjc5Q3FEUmt5dVJJY21BLXZwakk4bTJpaUhmNW9rekRMUzEwYmR2TDRjbjdMZENpWkRqc195TE5LRWUxTHM0bEp3VDU4LURtNQ?oc=5 |  |
| esg | 한국경제 | ESG 공시 로드맵 초안 공개...쟁점과 과제 남겼다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5fUHhtNHpadHZiaHFKSWx1V2Rkd19hZzhkUkp1b1dIUGpMc1ZFWnZMMzhtcjg4cjhTeTNnNlpsYzhRZFNUMzlhN25mbURURVhjT2JvcVVqZUV0Zw?oc=5 |  |
| esg | ESG경제 | [ESG 신간] 'KSSB 법정공시 전환 2026' 실전 가이드북 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBrUzRGU3pWdmpXamtLdlFab3psaXNSNWQ4UzVhTm12SDlsNkt1U2xxVFY0VFVGY2JScGxPX1o3cGRaY2JqSlJWT2QxRURKSGItTWVyLW4zY2h6bTNRYy1EOS1YUE9wUWJxamd5ZA?oc=5 |  |
| esg | ESG경제 | 국민연금, 금융위에 ESG 공시 로드맵 '전면 수정' 의견 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9sYWtZaXA5dUczZUZJTGxWWTBuUnMzazBxLUc4cUFGTi03OFFSWFo2Yi03QWNfaVhFckhfTi1BQXUyWjNPeHpwbnA0dGRncnFDVzVKSXFnWHcwQTBXUHlvZXUySGM0VllDNnU5Nw?oc=5 |  |
| esg | ESG경제 | 'KSSB 공시 의무화 시대, 무엇을 준비해야 하나' 세미나 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE81V1p4YkEyeGp6aWFCY2lCYmcxVXNZYm5ZWEJrV21QR0NOSjZfMFN0RWgza3otTFR4ZjZzTnBoQU9sWkw5SDFkSS05bkRQUXBxY0l2LTVQaW5QbWFOR2FWcUZWVE1oSlpNR193ZQ?oc=5 |  |
| esg | hani.co.kr | ESG공시, 공약은 ‘신속 추진’ 로드맵은 ‘늦장 추진’ [왜냐면] - 한겨레 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTFBQR0NwWHowWHdLZ2lPVG8tdm5fcm9pRm5pc1hVdVh0S2s4U2ZnRUx0VGJ2a2Rxb0xWNjF1V0J5bWJadkdwTnVjUWJDYkNwYjJOZS1OSERWWHlwQW1oWmJwT1V0MTY5cTg?oc=5 |  |
| esg | dhdaily.co.kr | KSSB, 지속가능성 공시기준 첫 세트 공표…기업 대응전략은 - 대한데일리 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1qTnFWLWFlSWx2cjVmaEswUXdpRUVlLU5BZHpTN3VlQWZWOHd4NEhqSVZxOThmRXR0eHpVbTlmcjNacFQ2RVl4Mlpmd0g3eXY4eGxVNDhzWUtTaEdCUUl3OHdNdVJfcnBHQnlr?oc=5 |  |
| esg | ESG경제 | [단독] 지속가능성 공시 로드맵 내년 1월 발표 계획 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5wNV9rc2dQMTJKQTVLcnpSbmY2R21OYjRuUzBCSjU4YnNVbGdJMUtsRm53NGlKYVZ5bXg0a05wbmlfYnJzT29UR3R3N2JHaHMxQ1ktdmVxTk5rLXBIWUdDeHJ0bW9oU0haUkliQw?oc=5 |  |
| esg | ESG경제 | 아시아 각국, ESG 공시 의무화 '질주'...한국은 계속 '헛바퀴'만 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9iT1p3aDQ1bGItZFl4NDZ4Z3QxVGtEUS0wYnpjZ1BkTmF6MF9aakdtRVpBaGdIN3dUSms2bkxKUlBjU1VkT2NUaDRpNVdEaEExdDZjWkZEQlI0RjFQS0gwZ3IwRTVpTmNHNWJTMw?oc=5 |  |
| esg | PwC | 아시아·태평양 14개국 지속가능성(ESG) 공시 현황 - PwC | https://news.google.com/rss/articles/CBMihwFBVV95cUxOZXlXZzdsZGtiYXBTTlM2b2pfYWJGbVEwWU5xVTJ2alhvOUdLeHVRVkZVMnRTWGJQbXVENW5Fbk1GUnIxSFdKSEtlbVFMbklWSmpwMmlyM3czSlRyN1ZCRnlXQXgwMVFyUFZIbWhEUzlIZTlGOExkaXFSYnpKczMxd0tlM0E5ems?oc=5 |  |
| esg | greenpeace.org | ESG 공시는 무엇이고 왜 중요할까요? 글로벌 ESG 공시 의무화 이해하기 ① - Greenpeace | https://news.google.com/rss/articles/CBMikgFBVV95cUxNLW1pY1JGTUNqTUZKakJCemhOdW5famNyeVNBSmc0Rno4ZFk4a3VJRFVlM3NYa3g4elhWVXkzaGdtZlRRc21ROVNhdXdMejlMTGlfWGZRZTJqSXVJZU43ZV9EYUZYRTRubHBPenZPTGFEakpjTkhTTHBrdThOMTE2SkFhMXh3azIzU29yRDNWdFl5Zw?oc=5 |  |
| esg | ESG경제 | KSSB, 지속가능성 공시기준 12월 의결...내년 기업 대상 파일럿 테스트 - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5GUDZYRVVFNTRYLV9YNEd3ODdtQjNFQjlxci1ya2FRblU1dndlYm5nS1FLM2NsSnNBOVpyZG1IS0VlQ28tOXZJNklnRW1BRFZuMGFCWnVoYXhiT0dQUk91UUZ0LUlzbUlJT2lR?oc=5 |  |
| esg | ESG경제 | KSSB, ESG공시 기준서 권고안 의결 연기...로드맵 발표 결국 내년으로 - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1Rc1JfaXo1Y2pHTkxyMGFwam55Q0IzUlVkMmhSaEVjYjRJVkVvd09vbERpVWtxU3U3SkduT2xWRDQzOEQwcEREVFFFVzVDcjBscWxJa0cyTlZIcjVSNXVHZTZYckZIdEJCaWw4?oc=5 |  |
| esg | 임팩트온 | ESG 공시 의무화, “스코프3 포함하여, 사업보고서에 2년 내 공시” - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1fTi1xaGVFNUNFb0RzakhKYkJ6dEgxUkhDSndoV1JOUTFKdVpxdGNRNDFxUC1RUjViVE9uM2xva1hhMDZLQXRrOFdvaU5SSFBocS11LTlXWV9vWm1paW1rS2tWMk0yTXUzZ3c?oc=5 |  |
| esg | ESG경제 | 국내 ESG 공시기준 초안 뜯어보니...ISSB 기준 기반, 기후공시부터 의무화 - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTFBLVlVLT1pHMDUwWVA2Nk1xMXFUNENZdzZRT2luYjdJdXdxT1ZsYkg1LXJtcEQzbE1jY3h6LWtWeHFGb3ZvWmhoQXN0OEUxeE9GcE8xWWtqc25kRUtjSU9yRThFLUpmbU53Y1dN?oc=5 |  |
| esg | 임팩트온 | ESG 공시의무화 2단계 적용하나...정부 공시 기본방안은? - 임팩트온 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE10SGgydk8wUXJqOWg5VVI0WUFLNVFRT3d1TWVKX3phQ1lFd2M2UzB3M2RyamZ4WmIwTzFaYlN6ZjVvM0VNQUZlSGhBdVBIMzdBTmFjeFBNYWFOUHVHdnl4WjRLb3JJMFZ5?oc=5 |  |
| esg | ESG경제 | KSSB 지속가능성 공시기준 초안...'유감'과 '기대' - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5IbzRUeVpVLUVnVUk4MGRxWHBfRmN2ZW0yU3VDYkxLbUdteXFPWGdVb05ueXNwTzBSS0ExSUU2V1BTd0xLYUo4eDlLVjc3LTFJS1QtQVVJNVdtZzNvcHF4UjdsVjFFUHdKZnJJ?oc=5 |  |
| esg | ESG경제 | 국내 ESG 공시, "27년부터 법정 공시로 순차적 전환" - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE94R3l4RXlud2VfYjMwMGNvcldzQXhYaXo4UFBpdXlINW5qV2ZfRHJCeFdhNlJLdWdjNXpjV19CbGc0RXlFZV95SW5SemxZa2M2RG1VQ25RbS1zeXJCWEMzUzJ0a2p3X05fZ2hv?oc=5 |  |
| esg | 금융위원회 | 보 도 자 료 - 금융위원회 | https://news.google.com/rss/articles/CBMijgFBVV95cUxPemhwMnRORE1fYU91ZUxxeU53UkROdFQyTHVlWHRZRXB0cHJza01WSGI1WHF6aXl0U2FyM3d6M2pHVlJLNU1RZzVsb3RkX2hCNmRGV0gwbUQwOHRrSnp3RU53WmdnVkIxem11R0VfcjA5LTlwYmdqSmx0UE1VS0Zac3o4ZWVyVXl3Z2ZFMlpn?oc=5 |  |
| esg | 임팩트온 | GRI 기준 따라 보고하면 SDGs가 따라온다... GRI 지침 개정 - 임팩트온 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5SMlEtaEhSTnRUUHY5UDlkT19rQkt3NklJZnozTzJzN1BHV1JXakhaaVlSdFVmRWgyVHNWaWtjVVAzY1BJTlVIQnlRWUgwQ2RfZ0xTVC1xdXpuemNHVlJiQ21TZmV5YXdr?oc=5 |  |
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

## collect:tax_subject (47건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 재정경제부 | 2026 세제개편안 재경위 전체회의 통과 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080101&menuNo=4010100 |  |
| tax | news.koreanbar.or.kr | [국회단상] 세법개정안과 ‘거주’의 정의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBYUmhtbTZ0UFVnckgyalZVakZIbTR6b0RoY0ZkckN0N2RvYzZYVDU4cUVpOGtKT1loUXB1aXhaSUFXMnZmeGw0YjQzbTJpR1NZUXRKVmlsQUl3N1dyemVwckk0eDdMQmV5ZmR6dDdTaw?oc=5 |  |
| tax | daenews.co.kr | 정부 세법개정안, 세수 얼마나 바뀌나…국회서 여야·전문가 토론:동아경제신문 & daenews.co.kr - 동아경제 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE9FcWU2RXNFenNRUnYyVUVzdFVjZHdvWGJhbEw2c2VWc0NmaWh2RHV5T29iRUlyVGtseHMyRHkxRlN3RG84QlHSAWJBVV95cUxNc2phRE9Fem1ZUUdTTndwOTlpNlBXNGpwVW1MTEhDeFhiR1hpNWVFU3pkVzFaUEh2UTNSLVJxSjhXdHBHTXNGRGF4TkZTVnVSc2pGSVBSeG9ZeERnNnd5QlBSUQ?oc=5 |  |
| tax | lawtimes.co.kr | 2026년 정부 세제개편안 – 가업승계 관련 개정사항 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBBNGJIZVlYa0tTNmc1NF9hYUZBVzVIcFRDc21aV0NUOTdtbmF1Ukw0VDQxNUY2T3k3b0ZQbTMwNGROTGpSTFdrTHZpT0JmTGR6NS1IQmQtYzF1cEpLLUdEY2h2WWFmdzk3UmJKX2930gFyQVVfeXFMTzNRUzY1VTZGZ091OHFLRzluTTJVQ2RLQmZENTVQNl9uZlJpdk5abXI0a2VmRlc1d05sUUduZ2d2akdfbTUwUUNCWW5hdGYwUnd6YmtGZGpVLXcwZGsydGhjMzlQdDlkS3pLT3kzeHhNZnhR?oc=5 |  |
| tax | 한국세정신문 | 한국조세법학회·국회입법조사처, 30일 '세법개정안 쟁점' 추계학술대회 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1yMHdHRnYwQWhEN0s5V2ZxNG02aFloamNqalgtc19vdFNwQjI5UldRTXhtTzhyeDB1ZVNiU0FObndnM1p4WFJtWV9scnIyRHJwa05iWHF0eUtuUzdROTllOVNuMWE?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 관련 입장발표 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9WeXlSSUIwZUVTUEg2amFnNWJqbTRLa0prcFBodkozdVpGRzVTMW44YkVoS0haLU43TDc1Vnh1T2hQdFhCN0JtbENmRl9iNjNHYVJrLTI2Ukt4QkXSAWBBVV95cUxPM3ducDJrU2lIdTJELXlCSk5SSi1xMUx2M1dYODU4NUF3UWR6STF0d21RbWkzTjFoYlVyc2xiNE5aS28wSmczTjVuWldkM0NXWjBRMWgwRGFVUnVvbHVzTE4?oc=5 |  |
| tax | busan.com | 국세청, 재경부에 건의한 세법개정안, 반영률 18.7% 그쳐 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTFBKVUtHdkhVdjJxdHpONlM0VVhvQ0dDRktsMWh3UVdOMk0xbG9ZZjVpUUhYdk9LM0M3V3ZsZmtkV000Zm1XTEtybzJGem12bXUyTkVaQ3h4UGU1SXhGMWxiODl1N18zWmx1TWotSUpFWXppYXNK?oc=5 |  |
| tax | sejungilbo.com | [칼럼] 판례 80건을 해부하며 본 ‘세법 책’의 변화 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5tMFlsREN2MC01T09YUEYyOGVwTmNfRUdCc1gzSjJzSHZtUFdJNjlETjYwRGZHRnVFeUNiNm9IbkNlSXluMXZoRFkyU3FsX1NqVFNCOGo1eW1oRTkwb0VocGM5cTFJeUZPX2lzZw?oc=5 |  |
| tax | yonhapnewstv.co.kr | [속보] 조정지역 일시적 2주택 처분기한 3년→2년 - 연합뉴스TV | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE9rcmtUNUlhbDJrbW9LMUQ5N1M3cDAwWDNDS0RIZHYzUmh2YlcxNVh0OGlhQlZhM0JqaThvUVhKb2Q2dEdtUnA0b2pacDVXNjcydEZfOEJ3WGVjVDRnd0hpb2hhQjVvX1k?oc=5 |  |
| tax | webzine.kacta.or.kr | “세법을 넘어 ‘판단’을 담았다”… 한국세무사회, 3년 연속 재산제세 실무서 발간 - 세무사신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE0xM3RjUFVubTBZbkZDbGwza3V1TUlpaHVrZkxfRlo1eUpPR24zNC1JdU84aWhGRUlkRl9SX1ExQ0pHZWxhZ2pZYkg5cmxoM3RQQUlFRWFzdU1mWkJlWm1LU2tzNlNicGY0ME1TUnpB?oc=5 |  |
| tax | wikileaks-kr.org | 국회 예산정책처, 9일 ‘2026년 세법개정안 토론회’ 개최 - 위키리크스한국 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBHVm1IeTZrc0NYZTluU2tjakR2d2Z4WEFrRzRtVzg1bnVkNlNKRTZobnhlV1BCY1VDc1ZSMDkwU0JXRWJUUGpYRFNUN01zYWM2dC1VVGdFbTB5Mk4zQjlHMklBRDYyNFU3MGNZZlE3Qzc?oc=5 |  |
| tax | news.jtbc.co.kr | 실거주 1주택자 종부세 공제 14억원으로…세법 개정안 재경위 통과 - JTBC | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1GekRQcVJEU2ZoUW1rcmFnOE54S1FJb2pZZ2lzU1U5QTB4T20zWW1xc01XU09ycnYwRE42MlFDM2ZpSTZqdjdiSzhxT3g0aGdhVkZzdQ?oc=5 |  |
| tax | m.ignnews.kr | 고동진 의원, 부동산 세제개편안에 강남구민 의견 반영 촉구 - 강남포스트 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE5xU0FuX2xzZWJrSHU3a3dQampWd0ZkeVpCSG83eGVodnJSbmdlb0dJSFdQcVU3T1VydGEzTllRMWg4Rk1FcDNEYjEyY21BclR0MGoxNWZrbW5WUHZLVzFhcjhjTQ?oc=5 |  |
| tax | news33.net | 국회예산정책처, 9일 2026년 세법개정안 토론회 개최…세수효과·세부담 쟁점 논의 - 창업일보 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9idnJUV05GRGV0LXQtZU1sM3lDTUdGeWJnek1HRFE1M2RVV2ktdUZaVWRZSFpoa1hBR0NINmg4ZFVkbTZmYXpic01PSEtIZlNxTVdBVU5oN244SWVTZ2JMVzhqb0Nqb0Zn?oc=5 |  |
| tax | sejungilbo.com | 국회예산정책처, 오는 9일 `26 세법개정안 토론회 개최 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5RRXJZOHc1RzlVakJaMnltS2VRVExTb3l2UHFpeGctSGR2SFJXdFBrWHY1dzAtVW1ob0doeDFBRmo1QWFTRDFwajU4YU1PcVctb1V6YzZNVV9wY2pBYi1VOXROWFRna1UxMllfTQ?oc=5 |  |
| tax | mobile.newsis.com | 이재명 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMieEFVX3lxTE9RNUVkeUJpOTA5UVoxM2Q3UHdjTEs3Y0ZBT1F3YUdSb0V3cjd0b3lvd0dlM2pRZHF1eWNKN3ZCX292TjU5WkpzTEczemlrbVdKYW90My1wWnhEQnJhVzBPTE8wVDQwYnFoeXJUZUpjc0NDZVNVaTZvMdIBeEFVX3lxTE9RNUVkeUJpOTA5UVoxM2Q3UHdjTEs3Y0ZBT1F3YUdSb0V3cjd0b3lvd0dlM2pRZHF1eWNKN3ZCX292TjU5WkpzTEczemlrbVdKYW90My1wWnhEQnJhVzBPTE8wVDQwYnFoeXJUZUpjc0NDZVNVaTZvMQ?oc=5 |  |
| tax | newsnjoy.or.kr | "법 지키고 싶은데 방법 모르겠다"…개정 세법 앞 해외 선교 현장 고민들 - 뉴스앤조이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9hU3p2LTdMRW9YcTVfbkxPV1BnUlJORUt6V0ZySFFtT1dJUXBZbGFwbkNCVGJIbGNMc2NvX2h1b3VTYzlCcWFMamo5Rk9iNFRGQ2VvSThsS05MSFktV05ma0U1LU5LOVFRSWVMUlp3?oc=5 |  |
| tax | m.ignnews.co.kr | 고동진 국회의원, 세제개편안 보완 촉구 - 강남내일신문 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE9xd0d6S0Q1XzJTM3JCMlhtTTQ2UkhaUkhrM1BQZkZRVW9WWWNvSTNya3F1TkdhdUxRMFRkd1RtX1lscUdPbUU5MzZUVUE2LVIxV3N2cGZwUVh3a2kwdGI2TlFINjJhb2M?oc=5 |  |
| tax | sejungilbo.com | 국민의힘·개혁신당 수도권 의원 모임 “정부 세법 개정안, 국민 이사 발목 잡아…4대 원칙·8대 수정 요구” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1GWWZObzhTMTA5b2lQbjdNQkFZNTQ1cmlDeVVWbEZHWVk3Y3JjNmk2Nl9MbTFyOG5UcTdNYm9pd3V2TWQ5TklVRVhRTzBhaVZ0b2J4RTl5TGczWVJJcUwxQWEtSFRvcVNCaXBVUg?oc=5 |  |
| tax | nodongilbo.com | 국회예산정책처, 2026년 세법개정안 토론회 개최 - 노동일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5Sc2Zjd0pLdFN1WVVVVUtkSUMwRXgyOGNUd3hsU0tsT1ZzY181TmlFb2hGSFRNekNBYmVNYWQ3NVROZUtUbG11X09WMW40cFJCRXpzTmszR0dVMEFNQnB2UXVQRzFISUZqalNRY3p3?oc=5 |  |
| tax | newsis.com | 수도권 주거혁신포럼, 이재명정부의 세법개정안 입장문 전달 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE94VVlqWWtnbjlKNXNWdkRSSURyU3otaGRPcE5taXdrUzZMMm1LdEIyQVdGSDl5RWpDWHFLU0pZMGpYUzl6RERab2dhRUVKNWxHN3BFZ1dWdUVGQ0lkcThwdA?oc=5 |  |
| tax | remagazine.co.kr | 전자서명동의서를 사용한 조합 설립 동의 - 도시정비 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBlVUk3QjdjZUZSbVBoMkV1aGdPb1BEYXNXTHBXN05qajVobUtMZlVPUDFJbW1XMVlPRGtFM05SZVZYMm54RXhkdEdzM0NVTk02ZTRhUUh1Vkwxel9xQTM0c2FhQ2tKWmRGQ3lHLTZn0gFyQVVfeXFMT0VDRUxCSk9MSWNmbFJlODBzWXZnanZhQWZVbElXN1lYVjRLSnI0SDR0ZHVrazFhczA2U0hyTXZLSl9CRGZHSzlVUVJ4NGxwbTAtSGdSMmo2OFA2RmpuM3dtby1NMzVGUzlWOXB4X1h4Znd3?oc=5 |  |
| tax | donga.com | 국힘-개혁신당 “세법개정안 철회해야…다음 총선은 부동산 심판선거” - 동아일보 | https://news.google.com/rss/articles/CBMiqgFBVV95cUxPQVRRVkVUSUJBS1lGRklLWFNKZXlJeUZGUGtMRzhGTk5qa1JCVkVud29qUEZGb2FnOVZpWVR6TnQyZEVCT3lTZkxVMldYVmVncTA5WUw3eW9ENmtCUVpwaE9QMXR6YklmNy1JWkd3V2pCTDN1SnBSRG1NSUkxOUszTUItZzBFUno2LUE1aFlwZk81OWZ4NWM0VUtvTmM1RWpQTjA3YVFaYXVqQdIBZkFVX3lxTFB0M3ZES0NGMjlrNlczaTVrU0lMSkQwaVZzaXZVWUdDRkJqcmdiNGprczUwaWZma1UyOE9hSmZyUU5FX3liTFJYMExiczhyb2JvamY3dDBJU2h0UXRhVWhhQlZwd1ZHQQ?oc=5 |  |
| tax | newsis.com | 세법개정안 입장 밝히는 수도권 주거혁신포럼 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5lY1ZoN0lVWnNwUVIxUlNkYXYyQm4zSm9GWVEyUUxzLXM5a3EwTkVHcHE3N1ZPQnRWeHZKbUtYcHFwbk81dWt3YVRJU01hOHQza1NUc0lqRkk4bGhMUncxZA?oc=5 |  |
| tax | news1.kr | 수도권 주거혁신포럼, '정부 세법개정안 수정 요청' - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTE1sUGVVb1BjeGdxYWdaWk12MWMtNHo0aFI1ellsRnNtbDZ4SWFzdGtJSzlvWGtVcDF1N3dkeDBuQUJ0MGJkTlB4MUFrTQ?oc=5 |  |
| tax | news.skbroadband.com | JTX 사업비 절감 '기대'…세법 개정안 국회 상임위 통과 - SK브로드밴드 회사소개 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5YN19KTEVreE9Za0xsSHRfSU5lUUJZTnY2MDdpeUZmX3hFcVZ2UkpLblljQTR5cnJ5Z2NmR2o1R1dfdGNGWVhZY1JxNzZjY29Ld0xGYjVGXzRMb0ZZSmNaTUh5UXVjcFpPZDlsbGMtSEs?oc=5 |  |
| tax | jejusori.net | 미래기금 이어 세제개편...제주 세입 낙수효과 혼돈 - 제주의소리 | https://news.google.com/rss/articles/CBMia0FVX3lxTE9sMjYzMlVwSzJRMFhCSjFaZGxIZlp5cDFYVjNrbE9UVmdCQ1BiQlV3eDhzcEdyWTh3S3FqenhiaWNGRWctYTJwb0lmWkcxQU0xd3VQUFFpT2pOZUkycDRPMnlVWXZ2aW5BMmdZ?oc=5 |  |
| tax | news1.kr | 재경위원장에게 정부 세법개정안 수정요구서 전달하는 박수민 의원 - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTFA3QmpNY1VFMklHZ2ZQdkpKRlc0Q1VHWFpvcjdnWjd5c29nRlVGcVZGRTRyTXV5SzE0cENMVzhDUU9BaDV2OEpsSVoxaw?oc=5 |  |
| tax | christiandaily.co.kr | 샬롬나비, 세법 시행령 개정에 “해외 선교비 과세 우려” - 기독일보 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE5rYk12WWY2QzY2SktqY0s4UDYwTnc4azhpcXBpRDhienBKS1E3Zkprc2VwUklIal9pRGRKcW1CdmRSLU5BTUE2UmdFUjYwYjlHbVo0VWhBWdIBXEFVX3lxTE1QNE5tWFA0cWJLaEdOa19PbzVFNDQ0ejhuTzdXLUdWVTlaSm9YejZtV0hJb0E5ZkdBeEY5TC1QN2ozOE1YRFhWdjJUMUxGMll2WVpLV0cwcWNFSWZi?oc=5 |  |
| tax | goodnews1.com | 세법 시행령 재개정 논의 착수…"정당한 선교활동 위축돼선 안 돼" - 데일리굿뉴스 | https://news.google.com/rss/articles/CBMibEFVX3lxTFAzeHQ2TEdpOUlyU1E1Wmd1Ql9FN3ZMSURic2xUdk1OTF9raS1CLXZ6NlpYZ3YycFBrZkR3Ym9jYVFjTjRsczVFTTl6eC1LWXJvSFZmcjVOa0JtX0F0X2lyQlN2RXNkRU9WTEEzcA?oc=5 |  |
| tax | sisajournal.com | 등록임대 내년까지 팔아야 중과 피한다…상생임대 특례 종료 - 시사저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5xbG0tS1lZTEVaVWpVdTlTSWpKRlBpdlZMTGwtbGpXRWMyUWkyYU5PU3BneEg3QWxhRmlMaGdFRzJZaDZrbHJLQmtObHdqdk42WU95NkFCVHhLSjNzVTNIZHNlZXB2eXNaR3JpVWhMRdIBc0FVX3lxTE1uSXJUSXhxckp1ZkJwT1FUaGJ5bkE1UHd6NzZQMGQxd0ozSHRuYmVJRDdLWE05MHZXamxEWEpWZmxDVERBMTFTeTJwTVJ4cWVCUlJWSHJhQ2xFYk52Zml1QnhSbExPMFBOQVhrbXoxUnZPTDg?oc=5 |  |
| tax | pressna.com | 종부세·장특공제 손질한 세제개편안, 국회 재경위 통과 - 프레스뉴스 | https://news.google.com/rss/articles/CBMickFVX3lxTE9JZ0dLY1FrVjVPcUtzcUVSaUpYQUFzN0VCa01PU3ByNGFBUmhrdnlPZFJXU3VHOURRREZhb0UtVFE3aXRvaUc1WUhEdHRnVVZpUnAwTFF5OFU3eGgyc0UxaVN3VF9XTmd1bnRuczZTTU9DQQ?oc=5 |  |
| tax | christiandaily.co.kr | 해외선교비 증여세 과세 위기에 대응 방안 모색 - 기독일보 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE5xZkJCTzg2a28zcmN0TGtKWEFWOFcwcF9SbG81UC05dkp0X1pJeDhnRGtTQWdjNFo3MFB5T0FlTkpQTmxReEpjWl9rWHE2ZDNod3BJTE5QY9IBXEFVX3lxTFB4am9MaGNkdGNXWC1kVjBMWXZ0bS11YlR6SDkybi1rd09iWmZCZVBNeW5rSDRvUDhZNlB3ZF9fS0N0R01HZXR3SDYyVXM5QTVJX2hPSE4tR0I2cThp?oc=5 |  |
| tax | ggtimes.co.kr | JTX 사업비 9000억 원 폭탄 피했다… 용인특례시 건의 담긴 세법개정안 국회 상임위 통과 - 경기타임스 e | https://news.google.com/rss/articles/CBMibEFVX3lxTE94ZkU4RGdYaVI4S2FFX2g5ZlhOal82U1F3UGY5eEdvVmxLZDd4ajhjQlJsU0hNSHU0V2lGcDV0dEh1Njk1OGgtVkhTdFdXNnhfeEEyN1NXcGNMaXpFb3JrQXBYZUxNQ2lPT0hWTQ?oc=5 |  |
| tax | it.chosun.com | 교보생명 지주전환 늦추나… 세법 개정에 시간 벌수도 - IT조선 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1qcy16Tk5wQlBhNF9NbHc5TF9Gbk0tdGFTbVdWajZIQ3lBaTdlQ2M3LUpjQ1JQa2hVdFhoZ0x1MzdPeEgxRlB5dG9mdk1jVlFQVEx5OWRiRDlGVW1aSWQ1LXJSMzdhV1NjNENPMFpEQmrSAXRBVV95cUxQdEliQTlXb1JZb3FHYXZCMFlIVWxmQjJLXzZyM3BtS2ZXWkRlN0hJRU5jY1F4ZzF6ekNsalFfVEJBakpsc0gxYnBBakFWT2VORVlSZkltQ21jbXNwV3ZJbUFFMFZ1c2tLN05VOUlPZlZJX05meA?oc=5 |  |
| tax | etaxnews.com | [국회 세법심사] 국세청, 세무플랫폼 행정지도 근거 신설…세무사 세무대리는 제외 - 이택스뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1INXpzcXNia1BUMDVzWHFuakRtUkoyUlZvQkZrZzZicW1BWkZqd0ZONVlMTmZ1RDNycUs2NDNkM1VDandFMmNEU1lXMDdMS294Y3htSDFqWUljcFRPbG5UOHZuWXFkVEJlREE?oc=5 |  |
| tax | sportsseoul.com | 국회예산정책처, ‘2026년 세법개정안 토론회’ 성료 - 스포츠서울 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFAxY2luMmRVY3NUUEZNdkVZQzVPUURuSXZYRW1uU3EtLTFRcXRDUGp6WTgxX0o2NzNaamducGdHbENLYlY4bU1iOUZHNThXUnNaMGMtNHU1S2U?oc=5 |  |
| tax | sidae.com | 용인시 건의 세법개정안 통과…JTX 9000억 절감 전망 - www.sidae.com | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9BZkhadlREWHNNV29RYmI3ZGgwSlF2ZEVjeWVKbzVXS0VDVXgwRUNHYmNoZEIzZG1raW1RcV9xUWFHR1d3TTJyV1RiaWpub3BGUkptRld2RGhtTXlaM2c?oc=5 |  |
| tax | sejungilbo.com | 2026 세제개편안 국회 재경위 전체회의 통과 주요내용 | https://www.sejungilbo.com/news/articleView.html?idxno=61372 |  |
| tax | ekoreanews.co.kr | '비거주' 종부세 공제 결국 12억, 재경위 통과 세제개편안 주요 내용 정... | https://www.ekoreanews.co.kr/news/articleView.html?idxno=89465 |  |
| tax | 한국세정신문 | 세제개편안 재경위 통과…가상자산 과세 2년 유예, 국세청 세무플랫폼 ... | https://www.taxtimes.co.kr/news/article.html?no=278017 |  |
| tax | inews24.com | 국힘, 與 세제개편안 '단독처리'에 "재경위 법안심사 보이콧" | http://www.inews24.com/view/2031862 |  |
| tax | dream.kotra.or.kr | 모로코, 2027년 재정법안 발표, 수입 선납금 도입 등 세제 개편 추진 | http://dream.kotra.or.kr/kotranews/cms/news/actionKotraBoardDetail.do?SITE_NO=3&MENU_ID=80&CONTENTS_NO=2&bbsGbn=242&bbsSn=242&pNttSn=245194 |  |
| tax | newsnjoy.or.kr | "법 지키고 싶은데 방법 모르겠다"…개정 세법 앞 해외 선교 현장 고민... | https://www.newsnjoy.or.kr/news/articleView.html?idxno=400920 |  |
| tax | pointdaily.co.kr | 생산적금융 세제개편…국내 투자·모험자본 활성화할까 | https://www.pointdaily.co.kr/news/articleView.html?idxno=328387 |  |
| tax | 조세일보 | 채권최고액, 순자산가액 부채로 볼 수 있을까 [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575604&class=7&grp= |  |
| tax | 조세일보 | 父 먼저 살던 임대주택에 자녀 전입…특례 기간은? [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575258&class=7&grp= |  |

