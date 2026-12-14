# 필터 제외 목록 (EXCLUDED_LOG)

생성 시각: 2026-12-15 01:20:02 +0900

이번 수집 실행에서 필터에 걸려 빠진 항목 전부다(2026-10-29부터 — 규칙과 사유 코드는
`docs/FILTER_RULES.md`). `excluded:…`는 정제 파이프라인(`main.build_data_json`),
`collect:…`는 수집 단계(각 어댑터)에서 빠진 것이다. 여기 없는데 안 보이면 필터가
아니라 메일·화면 표시 조건이거나, 그 소스가 실패해 전일 캐시를 쓴 경우다.
**과다 필터링 점검용**: 실제로는 우리에게 적용되는 항목이 있으면(오제외)
`sources/_config.py`의 해당 키워드를 빼거나 예외 조건을 추가할 것.

- 금감원 심사·감리지적사례 중 FSS/24xx 이전·공개번호 없는 행: 178건 (제목은 남기지 않음)
- 네이버 검색 결과 중 카테고리 미분류: 1521건 (제목은 남기지 않음)

| 사유 | 건수 |
|---|---|
| excluded:category_cap | 1 |
| excluded:company_event | 3 |
| excluded:company_self_activity | 7 |
| excluded:corporate_pr | 1 |
| excluded:doc_variant_merged | 1 |
| excluded:duplicate_exact | 4 |
| excluded:financial | 5 |
| excluded:foreign | 2 |
| excluded:foreign_news | 1 |
| excluded:foreign_tax | 18 |
| excluded:industry_specific | 7 |
| excluded:industry_tax_program | 1 |
| excluded:manual_id | 2 |
| excluded:no_regulatory_signal | 111 |
| excluded:non_target_tax_subject | 4 |
| excluded:other_industry_tax | 27 |
| excluded:related_news_attached | 2 |
| excluded:similar_news_merged | 117 |
| excluded:smb_only | 4 |
| excluded:standard_setter_governance | 1 |
| collect:event_announcement | 35 |
| collect:incident | 2 |
| collect:law_name_mismatch | 7 |
| collect:no_category | 283 |
| collect:noise_keyword | 1 |
| collect:non_kifrs | 33 |
| collect:old_year | 8 |
| collect:out_of_scope | 208 |
| collect:out_of_window | 204 |
| collect:tax_subject | 53 |

## excluded:category_cap (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | lawtimes.co.kr | ISSB 자연 관련 공시 실무지침 공개초안 발표 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE13RElVekpCckdac3A3N2FULVQweFJHZkRhT0NFRmhJOVNqZ0E0TFpMa0RtSlJSZ00xTzlQUnBMYnhRTGNFSmt4T3Z5VlFJTGVNNl9JRHBTbjR6UkdMZVBwZ3NtTnhjMHV6ekpGc2930gFyQVVfeXFMT25BSGZqNnJOYTg0cXBPVm9YSFl5bndTN1NIUFFuSnZsN0pLZEtuM2F3REtjdEJFSm8zMEdHYWNWOGlxaWxRak41Rzg3SXh2MEpxbFF2a2JmOW9TU3V4cU9GRjk3ZmhrMmdEU0JKQ2RxS3VB?oc=5 | 뉴스 카테고리당 15건 상한 |

## excluded:company_event (3건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | yna.co.kr | 금융위, '회계기준 위반' 금양에 76억3천만원 과징금 의결 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFA3ZXAtQlFZQjUwUV9rbDZDZ0dodTF2MGw1MG9NS09xRUFJekhCQlcxVk4wWkJmZVRoYlkwR2xNdGJEbmVrdU5LRV9qZXpzbkNXVVVNeXlDc3BRZ0XSAWBBVV95cUxQVjBoZ29XNWttV2hfYkFPTG1KWjRuTXRadFBtQnhON29lekYyck5PelV1b3hnbHZVa291TmpZQmdRak1FNmhKLTFTWkZsOGJSZnBUQV91eG9kNXNiV0sxcHE?oc=5 |  |
| tax | financialreview.co.kr | [강동형 칼럼] 대손세액공제, 부도보다 대손확정일이 가른다 | http://www.financialreview.co.kr/news/articleView.html?idxno=46483 |  |
| icfr | thedailymoney.com | 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 | https://news.google.com/rss/articles/CBMickFVX3lxTE5KN1hXclZRei1LY3E2eFpla1V5R202cFFWb2xOVTF5VlNqZUhzZ0dqZG5qM2ROYVFCbll5TFpHOUZvSWMtOVJELWpzQkIwaThYalVWZjhrUDRSTkplY3VYTEhRY1JCX25RcW5CX0xRaTR6Zw?oc=5 |  |

## excluded:company_self_activity (7건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국세정신문 | 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5VRG5McUJSRjdzQXBoblpGYjBXaW4xTndXX0ZMTDhqbm5VQ0JrV1lQUzJKWDZtOWNrclV0ZjZZUFNYRW9UNEt3b3UwcFBtZjc4SXVSN0t3UHk3WmVPQTFFNkdNRm4?oc=5 |  |
| kifrs | futurechosun.com | 회계기준은 제각각, 보고는 중복…‘회계기본법’ 제정 목소리 나와 - 더나은미래 | https://news.google.com/rss/articles/CBMiUkFVX3lxTFBhZ3dNVjNHQldlUXYzVlltVzgwTGtmb1ZMWlh1SHZwNDBhemYtTkF6c1dPVmxyNHE1dlVuSTg1ck1yUHB4MzVqdlRjQ3R5R296RXc?oc=5 |  |
| esg | ESG경제 | TNFD, ISSB에 자연 관련 공시 기준서 도입 촉구 | https://www.esgeconomy.com/news/articleView.html?idxno=17565 |  |
| esg | m.ekn.kr | TNFD, “자연공시 실무서 아닌 공시기준으로”…ISSB에 제도 강화 권고 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1ZRHhKeVl5Yi1rVTdJcGwyQ0dnUUFyR01SZGQtX252WTRVaTU1NEVDQVFmSncwcHYtMDZwbW1qUmhjN052U1IzSks1Ym5ISXhYWHNkdGo5bHg3Qzg?oc=5 |  |
| tax | 한국세정신문 | 장상록 한국지방세연구학회장, '재개발·재건축 취득세 실무' 발간 | https://www.taxtimes.co.kr/news/article.html?no=277994 |  |
| tax | journal25.com | 용인 JTX, 부가세 영세율 적용 길 열려…세법개정안 국회 상임위 통과 - 저널25방송 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5tU0lkREc0RGlLWEVzS2U1T2VQd0FxeHdGaVlqVmhlUlhTbjkwb3MzaWY0MTVIMzhUWk9KUXBnNHhTNWtoTkZvRENpMUt0WVFNcnZQNHd2UlhGcGdDSFU1ck0xYkxKUW9TOHptMQ?oc=5 |  |
| icfr | mydailybyte.com | 엔비디아, 재작성 absence로 우려 완화…내부통제 취약점은 공시 - 데일리바이트 | https://news.google.com/rss/articles/CBMikwFBVV95cUxQNnJZSmVZLVZXZW0ybzlUb191bHB2T2E4azI3NnBTLUpFTFJ5NUt5WlhVd0gtMEpLYTJwb2F4ckVTdmhLMnpsVl9RSTZQNzgxeGowaGtmb3ZkMkVpcEhTaEw0WklYbG5fRGlORlM0YlI0ck0wMTJ5c0I1T19mM2M4NGEzbGY2NXJiSnp2UHEzZ1pWTlk?oc=5 |  |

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
| kifrs | newspim.com | 금감원, PRS 회계처리 기준 명확화…증권사 채권 인식 기준 제시 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFBrUVZBR3FrcFpHbWlfaDhZZmZNQ2ZjeTN1dXlaOVdKWDF2SGRCQ2tHVmRad3FRdEtMNlpDbFdObnAzeE0yaC1PRm00eUZFd2ZIRWpWcTljTy11UGd4?oc=5 |  |
| kifrs | g-enews.com | 금감원·회계기준원, “증권사 PRS, 대출채권으로 분류해야” - 글로벌이코노믹 | https://news.google.com/rss/articles/CBMiiAFBVV95cUxQVXJMaUVwdFd0aExSY0xzNU16VlhVY1hiMEQyMEpyQktzSHBVVUEySFE1RHFIRER3Sm8zQjZ4VzZKVlNEejhLSnd0WURnemllLTFKU1R6ZFlmRHY4NnlvdHJ4RWRiRi04REVHeWhGbzNwbzBJWVhkUUlSbWlzTTRPWXhWbFVKak8w?oc=5 |  |
| icfr | efnews.co.kr | 금감원, 사모펀드 운용 증권사 내부통제 취약점 지적…투자자 이익 저해 우려 - 파이낸셜신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTFAxd00xd1A3TWNWU28zYWZnaFVzRmlDYXI0NVNTQXhiT0g2bVE0TWZ1U1FZSE96UGxpel9SUFdCVlBzS3I4eU1WbU1XOTY2MTVoTmdYZDlBamhLbmJEWmZ3aWdrZEk5Zw?oc=5 |  |
| icfr | newsworks.co.kr | 금감원, 증권사 발행어음·IMA 내부통제 '고삐'…모범규준·TF 가동 - 뉴스웍스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1vbk55YWxXWG1IdVdWeUQ4N3hRTENQNTJ2MU5vRHVoSUd3aEFWbzMtMEdSalNOQ0V0c295d3FFbENLQ1oyQWZLZEhwU2xianFXd2hkLUlQcmNIUHYtODg3LWhEblNvV0RVTHpubE1ya9IBc0FVX3lxTFBVWkwtM3MzbHl6RzhDaTRSd3BBVnRINjFTQWVhTms3UGQ1YjJpbU95NmFMd2JacXZnOFlSaHdRQzAyeVI3V05hVzB5amM0UE5qZXdxVVRhX2FpSHBmUzh1aU1mQVR4d3BYVmgyNnZTRDBuNDg?oc=5 |  |
| tax | 머니투데이 | [단독]증권사 교육세 1조 넘었다…법인세 2배 늘 때 교육세는 4배 | https://www.mt.co.kr/stock/2026/12/14/2026121415142480162 |  |

## excluded:foreign (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | biztribune.co.kr | [이슈+] 미 FASB "빌려준 코인, 재무제표에서 빼지 말라"...암호자산 회계 공개초안 - 비즈트리뷴 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1CWDhuWFY4LUJ0WS12aWxQcVZnTF9wc3VhZHFjWlE3ank2dUUzeWFmdFgzMW5WLUdFQVJ0RVNtSGZjaHFwVHNvWm95eFZDWUpxNlNpREgyY08xaHp6cVhpelcxd3ZwcWFhTEFVb2lIUkk?oc=5 |  |
| kifrs | bloomingbit.io | 美 FASB, 가상자산 회계기준 개정 추진…대여·이전·공시 규정 손본다 - 블루밍비트 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE9NZmxKaHU3aEVtTU1kMWphRFpTY2NtazhsU1NUZWFuZnp2NW9ha0p2NzZqUGZ2ZXJSdTRIMTdYajI2XzlNb2hIUW4zaDk2QnRN?oc=5 |  |

## excluded:foreign_news (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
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

## excluded:industry_specific (7건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 2025년 제1117호 보험계약 | https://kasb.or.kr/front/board/comm020View.do?boardMngNo=&boardNo=&cmtreadSeq=&seq=494&siteCd=002000000000000 |  |
| kifrs | 한국회계기준원 | 2022년 제1117호 '보험계약'과 제1109호 '금융상품'의 최초 적용 - 비교정보 (제1117호 보험계약) | https://www.kasb.or.kr/front/board/comm020View.do?siteCd=002000000000000&seq=316&searchfield=ALL&searchword=%EA%B3%B5%ED%91%9C&s_date_start=2022-01-01&s_date_end= |  |
| kifrs | 한국회계기준원 | 2021년 제1117호 보험계약 | https://www.kasb.or.kr/front/board/comm020View.do?siteCd=002000000000000&seq=300&searchfield=ALL&searchword=1117&s_date_start=&s_date_end= |  |
| kifrs | 한국회계기준원 | 2018년 제1117호 보험계약 | https://www.kasb.or.kr/front/board/comm020View.do?siteCd=002000000000000&seq=231&searchfield=ALL&searchword=1117&s_date_start=2018-01-01&s_date_end= |  |
| kifrs | 한국회계기준원 | 2017년 제1104호 ‘보험계약’과 제1109호 '금융상품'의 동시 적용 | https://www.kasb.or.kr/front/board/comm020View.do?siteCd=002000000000000&seq=220&searchfield=ALL&searchword=&s_date_start=2017-12-01&s_date_end=2017-12-31 |  |
| kifrs | 한국회계기준원 | 2015년 건설계약 공시 (제1011호 건설계약, 제1037호 충당부채, 우발부채, 우발자산, 제1115호 고객과의 계약에서 생기는 수익, 제2115호 부동산건설약정) | https://www.kasb.or.kr/front/board/comm020View.do?siteCd=002000000000000&seq=166&searchfield=ALL&searchword=1115&s_date_start=2015-01-01&s_date_end= |  |
| kifrs | 금융감독원 | K-IFRS 제1117호‘보험계약’관련 사전공시 모범사례 | https://www.fss.or.kr/fss/bbs/B0000128/view.do?nttId=36151&menuNo=200435 |  |

## excluded:industry_tax_program (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 재정경제부 | 생산세액공제 시행준비 TF 킥오프회의 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080203&menuNo=4010100 |  |

## excluded:manual_id (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 공정한 표시와 IFRS 회계기준서의 준수 IAS 1 ‘재무제표 표시’[IAS 8 ‘재무제표의 작성 기준’] | https://www.kasb.or.kr/front/board/View016002.do?siteCd=002000000000000&seq=40688&ctgCd=016002&replySummary=Y | 결론이 '별도 기준 제정 없이 현행 규정으로 충분' — 바뀌는 게 없음 (KASB 질의회신 '공정한 표시와 IFRS 회계기준서의 준수', 10/30) |
| tax | 일간NTN | [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는? "사실판단 해... | http://www.intn.co.kr/news/articleView.html?idxno=2053355 | 주거용 오피스텔 임대·양도 부가세 — 제조업 법인과 무관 (일간NTN [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는?, 11/20) |

## excluded:no_regulatory_signal (111건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 일간NTN | 한국회계기준원, IASB 위원 초청 K-IFRS 제1118호 ‘재무제표 표시와 공시’ 투자자 세미나 개최 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE43SzV1ZWNkVHBRQzZUUkJ4OW5zQWoyekgtQ2pvZ0FJTXQ4NHVLNjYwa0lPa1RqVHpMemJzRUNxLUJyeXpuT29LWGVJbFNLMWZtelJseHBfNWNoVTBuVVJtb2xoWlpEQ1oyY3c?oc=5 |  |
| kifrs | 일간NTN | 한국회계기준원, 제9대 회계기준위원회 상임위원 선임 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTFBxNGhCdE9jdjB1WWp4WGdJd3BHNmxpVVRkMHBoaWdlc1NSbHlydTJIR0JyR0pLanJlVEtlcndHTmFkSjEyWnhiM2pnOHVLeUxPam04T1pNNUgycW9vREx1VklyREJ0WmdDT0E?oc=5 |  |
| kifrs | 조세일보 | 금감원, 회계법인·감사반 회계현안 설명회…감리 지적사례·감독방향 ... | http://www.joseilbo.com/news/news_read.php?uid=580980&class=18&grp= |  |
| kifrs | 일간NTN | 10분이면 연결재무제표‧현금흐름표 작성 완료 - intn.co.kr | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBEMjVPSUZRSlc1dXhiTzliQTVvanN2cnJrRTg2aWtOc0N3aUwzTFYwbTBzWDNjcVJvelFwOUdlb290cmNiTlhCazRvUHVPM1RERTVrSl9YNDlWdTFWdlVKQUVjbTNFWVYz?oc=5 |  |
| kifrs | CPA뉴스 | [재무제표 수다떨기] 중소기업 결산 부담 덜어주는 '회계처리 특례' 핵심 정리 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBKelZUejQ5TnZobWNMcmZGbWZ3YU1Yd2toSHI1VDUtanM1aW9pWjY5YU1QZFo3amNMZzk3Sk1PTlNDYWx4MWo5cWJwbFgzYjFmS05mNGZtM2pJVTJzdXVNRThfbzR0c1Jh?oc=5 |  |
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTFBzeU9rNU1EdHUxZlZPOGFLOFljdWxrLXE5bDlVS0xod0kxUXl1dm5TNXRFTzVVYVlpNUtfaFpzdERFNkxYdmIxTm5vdFZTUm5GWnJvQVM5SDBfaDhid29DXzk2YWJLRllWeEE?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑨] 손익 분류 개편, 현금흐름표는? - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5kYi13cTFSSkpCS0VXWXdpMHBNdkJsMkEzR3ZuSjBvWG9iUkpnRXJxNnJnNllROGhOZWlVTXJ6QXRZU3ZRZ2U0d3h1UGZNYjIwbXdobGpsVUxhcDFjbkZPT1NNbHdCM2xD?oc=5 |  |
| kifrs | 한국세정신문 | "재무제표 정정 또는 고의·중과실로 손실 내면 이미 지급한 성과보수 환수" - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5yN0FYRC1aQ3dWWHFDanRvN3pudVRibXBrYk42bDVpZ3hrZnkwMGlGYkZFWXpGZlQzNGpYQTZYeXJnSnZ1ZkRsdHZaMEpkS0ZMRUg3Y1F6ZnRlSGtDQ284MmVMTTE?oc=5 |  |
| kifrs | 일간NTN | 증선위, 셀바스헬스케어·대우산업개발 회계기준 위반 적발 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE9tQmxSTkNsdGZjelBnMlcyWUpmYWszeEtOdThRZmlyeXl5cUJERjd3WEx2WGpIRWxSZEl1bXNLYTV0R0c4VnRtR0xIN2sxZTh0QzY5bVdkd2RaQnFZTzRNdmZ2RHNwZmx1WXc?oc=5 |  |
| kifrs | 조세일보 | [진단] 제각각 회계기준, '회계기본법'으로 통일되나 - 조세일보 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1iZExnWDViSmtJa1VsVmpUS3MtTHpYcDNDQU1iWkFWMlBkYi1QMjljcW9za0MwUjE5Vmg4V2dkdDg5blhYZjFrNkhDRmRkbnZ2bjVla0pOR2xMenlvUEc4?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑧] 현금흐름표도 함께 바뀐다 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5OWVd5Z0VCYWFKcFRxZ2MydDVicTBORGU5YzhnTFpXQ1NLRFJ0ZHNLVzRKd3N2SEZuQlJqTFZWb1ZidWN2MGJfQmM5ZzdWZmVvVXBTcGNlNFRhT2ZTT2pqYnZ6bEc3aXJv?oc=5 |  |
| kifrs | EY한영 | EY한영 설문조사, K-IFRS 제1118호 준비 완료 기업 16%에 불과 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE93b0lTOVNRRHk3am03YUdVT0hoVWQ4WHZfWTI4NFRZVmVidDV3Y2hJNEtneTBIMnFOb2w5WEItT0ZtT1BjMW14U2psY0xqcWd2d19feUs1cUNncnl5Ukg3N180U05ad1FlWGo2TXo4UzcyVVdub2pZSzlxNUdBdzg?oc=5 |  |
| kifrs | 머니투데이 | '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5UQk5sUEthSzR2NWZGT2RYVENpZG1XVE1YVF9ldV8wUWdvdUtVN1NuR25rSFpXYWFDMDZMNGNubzhWc0RYdkE3TXg1OHVET2djZHU5QTJGc0JnRVFJQnZiWGdPYnk3bUVi0gFuQVVfeXFMTW1PT2FNYjBhdjZQNjZYMWNxbTZJOGpkdGVaZ2RUUnFFU0R4cmt2WnZ0MDQxODQzaWUyNHREdm1XU1VkMlZmSDlQRzNSOW8xTWI4R21nSzhqQ1haQkFoNG5TNDBfd3NHQjVVWldjT3c?oc=5 |  |
| kifrs | 머니투데이 | "PRS는 대출" 금융당국, 회계처리 기준 손본다...기업은 자금조달 '비상' - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBUSmhWQWNlYi05cTZQSW1maE5WaXVMcW1FaEJheGxWYW9YMkN5dVRnWmQ5Y0RwLUdlZDZ5QzRJSHZCVGRTQWhidzE5VnpLT1VoUHZmdXNUWUlycTJ6Q1JtY3B2R0RhQjg50gFuQVVfeXFMTkg2anExMnltRDNqdDJuZnNveGxzM0FTUW5UYkdNZG53YVV4ZFdaSGtMcHQwUzE4M25fQXBTTjFJYVRfYnNpODM0NThBS3RrampVUWVQS2RfZHR2YWhZN0pyT2RTRlpOX2JQTFg5Y0E?oc=5 |  |
| kifrs | 매일경제 | ‘회계처리기준 위반’ 해태제과식품, 거래 재개 첫날 급락…11%대 ‘뚝’ - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE51S0dscjIzU0MxMnhMZXB0elJqR3lfNnFHTzh5QzA2UzNhbUtVX0hhVnVHTzNIU01QZzV4YVZodnJSLW1vZmktQmcxOGRkWWhPeUE?oc=5 |  |
| kifrs | 한국경제 | 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... | https://www.hankyung.com/article/202611200435r |  |
| kifrs | 매일경제 | “글로벌 투자자들, 재무제표급 ESG공시 원해” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5wb2Z4TVdNX0NsQndNU08tQldGZ2JGOFhpTmVTM2x2b0FtY2xYOEVPWGFRaFdhTWw3Rk1jQWNnRHJ3WldSa3RyV1RldHRhLXZsaVE?oc=5 |  |
| kifrs | 머니투데이 | "이런 회사는 거들떠보지도 마세요"…회계사가 경고한 재무제표 신호 \| 이대훈 회계사 - 머니투데이 | https://news.google.com/rss/articles/CBMiU0FVX3lxTE5JTkZueGtnejVfQkg5QkxUclVDUm8wVkRrVW9wamxneXp6R0lxdE9iRkpGell6N1dnTnhhTF91UlVlZ1EzQ3pIZl94MGZSbUhDcTVF?oc=5 |  |
| kifrs | 이데일리 | 금감원, 회계감리 전담인력 150명 안팎으로 확대...“감리 주기 본격 단축” - 이데일리 | https://news.google.com/rss/articles/CBMigAFBVV95cUxPZXNoZWZWYXJjQ0E3bkRBX2ZQbHBmdWVTc2xUUU4zbTROYVh6UkFndFRNS3BVVWpxX3lZcEVUTmo4NzF0U2JzMFdaeXBzN0pZbWJYbjJDaklncy13aWs1eDZPZU1LZ1ptcFlVbXpkTWctTk8yM0VaNVhNQWhwQW1ObQ?oc=5 |  |
| kifrs | 파이낸셜뉴스 | IFRS18부터 PRS까지… 재무제표 바꿀 변수 쏟아진다 - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1qMmQyTGZyUUpzOFBMOVF0Z1I4WHNUcUFZLUo5ODRlMkdOMGNqZ2pvSXJGODl1eUFYT1lDanRka29kdkRuWEJPNGRYdWNxWHBXZlA1ZGFqMGJJZw?oc=5 |  |
| kifrs | etoday.co.kr | 횡령손실 누락ㆍ매출 부풀리기⋯증선위, 회계처리기준 위반 기업 5곳 적발 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE5oeDBXeEd3YnhndXM1NmhVcGhvUTB2VHFmWmVYQ1paTUY3dVl1dnQycjdENmxGeHNBWURURHlpYlE5NURWMlNGQXJ3M1VNN21WdEJIOQ?oc=5 |  |
| kifrs | kr.investing.com | Maison Solutions, 특수관계자 거래 공시 누락으로 과거 재무제표 재작성 - Investing.com 한국어 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1ZVGh3Ri10bzJUUFl0UG0tZVdSR3gydmx2Q3lfNUFUQ3BFbFJ1MnJvUklidS1DN2cxWGxKRnJBNjh1azBTU3Q5c2pqay1IdmpnUmhKX3UxTnJCY3FhOXFrREtfXzdaRGRDdHh5NV9ydw?oc=5 |  |
| kifrs | newsworker.co.kr | [분석_상장유지 리스크 ⑦피델릭스] 이례적인 실적 급반등에도 경영 투명성 논란... 회계처리 위반에 회계·지배구조 신뢰 위기 - 뉴스워커 | https://news.google.com/rss/articles/CBMicEFVX3lxTE9aeVg3a0RqaHJXdkF1M2Z6amhyRHYtRDlUR0pacnd3T2pLQk5IckFwdk9Xb19xbGhUaUlRMFprSWduNWRHWklwVFM0YWhPUF9EdTk2Z0ItSHZDQktTdVFOM3VSd3g4ZFNxR2owcE92bXDSAXRBVV95cUxQb29hU2pPNmxxTzdwcXN2dHlEaVR0cVk1Rl9LQkNLSW9wUVBFck95MzlCWjBKUHN5ektteERqWWFJVklqa2NhaG5iRFdVekxiOXdadlVHMEliSmpuNklyNGl4bnR0OTYxcXZZUnZoamgtWVEwbw?oc=5 |  |
| kifrs | etoday.co.kr | 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBwM2dRdVdadG43Sjl5bVVWTUxVa0w1aVl4WEdyaEIwYTNpU19mbkV0d1R3eVhNZ2V2c3Fsc2F5NkJSTGtpam4zZnNYaTlDeWJxMWlaTg?oc=5 |  |
| kifrs | pressian.com | 익산도시공단 부적정 행위 '얼룩'…회계처리 소홀에 정산 부적정 등 '무더기 적발' - 프레시안 | https://news.google.com/rss/articles/CBMia0FVX3lxTE9fZEpBMXVjNDhZcFlQbnVGRGlxclFuVm5lRGYybmJTd3ZpNHBzTGxJbnE5UWdTNTdrTUFzMnR1dG51Mm5RNFJzZll0VVB3eVhDYzM3SjJVR3NJR28zaWFDdXVvQjlmb0xBUldJ?oc=5 |  |
| kifrs | joseplus.com | 회계기준원, 회계기준위원회 상임위원에 김재호 회계기준실장 선임 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE02WFRCZnBNZXhhQVJLT2hKd0U2Slk3T1djSGZNdmY3bHRkM2lhU0xYVDdiVE8zdkp0WWxiSmFrdWhNbDJ3SVNTLUl0SEd4Unh0b2JJVlF2a2TSAVNBVV95cUxOVWdYS09ETTh0STZDbnJmb05fcjVUUWg2ZTZEelpHOXcxaU5DNWdGNDNFLWNROG52MWcwYXRMUTJtdmZTckhJMm5NbUhhaWdqbTBPZw?oc=5 |  |
| kifrs | newsworks.co.kr | 재무제표만으론 부족하다…신한은행, 기업대출 심사 대수술 - 뉴스웍스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5TNTgySm1fUkVEdGtVZWx2STFrN0NwdDNsVG9nQ2FpVjdxSG9wQTltQzR5YnFoNUFsNWNmRnhSVDVfQ3FXekN1ZXpxcldFb1VxbGZCZGd3WU1oNVlYZEtvY243UnBNSmNyZ0N0S25SVQ?oc=5 |  |
| kifrs | webeconomy.co.kr | [생산적금융의 대전환②] 재무제표 너머 기업의 미래를 본다…신한금융의 '선구안' 혁신 - 웹이코노미 | https://news.google.com/rss/articles/CBMickFVX3lxTE1uTXEwUTdsYXJtem9uUnkySlhndHZ1UzZNM3plNFJUcERWQmpudWhTN1hfdjkwSHhMSzQ3NkZyVTNrb0Zvci1CbEpLLUlIUlZ0UVBqZHo5cXJCXzMtSnZKVGRhZ3dhSndfNkV1WWV3aks4Zw?oc=5 |  |
| kifrs | ggnews1.co.kr | 전북특별자치도의회 이인숙 의원, 전북도 산하 공공기관 지정금고·협력사업비 관리 ‘제각각’ - 경기뉴스원 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBfZDhhbVpSQ1lZcUZsLWg2ajZKOWQzakREYnRFZ2RUWFZjS3RzS2I3enZscEZ1Sk1KSXBQX1Y5aUF3TnJ5ZDg3NW9fNzAxYUNSTUF5MmFFa01ERjNaMGJnUmFBUQ?oc=5 |  |
| kifrs | crowe.com | K-IFRS 제1118호 영향 관련 사전 주석공시 모범사례 마련 \| 한울회계법인 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE13d18yem9ReWp0R1hMQXhJaVctcGpyTzgxRm9XSXBNOXZxcnNZaDhfZVgzajBhR0gwNm9EQnBmZElrWWhsQ01mbE05dzc5NmVWbksxVVE5STk?oc=5 |  |
| kifrs | newspim.com | 엔비디아 덮친 회계 리스크…메가스피드 거래에 재무제표 재작성 가능성까지 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE82VFhoQmhoWTFQY0tOMVp5X2s3dEN4N3JXQjVCc3Y5azA1ekJwWXloMVJlNmhRd3lJX2Q0RWxLWFkyMElXQ1VDallWNkpHMUEwVDJVU0M1WDFmcEVi?oc=5 |  |
| kifrs | news.einfomax.co.kr | 영풍·고려아연 회계감리 직전 자리 뜬 증선위원…배경은 - 연합인포맥스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE81Q05HVEl1U0M0MXlBdV9ZVGcxOVk1R0hQUFBzMUdxdGtGajVjUEZkb1I1ZGNtRzJiOVM0Y1dZaTJRWHRLYjgxV3YyaDMtZTRjbFZCd3VHTkhYZnA1bEZSOXMzNGlUZnFJc3BQOHgyczI?oc=5 |  |
| kifrs | joseplus.com | 회계기준원, KSSB 공시기준 파일럿 테스트…전문가 TF 논의 착수 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE1RaUpIeDFhcmlxZnNlRzdmaGpSQlVFSmNZVW5SZEE1a3JEQVEtQzc0MGJBWlg4dVRiSF80ZmREakM4NGVqbTJYcFhQNURTVV9DZ0J5T3JBd2TSAVNBVV95cUxQVXlNZWU5R19CVWs4MUZ3S3lnTEhGRGxmTlZCcXcwM1I2RkpwMWhDN2x0TkNkTlhyaGdKZ0FoZmU1T1BxRElhZ1N3M09ZaTJqTDAzYw?oc=5 |  |
| kifrs | tfmedia.co.kr | 제9대 회계기준위 상임위원에 김재호 회계기준실장 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBWdFhiU0RQekZiVE9zb1VzYWNYODdpZzVSbmE0U2pkNlc4aHlGS21FUVdpang4bHJ0TXo3d1J1ZU5BNWRqVm1xZXpETlhLLU5GYmNJV3FwaFoxbkJrTXFyZlRYTQ?oc=5 |  |
| kifrs | biz.chosun.com | [단독] 10대 그룹 CFO 내달 회동…국제회계기준 발언권 확대 논의 - Chosunbiz | https://news.google.com/rss/articles/CBMihAFBVV95cUxPbm9pdFYyUTV6YUU2ZkpEdVFVNmwyOXcyeF9TV3dMazRZdTRsMEJvYVNrSlJpSG5oODZkb2lJQ0tsRGNjbktXXzZkdlJTalNiYWJBVDhrUmktM3FUT2k0eWJ4SHJBdHNCdDVnNmUtUklSWnVsOU01X1NLcjVqQmhiRHFZNk7SAZgBQVVfeXFMTlVZMGMxWGMwdXg3SktMZ0JMSmZacFR1Z0g2WlFBZXZscVBvck9qYmdDa01qMFlJUEVCNjhaX1VIMkVKdkV0OERYYkRpWTdkQU96SDEzX0NXbFppN0hUMG9waHlEbHdwd05YQXM5UUZXV3J3cno2TzZpNjBhcG9zaUwtQ21zU05rWWdYVExsZFJlOERuQzNSSzI?oc=5 |  |
| kifrs | hidomin.com | “좋은 회사는 재무제표부터 다르다” - 경북도민일보 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9hRXJJZDlCZVBjOGMtNGpwLVY3MEdteUpzeUlFSkZJS2FodWNnckhCaXVjRWpqdDNPSnNVU2dUUExPek16TUNCRFcxcWhhZ29ldnRja1VXQVBud3hTNDdLdWNRVVdjbWZMSmc?oc=5 |  |
| kifrs | yna.co.kr | 올해 두나무 흑자·빗썸 적자…"배경엔 회계기준 차이" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1rOWZja2JQMExkMFlCd0diYU4temNSR2JZTllYSlZTLVYyUTdBOERMQmFXeDNEdnA5SnRWQmw1YmlfXzRsdF9ndlpSOVJPbDlrNE5MczY3ejdpZmPSAWBBVV95cUxPb3ZnTksxNlMyY1FVYzE1a3h0c3ZFRFFQUzZxek16V3RubV95TmRyN1ZrYi1GejlteFphOExpeGdHVFU5TUdmRFA3Q24yR3k0b1FJSmN3cWQzT2FTOG1uUFo?oc=5 |  |
| kifrs | opinionnews.co.kr | 美 증권위, 엔비디아 회계 처리 방식 조사 - 오피니언뉴스 | https://news.google.com/rss/articles/CBMickFVX3lxTE9WeVlZRG8wdjhmVjFaMHYwQjNRcS1HbGhGc0RfQWF3eWJhb2FreXd2WjBtNDF6Q3pBZHdsT2Rlb1VQVWdkczF2ZDJXMkQyMzJSR0FtR1lXTkI4cmtlM090V2RMQWVBcndYX0YwcHhBb1hzQQ?oc=5 |  |
| kifrs | yna.co.kr | 증선위, 해태제과에 감사인지정 등 조치…회계처리 위반 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9VYm1UdW9mM2l1SG84VFJPSnBhSHNGa1dpUzJobWpjNnJ1aXliX2RGMkhNR3FPM09rYjQtREI1d0hBTHU3V2V5aGcwRzJfUEpvaFdvc1V3WENNeVHSAWBBVV95cUxQT2JUYXQzVE5hTGZwR0dROTBxLU93YWYyUDdjMkVxbjBtaEFMYzltaWNJRzRKLVh1OG1ZLWx1ZEJTOWktcHZFRmNOR1lfZzdjZG5wdnB5YzM0M3dra0hXaDU?oc=5 |  |
| kifrs | yna.co.kr | 금융위, '회계처리 위반' 해태제과·관계자들에 13억 과징금 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBJYkpxaXBTcjhUQkZPcHVfay1mQnptQXRhMklhUVNBQ3VSZy1WYWpzeVp4eGdkMmF2bHhDclR6ZHMtMnNJQlNWYVFmb2tsWWxYYndaTEFrcVVHZUnSAWBBVV95cUxPelVLaldNY3hnelFDQzFqaVY0UDBDX3EwY2xkU0QzS3JBc0JBUm5STlFaVlhxRnlpN0FmbXNSQjdEd28zTXFCQWctb2JYN3JLWGZQcUZFdEM3MzJtOFhTTlk?oc=5 |  |
| kifrs | joongang.co.kr | 기준 바꾸니 27조 흑자가 적자로…새 회계기준에 지주사 ‘비상’ - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE4ybk5IZk1jY3dMRTE3a21sWnlBZ0RYcVpPYnduMW56UzJhek1fellTTEdkMmJSelc1LVBIME55clJXYko5Z0lnbkpEakVFbmVkdmdzbHB3?oc=5 |  |
| kifrs | dailymedi.com | 셀바스헬스케어, 회계기준 위반…외부감사인 2년 - 데일리메디 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE4xaVlFekdIcGhMSndrR09HejgtSUlJY2ZodnRYRFpUTjhZRi11Q0JSbVBnUTA4RHhFNF9BQThOQVh4b0R4VE5qUVliV3hFVmItRUJadHZnLXZfX1N1b01Xd0hfdjF3QWpI?oc=5 |  |
| kifrs | safetimes.co.kr | 금융위 '회계처리 위반' 금양에 과징금 76억 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE85NENZdTJ1VVl2Zl85aFlqUnVCa2tuZ19BWk1BRWpOUkhrQXZVVzNIR1djeEh1YkVBY0hld1FkOGtiTEtlS3lUd29DcVNDdF9XSGVKMUxLeUc5RlQwUXpwbkRkWjFDNWNqb3Q4RzJKa9IBc0FVX3lxTE1MdWw3dTRUX2o2eEtKNFg1Wlgyb2tSY193eml3cUJ6M2ZoZDNRNFVoLXgxRWZZblBJN2xqZklteFExdDEtaEppU0RvZ1I1ZFFUYTExaGVteUxxSkxhOVJQMzhqTlluMGs0MFpGLVdNQ2lpQjQ?oc=5 |  |
| kifrs | news.bizwatch.co.kr | 상장사 회계감리 20년에 한 번꼴...이찬진 금감원장 "획기적으로 줄일 것" - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE05dWV0Ul9JcGNYOFN2b1drODJqNzNLNnRfMGNXYngzODk3d0I0eS10dTJJWHZ1VEZzZDRqRDRVOXFOM3M4RGFaRnlURGV0c3NwZDFsMnIxZUQ4U0RKMVVTZ2tlUjBBbHZPeFE?oc=5 |  |
| kifrs | ebn.co.kr | '감독회계 포획'에 갇힌 K-IFRS17…보험사 회계 착시와 주주환원 훼손 | https://www.ebn.co.kr/news/articleView.html?idxno=1729955 |  |
| esg | 임팩트온 | GRI, ISSB 병행 공시체계 제안…GRI 적용 기업 75% 재무적 중대성도 공시 | https://www.impacton.net/news/articleView.html?idxno=31020 |  |
| esg | 임팩트온 | 더씨에스알·동성회계법인, KSSB 기후공시 대응 포럼 개최…재무제표 연... | https://www.impacton.net/news/articleView.html?idxno=31092 |  |
| esg | ESG경제 | 한국 기업, ESG공시 외부 인증률 98% 세계 1위…정보 신뢰성도 1위일까 | https://www.esgeconomy.com/news/articleView.html?idxno=17717 |  |
| esg | ESG경제 | 지속가능성 공시, '과잉의 함정'에서 벗어날까? | https://www.esgeconomy.com/news/articleView.html?idxno=17715 |  |
| esg | ESG경제 | ISSB, 기후공시에서 GHG 프로토콜 LSR 표준 "적용 의무 없다" | https://www.esgeconomy.com/news/articleView.html?idxno=17670 |  |
| esg | 임팩트온 | KSSB “EU, ISSB 공시 인정하고 필요한 정보만 추가해야”…해외 공시매체 인터뷰서 밝혀 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1QTEJtQU9nQkpqX1BCR24zM1RuQlNhNGJqQXlTUmpCNWJtNVh0VkM0TS1TbFJmYW5GbHpGNWVzbTdSMUVJSElhOFk2LURqX1B2OWNhby1aTHRqWE5oS0FwazFqNWxRb1pVSGc?oc=5 |  |
| esg | 임팩트온 | 한국 기업 ESG 공시 아태 2위…자발적 공시 평가 반영하니 1위 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1nVEhIaldGUWdTUzdQQjVqNE5kZTREWDFkb25GX1BfdmpyRDFJRGxtOFAtdUdXc09sV0hvVlhhaXZ0UkdzV2VFZzRyUXRrTUs1dzhxU2NiQUN2aWxOTVpSM1BFYjR0OXN1VXc?oc=5 |  |
| esg | 임팩트온 | ISSB, 22일 자연공시 초안 공개…사업장 위치·가치사슬까지 평가 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5ibFRYdXJrMWtJRnhPUW1NTUR6bEZ1OWZ1ZUp4UmZIZ3hYNFUwZW5DUk4yZEhUSk5MVTZNdnQzaC1zajl0TzA5Tm9OTjI2SEdKaVE4WnN5NWFrVzRDYlp6MmtzbW5sU0dCX1E?oc=5 |  |
| esg | 한국경제 | “우리 기업의 공시 법제화 대응은?”…‘제1기 ESG 공시 클래스’ 성료 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1YLWl5aDBYcXFEd3V5cnc1enhiaWlSVXF6Rlk3TnhlaUVZMEFBWHNGRmthSVhackFNUkpVNElVRVQtMF9SZUw4c3p5ZUxXRnRHOHVLRTY5OXY1dw?oc=5 |  |
| esg | 한국경제 | ESG 공시 표류와 RE100 위기…한국 경제 골든타임은 지금[기고] | https://magazine.hankyung.com/business/article/202611172333b |  |
| esg | hellot.net | [ESG 칼럼] 2026년 지속가능경영보고서로 읽는 ESG 공시 흐름 다섯 가지 | https://www.hellot.net/news/article.html?no=116966 |  |
| esg | etnews.com | [ESG칼럼] AI 전환과 맞물리는 ESG 공시, 어떻게 대응할 것인가 | https://www.etnews.com/20261211000241 |  |
| esg | biz.chosun.com | 인증기준도 안 정했는데 지정제부터…ESG 공시법 남은 과제는 | https://biz.chosun.com/stock/stock_general/2026/12/12/Y5YIROXEJ5CABKNT7EKHKHRV7A/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| esg | biz.chosun.com | 법무법인 바른, ESG 공시 라운드테이블 마쳐… 데이터 검증·내부통제 논... | https://biz.chosun.com/topics/law_firm/2026/12/11/5OEZBXMPGNFNHDNOB4BG6BNZCI/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| esg | mediapen.com | [ESG특별기고]자율에서 의무로의 전환, 표준화된 ESG 공시와 기업 고유의... | https://www.mediapen.com/news/view/1143706 |  |
| esg | lawtimes.co.kr | [공익을 위하여] ESG 공시 '세이프하버' 필요하다 | https://www.lawtimes.co.kr/news/articleView.html?idxno=230692 |  |
| esg | inthenews.co.kr | 삼성화재, 기후변화 대응평가 최고등급…지속가능경영 리더십 입증 | https://www.inthenews.co.kr/news/article.html?no=95716 |  |
| esg | newsmap.co.kr | 삼성화재, ESG 우수기업 2년 연속 선정…글로벌 수준 지속가능경영 리더... | https://www.newsmap.co.kr/news/articleView.html?idxno=6411 |  |
| esg | sisunnews.co.kr | 한국준법진흥원, 내년 1월 14일 '2027 준법·지속가능경영 ISO·ESG·CP 워크... | http://www.sisunnews.co.kr/news/articleView.html?idxno=251094 |  |
| esg | news2day.co.kr | 국회 금융입법 본격화...금융사 보안 책임·ESG 공시·디지털자산 규제... | https://www.news2day.co.kr/article/20261206500022 |  |
| esg | netzeronews.kr | ISSB, 스코프3·금융배출량 디지털 공시체계 개편 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5maUMwMVNPaE1tN2tMRVlnUDQxMk5JVmhTNjFxVVVLRk80cVlhb0M5NlNMWkVPTVNucmhZQzZra3p3YWVEUGZMYzFRNTkxOWpSVVpiLTJab2JONUUtckJBV2oybXd3U2FSZmfSAW5BVV95cUxPeTk2RGtlRWlNb1QyT0pZUFBKTjItWXlUNGVKaW8xRUlYSmY5NWp1N1ZVQ0RkR0tqWmxndHctRS1EbXRwdndjcTF4cTBwdWJiU3VnNUdkeWlIQjFTLTBobWJNOENnZzJYNWpQT1VhQQ?oc=5 |  |
| esg | netzeronews.kr | 'ISSB 공시기준' 50개국 확산…한국 2027년 적용 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE02T0tUOC1hUWJtM0M5bTEyTzAwS0U4ekZmNTFuT2JsV3FFNkNtb1NUNDlRdlRkNkdkbFotZGE3MEZncGowY2ZrM1lvS1d2Z3djZHJfOGxUMWJLTFgzcXlweHFhSUM0OXJRbXfSAW5BVV95cUxQOV9tSkFGY2w0VGQ4b0dRUUZ6anhvM3R5S3lpZVpzc3NMRmZSeUZzTEFIRGNQbW5PS3FnSkEwcHdFcWxfeHBvdklsYkpmQnAtV2E2a1htX2p5eERydlU2QTYwdVF4blFtVWxwR2x0Zw?oc=5 |  |
| esg | seoulfn.com | 회계기준원, KSSB 공시기준 전문가 TF 가동···실무 쟁점 52건 논의 - 서울파이낸스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBycHhoWWZqWWRDeFVnV3k5UHZWYktkOFRyaUdodjBSV21ZRmhPSzZNaXk0b3JrVW5UbmFzaklYNmtTWFlza0ticG9fS2JRNnl0VFNYQndsLTVxZXY2VDZyRWtzeVdtWXdyTGc?oc=5 |  |
| esg | kpenews.com | [ESG전략] 사회공헌 프로젝트 인정 한화호텔·최신 ESG 공시 기준 적용 ... | https://kpenews.com/View.aspx?No=4328948 |  |
| esg | energydaily.co.kr | [초점] 환경정보 공개가 '기업 경쟁력'…ESG 공시·EU 공급망 규제 대응... | https://www.energydaily.co.kr/news/articleView.html?idxno=205428 |  |
| tax | 한국세정신문 | 최은석 의원 "기업 지방대 산학협력비용 최대 15% 세액공제" | https://www.taxtimes.co.kr/news/article.html?no=278233 |  |
| tax | 한국세정신문 | 조세심판원 "재산세 납부 의무자가 반드시 종부세 납세의무자는 아냐" | https://www.taxtimes.co.kr/news/article.html?no=277875 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(64) 토지의 무상사용과 재산세 비과세의 실질 | http://www.intn.co.kr/news/articleView.html?idxno=2054488 |  |
| tax | 한국세정신문 | 111일 만에 전입신고…실거주 확인 땐 취득세 감면 | https://www.taxtimes.co.kr/news/article.html?no=277876 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(67) 대도시 내 부동산 취득세 중과, '형식' 아닌... | https://www.intn.co.kr/news/articleView.html?idxno=3000354 |  |
| tax | 파이낸셜뉴스 | 여야, 이차전지 세액공제 확대 등 논의 | https://www.fnnews.com/news/202612081816455211 |  |
| tax | 서울경제 | 중고폰값 낮아질까…2028년부터 중고폰 매입가 약 3% 세액공제 | https://www.sedaily.com/article/20124004?ref=naver |  |
| tax | 머니투데이 | 중고 휴대폰 매입액에 세액공제…소비자 단말기 가격도 떨어질까 | https://www.mt.co.kr/tech/2026/12/09/2026120714105666081 |  |
| tax | 이데일리 | 전입신고 깜빡한 사위…장인·장모에 '재산세 폭탄'[세금, 그 후] | https://www.edaily.co.kr/News/Read?newsId=01079126645675568&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 이데일리 | “형 집이 왜 내 집이야?”…잠깐 얹혀살았을 뿐인데 '재산세 2배'[세금... | https://www.edaily.co.kr/News/Read?newsId=01079126645650312&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | shinailbo.co.kr | 소공연 송치영, 카드 세액공제율 1.3% 지켰다…2027년 '고용규제 개선' ... | https://www.shinailbo.co.kr/news/articleView.html?idxno=5095051 |  |
| tax | pointe.co.kr | 韓 재산세수 비중 OECD 1위 지속…국민부담률은 26.2%로 하위권 | https://www.pointe.co.kr/news/articleView.html?idxno=89242 |  |
| tax | inven.co.kr | 강유정 후보자 "세액공제 대상 확대·공제율 상향 노력" | https://www.inven.co.kr/webzine/news/?news=324521 |  |
| tax | kyeongin.com | 경기도·도내 국회의원 ‘지방세제 개편’ TF 구성… 내년 상반기 입법... | https://www.kyeongin.com/article/1776507 |  |
| tax | daily.hankooki.com | 국내 배터리 생산량 반토막…업계 "세액공제 직접환급 필요" | https://daily.hankooki.com/news/articleView.html?idxno=1433411 |  |
| tax | aitimes.com | EU 전기요금 감세 논의 난항…유럽 전력업계, 부가가치세 인하 촉구 | https://www.aitimes.com/news/articleView.html?idxno=218220 |  |
| tax | jeonmae.co.kr | 부산시, 취득세 과세기법 개발… 400억 원 숨은 세원 발굴 | https://www.jeonmae.co.kr/news/articleView.html?idxno=1319945 |  |
| tax | kukinews.com | 지목변경 취득세 ‘계산식 빈틈’ 찾은 부산시…400억 세수효과, 전국 ... | https://www.kukinews.com/article/view/kuk202612070147 |  |
| tax | taxwatch.co.kr | 작년엔 안 됐는데 올해는 된다?…연말정산 체크포인트 | https://www.taxwatch.co.kr/article/tax/2026/11/27/0001/naver |  |
| tax | news.tf.co.kr | 다가오는 LG家 윤관 '법인세 불복' 2심…'세금 회피 검머외' 꼬리표 뗄까 | https://news.tf.co.kr/read/economy/2395881.htm |  |
| tax | kyeonggi.com | 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9VUkZjcmNGVThXaXFwdlpfS0pUVjVMQXJMYUJ4YnF5TVo0SjRHcXZiekNScnkzeWhaT25kWkhFTlhabGZZdmxnSllpU2YwWG53YjFfT3lzUWlSMkE?oc=5 |  |
| tax | thedailyeconomy.kr | 자사주 매각 시점이 가른 법인세…올해 판 기업만 세금 부담하나 - https://www.thedailyeconomy.kr/ | https://news.google.com/rss/articles/CBMicEFVX3lxTE5OZkZQdDdfWENValBPcHBjRkxjeHpXWWNZTTRBZGZQUXdPU1E2SkV5c0FxLVZOYmhlUzFFODA1Szc4OUg3NFZZRThCZ09GSG9OUzZ3Q1dJRVVXRHlSM2RnN2E5WnVIRV8xWV9Dd1l4TXM?oc=5 |  |
| tax | news.tf.co.kr | 추미애표 지방세 개편 시동…4년간 14조1000억 원 재원 확보 입법화 - 더팩트 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE5SUHhJNDhtLW90RXdYQ1BHN0FJeE5ZX3BvV2MwTjBpQjFjNklDcWJLNVozb3lVZi1ySkhaYzVMMDY5a05LY2dwaU1XVm9ZeUVrdF96Y0VwVTQtT2_SAVZBVV95cUxOVWlaanZoOGhvOHJ3aWhjbWNfb2lqR1lpNWpXZFNiWmdpTTByRG8wN2dkeGZmMi15T05xMUN3NnFubFlVM1pDcmdpRkdZSnJYR3FkUHExQQ?oc=5 |  |
| tax | sejungilbo.com | [절세톡톡] 일시적2주택 취득세, 용도변경도 종전주택처분일까요? | https://www.sejungilbo.com/news/articleView.html?idxno=61088 |  |
| tax | koscaj.com | "하도급받은 공사액보다 더 큰 세금계산서는 가공거래" | https://www.koscaj.com/news/articleView.html?idxno=327682 |  |
| tax | sejungilbo.com | 사무장에게 상호 빌려주고 세금계산서 발급한 회계법인…심판원 "가산세... | https://www.sejungilbo.com/news/articleView.html?idxno=61223 |  |
| tax | fieldnews.kr | [단독] 국세청 조사대로 법인세 낸 인천공항공사, 4년치 환급 거부 뒤집... | http://www.fieldnews.kr/news/articleView.html?idxno=33316 |  |
| tax | updownnews.co.kr | 기아, 현대카드 포인트 부담분 부가세 환급 불발…"결정 존중·소송 취하... | https://www.updownnews.co.kr/news/articleView.html?idxno=319665 |  |
| tax | sejungilbo.com | [판세] 과세기간이 다른 여러 국가의 소득, 외국납부세액공제 계산방식... | https://www.sejungilbo.com/news/articleView.html?idxno=60678 |  |
| icfr | 한국경제 | 엔비디아, 분기보고서 지연 일단락…美 정부, 내부통제 조사 본격화 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBLTWgyOVZTNjZGZmlQTVRVVExZdFlpc3ZSd2N2S08welBmcDFiMzZKdVJwd1pUX2VUVTBvSVVfWFdCSnFBUC1BdHQ1V1BzNTFhalFEbGFhNnQtdw?oc=5 |  |
| icfr | 이데일리 | 엔비디아, 분기보고서 기한 내 제출 못해…"내부통제에 중대한 취약점" - edaily.co.kr | https://news.google.com/rss/articles/CBMigAFBVV95cUxNbkVMM1NobzNTejFmaEVZZ3pzd1pkWG5UME5MeUptV1lUQXRFRzNaWDhJWWx3YXBrd0hlVWpzdTJ2SXh6WWM4YUYzMnZsN1lXSERwN1B5OWN6UWVyZkNfTlpELWxoc0RWc3RmdUJTYk1kTjFjNGcyRFQxZ2ZRLWhtVA?oc=5 |  |
| icfr | bloomingbit.io | 엔비디아, 내부통제 취약점 공시 후 3.5% 하락…128달러대 - 블루밍비트 | https://news.google.com/rss/articles/CBMiUEFVX3lxTFBwVmxLd044cDdUSnhwYWtTMWpTMVE4MUhmN3d5MGUxSjV3SUlIekZ1aHBzNW5VektCdVlFZDU5dXdyZTk3VHBCVlZtb0RhN3ln?oc=5 |  |
| icfr | contents.premium.naver.com | 엔비디아 10-Q 제출, 숫자는 그대로인데 조사 기관은 셋… 내부통제 취약점이 투자자에게 뜻하는 것 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMilAFBVV95cUxPS0dkejRKeFdQZ1Z1ZDhkX19QU1JMTUwzem9DRVhUamdCdVB4SGNpd09ZRUloYWpzY1NBa3QzOTMxMVpKbGoxREhYV1ZSOHdXLUhhUk1kRGtmZTkzMnFpN1VhQjg1ZE5oQk1RbHV0YmlQQmZCWUhLc3JTU2tsZ3VUcktmcTNpMXZ1aTVJX281eDJiNDhY?oc=5 |  |
| icfr | news.hada.io | Nvidia, 내부통제의 중대한 취약점으로 분기 보고서 제출 지연 - GeekNews | https://news.google.com/rss/articles/CBMiS0FVX3lxTE1veGF4VXdXNVBtUmVlRlRjTERxMmEzNW1xWlVLb0tHZGFVOTljOURpLW5ZMWg3bXQ5Y2ZoRVlFOFhNWjBEQ0E1MmtHaw?oc=5 |  |
| icfr | unite.ai | NVIDIA, 재무 보고 내부통제 취약점으로 10-Q 제출 연기 - Unite.AI | https://news.google.com/rss/articles/CBMikAFBVV95cUxQQWpRekRudzhuTUtxYjBOTHpQaXZrckxBX3V3RXVnMkN6QzVZVkVodkdhMmsxdGxOdnpuSWdHR1dYOGQtakFjZXJJWEtlYlUzcTNCaDN6T1ByOGJNX2l2S3ZxUjFPcXloT3pFdk9CNWJxM0poVmdzaHE0VEFOZm5ZNy1WaGhmTTNVWm9BQlNiQ1k?oc=5 |  |
| icfr | insjournal.co.kr | GA 검사 대응, 정도영업이 답이다...③"서류만 갖춰선 부족", 상시 내부통제로 '취약점'부터 잡아야 - 보험저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1wNE1tMXlPTk1hQXNhbzcxdm1CbkFKbHBnNzk3VGRKc3FwX1c0cU1seVVWNmlKMVA0Uzl2dGR0cllJSHZpa2w4a3hpT0Z0TzhKby0yUm9OaUtieC03aGlnU2M1WXp1NmdVdGJzNnNfTQ?oc=5 |  |
| icfr | datatooza.com | 리소시스 커넥션, 내부통제 중대한 취약점 미해소… 1분기 구조조정 비용 41만 7000달러 - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTE4xYy1JWnFhRGhwbDJwMzRiVkgxUjdfMlYyWl9yMzVQd1NMS3kwanZRR2p2LU9oU0Fob19kbzN0M2NSaE9iSUhBX2hWb1JGTFUyUF81LXp6S0lHa0hLaThtaWhnSTl5MlZVYXJQR255RUVYa1k?oc=5 |  |
| icfr | enewstoday.co.kr | 신외감법, ‘감사 품질·투자자 보호’ 개선 효과 미비 - 이뉴스투데이 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBETExmZXlycGxuSndvSW5tRENIdmdVeFVya1RSOHZZdmlUb2lsUXVvMFVCWHpoTDJWQXEtNWF1X2htRG1fWHRuRDB3VGFxUjUyaG5La3FhMW1uYTkxZjN1YTAweFVZOHdiZ19FejdxelrSAXRBVV95cUxPOEFoSERVakpVNHBWMFc3d0VycnRMSkxoanFtSFhmUS1BTndKclpYaFlQTzhqQlZTWkkzOHcwUlNKQWhjWXJfWkJJQWxvMnh3ZmxxcTQ0dFpqQjZsc2Z4TmNyeWVXYjdsWi1lbTdhRUNPeDVOUw?oc=5 |  |
| icfr | news1.kr | 최운열 한공회장, 세계에 신외감법 성과 알려…"韓 회계투명성 껑충" - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9ITUEzOUMwcWJBVFF4cWRyT2NmZ2xKeHh1V2o0RVhVVmF6T3RkYUxzMGlCRFVtZ0pqNkdMV1hpUTdRaWpCOXVIc0lQY0Q2NUZCcHRoR3pCdnZNTkVyZFpR?oc=5 |  |
| icfr | lawtalk.co.kr | 회사 재무제표를 부풀렸는데 외감법 위반으로 처벌되나요 - 로톡 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE5SNHVGNVhqcF9pRjBSSFEtUzNPWWtJQldRYVAyY1hXZW1xaFB3ZWdKd1JHcXhXQ2YwQWU4cVBnWXNPcHZwYlhmU3NMWk9fd2M?oc=5 |  |
| icfr | tfmedia.co.kr | etaxkorea - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBuWEU3UmFjZ0VRRVdWRi1DQURQVTFHaEJmVFczbXN0Y2JRZzVxd0VqZU5QWEFtd2FiLTZMT3JDOXdEQXV6S2hQMV9tX05pRnI5T05YbE5hZy1zZUxBWEdjdg?oc=5 |  |

## excluded:non_target_tax_subject (4건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 이데일리 | '세금 지옥' 한국...재산세·상속세 OECD 3년째 1위 | https://www.edaily.co.kr/News/Read?newsId=01722006645678520&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | joongangenews.com | 한국 재산세수 비중 3년 연속 OECD 1위…거래·상속세 압도적, 보유세는... | https://www.joongangenews.com/news/articleView.html?idxno=570725 |  |
| tax | newsworks.co.kr | 韓 재산세수 비중 3년 연속 1위…거래세·상속증여세 집중 | https://www.newsworks.co.kr/news/articleView.html?idxno=906504 |  |
| tax | tfmedia.co.kr | [펜타곤의 택스노트] 증여세에서 공제된 보증금 채무, 취득세에서 인정... | https://www.tfmedia.co.kr/news/article.html?no=209643 |  |

## excluded:other_industry_tax (27건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | techm.kr | 강유정 문체부 후보자 "게임 제작비 세액공제·지역 게임산업 육성안 개... | https://www.techm.kr/news/articleView.html?idxno=158289 |  |
| tax | asiatime.co.kr | 반도체·전기차 등 7대 분야 생산세액공제 눈앞…‘한국판 IRA' 기대‧우... | https://www.asiatime.co.kr/article/20261211500070 |  |
| tax | ekn.kr | 첫발 뗀 게임 제작비 세액공제…사각지대 보완 요구도 | https://www.ekn.kr/web/view.php?key=20261211022501833 |  |
| tax | ziksir.com | [이슈 직썰] 게임업계 숙원 풀었지만…세액공제 실효성 확보 과제 | https://www.ziksir.com/news/articleView.html?idxno=156418 |  |
| tax | smedaily.co.kr | 현대차·기아 국내 전기차 45만대 증설 절반은 수출용…세액공제 대상서... | http://www.smedaily.co.kr/news/articleView.html?idxno=367333 |  |
| tax | news.bizwatch.co.kr | 첫발 떼는 게임 제작비 세액공제, 기대와 우려 사이 | https://news.bizwatch.co.kr/article/mobile/2026/12/08/0023 |  |
| tax | globalepic.co.kr | [Ceo’s Speech] 정의선 회장 "전기차 생산세액공제 감사, 성과로 보답할... | https://www.globalepic.co.kr/view.php?ud=20261209111901874448439a4874_29 |  |
| tax | dealsite.co.kr | 게임업계 숙원 푼 '10% 세액공제'…마냥 웃을 수 없는 개발사들 | https://dealsite.co.kr/articles/174238 |  |
| tax | seoul.co.kr | 정의선 “전기차 구매 부담 낮출 방안 모색”… 세액공제에 감사 | https://www.seoul.co.kr/news/economy/car/2026/12/09/20261209031005?wlog_tag3=naver |  |
| tax | chosun.com | 정의선 “전기차 세액공제 혜택, 동반성장에 쓸 것” | https://www.chosun.com/economy/auto/2026/12/09/IUNXZZ4ZSJEC7AZAJL3XHFAAEA/?utm_source=naver&utm_medium=referral&utm_campaign=naver-news |  |
| tax | 4th.kr | 정의선, 국회의장 만나 "전기차 세액공제 지원 감사" | http://www.4th.kr/news/articleView.html?idxno=2123749 |  |
| tax | joongang.co.kr | 전기차까지 국내 생산세액공제 확대했지만…배터리업계 불만 왜 | https://www.joongang.co.kr/article/25485723 |  |
| tax | sisunnews.co.kr | 정의선 "전기차 구매 부담 낮출 방안 모색"…국내생산 세액공제 도입 | http://www.sisunnews.co.kr/news/articleView.html?idxno=251289 |  |
| tax | ddaily.co.kr | 정의선 “전기차 구매 부담 줄일 방안 모색”…세액공제 성과에 화답 | https://www.ddaily.co.kr/page/view/2026120816151945786 |  |
| tax | delighti.co.kr | 정의선 "전기차 세액공제 힘입어 소비자 부담 줄이고 부품 생태계 키울... | https://www.delighti.co.kr/news/articleView.html?idxno=126451 |  |
| tax | mbnmoney.mbn.co.kr | 조정식 의장, 전기차 생산 현장 방문…정의선 "생산세액공제에 전기차 ... | http://mbnmoney.mbn.co.kr/news/view?news_no=MM1005979568 |  |
| tax | srtimes.kr | 정의선 회장, 생산세액공제 입법에 화답…"전기차 구매부담 낮출 방안 ... | http://www.srtimes.kr/news/articleView.html?idxno=219782 |  |
| tax | whitepaper.co.kr | 정의선 회장 "전기차 세액공제에 감사, 고객 구매 부담 덜겠다" | http://www.whitepaper.co.kr/news/articleView.html?idxno=269568 |  |
| tax | newspim.com | 정의선, 전기차 생산세액공제 화답…"고객 부담 경감 모색" | https://www.newspim.com/news/view/20261208001095 |  |
| tax | public25.com | 정의선 현대차그룹 회장 "전기차 생산세액공제 도입 국회·정부 지원에... | https://www.public25.com/news/articleView.html?idxno=59922 |  |
| tax | pointdaily.co.kr | 정의선 "전기차 구매 부담 낮출 실질 방안 찾겠다"…세액공제 화답 | https://www.pointdaily.co.kr/news/articleView.html?idxno=329139 |  |
| tax | 매일경제 | 정의선 현대차 회장 "전기차 생산세액공제 감사…고객 구매 부담 덜겠다... | http://mbn.mk.co.kr/pages/news/newsView.php?category=mbn00003&news_seq_no=5235185 |  |
| tax | livebiz.today | 조정식 국회의장, 기아 화성공장서 정의선 회장 만나...전기차 세액공제... | https://www.livebiz.today/news/articleView.html?idxno=207376 |  |
| tax | newsroad.co.kr | 정의선 "국내생산 세액공제 바탕, 전기차 구매부담 낮추겠다" | http://www.newsroad.co.kr/news/articleView.html?idxno=69135 |  |
| tax | zdnet.co.kr | 전기차 국내생산세액공제 법제화…정의선 "구매 부담 경감 방안 모색" | https://zdnet.co.kr/view/?no=20261208150716 |  |
| tax | techholic.co.kr | 정의선 회장, 국회의장 만나 "전기차 생산세액공제 감사-고객 실질적 혜... | http://www.techholic.co.kr/news/articleView.html?idxno=223982 |  |
| tax | etnews.com | 정의선 회장 “국내생산세액공제 바탕으로 전기차 구매부담 경감 모색” | https://www.etnews.com/20261208000356 |  |

## excluded:related_news_attached (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - edaily.co.kr | https://news.google.com/rss/articles/CBMigAFBVV95cUxQNWxObDM0QWZ5cW5EbS1oVXFjTnVDaUF2SXljLVNvaGw3TDBzekI2X1VibEcydm8wdGZaYkU4aTVGMHhGOER6NEh6YWc2aTBnQ1I1eXVNSXNjYjN1U1FEU0RSSlBGMTRONzh6S01SZzFKRExBak5SLTIzT0xxeG0wcw?oc=5 | → 관련 보도로 붙음: 2026년도 K-IFRS 제,개정 내용 설명회 개최 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE9nRjdudGFRU2U4Ung3OGVXVWFnQ0xuLWFpZjhQVWxVbV9iZWwtNURvem1KX3EzbWttUnRRYVpXZC1sZW5iLXNWdGdwSGZZbjVwODUyRFpiQnZZbkQzRjFDcHNGUQ?oc=5 | → 관련 보도로 붙음: 2027년 K-IFRS 제1118호 시행, 준비상황을 점검하세요 |

## excluded:similar_news_merged (117건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | joseplus.com | 회계기준원, IASB 위원 초청 K-IFRS 제1118호 ‘재무제표 표시와 공시’ 세미나 개최 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFBOTGZHQncyWkZkNWphSDRhUGV1S3ZSNDYxWmxtRVpVUkV4SzVxaGV0eWZ1allzUnJ1REVBTXBsY1BLcGpoVU9JblZRWjZQcy1MSFh4Ym5RWEnSAVNBVV95cUxORWdjXzk0bGwzdHhMMzJMQjNCWm5Rb0xxTWctc2lOaFZmQ215Tl9iZS1ZTGlwckpUTjBmUnVmQ2h1V0ZEdHQtUHJrOUhBZEtCUnJ5QQ?oc=5 | → 대표: 한국회계기준원, IASB 위원 초청 K-IFRS 제1118호 ‘재무제표 표시와 공시’ 투자자 세미나 개최 - Daily NTN |
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 | https://www.intn.co.kr/news/articleView.html?idxno=3000418 | → 대표: 한국회계기준원, 투자자 전문위원회 확대 - intn.co.kr |
| kifrs | greened.kr | 새출발기금, 회계처리 오류로 과거 손실 600억 늘어…재무제표 다시 작성 - 녹색경제신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5VWExRb21kWUZMSWk4d0NUUVpqQ3UzQXdtOHZzY3QybEJ1Vk9NbDhVQ2RaWVlISUY2bE9tQkg4clltVEVfLWFvcm9PMDNicHdvdV9FNzIybVZoN3JtdXlTemRHZmxzc1Z1?oc=5 | → 대표: "재무제표 정정 또는 고의·중과실로 손실 내면 이미 지급한 성과보수 환수" - 한국세정신문 |
| kifrs | newspim.com | 증선위, 셀바스헬스케어·대우산업개발 회계처리 위반 제재 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE5xVHFZUm5oMzU2dGxzZ1ltTnpaS0pOQl90cm9vRGh1Q0NGTzFRVVhpSVlhWkZMaGlxZ1NENzVSRkZ2Ykt5WEtzYUdmZVZ4TkFCS0Y3OHlXOG9EZWsy?oc=5 | → 대표: 증선위, 셀바스헬스케어·대우산업개발 회계기준 위반 적발 - Daily NTN |
| kifrs | biz.chosun.com | 내년부터 K-IFRS 1118호 도입…금감원, 기업에 사전준비 주문 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxPem92cmstLVM2NjhYa25fWHlES3J3TUVqeVhTY3NLQll6UzlHZEdXQmpEaExhNjNyVnN6b1ZBX3h4cVpxZGdoXzdjTzZpUGRITTg0SUE2YzZzX1EwX0MwYkkybTNXM3N2dHVXZE4zaklpTTRpQlVSdUxMbmtVZE5HVlJPTmVlQ0Jv0gGcAUFVX3lxTE9DSDQzaEs3Uy1kRTEtZ0QwdWRwMzVPdXpWMTdlT1JpaGVrejNyMlIwZXg3cFdGTGlqb0lZVmhMZkl3djNuNy1BbE5FTVRxRmYwdGdveHY1X3hRSVFLSFdDVmVJaEE2TE5YX3lpZ2lPTFdpZWN2YTIyT1JIUWwzOVpVRU54RDRFa0Q2OWYtZWZlQ0VzMC1saXZlRUNUTA?oc=5 | → 대표: 영업이익 새 판 짠다…K-IFRS 1118호 시행 석 달 앞으로 - 조세일보 |
| kifrs | 한국경제 | 화우, 장석일 전 금감원 전문심의위원 영입…회계·감리 대응 강화 [로앤비즈 브리핑] - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBCVW1xY0w0Z3V6ZmNNdl95dVl0cXpURnV6SnlaVkpmMGdoM3VFbEk0VGZjN0NsMTBTdGxTYlRKNl9aZHg5Rmd4d0JQNkRtam51RTJabFE3dUc4Zw?oc=5 | → 대표: 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 |
| kifrs | view.asiae.co.kr | 화우, 장석일 전 금감원 전문심의위원 영입…회계감리 대응 강화 | https://view.asiae.co.kr/article/2026112613375378875 | → 대표: 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 |
| kifrs | yna.co.kr | 횡령 숨기고 매출 부풀려…증선위, 회계기준 위반 5곳 제재 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1MVW1wcUljVnRESDlvUjI4eFRLWGJ3bFVrUmNpbVd0VVJZa0F5R3hGXzVrX21XYU45VlU3VTRnMl8xNmdxZ3JIdGdMN28yZ20tbWZuQUxUWHN2UkXSAWBBVV95cUxNZlMyTkFGOFF4OWlBcGVYVDRpQll6YnpodThMQ3piSHBDMGU4VHllVmFaallmNmFCdTN5TnotTmhjOFdUeGZQVnhSTXpkczlBRmtEYnl4RDNLdUFNcUNTcHc?oc=5 | → 대표: '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 |
| kifrs | newsis.com | 금융당국, '회계기준 위반' 휴민로보틱스 등 5곳 감사인 지정 조치 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE52cVIwcHZXSjVQSU82LUU1cTFGaUpqUW1wQTJFeVVhVGZZbkNHVnBmUE45MEp6UWc4eFBGLXR2Znp0c1duTWRtcGJ4aGRaSHNfV2VBRzZNWkt1bTVkNDhlMNIBeEFVX3lxTE9KTklaaHJzMHFkUUVkbldnZ3NoZkU4bUFNOEVDZHpKVWdnV0dWNlFaVjlZSE5XSURNcl9JM1JUUHRXY0NUbkkyVjJJU211RW5pRTIxcXlMcWpTZlpONklENnR3MkRTd3o5eTlxeE5aTjZRSkZTc0JMZw?oc=5 | → 대표: '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 |
| kifrs | joseplus.com | 회계기준원, 투자자 전문위원회 12인으로 3인 확대. - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFBIaHFndzBsVnRHVzdQV1VGLU5QRjdIQWhfYVFmdkdmeHN5eDVISTNPcTcwZ0kwRnM4MkhVU2U3c0pJQUp4T3hTdVFSVlhfa2hvcW9XR3BiZkzSAVNBVV95cUxPUUwzT3BBMUs4SXl3UGVheW11Rmlad25HcEpRMnpBZFU2aE8tZEtkdUhWMlF3Umt0Rm1ySXpJVHFzWjhHc3gtWHdTeGtfS1Q3M25POA?oc=5 | → 대표: 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... |
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 | https://www.edaily.co.kr/News/Read?newsId=01207046645650968&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - edaily.co.kr |
| kifrs | ajunews.com | 금감원, 내년 새 회계기준 시행 앞두고 K-IFRS 설명회 개최 | https://www.ajunews.com/view/20261130073816481 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - edaily.co.kr |
| kifrs | ajunews.com | 금감원, 내년 새 회계기준 시행 앞두고 K-IFRS 설명회 개최 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBSWUhzU094bmMyaHd6Q0tUUWYyZ1gwVkVFRkRHOVRGa1ROYWFjdGVjbGpyb3oxZU8xajV2Q1dhSUM5b3NMeVFHNUN0SFQtdmw1SVlTQ19hLS1DQdIBWEFVX3lxTFBQbnkwYS10LXE3Wk1YalRUbTA5ZnZreEN3eVpEaFhXX1lQVzFUMVBQMnRnN29FNmxQQXFuUFpiVFZnVWNvN3RWZ3RiZXJtTTdaY1VRUU9OckI?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - edaily.co.kr |
| kifrs | dailian.co.kr | 실무사례까지…금감원, K-IFRS 제·개정 내용 설명회 개최 | https://www.dailian.co.kr/news/view/1720784/?sc=Naver | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - edaily.co.kr |
| kifrs | yna.co.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 | https://www.yna.co.kr/view/AKR20261128054000002?input=1195m | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - edaily.co.kr |
| kifrs | view.asiae.co.kr | 금감원, 내달 K-IFRS 제·개정 설명회…선착순 각 350명 | https://view.asiae.co.kr/article/2026112716555610618 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - edaily.co.kr |
| kifrs | yna.co.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBBaTBXQXdxd01sd0pMeTgtWjJpTUJYUFdpdmhUVFpYNDl0bGhqd09BWjdoZElDRkZ5NUx0clVQb2xfcUVPRUdMd1Y5bVBOUjByMnUtaVRfYkdJSGvSAWBBVV95cUxNYlFEbU1DRjU5czg3V0Z4U0dwcXU3ZXhYTVR3eGVXajlkLTVPWnNFSWh3cEJjWW90Q1hLekNLS0F0Z0U2Y0VGUW5kOVdCdnJUQy1kTGNlRnc5QThUT2xKbzQ?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - edaily.co.kr |
| kifrs | econovill.com | “내년 회계기준, 어떻게 달라지나”…금감원, 내달 K-IFRS 설명회 - ER 이코노믹리뷰 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5yYlRNMEZRampHZjFkSHBMd0dybVlsY0d6SFV6TlFSSmtTTFl2OV9kSWk1NVZsejFmT250RC1hOWNIY2N2dVdodDRVV01RRnlXZHdDNG50QVRwRDd5c0g4UFdDSWNIT2dFQ3J2Zg?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1OV0dfRDczcDMwdGljSGJHd0JmRWp6d1U3SzZfMHhaTGM1c1IxV0phY0JES0J2THVlVGpoSUU0REotUW41RTBnS1phOEdOT0U5Z1pPbGxENHFuY1dncWtNYtIBeEFVX3lxTE9OZE1oLUU0R1RQcjEzdWxfNXFzQlh0SlU5czdEMHJqOFVWZUhIcWtvRXM4QjhETEVvbXVzNEZyT0VINXh6TkRDd29zWlhxUElCSEM2cUJRMF9lLXBmSGkwdWZ6TzBWcVd0LWpSSGxpeTByaW9sOUt1Tw?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | econovill.com | "내년 회계기준, 어떻게 달라지나"…금감원, 내달 K-IFRS 설명회 | https://www.econovill.com/news/articleView.html?idxno=758832 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 | https://www.newsis.com/view/NISX20261128_0003887122 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | pointdaily.co.kr | 새 'K-IFRS' 도입 대비…금감원, 내달 제·개정 설명회 연다 | https://www.pointdaily.co.kr/news/articleView.html?idxno=327957 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | asiatime.co.kr | 금감원, 내달 회계기준 개정 설명회…실무 대응 지원 | https://www.asiatime.co.kr/article/20261127500383 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | news1.kr | 금감원, 내달 K-IFRS 개정 설명회…기업 회계 실무자 등 대상 | https://www.news1.kr/finance/financial-policy/6369594 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | news1.kr | 금감원, 내달 K-IFRS 개정 설명회…기업 회계 실무자 등 대상 - 뉴스1 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBxU3lva0d3WDJRcHlZSXlHNXlWSlZjY3hxRGZaZ0ltUVEtWm5IUjZZbi03X0JwOHk4V2NoX1U4TmVNX1ctUFNRTE5uc1B6RjBOVHl3MGNGTkdXN080Nl9oeEExUQ?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | etoday.co.kr | 금감원, 내년 새 국제회계기준 시행 앞두고 기업·감사인 설명회 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE0tenNoWWpQV1pCTkEzR09lU1MtdUlkcFR0Q21xVndvOW9lNV9mWklja3pBd0liVEFDNzc0Mkczc3VWQm5rMV9xeUw2WTBGVnpfV0lDSQ?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | etnews.com | 금감원, 2027년 새 회계기준 시행 앞두고 설명회 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE9qQUZNQldEb2hZX2RCblF2QUxCSlRuRC12Z0JRNTV5V1JkMTRaaWdSQnVNcEctZkp0RktKcS1ZcHlqSXFZSG9LR2dfcXJZZw?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | 이데일리 | 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5ld2NBM0dGUjlxX25jVjFiQmV3cVdPQ0FLYzFUQU8yX2lqUEItQ0JJZ0hEdVBVai1rNmlrZXc5b2stUHhoYWdkdDZpQTAyTWdBM3ZnQUNYX3ZMMjI0cXNKUjBRcjN0UjJXYWNkYkdvSzNOT2c?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | yna.co.kr | 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9HdzNlalNOQ0Z1V1Bvc3htT0dPUTdRUG9xQWtTZmx4Ty1YdGRVNHEwZHM1RmZnMDNNYy1ta3k4Rkp4c1c5ak5abFRaemlkMVJxSndadFVYbXBWV2PSAWBBVV95cUxNMmJYczY2eWxWNlcybDIyMGlQbFJleWNWRUZJMi1Sb0V5d2EyTzlWcm5mbER2WXdzOGpRQ0JHREtubElCVl9PV3ZtN1I0N0JYTmpfY19YYjhPZkQxelRwM0o?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | insnews.co.kr | 금감원, 내년 새 회계기준 시행… 기업 준비상황 점검 당부 - 한국보험신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5PTnlLYzlLQklteE1MaW50MjZwRV9RQkRtZDAyal9rdVpCc1pvNXk0M2tCS2hLOVpFa18tVDFmd0VQTDh6bmVBZGR3dkdIU1VFR0ZrWWFrOFpRRkZ1a0Z1eUxsNG9UOG5ncjZF0gFvQVVfeXFMT3dydTBxd2xRSzI3ekVzdF9GVEdtakV1TURuT0VTOEFSbkloTURQV0UzX0F2NWk2MVFqYVBFaDdZN0M2V2xTOGhwR3N1RTB6QnNWUlhNLU9RNkVEbUpmZk12cXlUb3NXUmJJc2dWcFFn?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | datatooza.com | 메이슨 솔루션스, 과거 재무제표 신뢰 불가 선언…공급업체 등 특수관계자 거래 미공시로 재작성 - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTE0wMWVZM2djN1U3WWhlN19wQ2dzWTNVaVU5SUZzblJGMXBVSjJLNHBJSkE1VWZfM0J0Z1ZUMzJoei1FYmY4bE9VTUNZNkdmUzE0NE9MXzJVTThkLUgxTVp5MmtveWlmSFFfal9tTVREN0docXc?oc=5 | → 대표: Maison Solutions, 특수관계자 거래 공시 누락으로 과거 재무제표 재작성 - Investing.com 한국어 |
| kifrs | mediapen.com | 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 | https://www.mediapen.com/news/view/1141837 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | viva100.com | 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 | https://www.viva100.com/article/20261202500859 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | etoday.co.kr | 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공... | https://www.etoday.co.kr/news/view/2655696 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | yna.co.kr | 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBtMWMxOHl0eVNxNlgtS3FWQlpfZDJlRTJ1M1FZR3Q3bmlOQlRqVW5ILTNtcWw4TWVwYnFsUEtfbGdQbTdRZDBGYkZmMnlRMktpbjRKLWV6eG9IOWvSAWBBVV95cUxNUUVMZ2g4Z0Q1RHJqX09zSGt6RTkwVUMxa1dPYndMdmp3RGpMc2xheUtDdTRoY2lBRzdYVkNQOWpJckxHLXNHSmdLNVhPUGxyQ1ZqUVBiX3laU25lYUljQUM?oc=5 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | g-enews.com | “상장 유지하려 매출 뻥튀기”…금감원, 회계심사·감리 지적사례 11건 적발 - 글로벌이코노믹 | https://news.google.com/rss/articles/CBMihwFBVV95cUxNZ0JiZW9mTnJyNWZLQWpTT0pDcjY1dTdCOTFFb2daQWRtbGloWVNjZjNibU9sazk5OWpTUmc2Z29WNzBYQVN4UWtYZ3lZLXRvTE42MDdoUl9XT0RtUTlaQWUtTHhHcU1vMWN0NzhvY3JpV1R1RnBkc3NLQmlZYWk2YVJrUmhqRXc?oc=5 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | g-enews.com | “상장 유지하려 매출 뻥튀기”…금감원, 회계심사·감리 지적사례 11건... | https://www.g-enews.com/view.php?ud=20261202151400494923c501012_1 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | news1.kr | 관리종목 피하려 매출 뻥튀기…회계심사·감리 지적사례 공개 | https://www.news1.kr/finance/financial-policy/6373458 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | srtimes.kr | 금감원, 상반기 회계심사·감리 지적사례 11건 공개 | http://www.srtimes.kr/news/articleView.html?idxno=219278 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | dt.co.kr | 관리종목 피하려 매출 부풀리기…상반기 회계·감리 지적 사례 공개 | https://www.dt.co.kr/article/12098433?ref=naver | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | yna.co.kr | 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 | https://www.yna.co.kr/view/AKR20261202067000002?input=1195m | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | pointe.co.kr | "연결서 손상처리하고 별도선 누락"…금감원, 2026년 상반기 회계감리 ... | https://www.pointe.co.kr/news/articleView.html?idxno=88755 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | view.asiae.co.kr | "매출 부풀리고 재고 수량 조작" 금감원, 회계감리 위반 사례 11건 공개 | https://view.asiae.co.kr/article/2026120209124294393 | → 대표: 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공개 - 이투데이 |
| kifrs | news1.kr | 회계기준원, 김재호 회계기준위원회 상임위원 선임 - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9jNF96eUhmdy1yQzZuUmJkd3E5anQxVmQ0YW1LVFlWbVE5aHdfeDdLYml5M3RfaFhvbEhHZWRpM09ySlZvcFhRMHEwazdVSmNFSmdlRTR1MEFBclZER2E4?oc=5 | → 대표: 회계기준원, 회계기준위원회 상임위원에 김재호 회계기준실장 선임 - 조세플러스 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 | https://www.tfmedia.co.kr/news/article.html?no=208000 | → 대표: 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 |
| kifrs | kr.investing.com | 미국, Nvidia 범죄 아닌 사업 관계 조사…재무제표 재작성 위험도 - Investing.com 한국어 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1yZkY3Y3EzRm9xQnJUdEd4OHNrbXZrNXVkSWFKMTFIQXRCYzdzSXdTNkZhRk1JSkFKX2ZSem1MbXdFcDV1czRnQldPVFN1MkhyeGdLTzBsTzFSS2kyeWktbmJkSW14SzdxT3c?oc=5 | → 대표: 엔비디아 덮친 회계 리스크…메가스피드 거래에 재무제표 재작성 가능성까지 - 뉴스핌 |
| esg | ESG경제 | ESG 공시 유예, 준비하라는 것이지 쉬라는 게 아니다 | https://www.esgeconomy.com/news/articleView.html?idxno=17748 | → 대표: ESG 공시 유예, 준비하라는 것이지 쉬라는 게 아니다 - ESG경제 |
| esg | 임팩트온 | ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관... | https://www.impacton.net/news/articleView.html?idxno=31028 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | ESG경제 | 자본시장법 개정안, 지속가능성 공시 담당이사 서명 명문화…제도적 면... | https://www.esgeconomy.com/news/articleView.html?idxno=17726 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | ESG경제 | ESG 공시법 국회 소위 통과…당초 발의안과 달라진 점은 | https://www.esgeconomy.com/news/articleView.html?idxno=17697 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | 이데일리 | [단독] ESG 공시 의무화법 소위 통과…6년 연속 인증기관 이용 땐 금융위... | https://www.edaily.co.kr/News/Read?newsId=02945446645676552&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | eroun.net | ESG 공시 의무화법 정무위 1소위 통과… 2028년 자산 10조원 이상부터 단계 적용 - 이로운넷 | https://news.google.com/rss/articles/CBMiZkFVX3lxTFBLUm5yOGk1YVFZVF9VaVFhd2ZIRDlQTTFTa1J3OVJQSk0zNjU2VGRZWjQtaS1UZjFEUDlSQWFOalJjMVJ4ZGt5Z0ZiVTRWSXN1UXNfQU8wTnBQN1lNUFo3RGFXcnpyQQ?oc=5 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | hansbiz.co.kr | ESG 공시 의무화법 소위 통과…환경투자 위축 우려도 | http://www.hansbiz.co.kr/news/articleView.html?idxno=892214 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | eroun.net | ESG 공시 의무화법 정무위 1소위 통과… 2028년 자산 10조원 이상부터 단... | https://www.eroun.net/news/articleView.html?idxno=98173 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | etoday.co.kr | 지속가능성 공시법 소위 통과…인증·스코프3 기업 부담 줄였다 [종합] | https://www.etoday.co.kr/news/view/2658312 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | segyebiz.com | ESG 공시 의무화법, 정무위 소위 통과…2028년 10조 이상부터 | http://www.segyebiz.com/newsView/20261208514038?OutUrl=naver | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | etoday.co.kr | 지속가능성 공시 의무화법 정무위 소위 통과…2028년 자산 10조 코스피사... | https://www.etoday.co.kr/news/view/2658266 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | greened.kr | ESG 공시법 정무위 소위 넘었지만…KB금융·삼성생명 '대출·투자 탄소'... | https://www.greened.kr/news/articleView.html?idxno=356955 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | etoday.co.kr | [ESGX 이슈 5] 지속가능성 공시법, 국회 정무위 법안소위 통과 | https://www.etoday.co.kr/news/view/2658767 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | etoday.co.kr | 국회 정무위, ESG 공시법 소위 통과…해킹 과징금 계속심사·금소법 논의... | https://www.etoday.co.kr/news/view/2658433 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | electimes.com | ESG 공시 의무화 국회 첫 관문 통과…과도한 기업 부담 낮춘다 - 전기신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1XeUxIOV9mWlJ0SzRSbU52T3k3TFBxZ1doWEhwalAzVkZtZzNoSXpvV0lweHJIdzUweXNYOEF4SE9xTXd5YXhqd0lmNkZZOEdJcU1QMzRpd3NlZ0JLM0tOdkREMExFdy1kZ195U9IBcEFVX3lxTE9rZzBZNnY3MVZjMzA0d0ZLdEhacHQ3TXhkZjk3UVlzR1ZiWUU3MUREWDdXQ1E5VHZrRHVET0tkZE9nc3ZFalhUUG9FdWVHZmNWRmxHOTQxT3JQaFF3X3oyNWNDUVo2dWFZQjZYSExBanc?oc=5 | → 대표: ESG 공시 의무화 첫 관문 통과…민주당, 주총 개혁도 속도 |
| esg | 한국경제 | ESG 공시 의무화법, 8일 국회 소위 처리 가능성 [ESG 뉴스 5] | https://magazine.hankyung.com/business/article/202612073292b | → 대표: ESG 공시 의무화법 국회 첫 문턱 넘어…인증기관 등록제 도입 |
| esg | sdgnews.net | ESG 공시 의무화법 국회 첫 문턱 넘어…2028년 자산 10조 원 이상 상장사부터 적용 - SDG뉴스 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE1ldDZpeV96aVV1RGtwTVp1RTNUVnNpZnRrRS1UdTBKMkFVTkFHZUVhdmVURHBHelB5WUhCSkE4dERlSDVXUUJ5TXdRcGlPaXNUT3AtVU9rT1ZUSG0za0twZDNDaVZEdVnSAWtBVV95cUxQT1lpeFFtWVc1TGxvUnJ0Z19xYnFSRkduRDZkOFpvdXdac21DUmVYY2U4NFp4YTJkR2JXZThLWkM0WjRpaGN5RHNNWVI1VWZtVXJkZFNXdldJNVdvVHNnZThmUnJlV3hiMTBpRQ?oc=5 | → 대표: ESG 공시 의무화법 국회 첫 문턱 넘어…인증기관 등록제 도입 |
| esg | 이데일리 | ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5RU3E5Sy1HWThETU15X0xDOC1lRWxRekFqTkNkcTZCaWdSVUhOcFl3Q0IyN25TREtMVGxQNWUwZ0haU0lOWG9fVmF4TG9YWUZmbC1udmtibzNVU05KNVZmMlpnT1lISEtwOS1ocXE5dmNiVVU?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | m.viva100.com | 1년 남은 ‘ESG 공시’ 의무화⋯ “법적 리스크 점검 서둘러야” - 브릿지경제 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE1jVEV4V0s5SUtFQVhFUUZsM0hnWXlFSnhDVmNkVjJjQlZReGJ5QV9ULWVYcTE3N0dpc0FfR3ViSzU0RXdiREMzZmlKdHpySEJ2Z3RpUzg5MA?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | hankookilbo.com | 2028년 ESG 공시 의무화… 기업들 탄소 관리·법적 리스크 대비해야 - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE0wLXdUWE9raFJpckwtOEVyTGpQenBUNXZDWW16UzdCTmJXeEZJemZZZmgtSF9mdkd0YWx4VVliNXRWeXg0NXEwYzFJSE5ZbFFlc05XaXl0X040ckdIVGdOSVJpU3d3eVdiX3dfem9B0gFzQVVfeXFMT2gwblVWcWk3dXVRN1lDY2w1Qy0wZFcxd0F6UUxFclhsYkJzTW11eDlxNjZ3TF9xWnNQSlZFeHZFWmptRlQ0bnFvcFhzMnNETG4taEtWVkFaZGVWSEVkMmxhVF81U19pV29uWFZYWExpM3BtZw?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | dailian.co.kr | ESG 공시 의무화 1년 앞…기업들 "탄소 데이터·법적 리스크 지금 대비해... | https://www.dailian.co.kr/news/view/1721438/?sc=Naver | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | g-enews.com | 1년 남은 ESG 공시 의무화…"데이터 체계·법적 리스크 점검 서둘러야" | https://www.g-enews.com/view.php?ud=20261130083639310427fa31d75c_1 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | worktoday.co.kr | ESG 공시 의무화 1년 앞두고 기업 대응 본격화 … "탄소 데이터·법적 리... | http://www.worktoday.co.kr/news/articleView.html?idxno=92902 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | efnews.co.kr | 2028년 ESG 법정공시 의무화 ... "탄소 데이터·법적 리스크 대비, 지금이 골든타임" - 파이낸셜신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTFB1YkttX1ZxZzM3VUJmRGZXYjRBUXB1S1B2WkVDNTB4TElrX0NtSzdQR1BvTGRVNl9JbnJmdWZVMEk2RTV0cS1KN19yTDJoSWZ3M1FfN2tpSXhXMDAyc2hodmZMdXNFQldOVE9Z?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | m-i.kr | ESG 공시 의무화·탄소 규제 대응…대·중소기업 공급망 상생 해법 모색 - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5MZUlrWUhhZjZmenNFXy16Nko2cFJmc0J6WW9fOWlNM2t5V0xfWUM2NmZ6ZG9NOF9sWTFyY2Q0VEhLSVR2eWpRcWNzY3dVX2Q4dTNqMlYtSlgxeHg4aFIzV3hPTXY?oc=5 | → 대표: 정일택 금호타이어 사장 "ESG 공시 의무화 선제 대응…데이터 관리 고도화" - 파이낸셜뉴스 |
| esg | edata.ekn.kr | ESG 공시 의무화 코앞으로…기업별 데이터 관리 ‘제각각’ - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE4tMXlWRVBfMUpGeEtzWDZ3RjNjV2VRd2lyRThnVzRtcFlFNW92blhGZFNMSXN1Mk1icDZLVzlQWmIyblBJNDVCa0dkalVlMFQzblo5UF9NelBIZ0VwcEE?oc=5 | → 대표: 정일택 금호타이어 사장 "ESG 공시 의무화 선제 대응…데이터 관리 고도화" - 파이낸셜뉴스 |
| esg | ekn.kr | ESG 공시 의무화법 여야 접점 찾아…연내 처리 가능성↑[김연지의 ESG 오... | https://www.ekn.kr/web/view.php?key=20261207024159729 | → 대표: ESG 공시 의무화법 여야 접점 찾아…연내 처리 가능성↑[김연지의 ESG 오답노트] - 기후에너지데이터뱅크 |
| esg | ppss.kr | 국회, 금융사 해킹 과징금 '최대 매출 3%' 추진…ESG 공시·디지털자산법... | https://www.ppss.kr/news/articleView.html?idxno=325097 | → 대표: 금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화 |
| esg | econovill.com | 국회 금융입법 속도…해킹 과징금·ESG 공시·디지털자산법 처리 '주목' | https://www.econovill.com/news/articleView.html?idxno=759734 | → 대표: 금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화 |
| esg | hansbiz.co.kr | 삼성화재, 글로벌 수준 지속가능경영 리더십 입증 | http://www.hansbiz.co.kr/news/articleView.html?idxno=891661 | → 대표: 삼성화재, 기후변화 대응평가 최고등급…지속가능경영 리더십 입증 |
| esg | econonews.co.kr | 대한상의, 2028년 ESG 공시 의무화 앞두고 기업 대응방안 모색 - 이코노뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1oa0dFSXdCZmRFSE1ndjY2S0tNR3FqUFdPakZ6QUM5QnV2SmtWWXFfR2t3RXl1ZEtyRUJELWFuMXZvVDJfV0RueXNrVVl6OFFEZUxwVllFT09hMnpyekFEWThkeHVOd3dNc1Z2SHVtaw?oc=5 | → 대표: 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 |
| tax | fntoday.co.kr | 최은석 의원, 지방대 산학협력 비용 최대 15% 세액공제 추진…지역인재... | https://www.fntoday.co.kr/news/articleView.html?idxno=406988 | → 대표: 최은석 의원 "기업 지방대 산학협력비용 최대 15% 세액공제" |
| tax | imaeil.com | 최은석 의원, 기업 투자로 지방대 살린다…최대 15% 세액공제 추진 | https://www.imaeil.com/page/view/2026121414531307618 | → 대표: 최은석 의원 "기업 지방대 산학협력비용 최대 15% 세액공제" |
| tax | breaknews.com | 최은석 의원, 지방대 산학협력 기업에 최대 15% 세액공제 법안 발의 | http://www.breaknews.com/1259672 | → 대표: 최은석 의원 "기업 지방대 산학협력비용 최대 15% 세액공제" |
| tax | inews24.com | 최은석 의원, 지방대학 투자 기업에 최대 15% 세액공제 추진…지역인재... | http://www.inews24.com/view/2036909 | → 대표: 최은석 의원 "기업 지방대 산학협력비용 최대 15% 세액공제" |
| tax | sejungilbo.com | 최은석, 지역대학 산학협력·인재 양성 비용 최대 15% 세액공제 추진 | https://www.sejungilbo.com/news/articleView.html?idxno=61557 | → 대표: 최은석 의원 "기업 지방대 산학협력비용 최대 15% 세액공제" |
| tax | financialreview.co.kr | 최은석 의원, 지방대학 산학협력 기업에 최대 15% 세액공제 추진 | http://www.financialreview.co.kr/news/articleView.html?idxno=47101 | → 대표: 최은석 의원 "기업 지방대 산학협력비용 최대 15% 세액공제" |
| tax | 매일경제 | "전입신고 늦어도 실거주땐 취득세 감면" | https://www.mk.co.kr/article/12214810 | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | news1.kr | 조세심판원 "첫 집 전입신고 111일 만에 마쳤어도 취득세 감면 인정" | https://www.news1.kr/politics/president/6360765 | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | biz.sbs.co.kr | 조세심판원 "전입신고 늦어도 실거주 땐 취득세 감면 유효" | https://biz.sbs.co.kr/article_hub/20000347776?division=NAVER | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | yonhapnewstv.co.kr | 조세심판원 "전입신고 늦어도 실거주 땐 취득세 감면" | http://www.yonhapnewstv.co.kr/news/AKR20261120103447oGO | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | yna.co.kr | 조세심판원 "전입신고 지연돼도 실거주 확인시 취득세 감면" | https://www.yna.co.kr/view/AKR20261119156700001?input=1195m | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | taxwatch.co.kr | 111일 만에 전입신고…취득세 감면 인정된 이유 | https://www.taxwatch.co.kr/article/tax/2026/11/19/0002/naver | → 대표: 111일 만에 전입신고…실거주 확인 땐 취득세 감면 |
| tax | ktv.go.kr | 2028년부터 중고폰 매입세액공제 특례···가격인하 유도 | https://www.ktv.go.kr/content/view?content_id=765261 | → 대표: 중고폰값 낮아질까…2028년부터 중고폰 매입가 약 3% 세액공제 |
| tax | m-i.kr | 중고폰 매입 세금 부담 줄어든다…2028년부터 매입세액 공제 | https://www.m-i.kr/news/articleView.html?idxno=2028626 | → 대표: 중고폰값 낮아질까…2028년부터 중고폰 매입가 약 3% 세액공제 |
| tax | dailian.co.kr | 중고폰 매입세 부담 낮춘다…2028년부터 부가세 공제 | https://www.dailian.co.kr/news/view/1724046/?sc=Naver | → 대표: 중고폰값 낮아질까…2028년부터 중고폰 매입가 약 3% 세액공제 |
| tax | hansbiz.co.kr | 2028년부터 중고폰 사면 부가세 할인?…'안심거래' 사업자 특례 통과 | http://www.hansbiz.co.kr/news/articleView.html?idxno=891344 | → 대표: 중고폰값 낮아질까…2028년부터 중고폰 매입가 약 3% 세액공제 |
| tax | viva100.com | 2028년부터 중고폰도 매입세액 공제 받는다 | https://www.viva100.com/article/20261208500577 | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | koit.co.kr | 중고단말에 매입세액 공제 적용, 구입비 부담 완화 | https://www.koit.co.kr/news/articleView.html?idxno=210313 | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | news1.kr | 중고폰 매입세액 공제 길 열렸다…단말기 구입비 부담 완화 기대 | https://www.news1.kr/it-science/mobile/6379402 | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | etnews.com | 중고폰 매입세액 공제 2028년 도입…판매가 인하 기대 | https://www.etnews.com/20261208000145 | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | yna.co.kr | 내후년부터 중고단말 매입세액 공제…안심거래 세 부담 완화 | https://www.yna.co.kr/view/AKR20261207132300017?input=1195m | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | digitaltoday.co.kr | 정부, 중고폰 유통 활성화 나선다…부가세 공제 특례 도입 | https://www.digitaltoday.co.kr/news/articleView.html?idxno=721086 | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | econovill.com | 한국 재산세 비중 OECD 3년 연속 1위…보유세는 12위 | https://www.econovill.com/news/articleView.html?idxno=760613 | → 대표: 韓 재산세수 비중 OECD 1위 지속…국민부담률은 26.2%로 하위권 |
| tax | etoday.co.kr | 한국 부동산 보유세 비중 OECD 12위⋯취득세 부담은 여전 | https://www.etoday.co.kr/news/view/2660089 | → 대표: 韓 재산세수 비중 OECD 1위 지속…국민부담률은 26.2%로 하위권 |
| tax | yna.co.kr | 국회의장 만난 정의선 "세액공제 도입, 국회·정부 지원에 감사"(종합) | https://www.yna.co.kr/view/AKR20261208112151001?input=1195m | → 대표: 정의선 회장 "세액공제 도입, 국회·정부 지원에 감사" |
| tax | pointe.co.kr | 부산시, 지목변경 취득세 숨은 세원 찾아 400억 세수 효과 | https://www.pointe.co.kr/news/articleView.html?idxno=88951 | → 대표: 부산시, 취득세 과세기법 개발… 400억 원 숨은 세원 발굴 |
| tax | yitoday.com | 용인특례시, 중부권광역급행철도 사업 ‘청신호’…부가세 영세율 적용 받도록 세법개정 - 경기시사투데이 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1YNlNrbTBJX3VYX01PVTllQUhQazJwVG03NFZ6NlZDd0NoeU5lYTBkRnA5TlNCajJvSnlkaVBaLTNPbjczVFZtSXpQVk1YaVZXZlRPQjJCbDhHZzVGZmgyeXZxdlhRWlNsdUE?oc=5 | → 대표: 용인 JTX, 부가세 영세율 적용 길 열려…세법개정안 국회 상임위 통과 - 저널25방송 |
| tax | news.ifm.kr | 추미애 지사 '지방세제 개편안' 국회로…지방소비세율 25.3%→40.3% - 경인방송 뉴스 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE0yTlpFX243TktMVXNrRWxyUGF4ZjVRNUMzQ1J6Vm5JTFhYM3BLR04zNjFGWkVMeXp5SG9JTE90WHZnajloQkRXNjB6dl82eC1tWURISjV5d3BjYXM2c1FWNVdON0vSAWhBVV95cUxNNWdtNnZSYW0wN0hDR2QzUFRuNFVVOE1WeFBlTXZnSDNjRVRKa2ZaWW5pNHZkbnNkLXZ1b3B6UXRNc0N6NGJWTWpPYXR6RFFXdTllcUNYVFVPMWlJeVhoZmxRT1FXenhNZg?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| tax | gnews.gg.go.kr | 추미애 지사 제안한 지방세제 구조 개편안 국회 입법 절차 돌입 - 경기도뉴스포털 | https://news.google.com/rss/articles/CBMihAFBVV95cUxOYUk2MWJmeG9ubWViMkozZlV6X3ZmTi1uRkdrb2JwN1JlQ0VEQVlhaHNjejdEanpPNVNjLWg1SjFmeV9vNko3TlI2eTB4Uk1zUDZkZVB3R1Bfdld6SUR2UW9obWltc3Y0cm1lb3JJRGc5Z1Fpck5RSllkNFhRdFZFZnRQV0U?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| tax | bukbuissue.com | 지방소비세율 25.3%→40.3% 인상 등 지방세제 구조개편 입법절차 돌입 - 경기북부이슈 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE5aN1FqVDg1Q0dJeE1XRUlSYjEzV0YxeWhPcVlOZl92VGxnN0lRSzAwZmRaelVUYzdEUXpxZkFhVTFKYVktWlE?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| tax | newspim.com | 추미애 지사 제안 '지방세제 개편 3대 과제' 국회 입법 본격화 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFBWdVA4T0p0YVN4LUdhWTZfUnZTdjhhM2FRV0o1ZVROaXU2cUJRTVRZRG9jMEtkVEh1YW8wZzdycWJFVTYtVWc0S2FpXzQxMjN6N1RfYTFKZS1LMHhi?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| tax | yna.co.kr | 추미애 제안 '지방세 3대 과제', 국회 입법 착수 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE5RbENMMG1vdm8wdDdZbDE5Q1ZfbWtDNzd5UTRTU2pMc2IzYVpoOE9fejJzamlfcUw5eHdjd1VCRmJlS0Fmc3M4bHJ0bGpvNF9GZHY0VTJwU0VjME3SAWBBVV95cUxOWTdJRzBnckZva3pINjQwNXdCZ3RNTVFjNGdSOFFXekw5X3Q0YVl1eENBbUwxaUNkT29sbERHQXpRYThhVGk4aWFpNTNMZUZSV0xZUjNnVGYzOGw3UzU2a3A?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| tax | m-economynews.com | 추미애 지사 제안 ‘지방세제 개편’ 국회 입법화 시동…6개 법안 발의 - M이코노미뉴스 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE90OTdoM0YzVGJBcXR0YkVaTjdjMUpLVXVkS2NGV1lKZ0tTUWF2ZkhYWGhmeEpZeTJMTkpZWDlqZzJsenNKRXFYOU5iSTJaNXNMWHBvZTQ3RWU4NW5uN3lBbDJUa2ViblU?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| icfr | mydailybyte.com | 엔비디아, 내부통제 취약점 공시와 핵심 인재 상실 위험에 3.5% 하락 - 데일리바이트 | https://news.google.com/rss/articles/CBMikwFBVV95cUxNYldQSlFrNURGd3R2S0w3aFhYa2c4VFl0TjBxdzF2RmJSM1BhSDNiNkc1UWpIbkZjZENUQWN2WVF2elRjZU5jUFVNeXIwaFBoVDRwcVhiMUdzNDE1YjJTV2tFNkJDTTFjTjlmOGxFNWhyTmVhWWFPeDkyclVqck1Kc3ZVYVlvX0ZnYnpfQk9VWWxWQ00?oc=5 | → 대표: 엔비디아, 내부통제 취약점 공시 후 3.5% 하락…128달러대 - 블루밍비트 |
| icfr | tokenpost.kr | 엔비디아, 지연 10-Q 제출…내부통제 취약점 명시 - 토큰포스트 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE9yZFpDWTgyckU3MnJ2Z2xwMlc3VG5kWkRjcDJqX1IzeGdFNGxYbG4wdGw1akoyVjRQWTBsTU5LOW1VNnlLaUk4Sm1sSlNWbDA2YW1hWjhB0gFbQVVfeXFMTjYwaU1NaXo0ZTgwbTlQSnBHR2xFZEJqemMzQTJOek45bi0xaDZkR0xORHE0dHh2OGxsNGM3aW5xN1NpNUVObmpYWnNlZ1Fwb195VWM4bWpmcU5XUQ?oc=5 | → 대표: 엔비디아 10-Q 제출, 숫자는 그대로인데 조사 기관은 셋… 내부통제 취약점이 투자자에게 뜻하는 것 - 네이버 프리미엄콘텐츠 |
| icfr | blockmedia.co.kr | “젠슨 황 논란에 흔들리는 엔비디아”…美 당국 조사에 내부통제 취약점까지 - 블록미디어 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5tQWZ6YUpYYWlOVzRfUG04Z0xMRkRXdXpjOHVRZHhsZmVqbHdlRU1ISnQ0VkpZaENKTkFfTXd6TkNCM0NqdFJBajM4WWpzQmUwcTZkT3hRRFU?oc=5 | → 대표: 엔비디아 10-Q 제출, 숫자는 그대로인데 조사 기관은 셋… 내부통제 취약점이 투자자에게 뜻하는 것 - 네이버 프리미엄콘텐츠 |
| icfr | ceoeconomy.com | 엔비디아, 젠슨 황 조사 속 10-Q 제출 연기…내부통제 취약점 공개 - CEO Economy | https://news.google.com/rss/articles/CBMitAFBVV95cUxPWDJzajE5bk5KSzRaR3V1aWZCNEdTWnFIME16ZTVJU1JHazRpTzRORXc3THRXU1U4eUJ4M1paNUpkZ0FVRy1uaEl6a2tHLThDNVFpbnd3YnlBTzA2dDdYVFF5WFNuMDYxVUhZV3R5eUNlanhieTQzNV9fXzVvaUJMR3EwaV9MNG1hdFBhc2Ruc2p5N082c2xkbE5DVXN6TlZyMVJ5N3VtYnZzNWNZNlQyR2RTeWI?oc=5 | → 대표: 엔비디아 10-Q 제출, 숫자는 그대로인데 조사 기관은 셋… 내부통제 취약점이 투자자에게 뜻하는 것 - 네이버 프리미엄콘텐츠 |
| icfr | news.einfomax.co.kr | 엔비디아, 지연된 분기 보고서 제출…내부통제 미비 인정(상보) - 연합인포맥스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1RQU1FUTh3ZDEtZERyZzFOWGJseERVTk43VEZibUZaV3pPTnVZTUlBOFFhY2tLaEthNURkZWp2M25PaWFrTmhRUHI2UHUyaWdCN05feXM0UkZMdjdrUXFxREtQLVhwLVJhSkViVzZLdmE?oc=5 | → 대표: 엔비디아 10-Q 제출, 숫자는 그대로인데 조사 기관은 셋… 내부통제 취약점이 투자자에게 뜻하는 것 - 네이버 프리미엄콘텐츠 |
| icfr | contents.premium.naver.com | 엔비디아 10-Q 제출 연기, '중대한 내부통제 취약점' 공시… 저는 12월 9일 마감까지 새로 사지 않습니다 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMilAFBVV95cUxOME1laWQzZWc0QlRKMm1yTzItOEdNQWNtaFB1X3ExblEzUDh0eDlXWkNBM21sM2IyMnZMdElocjI0Y1FTcDg4VUJHOXBMTzFyX2haUDFGZVp3UGRadFFSNTR1LUFESTFuajhVa0FGQ254VDNBVklRbGFfTGVLWGNrUVVnc3QyWkVrOWFSREIzVWdJT0hq?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | tokenpost.kr | 엔비디아, 분기 보고서 지연…내부통제 취약점 공개 - 토큰포스트 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9RRUJTd052cTRrcExpZU1BMTRLeFpxYVdZQl9aTU85Y1VlOVo4bzJBbHpCTm4wT05kdkVnSEZLblJ4b1RJX2V6U3NaZUpJYmtfVTlfY19aNE_SAV5BVV95cUxQbWtva2t6cDJwQnlFbjR0WVdid3JjbFhESm95cWpXbDZoUWRZTkxpeXVfRWl3dEVNWVN6UFFEMDBzcXhzcWw0SnNZMjl6X3dfcmJRTEpSRERJSkhGWTBR?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |

## excluded:smb_only (4건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 한국채택국제회계기준과 일반기업회계기준 개정 공표 | https://www.kasb.or.kr/front/board/comm010View.do?seq=2217 |  |
| kifrs | joseplus.com | 한국회계기준원, 한국채택국제회계기준 및 일반기업회계기준 개정 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5IUkF2LVh4RTlPQUVZMlFkOE0zYWRGVXd5ZUJJYVFCSDhvV0Y2cnFPUnZvcHZFb0ZESzg2aFRmVzJBTUY4MUc5RGg1UktTLXV6TkJ4MkVVN0HSAVNBVV95cUxPTGNVUnIyNEVNeVBmR0JscnR0SmlkcFZERFN2cVNhc3VGS3FUNEF3cXZaajNaNVFUVXd5bGVzT3pGSEd2X3pKc3JaWWR5TXAtM0cxWQ?oc=5 |  |
| kifrs | popcornnews.net | 회계기준원, 국제·일반기업회계기준 개정…내년부터 시행 | http://www.popcornnews.net/news/articleView.html?idxno=142495 |  |
| tax | imaeil.com | 부동산 중개수수료 요율표는 상한…부가세 10%, 간이과세 중개업소는 4... | https://www.imaeil.com/page/view/2026101018554473359 |  |

## excluded:standard_setter_governance (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 한국회계기준원 | 2026년 제9회 지속가능성기준위원회(IFRS 재단 정관 개정 공개초안에 대한 검토의견) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1133 |  |

## collect:event_announcement (35건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 2026년 제12회 회계기준위원회(2026년 제11회 회계기준위원회 회의록 등) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1135 |  |
|  | 금융감독원 | 상법 개정 이후 조직개편 공시심사 결과 공개 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250494&menuNo=200218 |  |
|  | 금융감독원 | 제1회 민생금융범죄 피해예방 및 적발 유공자 시상식 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250426&menuNo=200218 |  |
|  | 금융감독원 | 26년 하반기 보험회사 내부통제 워크숍 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250425&menuNo=200218 |  |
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
|  | 재정경제부 | 선진시장 수준의 주식투자 환경 조성 추진 - 제4차 글로벌 핵심 투자자 협의체 개최 - | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080223&menuNo=4010100 |  |
|  | 재정경제부 | 2026 글로벌 인프라 수주지원 협력 컨퍼런스 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080195&menuNo=4010100 |  |
|  | 재정경제부 | 권대영 제1차관, 서비스산업총연합회 창립 14주년 기념행사 축사 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080199&menuNo=4010100 |  |
|  | 금융위원회 | 대전환위 보도참고 > > 자본시장 대전환위원회 국제자문단(IAC) 위원 위촉 관련 정정드립니다. | https://www.fsc.go.kr/no010101/88334?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
| kifrs | 머니투데이 | 상장협, 코스피 회계담당자 워크숍…K-IFRS 1118호 대비 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5xekt1ZklkaEpObnJKV2FodzNpM3llSkhNZGRlLUwtVkVadjRYTklkdUw5dXlJT2hlcmVmbWlrQXNLRWtISmxhTkptNEFta0xwME5TYzJHaXJvS3BJUENQVEZhTXB5TWd40gFuQVVfeXFMTTMwUzJUVEhQd3hReUl6d3otd2wzdVMyUUZLNERKdl9hRHN2SmU0aXZ0N1pyMjhmc05tSlp1UExpVy1HclJJR1BCcG00dTlRLTJ6RXNiSzVEYzFEdWhndXRNWHlxTVVTUVhQWmkzR3c?oc=5 |  |
| kifrs | 파이낸셜뉴스 | "새 회계기준 안착하도록 제도적 뒷받침 필요" [제18회 국제회계포럼] - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1ST0FLRjNmYjNJRHRqZ2R3QS1WeWVKbVNnTHB0OXR1ODY4R1RuOElXZ1oxYW44NmN2b0daS3IyOTd4UFF5N091T3NzX1dEcmtSMTVOVFNqY0l3QQ?oc=5 |  |
| kifrs | 파이낸셜뉴스 | 회계기준 바꿨을 뿐인데… 똑같이 벌어도 영업이익 달라진다 [제18회 국제회계포럼] - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBSSEpaZHdneFhyM3RyUzVXaEduOFRGZkp3c21SNXZycHlMMTUzM2NyOE8wT21TaS1ONHJxUlpScVpVRDREVHJKaGtPUFo4RldhRHBOaFVxWFZZUQ?oc=5 |  |
| tax | sejungilbo.com | ‘한국 세법학 40년’ 돌아본다…한국세법학회, 16일 창립 40주년 기념식 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBvWmZPdElVbGJ2M01fMmdvZlJ6WU41bUQ3ZDdaa0hHR3NxR0VadXE4NE93RndXenhyTjJ3OEpXWllydDhMNFo1a2hmSDVsNTBVd0c3eDFiTzktWGJyVTZuZ2ZoTVEySXNVSkRycw?oc=5 |  |
| esg | todayenergy.kr | 더씨에스알-동성회계법인, 'KSSB 기후공시' 대응 웨비나 성료 | https://www.todayenergy.kr/news/articleView.html?idxno=306836 |  |
| esg | swtvnews.com | 마크스폰, ‘2027 지속가능경영보고서 준비 전략’ 무료 웨비나 개최 | https://www.swtvnews.com/news/newsview.php?ncode=1065594473366003 |  |
| esg | e2news.com | 마크스폰, '2027 지속가능경영보고서 준비 전략' 무료 웨비나 개최 | http://www.e2news.com/news/articleView.html?idxno=336872 |  |
| esg | thepublic.kr | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 강화 | https://www.thepublic.kr/news/articleView.html?idxno=328481 |  |
| esg | news1.kr | "ESG 공시 정교화"…KCC, 지속가능성보고서 12년 연속 수상 | https://www.news1.kr/industry/sb-founded/6366089 |  |
| esg | smartbizn.com | 한샘, ESG 공시 기준 선제 반영···지속가능성보고서상 2년 연속 수상 | https://www.smartbizn.com/news/articleView.html?idxno=160624 |  |
| esg | thefirstmedia.net | 한샘, 지속가능성보고서상 2년 연속 수상…글로벌 ESG 공시 기준 반영 | http://www.thefirstmedia.net/news/articleView.html?idxno=214622 |  |
| esg | thefirstmedia.net | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 고도화 | http://www.thefirstmedia.net/news/articleView.html?idxno=214593 |  |
| esg | the-pr.co.kr | KCC, 지속가능경영 12년 내공…보고서상 연속 수상 | https://www.the-pr.co.kr/news/articleView.html?idxno=63488 |  |
| esg | energydaily.co.kr | 한전KDN 지속가능경영보고서 10주년 특별판, 공공ESG경영대상 대상 수상 | https://www.energydaily.co.kr/news/articleView.html?idxno=206115 |  |

## collect:incident (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 일간NTN | 증선위, 5개사 회계기준 위반 적발…감사인지정·수사기관 통보 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTE8tbERqeFNDSFNMVy1BN3h2MlRfYjBHR0ZHWE9TSVFERy0ySkR2Z2gzQnFzNFM4ODc3T1dXSUdRRDQtV01WbDJfcTNUMzR4d2kxdWhxZ1FlSENyWU9IV0RMSXBSc2pRMVlnQWc?oc=5 |  |
| kifrs | 머니투데이 | 증선위, 코스닥 상장사 피델릭스 '회계기준 위반' 고발 조치 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBzNHNDbVFWaDFDNk1nWXdVWW9hZnBpWV9qMXNTSkxBTEthWHM1RFZFb3UtaFE3M1hvZXR5d2ROdC1WaDRMSVJuZ0d6TEJabTR5VmtJbVB6eVZNbWRfNW5Yc3ZBLVJ4UUJ00gFuQVVfeXFMT21rM0lwdWF2UFFfLU5PN0FQUHFtMzl3OW1aZ2UwRm1BTGwtTHY4WWhFb2d3bC0yczhJM3Vmemd1VjFoWk0xc3VKVUF2RzFyU21vT3ZBbnE4RHQxRjRlQnMwajhTSlVuQW85Yk55RVE?oc=5 |  |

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

## collect:no_category (283건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융감독원 | 보험 상품설명서, 중요한 정보부터 알기 쉽게 안내합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250493&menuNo=200218 |  |
|  | 금융감독원 | 가상자산사업자 변경신고 심사결과 및 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250480&menuNo=200218 |  |
|  | 금융감독원 | 택배, 교통범칙금 사칭 스미싱 증가 소비자경보 발령 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250479&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 금융권 합동 사랑의 온기나눔 활동 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250464&menuNo=200218 |  |
|  | 금융감독원 | 전금업, 온투업 등 중소 금융사가 최근 심화되는 침해위협에 효과적으로 대응토록 보안규율과 지원제도를 획기적으로 개선하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250455&menuNo=200218 |  |
|  | 금융감독원 | 2026년 11월 가계대출 동향(잠정) 및 「가계부채 점검회의」 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250454&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원장, 불법사금융 피해자와 함께 ‘사람 살리는 금융’ 릴레이 캠페인 동참 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250453&menuNo=200218 |  |
|  | 금융감독원 | 2027년 외부감사인 선임시 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250449&menuNo=200218 |  |
|  | 금융감독원 | 26.9월말 기준 보험회사 지급여력비율 현황 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250450&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사, 감리결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250445&menuNo=200218 |  |
|  | 금융감독원 | 상장폐지 등 회피 목적의 부정거래행위에 대한 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250444&menuNo=200218 |  |
|  | 금융감독원 | 사모펀드를 직접 운용하는 증권사의 내부통제를 강화하여 투자자 이익이 우선되도록 하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250422&menuNo=200218 |  |
|  | 금융감독원 | 「투자성 상품 설명 가이드라인」 마련 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250377&menuNo=200218 |  |
|  | 금융감독원 | 보험회사의 경영공시를 개선하여 시장에 대한 충실한 정보제공과 이를 통한 스스로의 위험관리 역량 강화를 유도하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250376&menuNo=200218 |  |
|  | 금융감독원 | 2025사업연도 회계법인 사업보고서 분석 결과 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250372&menuNo=200218 |  |
|  | 금융감독원 | 2027년 1학기 대학 실용금융 강좌 개설지원을 신청하세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250371&menuNo=200218 |  |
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
|  | 재정경제부 | 지식공유로 여는 경제협력의 길... 재정경제부, 학계와 KSP 혁신 논의 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080222&menuNo=4010100 |  |
|  | 재정경제부 | [보도참고]아세안+3 거시경제조사기구(AMRO) 2026 한국 연례협의 결과 발표 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080202&menuNo=4010100 |  |
|  | 재정경제부 | 확대 거시경제금융회의 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080200&menuNo=4010100 |  |
|  | 재정경제부 | KSP 업계 라운드 테이블 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080190&menuNo=4010100 |  |
|  | 재정경제부 | 우리 청년 5명, 글로벌 기후 금융 무대에 진출 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080193&menuNo=4010100 |  |
|  | 재정경제부 | 경제협력개발기구(OECD) 고위급 투자위원회의 참석 및 주요인사 면담 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080176&menuNo=4010100 |  |
|  | 금융위원회 | 가상자산사업자 변경신고 심사결과  및 유의사항 안내 - FIU, 가상자산 보관·관리업자의 교환중개 업무 추가 변경신고 수리 결정 | https://www.fsc.go.kr/no010101/88365?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 금융위원회, ｢정부혁신 국민제안창구｣로 국민의 목소리를 듣습니다. | https://www.fsc.go.kr/no010101/88352?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 대전환위 보도참고 > > 자본시장 대전환위원회 국회와의 소통 본격화 - 자본시장 대전환 방향에 대한 공감대 형성 및 국회와의 소통협업 의지 공유 | https://www.fsc.go.kr/no010101/88348?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 주택공급 통합지원센터 개소‧민간정비현장 밀착지원으로 사업 전 주기 맞춤 지원 | https://www.fsc.go.kr/no010101/88344?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 전금업·온투업 등 중소 금융사가 최근 심화되는 침해위협에 효과적으로 대응토록 보안규율과 지원제도를 획기적으로 개선하겠습니다. | https://www.fsc.go.kr/no010101/88342?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 2026년 11월 가계대출 동향(잠정) 및  ｢가계부채 점검회의｣ 개최 | https://www.fsc.go.kr/no010101/88341?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 국민성장펀드 출범 1주년을 맞아  1년간 성과를 점검하고, 2027년도 운용방향과 3차 주력 프로젝트를 논의하였습니다. | https://www.fsc.go.kr/no010101/88337?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 사업보고서 등에 대한 조사·감리결과 조치 - 제22차 증권선물위원회(’26.12.9.) 조치 의결 | https://www.fsc.go.kr/no010101/88332?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 상장폐지 등 회피 목적의 부정거래행위에 대한 조치 - 제22차 증권선물위원회(12.9.) 의결 | https://www.fsc.go.kr/no010101/88331?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | ｢보험업감독규정｣ 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4197 |  |
|  | 금융위원회 | ｢자본시장 대전환위원회의 설치 및 운영에 관한 규정｣  제정안 행정예고 | https://www.fsc.go.kr/po040301/view?noticeId=4196 |  |
|  | 금융위원회 | 「금융위원회와 그 소속기관 직제 시행규칙」 일부개정령(안) 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4195 |  |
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
|  | 정책브리핑(국세청) | 새해부터 하숙비, 놀이방 이용료도 현금영수증 꼭 챙기세요. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793627&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | 가상자산사업자 변경신고 심사결과  및 유의사항 안내 - FIU, 가상자산 보관·관리업자의 교환중개 업무 추가 변경신고 수리 결정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793546&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |

## collect:noise_keyword (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | viva100.com | [특징주] 전기차 세액공제·신차 기대감에 현대차그룹주 강세 | https://www.viva100.com/article/20261209500294 |  |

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
|  | 한국회계기준원 | [세미나] IASB 위원(Nick Anderson) 초청 투자자 세미나: K-IFRS 제1118호 ‘재무제표 표시와 공시’ | https://www.kasb.or.kr/front/board/calViewA.do?seq=1129 |  |
|  | 한국회계기준원 | [세미나] 회계기준원-환경산업기술원, 지속가능성 공시기준 이행지원 세미나 | https://www.kasb.or.kr/front/board/calViewA.do?seq=1127 |  |
|  | 정책브리핑(외교부) | 주한 동남아시아 국가 외교단 초청 '한-동남아 파트너십의 밤' 행사 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793736&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(통일부) | 제2기 평화경제특구위원회 위원 위촉식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793690&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 이두희 국방부차관, 스페인 국방장관 접견 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793691&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(통일부) | 국립평화통일민주교육원-연천군, 평화·통일·민주교육 활성화를 위한 업무협약 체결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793689&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 재선충병 확산 차단 및 중요 소나무 숲 보호 기반 마련을 위한 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793688&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행안부, 339개 재난관리책임기관 대상 2027년 재난관리평가 계획 설명회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793685&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부, 습설 등으로 인한  겨울철 재해대응 상황점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793683&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 「청년 생애 첫 연금보험료 지원」 "사전신청 10만 명" 돌파! 청년 ？ 부모 관심 뜨거워 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793679&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 최용철 소방청장, "역대 최대 소방재정 확보…국민의 성원에 더 든든한 안전으로 보답" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793682&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 데이터와 클라우드로 여는 인공지능 혁신의 미래「2026 클라우드·데이터 진흥주간」 개막 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793677&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | '달팽이기금'부터 하루 119원씩 모은 기부까지... 제6회 대한민국 착한 기부대상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793681&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 2026 탄소중립·녹색성장 이행성과 공유 컨퍼런스 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793678&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국가기후위기대응위원회) | 2026 탄소중립 녹색성장 이행성과 공유 컨퍼런스 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793674&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | 국민 눈높이 행정 실현...해경청, 정부혁신 전담팀(TF) 본격 운영 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793675&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 한국산업안전보건공단-한국수력원자력(주), 안전문화 확산으로 안전격차 해소 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793673&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 폴리텍대학, '피지컬 인공지능(AI) 센터가 여는 직업교육의 미래' 포럼 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793672&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 소방청, 포스코이앤씨와 함께한「2026년 세이프 하우스(Safe House)」성과보고회 민·관 협업 소방안전 복지사업 성과보고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793676&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 금강홍수통제소 새단장, 미래형 홍수재난 대응체계로 새로운 도약 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793671&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | 식약처장, 'AI 식육 이물검출기' 실증 현장 방문 및 간담회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793670&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 국가무형유산 '자수장' 최유현 보유자 별세 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793664&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 국가무형유산 '유기장' 김수영 보유자 별세 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793662&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 물기 머금은 눈·기습 한파 대비, 시설 온실 안전 관리 철저히 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793668&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 수요자 맞춤형 위성 정보 서비스, 사용자 목소리로 만든다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793666&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 신재생에너지 이용 '냉난방 에너지 절감', '생산성 향상' 꾀한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793660&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, '농작업안전관리자' 확충…촘촘한 안전망 구축한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793658&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 공공보건의료 한 해 돌아보며, 우수 성과 공유 및 발전 방향 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793657&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 신청 없이 바로 돕는 '그냥드림' 1년, 복지 사각지대 1만 명 발굴 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793653&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 법무부 2026년 「사회통합자문위원회」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793652&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(개인정보보호위원회) | 온라인 개인정보 불법유통 대응에 앞장, 6개월간의 대학생 모니터링단 활동 마무리 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793656&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 대한민국, 아시아·태평양 전기통신협의체(APT) 총회 부의장 진출, 아태지역 정보통신 주도력 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793651&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 국민과 함께 만들어 가는 '모두의 AI'(약칭 "모두 아이")가 여러분의 일상에 찾아옵니다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793650&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | 새내기 공무원 적응 도운 선배 공무원 6명 표창 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793655&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(기상청) | 기상청 인사발령(4급 승진) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793654&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고]  의료기기 품목 및 품목별 등급에 관한 규정 개정안 행정예고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793648&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(법무부) | "결국 당신의 이름으로 남습니다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793643&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | "K-농촌여행의 매력을 세계에 알리다"... 글로벌 농촌관광 서포터즈 10기 활동 성료 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793639&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청, 공급질서 교란행위(부정청약) 제1호 '집중 수사과제' 지정, 엄정하게 수사 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793638&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | HD현대중공업 특별감독 등 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793634&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 시험 부정행위부터 허위·조작 후기, 주가조작 등 각종 불공정 행위를 엄단한 경찰관 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793637&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 소프트웨어 중심 자동차(SDV)로의 전환, 국가표준(KS)으로 앞당긴다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793642&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 6개월 만의 최고가격 인하, 국민이 체감할 수 있도록 유통단계 신속 반영·수급안정 총력 당부 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793641&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 훈련 수료 청년의 마지막 취업 빈틈  청년 플레이그라운드에서 끝까지 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793633&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 공장은 AI를, AI는 투자를 만나다… 판교서 기술·제조·VC 묶은 M.AX 컨퍼런스 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793640&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 2026년 11월 고용행정 통계로 본 노동시장 동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793632&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 근로복지공단, 폐전자제품 재활용으로 환경보전과 나눔 실천... 기후에너지환경부 장관상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793631&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 2026년 11월 정보통신산업(ICT) 수출입 동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793636&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 산업부-현대차, 생산세액공제 마중물로 전기차 생태계 경쟁력 강화에 속도 낸다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793635&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | 「나토(NATO) 표준 검색 시스템」 구축... 나토 방산시장 진출 뒷받침 기대 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793630&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | K9자주포로 쌓은 신뢰,  한-핀란드 국방과학기술협력으로 확대 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793629&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | 방위사업청, NATO 표준 사격계산 소프트웨어(S4) 참여 기반 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793628&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 학생이 만드는 안전한 학교, 함께 실천하는 디지털 성폭력 예방 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793626&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 5단계 두뇌한국(BK)21 사업 기본계획 시안 공청회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793625&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 교육부, 하반기 진로체험 인증기관 351개 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793624&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 공중보건의사, 복무 넘어 성장의 기회로, 근무여건 개선 위한 최초 초점집단면접(FGI) 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793619&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | '26년 12월 '대한민국 엔지니어 상' 수상자 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793617&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 인공지능(AI) 시대 필수 경쟁력, 공공데이터 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793647&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 어린이·고령자 보행사고 다발지역,  사고원인 분석하여 개선한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793645&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 2025년 신혼부부통계 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793623&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 낙동강 상류 복류수 실증실험 결과를 대구 시민과 직접 공유한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793622&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | [12.15.화.조간] 심근경색, 뇌졸중 발생 전년대비 감소, 뇌졸중 치명률은 증가 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793618&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | '한-인도 우주협력 본격화' 제1차 우주 공동작업반 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793621&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 마이스터건설㈜, 하도급대금 미지급행위 제재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793616&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 관세청, 2026년 제6회 관세품목분류위원회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793613&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 2026년 11월 정보통신산업(ICT) 수출입 동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793615&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국가보훈부) | 지뢰 폭발로 왼발 잃은 이주은 예비역 대위, 전상군경으로 예우 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793607&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 한국형 통합교통시스템(K-MaaS),민간 여행 플랫폼 연계 "원스톱 여행 시대 연다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793612&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 가덕도신공항, 설계부터 건설 안전·품질 챙긴다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793611&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 해양수산부 내년 선원 최저임금, 월 2,794,250원으로 3.7% 인상한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793610&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 육상에서 바다로 유입되는 해양폐기물을 줄여 깨끗한 바다를 지킨다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793609&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 해양수산부, 한국해양교통안전공단과 서해권역 공영항로 위탁운영 계약 체결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793608&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(개인정보보호위원회) | "민-관이 함께 긴급대응으로 위기 헤쳐 나가자",  개인정보위원장 - 플랫폼 최고경영자(CEO) 만나 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793603&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 지방공항, 지역관광의 새 미래 열다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793599&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 국립고궁박물관, 국립국악원과 5년간의 편종·편경 공동 분석연구 성과 공개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793597&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 지식재산처, 일부심사등록디자인 대상 '디자인 유사판단제도' 시범 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793586&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 4대궁·종묘·조선왕릉, 사상 첫 연간 관람객 2,000만 명 돌파 눈앞 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793595&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "결혼·출산 지원, 다문화가족에도 차별없이 제공돼야"… 국민권익위, 관련 '제도개선' 권고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793591&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 지식재산처, 소비자가 직접 신청하는 「위조상품 확인 서비스」 시행 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793585&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 정읍국유림관리소, 숲가꾸기 사업장 안전점검 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793581&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | '기술유출, 진단부터 구제까지 한 번에' 지식재산처, 지식재산 보호 안내서 3종 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793584&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | (국영문 동시배포) 천 년의 시간과 세계를 품은 우리 종이, '한지'를 만나다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793593&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 의료기기 특허 10년간 48.5%↑, 인공지능 기반 맞춤형 서비스 '대세' | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793583&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(개인정보보호위원회) | 개인정보보호위원회, 인공지능 시대 학생 맞춤형 개인정보 보호 교육 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793582&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 지방공항, 지역관광의 새 미래 열다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793575&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행정안전부, 내년 3월까지 전국 한파쉼터 운영실태 점검 지속한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793590&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 인천·서울 서남권 지역 거점 정부인천지방합동청사 '스마트워크센터' 개소 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793588&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 공정위원장, 경제협력개발기구(OECD)  경쟁위원회 부의장 2년 연속 선출 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793574&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 소나무류 생산확인표, 이제 온라인으로 간편하게 재발급 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793579&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 다양한 우리 산림식물, 재배시설 지원의 폭 넓어진다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793577&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 한국잡월드, 2027년 메카이브 신규 청년 작가 모집 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793572&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 한국산업인력공단, 인공지능 정책확산 행정안전부 장관 표창 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793571&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 노사발전재단, 'AI 윤리 준수기관 확인마크' 획득 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793570&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 양봉 명인의 꿀벌 월동 기술, 국립농업과학원 기술 개발에 반영한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793568&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 2026년 '케이(K)-농업과학기술협의체' 성과공유회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793566&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 고양이 건식사료, 어떤 탄수화물 넣느냐에 따라 단백질 소화율 달라져 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793564&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 2026년 '대한민국 최고농업기술명인' 신규 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793562&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 2027 농식품 장바구니 공식, '덜 담고, 더 잘 먹는다' | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793560&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | ｢반도체특별법｣상 반도체클러스터 지정계획 공고 개시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793573&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, 2026년도 지역특화작목 사업 성과보고회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793558&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 대한민국 혁신기술, 필리핀 결핵 퇴치 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793545&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 잦은 비로 파종·아주심기 늦어져, 다음 농사는 '땅속배수'로 준비 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793556&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, 코피아(KOPIA) 에콰도르 15주년 성과공유회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793554&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 직원이 직접 만든 AI… 조달업무 혁신을 이끈다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793544&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | "모내기 전 잡초 싹!", 농촌진흥청 비선택성 제초제  사용 규정 개선했다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793552&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰, '마약제로를 위한 전면전' 본격 돌입 - 해외 공급원부터 국민 일상 속 유통망까지 특별단속 - | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793543&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 제1차 한일 산업통상정책대화 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793551&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 병원 넘어 가정과 지역사회로, 국립재활원, 「2026 재활로봇 심포지엄」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793542&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, '2026 농업과학기술 성과공유대회' 개최  "오늘의 도전, 내일의 농업으로 이어지다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793539&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 포도 '코코볼' 해외 시장성 확인, 국산 품종으로 수출 다변화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793537&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(병무청) | 병무청, 12월 31일 오후 6시부터 병역의무자 국외여행허가 업무 일시 중단 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793541&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 경찰청, 국민과 함께경찰행정 혁신 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793533&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 중견기업 성장을 이끌 초격차 기술, 산･학･연 집중 토론을 통해 발굴한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793536&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 훼손된 우리 숲을 되살리는 전문인력, '산림복원기술자' 신설 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793520&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(병무청) | 2027년도 병역판정검사 일자 및 장소 본인선택 신청 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793521&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 오늘 밤, 한겨울 밤하늘 수놓을 별똥별 향연  쌍둥이 유성우 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793592&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 국민 아이디어, 과학관 인공지능이 되다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793692&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 국민 아이디어, 과학관 인공지능이 되다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793686&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 아르헨티나·우루과이와 중남미 공공행정 협력의 지평을 넓힌다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793532&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행안부, '안심상속 원스톱서비스'  신청 기한 늘리고, 기준은 명확히 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793530&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | '중남미 AI·디지털정부 민관사절단' 파견 콜롬비아·멕시코와 공공 인공지능(AI) 협력 확대 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793528&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 2027년 마을기업 지정 공모,  지역경제에 활력을 더한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793526&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 지방공기업, 국민체감형 공공서비스와 사회적 책임 강화한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793524&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(외교부) | '중남미 AI·디지털정부 민관사절단' 파견 콜롬비아·멕시코와 공공 인공지능(AI) 협력 확대 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793522&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 꿀벌 먹이식물 활용 폭 넓힌다…밀원나무 15종 추가 지정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793518&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 국립수목원-포천시, 지역명 식물 활용한 식물거버넌스 구축 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793515&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "인공지능(AI) 기반 리더십으로 국민 권익구제와 부패방지 강화한다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793513&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "특이민원, 이제는 전문가가 해소"…  국민권익위, '전문대응관' 75명 채용한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793512&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 감염병 위험 관리, 인공지능으로 더 똑똑하게  가상 모형으로 더 안전하게! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793511&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 대한민국, 유엔관광기구 공식 회의 15년 만에 유치·개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793510&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 인공지능 시대에 달라질 2027년 문화와 경제, 미래 전망한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793509&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 대국민 열린 외교 플랫폼 홍보를 위한  대학생 기자단, 열정적 여정에 마침표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793508&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, AI 활용 의약품 개발 돕는 가이드라인 제정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793507&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(감사원) | 국립대학법인 인천대학교 교수 임용 특혜 의혹에 대한 감사 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793506&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 더 안전한 배달, 더 편리한 택배를 위해 국민과 종사자의 목소리를 듣는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793505&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(재외동포청) | 재외동포 장학생 선후배 한자리에...학업·진로 경험 나눠 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793602&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 아이들이 존중받는 보육환경 조성에 앞장선  근로복지공단 정읍어린이집 모용희 원장, 대통령 표창 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793504&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 위험성평가의 길잡이, 사업장 안내서 배포 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793503&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 선진시장 수준의 주식투자 환경 조성 추진 - 제4차 글로벌 핵심 투자자 협의체 개최 - | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793481&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 전기설비 안전성 강화 및 에너지산업 변화 대응을 위해 기술기준 제·개정 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793479&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 다회용기 지원 성과는 나누고, 지역 우수사례는 전국으로 확산 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793478&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 신규 액화천연가스(LNG) 열병합발전소 선정을 위한 용량시장 본입찰 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793477&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | '27년 개관할 국립도시건축박물관, 서울에서 미리 만난다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793476&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | "어촌지역 특성에 맞게 세밀하게 지원"... 해수부, 2028년 어촌뉴딜3.0 공모 설명회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793475&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 해수부, 2026년 소규모어가·어선원·조건불리지역 수산공익직불금 지급 개시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793474&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 2026년산 두류(콩·팥·녹두) 비축 검사 시작 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793550&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농림분야 안전관리 종합대책 이행률 91.6%… 현장 중심 상시 안전관리 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793549&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부, 「제2회 스마트농업관리사」 자격시험 최종합격자 24명 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793548&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농촌공간정비사업 2027년 신규 지구 선정 농촌마을 14곳, 쾌적한 삶터·쉼터로 재탄생 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793535&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 송미령 장관, 북미 K-푸드 수출 확대· 페루 농업협력 강화를 위한 글로벌 행보 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793534&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국가보훈부) | 보훈부, 정부혁신 국민제안 창구 14일부터 누리집에서 운영 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793472&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 지식공유로 여는 경제협력의 길... 재정경제부, 학계와 KSP 혁신 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793473&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 유네스코, 태릉 공공주택지구 세계유산영향평가(HIA) 결과에 긍정 검토의견 회신 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793470&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 데이터로 읽는 우리 교육 제20호 발간 - 한국의 아동, 건강하게 성장하고 있는가? | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793469&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | 우주항공청·사천시·KAI, '사랑의 김장 나눔'으로 지역사회에 온기 전해 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793601&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | 스마트 해양치안 시대 연다...해경청, 인공지능 전환(AX) 성과공유회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793458&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | 해양경찰청-한국선급 맞손... 현장업무 중심 협력 분야 확대 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793456&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | 해경청, 현장 밀착형 예방활동으로해양 마약범죄 선제 차단 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793455&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 난민 보호를 위한  우리 인도적 지원에 내실을 더하다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793442&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | (참고자료)산업부, AI 해킹부터 AI 안경까지... 기술유출 신종 위협에 민·관 공동 대응 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793441&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(기획예산처) | 사회적 리더들의 미래 이야기, 미래를 그리는 대담 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793438&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | (참고자료)산업부 장관, 한국자원경제학회 '에너지산업대상' 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793440&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | (참고자료)13차 최고가격, 리터당 60원 인하 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793439&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 경기 여주시 산란계 농장 고병원성 조류인플루엔자 확진에 따른 방역 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793516&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 알레르기 유발물질 미표시 양념육 회수 조치 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793436&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 과학적 산림토양 데이터로 취약지 선제 관리 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793435&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 글로벌 보호무역 파고, AEO로 넘었다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793437&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 시민 참여 기후위기 침엽수 보전 성과 한자리에 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793433&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농림축산식품부, 2027년 공동영농 확산지원 사업대상자 공모 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793431&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청장, 겨울철 화목보일러 안전 사용 당부 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793425&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농촌 일손 부족 문제, 현장에서 답을 찾다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793430&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리, 청소년 대상 마약 예방 캠페인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793429&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 강원 산간지역 폭설 피해 선제적 예찰 나서 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793423&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 도전하는 청소년이 흔들림 없이 나아가도록, 마약 예방 캠페인 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793426&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리 주재 청년정책 관계장관회의 겸 청년정책조정위원회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793428&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | (동정) 남재헌 해수부 차관  패류업계 현장의 목소리 듣는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793421&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | (동정) 남재헌 해수부 차관 굴 생산 현장 찾아 생산·출하 동향 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793413&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(경제사회노동위원회) | 12.11.(금) 경사노위 ｢사회적 대화 2.0 자문단｣ 전체 자문회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793416&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [부처합동] 도전하는 청소년이 흔들림 없이 나아가도록, 마약 예방 캠페인 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793414&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 한-메콩 협력의 비전, 함께 구체화하고 현장의 성과로 잇다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793412&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 자원봉사자의 헌신을 예우하고, 현장의 목소리에서 나눔의 가치를 찾다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793418&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 2026년 지역개발사업 우수사례 3건 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793411&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 범정부 국제역량 강화를 선도할  글로벌 정책 리더 42명 배출 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793410&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 중기부·산업부, 현대차그룹과 함께 8.5조원 규모 미래차 전환·협력사 상생협력 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793408&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 인공지능(AI)과 지식재산(IP)의 융합,  지식재산 전략의 새 체계를 열다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793409&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 보건복지 정부혁신 위해 국민이 내는 개선 아이디어 듣는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793406&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 정보생태계 회복탄력성 구축 정보무결성 강화 국제 컨퍼런스 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793404&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 2026년 소비자중심경영(CCM)  지정확인서 수여 및 우수기업 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793402&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 외교부, 2026년 하반기 재외국민보호 현장대응부처 실무협의회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793401&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 제4차 한·호·일 인도-태평양 대화 개최(12.11.) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793400&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 청년과 함께 뛰는 외교부 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793398&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | 우주항공청 과장급 인사(12. 14.자) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793399&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 현장 중심의 소나무재선충병 방제 관리 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793396&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 모든 산림기관이 손잡고 '더 청렴한 산림행정' 실천한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793394&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 기본소득으로 되살아난 농어촌 활력, '농어촌 기본소득 성과 공유' 워크숍 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793392&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, 알뜰폰 업계 정보보호  민관 합동 긴급 점검 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793407&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 「2026 국민 공공외교 공모 사업」 성과발표회 및 시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793391&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 조달청 시설공사 주간('26.12.14.~'26.12.18.)입찰 동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793390&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(원자력안전위원회) | 원안위, 「국가방사능감시센터」 출범 앞두고 현장 의견 청취 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793388&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, '2026년 AI 이삭이·애즈티스(ASTIS) 활용 경진대회' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793386&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-15&endDate=2026-12-15&srchWord=&period= |  |

## collect:out_of_window (204건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융위원회 | 「보험업감독규정」 일부개정고시안 규정변경예고 (게시 2026-09-11) | https://www.fsc.go.kr/po040301/view?noticeId=4171 |  |
|  | 금융위원회 | 「자본시장특별사법경찰 집무규칙」일부개정훈령안 행정예고 (게시 2026-09-04) | https://www.fsc.go.kr/po040301/view?noticeId=4170 |  |
|  | 금융위원회 | 「자본시장조사 업무규정」일부개정고시안 행정예고 (게시 2026-09-04) | https://www.fsc.go.kr/po040301/view?noticeId=4169 |  |
|  | 금융위원회 | 「단기매매차익 반환 및 불공정거래 조사·신고 등에 관한 규정」일부개정고시안 행정예고 (게시 2026-09-04) | https://www.fsc.go.kr/po040301/view?noticeId=4168 |  |
| tax | 국민참여입법센터 | 법인세법 시행령 일부개정령안 입법예고 (예고 시작 2026-08-07) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88012 |  |
| tax | 국민참여입법센터 | 법인세법 일부개정법률안 입법예고 (예고 시작 2026-08-04) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/87940 |  |
| tax | 국민참여입법센터 | 부가가치세법 일부개정법률안 입법예고 (예고 시작 2026-08-04) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/87934 |  |
| tax | 국민참여입법센터 | 소득세법 시행령 일부개정령안 입법예고 (예고 시작 2026-08-07) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88010 |  |
| tax | 국민참여입법센터 | 소득세법 일부개정법률안 입법예고 (예고 시작 2026-08-04) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/87942 |  |
| tax | 국민참여입법센터 | 국제조세조정에 관한 법률 일부개정법률안 입법예고 (예고 시작 2026-08-04) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/87944 |  |
| tax | 국민참여입법센터 | 조세특례제한법 일부개정법률안 입법예고 (예고 시작 2026-08-04) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/87946 |  |
| tax | 국민참여입법센터 | 지방세법 일부개정법률안 재입법예고 (예고 시작 2026-09-09) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88468 |  |
| tax | 국민참여입법센터 | 지방세법 일부개정법률안 입법예고 (예고 시작 2026-08-27) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88260 |  |
| tax | 국민참여입법센터 | 지방세법 시행령 일부개정령안 입법예고 (예고 시작 2026-08-27) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88292 |  |
| tax | 국민참여입법센터 | 지방세특례제한법 일부개정법률안 재입법예고 (예고 시작 2026-09-09) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88466 |  |
| tax | 국민참여입법센터 | 지방세특례제한법 일부개정법률안 입법예고 (예고 시작 2026-08-27) | https://opinion.lawmaking.go.kr/gcom/ogLmPp/88256 |  |
| kifrs | tfmedia.co.kr | 회계기준원 ‘비외감 종속기업 연결면제’…신속 질의회신 요약 10건 공개 - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5hQk9XSWNsdnFLTlVOSzUxQ2oxWWVFS2R4SGdGSXRfVVV1eWtmVDNIU0lMSEl4LUdMa0xFcFh6U0R1Nmg1VVlvNFgxTG5xa1A2ZUloWGN2X2pUbnJfSVJ2dA?oc=5 |  |
| kifrs | news.bizwatch.co.kr | 회계감리 중징계 영풍…내부통제 시스템 허점 논란 - 비즈워치 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5aNFQ0V2JXaVMtOVBoRVNNV2RZNE1GYS1mcE1Gd0J2NDA2YnhGaUV3cFJmZldxRDh3eUdNdkxvRktUNEFkQ1NkMVFCaVpBZG9TenNBYVR0Y09KUkZnS0poeUxQNjhEaXhKVVVSVg?oc=5 |  |
| kifrs | lawtimes.co.kr | 지평, ‘AI회계감리대응센터’ 확대 개편 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE05MDRqekxIcGRMRFZhMmdwVnM0OWZ3R2lMRGhka0NDWU1EblRBMFplYXc2bldHUDJvMnJtaG0tSnFaX2U3ckt1WXY1U2FxNk1zVm1yb0lUb09Mb2o5elV4S3ZNWVRfSUJPdmxvRHhR0gFyQVVfeXFMUFhvWmtXbVVXc2lzOTFnYnp6bGFkWnc3T2kzcC03bFVzam5Sb25NNWZsSmt6Q29WVmUyZ0EtYVY4SC1IVlB5QmtXTVIxR005WDVzdDYwcDhramd6dXRGOGh5eHdZRnVrTTBoYV9FNzBFbnVn?oc=5 |  |
| kifrs | 매일경제 | 한국회계기준원 “지속가능성 공시 이행지원 강화”…2028년 법정공시 논의 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTFAwLTNLemxMVlBZa2kwOTN2RHc3WmR4TTEwM0JHbmN1eXVJdkxJZGFjcl9xQTlEalI4YkVXVHh2QmpuTDZxWXNTZHBiTWJhTTJSdFE?oc=5 |  |
| kifrs | lawtimes.co.kr | 「2026년 재무제표에 대한 중점심사 회계이슈 사전예고」 발표 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBfbVVSbWFCOXVUa0JiekQyWVFwNmx3UWtJa1ViUGRteU1GQWZVM05ld2FKaUg5VkpKZEhMRk5lQ2JHTThUcnhEV0haQVYtMTMxd2tHeWlJYjlNa1Q5dHcyTzIzYzZFVzlIcE40aUtB0gFyQVVfeXFMUHlsUnhFOFZVRUlnSzJaeDVXWWhqaldGNlVTZ2xud25WdEdWVUM0Q3Y1WkZ6MHVZZTVUXzhleE82UU1UbENkam4xQzE4WUZWbmEwU3RrTzRaaHZFbk9mVjRveU1kcFFrb2lXZXBrWnRld1FB?oc=5 |  |
| kifrs | yna.co.kr | 감사 전 재무제표 제출 위반 76건…전년보다 24건↑ - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9lODhfd3R3TUpXOFZneW5tMjJ0OEVEeXBMWExHS1F1MzNOdExVUlNsdTFwYVpFZTRxLXNTZzZoZzRmQnhhYW5ZZlhtUjJJM1M4YXA0ZWNCbU5ubzjSAWBBVV95cUxNUWMwYlBCMlpvS2R1a2dOaVdCYkRqcE04YXNwb0JCSC0xb3NSc05OM194Z2dCcVhiSFU1elMzQklVZHNCc2dtRG1wMk5kSTJmMW1rVWZWdDFQcjZrZFVRTno?oc=5 |  |
| kifrs | PwC | GAAP 2026.06 - PwC | https://news.google.com/rss/articles/CBMiYkFVX3lxTE10WnRURVJhbE95UUxFdUVuVnlWakhCaEhMaXVxczhhdjlnbzJXQ251by1aUEd5NlpHTG9mbkZyMlBGREppZk9xYXNpVDRBc25ZdkhOVFgxQlBidTVIR3J4UzdR?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑥] 두 개의 영업이익 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5FRUxaZW9oYmNpYTBhR3h5d0VOQ0NtQmxKU0NHTTFsc3ltYkhTQURmNmV6TGMwNnBtOE85QjFvT1l5Sk9zRHpUX1lwZUYycTVsY1NYRW9seGpuN0QxaDZqdVZLeGczMk1i?oc=5 |  |
| kifrs | yna.co.kr | 증선위, '회계기준 위반' 금양에 감사인지정·과징금 조치(종합2보) - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE84VG44Qzl6Wm1UcmV6LUVNNWFhXzNSdXlDLXE0bmhrLXBLSWpCQldRYy1uTkxMY1V1WWVmRFdLcmxnZUZGdHRXU3hVTzY1akhNbGFGUXVhM0Z5dWvSAWBBVV95cUxQT0RISWQycmFQX2pXQXZtN3g2Wk9xYm12OURoVXduNk1zUmNmUllsRGV0cG14bFJxU1c4bGFIQy1QNGZzZjJMQ180b1BoSHBJT2d6NGliMUJvS1N4dnRpRHc?oc=5 |  |
| kifrs | 매일경제 | 감사 전 재무제표 제출 위반 76건…전년보다 24건↑ - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTFBfenU2WENSSkNLd3h4UUVGMnhCY3duY0lPYlZ2cEdoTHlic1BJYWVpa01GU2x0SXdoR3FjRjZKNGFMSzdnV0lBYW04R3pxOVhYUVE?oc=5 |  |
| kifrs | kbthink.com | 금융당국, '상폐 위기' 금양 검찰 고발…회계기준 위반 - KB Think | https://news.google.com/rss/articles/CBMickFVX3lxTE5lQTc4SmxUOWVORC1PcFp2M2xrSlNKcFhObGNybHFMQjJ6S2xOMEZvTGNXaFQ2TC1uSXZ2ME9EQzRhdGdoZDZWY2xIaUw5eHVMNnpDcG14RXBtcjk1TGU4aE5Oai1OTkl1eFFDUHdFb3ljdw?oc=5 |  |
| kifrs | 매일경제 | 증선위, '회계기준 위반' 금양에 감사인지정·과징금 조치(종합) - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE9GYk5PeHo4dEZRZWZ4ZVg4UGVySWJFLXpmUHR6dzJsMDdwVTUyOVpqTTRNUUJMLTREQVpsYndzRWNiZjhOZEpqdlVFSXdYODMxUUE?oc=5 |  |
| icfr | 한국경제 | 외감법은 경찰, 자본법은 중수청…분식회계 수사 차질 불가피 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8wOF91b3FKNTlVV3FUM3J2amdHek9VS29CTHZ1N3d3NFJiOWtOakNkRVRPSzhFd3ZKMHM3RkRmcW9QeE9hRFV4NHNhbmQ5Q0RSNUpIbEYyOG9zUQ?oc=5 |  |
| icfr | newsroad.co.kr | "내부통제 효과적" 자평한 빗썸 경영진…감사·회계법인은 "취약점 발견" - 뉴스로드 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5Cdzl4cjBaTmg1YmMwNTFrUm16YmVUcW9lTlBfcU1YWFBXR3kzeGkzWEtibERzajFnMG92Wk9oYWh6Y3FHRTdDNEJJVkNVZWxXLVdLYWpTUm5CWThiTGV0cURIcldhZDRMYU04?oc=5 |  |
| icfr | mediapen.com | 신외감법 후 외부감사 기업 증가…지난해 4만 2891사 - 미디어펜 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1scWRLWExwNnFZVlItbzk2QnhHMGo4VkdGc0Y5Y2dseDMtOGFxNDB0LWhTalFDV3J2ODNudEFnTllWZS1odGEweG52dU0zVGlLRFpNVdIBWEFVX3lxTE9KMnZUVy1CTWIybHRmSFFvZ1lqWkJibTIyNzN5eWg2V3lVeVRlLWhYaXJ2VnRKSmVOMXR4b1FxQVpnTnFya3kzV2tLbEh3OUJ4X2hSUVhiTEI?oc=5 |  |
| icfr | news.koreanbar.or.kr | ‘통과 목전’ 비밀유지권부터 외감법까지… 변협 추진 입법, 어디까지 왔나 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9rRC1majFwY1RhWm1sblJhbnFmcXppU2owcjhmRmZOcmxNb3drX3MwWTNPR0Q5VjFUTGNLWXRaOC1ZZmJNWVhTT2VlV3UySWh0UmVXQTRmMTg1bXRxVlo2S0g5VWZ4Y0xJdC1oY201VQ?oc=5 |  |
| icfr | specialtimes.co.kr | 빗썸, 내부통제 평가 엇갈려… 비트코인 오지급 사고의 진실은? - 스페셜타임스 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5YeWg4TlFGQ1EyMTNiMkpiYjROMTR2cXpBcHRkbGw1TDlINEdxNkRNdVpFQzVUUHhkbm1kTEI5TUk5S2FFMnZDd214S0J4Wmt6OVNkQVA3MzlNbndZWW5GYTc1eFpmYV8wc3RNZEFyUnRiaUk?oc=5 |  |
| icfr | 한국세정신문 | 회계사회장 후보 3人 "신외감법 유지, 강한 회계사회, 선발인원 축소" - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9QRlJacHRzOGxrbld4TDlxWTN4RW1xMFYwV1ZHaHd2c1VVWGtIZmVhSjM0ZzZsdnFXd3VZdXptWDRhcnVxV01TYnFCQ1hMUTJsMmJobUMtVEthcFlqbnl2RE90X0s?oc=5 |  |
| icfr | 매일경제 | 내부회계관리제도 모범규준 규정화된다 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE5jbEMtcmhHcFdSd2lSYU9xbWtFY21HVnI2bTNwcXcxUnVSUmZJaktVSzZzelZEM2xYOUgxZVNkbkZkNU9yU0t6emU3NnJvdDhr?oc=5 |  |
| icfr | dealsite.co.kr | 여전업권, 금융사고 사라지나…'내부통제 모범규준' 시행 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE01R0VBYjlSdExiWjN3MUE3NFFaUU5zSEJFck1fTUFfZG16WVk1WmZYYXNGRkxSOVlpdWNxV21YSDU0aE80R0RvNVRfbjhTclE?oc=5 |  |
| icfr | safetimes.co.kr | '한국판 삭스법' 완화될까 … '신외감법' 5년만 누더기 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1TSjE4VU1MTkcybmtWUFhvYTM4U0tJS19EZlhWMy12Y2FhLTZJRnRHcy1uQkVaNUZqMDJkLWRnVm4yWEYwWGpvSkhYN1FkOTdQTGRkU3JoYUhDd3JmVFhHREpqWFZWaDFlTm8xejNIZ9IBc0FVX3lxTE9YYUxEcFBCLW1xZ19RcTEwX1hzamVlY0QySi1yQ2RrOHNWVGNjbUdJYTg2eEtkd0N0Y2RDT1lUVEI1ckZ2Q0tvM2FBTVBMYV93NnVQSWNVcXNXejg3VWdtNWR5SFE0aFlDbGJSVnFBVmQ4LTQ?oc=5 |  |
| icfr | EY한영 | EY한영 설문조사, 국내 기업들 신외감법 도입 효과 확연… 83% 회계투명성 개선 체감 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE1SVm4xNGFDcVUzcDBKZWVPb09fd05NcFB5RmpuOW9jeVVrVXMtTjhOQU80MHZEWHJCUVh5VE9pMGJBeU1QYk1UWU1DZVBnUjQ4ZGNvTDhvb1V5ZkRiTDZ5ZnBVT2FtWFdGOEc3dE5VN09mLWZVbmQ4aXZLdVE1ZDQ?oc=5 |  |
| icfr | news.koreanbar.or.kr | “기업 외부 감사인에 변호사 반드시 포함”… 이정문 의원, 외감법 발의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5ET254R1JIeWVNLWFKNlBVTUNJdkdzdHJqSTVKTURkeVZMYkxpc2RxZzlSU0p2a3pXbWxCNFQ0U0tRbVpaWk9zajZEYWZwSW5UQmY1ZFlnSmxpUFdqT2YxWFI3Wkp2R2RsUFljS2FDYw?oc=5 |  |
| icfr | 한국경제 | 新외감법 4년 만에…회계사 몸값, 상장사보다 더 뛰어 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8tT01TR29FZkUtcHpOSmVST2VFZEV5RUh4d2tFT3hQcTktMUFfRnFwbUF4dnpLQTNKODRXUEI3QTVGbW5OMWVXRkliR3huY09CTEVneHZId3VaZw?oc=5 |  |
| icfr | dealsite.co.kr | 더코디, 회계조작 정황에 외감법 위반 의혹까지 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE1lVFFZeTZTYjczY0ZEWURUMHlDT1U3UjE5Mk1UVUExaDg1bDFJektIZDdwY25iRGxVWEliRWo1NEphSzRNYmdNdWdCQUpjQlU?oc=5 |  |
| icfr | news.bizwatch.co.kr | '신외감법 아버지' 최운열, 한공회 회장 당선 - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1ETWIzSm5ORHhWOFBHZ3BCYmt2N1laVVVIQXRPaDJVWmEyYXNYc1B5RmJYSUhZaWdwdDFnV2dmekY1bG9aQjZzazQ0Q1NEY1BNM0h1dlVoMnVEVkdhVzhXTUtyaDJsNDNtNkE?oc=5 |  |
| icfr | newspim.com | '신외감법 도입' 회계사 인력난 가속도...시간제 고용도 나와 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9jN0V1bGFpbDFpcGJOcTRFR0JOR0lCT0ZKUy0yS21MQ1NQYVUwbHY0RWFKRUs4M0cwUVJsZEhuR2tGUjlLUlBDeU4zRjlWRFhpUjg5Ukc0VGY5UzNX?oc=5 |  |
| icfr | joongang.co.kr | "5년 간 감사비용만 2배" '신외감법', 정부는 "일부만 보완" 왜 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1CWGlXei1TcmFmakl1RUhIbmh0R3pJS2xIWmY4cFh4V3ppT2tvOHUtcjdLaTl0VDBuUTBhWENyX3dFcVhtTE92VDU0RmVWT3NBWE9IakVR?oc=5 |  |
| icfr | lawtimes.co.kr | 주식회사 등의 외부감사에 관한 법률 시행 및 시행령/시행규칙 개정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5YczBOSVZJRVJMTGtyQkRxaXF0Vm01ZlR0Y01HZ25hakVXOWhoUWJRLXhfV3Ftc3ZNNWZsSldQaURSUUliZW56dmd6eDZ6aGdmelFqWkt1U0xMbHkwYUJzQzRvUGF1UlJpaTh4Z0Rn0gFyQVVfeXFMT3BKcmdfUEJVc3dmRjVzZFhPQzAyNEdUMEtMNW1MZmdTeUZaRkYtYVVneDJwbzViS3l5NEdvaW9mUVBoRFNCck9XZDM2aDhuWTB5RG1tOE9vQ010MXlqV2c4RGQ5UG9BODN1YkFzT3BYell3?oc=5 |  |
| icfr | kbanker.co.kr | 회계부정조사단에 ‘10년↑ 전문가’ 포함…외감법 손질 - DFT 대한금융신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBtdGx4aHdKQzluYXROcmN0dUxiRHoxWUd5ck0wYTFPNEhUdXFiUjZYWFhhTjBCS09HNG1FYzNCRi1ySnZDcm1raFpidVh3N0tYaXRqRjZNMEo5bmw2SVV5S1FHWnJfRk9CYUk5Y9IBcEFVX3lxTE9ZN1h2NEU3Y3BCd0VES2QwMzhveXo2SDZPeGdpckdLVUxXcEwxdWJfTTk4WE9ydjBHblNNaTdVWnI0em9IVXloYy1SMlpnc3dUcHdCaC03d3UxQ3dhMkVlUE1KeHY1MXNJQXhqNVNlbTI?oc=5 |  |
| icfr | tfmedia.co.kr | 기업 재무담당자 70% 이상, 신외감법 ‘긍정적’…회계투명성 대폭 개선 - 조세금융신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5BeFRkTl9qUGNmOTNkX1R6UlcwYXZzYTFIc3NHdklsRGZ1N2NUd00yRjVmYUI5TDdNSVRwZlhxY0gxMHhqWjlnbk9NUWJqeG1UZU1uYThRSlM5R014YlJBRjB6N0lXUQ?oc=5 |  |
| icfr | 이데일리 | 국내 기업들 83% "회계투명성 개선 체감"...신외감법 도입 효과적 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE01cF9QZC1aZEw0WDJzWTNlNmJ5eXFwZU13dW9ndmFOMHRtWTR0NFlrbzJFTTRacVhEZUM3Nms0NmtsdFl5MlFQN3BnU2lTSlZMWF9YeW96RENNLXAwbU1mRUVhWDRoNll0XzZ0SHo5RDdwUUU?oc=5 |  |
| icfr | 매일경제 | 윤훈수 삼일회계 “외감법 3년 기업 회계 투명성 제고 기여” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTFA4VjhHOTRoUnJKU1JHaE1pY2ZsY2IxRFJ3b2hqVmJwUU1pV3JTTXNLeFJ5dmwzVnRTQWw4ZWxvZVBqc0pScUpicnp2TW9xRGc?oc=5 |  |
| icfr | skkuw.com | 신외감법, 얼룩진 회계부정 지울 수 있을까 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBQUkRSQWdfMzd6aHpxOG84TDhqYXFyeVNJUzJnYjQ5eF8wc2pPdU9Pa0hFVC1sbTIzWnZhd3NiWGl5T1hzbGhlUmtaLTEwX29rLUZRaXV6eDhfbjhRS3Y1SUo2ckTSAWhBVV95cUxQc2tHUFNoSWM1U2c4ZzF0WkZuTU5JVlZPbEJHaGxqQ1BvNDhZMk9qU1o1SjFnT0M3YTRPbEJiZS0wcHlRNTNZU1p4a0tKZ3FoOWNWd0I1czNiRHZqVm80aklhZjdYbEg3aw?oc=5 |  |
| icfr | ESG경제 | 공인회계사회 새 회장에 최운열 전 의원 당선..."신외감법 유지해야" - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5wczU3VWVubFMtUTdpOUI4Sm5XQUozYW9mVjRwQVY5TlEtRE5heC1nSnZrWV8waWZjNktsX2MxZk14TC1sRTdCdUxhbDdtZldlQkhsRElIVFBya25mLW5PLUFMd2xpR3c0X3VV?oc=5 |  |
| icfr | skkuw.com | 양날의 검 신외감법, 좋게 쓰려면 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9pb05fYnpsS1lVRWNJcEdocHRMdDF2LVc3ODVrOFp5YWttRHVEdDYyV1FwSERlZzcxUEFLQnF0emhvNnFpYW11U1hROWlEM0VwMGR1Um1pa0xRajlxSVktM0VEQ2rSAWhBVV95cUxNOTN1dzB0OG02SEJDY2J2WHVaVGF1eHdyVnBEYS1jN3JORE1kbUhSbW8zbTUzT09xWm5zVDRXdU1UZ0V0T0YxcVRXZXV3Nm04elpZRE9obzVLM3BmZkxtUFNzd3NYSDN0Vw?oc=5 |  |
| icfr | m.ekn.kr | 금융당국, 여전사 내부통제 모범규준 시행...동일부서 5년 초과근무 금지 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzUkZ2RFlzUjE5OUZ4b3ZxOURwN3ZORVo1UWFXTDBrckdQREVSMmVpbUFkU0VqQzlHNkVVVjBvLWRPUURzenpUNkVjZXBrTlpMblpmMDdmWXFjcnc?oc=5 |  |
| icfr | 한국경제 | 新외감법 5년간 감사보수 급증…"중소기업 회계비용 부담 심각" - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5ieTJMTTF5dmsteU5Vbk9DTWR0LXI2REVHb1lTZTF0aDVPMVIydTN5bGV4RU9hRDFOeE5jejVaNkF6NlRaVXpuY0s4eWZmN25lY2pyeUpxZmIwZw?oc=5 |  |
| icfr | 매일경제 | "신외감법 시행 3년…외국인 투자자도 기업 투명성 개선 인정" - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE4wVlVodXJlT256M0hxZEJESVQtX1J0S0I2aUk5b3VNUlFscHZ4NEhzcU1XQnhxcmlIczFkeVRyalo3X1h0MGNlRV9YS3B4b0k?oc=5 |  |
| icfr | fortunekorea.co.kr | 글로벌 기업 깜깜이 실적 드러날까… 금융위 외감법 개선 검토 - 포춘코리아 | https://news.google.com/rss/articles/CBMickFVX3lxTE9GQnJfSm5OMk5pOWVUUC14aFBrQUJUZEJuMnVzLS01MU0tM3M5UzA5RzNPTnVfS21iUzI1QzZxNmU0a09iUG1RU0ZEY1hPdUtzNEFDME9pS1JqdmlFZkhULXUyWXh6ejZ5WU8xWTRmMFhYUdIBdkFVX3lxTE1Md0FkSEpRTmxlZENOUXBSRmtDMzBoZjl6dE1xTi1QcmtsN0d0OTR0NXhyVjdGUGpGSlc3dXpoRnNBQldzcWlzU2NzRlhsdlJieGhUS3o0ZUtFcnFTLWdCdmtDbmdaOVVIR0RRMU10LURKRXBIUlE?oc=5 |  |
| icfr | 머니투데이 | 신외감법 주도했던 회계전문가…'회계기본법' 제정까지 힘 싣는다 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9zZ2tGSkR1eU54TFk4RnYyTUlzcFhjbWNDdlpuTHkxNUppQnVQdHhQcjRtY1RsT2JkT0xudVpxdlVHSG9MSW9nWDhNa3FvRS1pUl9qTFlRcUtQMkRUY3hqSHphMTNRN0Yz0gFuQVVfeXFMTTlSZmpjcWZ5eDdQZTVwRjZPQzBmSXFScEN0bFlyanVlLUlTdGN2Mi10alpTZTd5ckVxei0zTGxWLUNPQTVISTNhb05PeUpXaFFwcXRHTzdUYm1xRG5zSDRLcUxsUXlVcy14LUhqQUE?oc=5 |  |
| icfr | businesspost.co.kr | 카드사 준법감시조직 확대, '여전업권 내부통제 모범규준' 시행 앞두고 긴장 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9XcUxKY1p0b2VRblVXa2txOXp6OHpwcmRtVXQwMXpqNzI3a25KMFVaeVRqNFhiRWFBd3ZsX19rV0tJQmJDN3l6cHUtN3h4OGhhZVc2N3VKZDQwRjI1MU5fN1NMTjdXaUp0d1ZNdTVOY25IQTA?oc=5 |  |
| icfr | asiae.co.kr | [단독]기업 부담만 키운 신외감법.."4년간 감사보수 84.1% 올랐지만 품질은 '미미" - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5RMHZERGlUd2hxZmhqQjV6X3VTcjBBb1c5RG9UU3E3MldUd3VKTUxtTFBMdUt0YXFoYVFmSkJUZU1PdGpUemtDQktTWlpLUnktaEgtM1VPa3lvdUVkejJNbQ?oc=5 |  |
| icfr | crowe.com | 신외감법 시행 이후 과징금 부과현황 및 시사점입니다. - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ONmp6d3VTVEVzdFBQUUprMEFZaXh3SzJ1Wml1dHdHWV9DR2NBQVpsZHJhMU5PSUtWOEwwN1RDbEthcnBYTGcxTHo1Q3hnOXFKeHZIclhiTEE?oc=5 |  |
| icfr | etoday.co.kr | 여전사도 준법감시 인원 의무화된다…내부통제 모범규준 시행 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE5FQjRaZWtNTGJlSnBSUm5rRU9GczQ5cnVuVEtkeDRKaU4tVVduUUNmVFhxRENMV2FJMkRaZkZOVVJ5aGtYY194TGI5NzNKSXR3T2Zzdg?oc=5 |  |
| icfr | hitnews.co.kr | 新외감법, 연말 ‘밀어내기’ 잘못하면 포렌식 당한다 - 히트뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1SdW1ibmVsdHg0UGZIX2NnQmlWM0hEWUlBZHRMQXdPQzlDQzdnOXA0eHhKOVFsTFVZWGlLTnBlZmZsV3E5TlNrYWZBZS1MTW1OVi1MWjNFYVU2X3FmVEUyZ25mZzZtY3JDMHc?oc=5 |  |
| icfr | investchosun.com | 두산에너빌리티, 회계 논란…신 외감법 이후 강화한 제재에 치열한 공방전 예고 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPd3hmMGM1TkJ4dFQwVkt5a3hmYmdZbmctQy1GYnpoR2JyUGN1MURsVWFyUWhtVENCaF9wUk1wZW5sYWhXSmp2OTBLeHFQN0pPRk5ESnZHTndNXzJzbmFjc1E4aTlzcXJOLUNKV3I0UVhhNXdFVS1wbUMtYmR3TElGVTRCMA?oc=5 |  |
| icfr | newsis.com | 초유의 오스템임플란트 횡령, '신 외감법 무용론' 번지나 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SR1lOd2VmanJnVW9FQXRwSVJYUlIzSkNnRndGNEcyRmlxUGxiUUE4VHkyZUwxbFZOMk1wMWZ0dXh3QUlkOXlUWHNvYlh2Qm80QlhOMGlydTJvTXNyQVF3N9IBeEFVX3lxTE1CUVJtSHR0MHpJa2JOZ1dtODNsZUp4ZlEtZ0g0ZEFpNDVzNHM5RlZndGdpS2xoc3hDcUVuOUsybGxVQUotSzJmdlRadEdPX1lhMlVMTzN2RzJaakNuWmJrZko3ajBfbmVNVXZ6eWpOemh4ZVNrOWEzcQ?oc=5 |  |
| icfr | 머니투데이 | 국내 기업 83% "신외감법 도입 효과…회계 투명성 개선 체감한다" - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9UMncyMC1pU3F2dUoyVUk4YTV5dWVfanIxOTdEcW5IWGtzaUpBLV8xSnZCalJWM1V5aGd2Nl91N0EzcC1nTUhRZU04RUYwVVhMMjZPalNGNkdxTDlhQkY2YVFXSkN2UHl60gFuQVVfeXFMTW9CU0JhTjlHQ0ExcVNUY2xyR01vZ3gwRzlYbFBxRlZINUZyeThmS21IRktHOEN3dkNhUXZTNjZhSE16TGgxdGd3Unk3OHZNQ3hkMlpaSFRGV0JnaUR4VzdQS25xd0dVTHdjQlVKVXc?oc=5 |  |
| icfr | lec.co.kr | 서울변호사회 “주식회사의 투명한 통제 위한 외감법 개정안 환영” - 법률저널 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE93X2E3MGZnZXpIZHBVRVVaT2d0MGxkU0pBbVJGd3k1c3RPazliZ1NnMGJYLWNZTXQ1Z3JJR3FTN2pRSFYzNDFFMlYxZG5KNjB5VG5BLWhxYmd5aWIwT0xOVkM3bktxdw?oc=5 |  |
| icfr | core.asiae.co.kr | [Why&Next]‘회계사의 꽃’ 파트너 승진, 신외감법 도입 후 최저수준 전락 - 아시아경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE1GQ0paYVh4cms0bTZZVFotNGI5OUI2cnpILU9TVi1qZmZ1MHFlbnRrZnhRNUJ6Y280OGl4TFV0QkpTOGtOV0UtM2Y2Q1JvdmVJTmxLLUxobk9jLV9CM3locm1B?oc=5 |  |
| icfr | crowe.com | 내부회계관리제도 위반에 대한 점검결과 및 유의사항 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ER3ZUdU1Wb1FkYjhrSWhCSUtWOWZ5dHllWU5tMHpPQ3NXSlRRNi1PM3BnNDliZjY0TXEtNkZNdHlyRFM4SVB6M3RMRFpvendjN241alBNc2M?oc=5 |  |
| icfr | biztribune.co.kr | 금감원-여신금융협회, 금융사고 예방 '여전업권 내부통제 모범규준' 시행 - 비즈트리뷴 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1lVGxvUjhBejhNT0I0M1R1QkY2czc3VUxBWWFoZjAyeEJycXJtNGxIMFdHaFppOVlSX3RrU3lqOUdtYkE0cGZmRlNJaVBIZW10ZVB3VnJQTFRYOU5WYkZ0WDlSN1pPRDBmVEJoVEZDdVQ?oc=5 |  |
| icfr | 한국세정신문 | 금감원, 상장사 내부회계관리제도 평가·보고기준 마련 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBvVVdNMHBLV3hMUzBpZTRsejB5VEp5d0w0UkhLbkxObXJGVk5mN3lDYW8tNUYzdlQ1UDd0cmZQZWsyczRXSWkyMXRINXc1VUQ1djJhODBHaGtoeC01eVE5eVFQS2g?oc=5 |  |
| icfr | khan.co.kr | 은행권, 내부통제 모범규준 마련...고위험 비예금상품 판매시 손실위험 정확히 설명해야 - 경향신문 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBUQ0l5TDdIX0ZNeVBKcWROYW9vZ0liZWJ1bzNGaVZhdHlDdUdYWm1xSWMtWkhQSUJ2LVMyOWQ3NU4xRWhCQ3R3VVBsMWJhMklxYUpJTEhaZ2d0d9IBX0FVX3lxTFA5X21XQUxJSnI1Um9ZaGNScHFsOFYtQ2xRQjMwa0hUQjJoeU5NeWtpVURONTVnSkd0cTYtN2ZZSFpmd0RLTWRRa2NpSzdSdmFzbU9IMG1TT0dzYU9CT3Fz?oc=5 |  |
| icfr | 매일경제 | “외부감사 대상인지도 모르는데”…감사인 선임부터 하라는 외감법 - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBfb3RIa3ZJZXVfMGlqNXVPSzh1bXhyMDdxRXY5Zm9tM2xselczNFhncmwwWGk3VE1McW5RZ1cwY0tydHBEdW5oRWpfUm9JMEVINFdhUg?oc=5 |  |
| icfr | ceoscoredaily.com | 금감원, ‘여전업권 내부통제 모범규준’ 마련 - CEO스코어데일리 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5uT1g3UWpVTlBNRkRaZ0lXdFpDT1RuekF3QmIwVlE2NFJaTTJYRmZSaU5fRERFUWdoaldUc3BYZ05pU3h6RldDSFA3cUxpME1nMzRtMG1QWmdrNU1jcUgzRDM2WmdnZw?oc=5 |  |
| icfr | news.bizwatch.co.kr | 신외감법 도입 4년…회계법인 사업보고서 미흡사항 23%↓ - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBnNEtVb2oxUEYxSzVma2dqaFNJQzlZSFJxV1ZnOFVpVTNmNEhiMkR0S0prTW05TWpObnZkQkJ3RGQwUk1lSFpTMU9XX2xzUHVtVnhlUVZZUmw4bnU4SFpOOHNHYlJUY0ZsNHc?oc=5 |  |
| icfr | 한국경제 | 회계기준 위반 내부감사에 과징금…외감법 개정 후 첫사례 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5lQlUwNGVxRFhSVUUzSlRnemExbzQ2M0Zka3ZMS0pna0RFOFZVODRiLWJwN1Z1dF8ydS1JaEdFdXhHeVlUM3c3UHpXZ05oamt6a0NBY000a1NEdw?oc=5 |  |
| icfr | ajunews.com | [경계불문 DX] 신외감법 시행에 ERP 회사 더존비즈온 바빠졌다 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5DUVhuQ0cyWmN2YmtERDB3aWRYTmVGMGlfek8yQ3lQTVpkTFdMLTZKVkpqZDN6RnhpQUhLcTVUa19CdlROS25TdUdkcU9rc0IyNkRYMUhKM2tIQdIBWEFVX3lxTE5NT1pQdWFtT0RrNS1SbG1Fdmx1SmhJYlVMcjQzSmpMenpNbFhtUWVNZldfc3FyekduZTkyakl0YTlHZ0R4MkZxN002Zy02cWV4cTlGMGlfR1Y?oc=5 |  |
| icfr | byline.network | ‘신외감법’ 적용받는 유한회사 – 글로벌 빅테크 기업들 - 바이라인네트워크 | https://news.google.com/rss/articles/CBMiTEFVX3lxTFA5WXBCTzF6LXIyb3R6MDNzazViYWVBNzVjOHVCMlJncXdyUTdxQmdmMTFPNVpNckVFYXBlTVp5TkFZY0MxcWROUy1NdDk?oc=5 |  |
| icfr | news2day.co.kr | “新 외감법, 부담 가중” 경제인 앓는 소리 진짜였다… 감사 보수액, 4년새 2배 '훌쩍' - 뉴스투데이 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5Jd2hPSnlTb2h1bmhZbXFvSmI4d1JrZEQwTzV3eFZfX0V5c201YWF6Nlk3YmdhQjlnejN1UjB5TDQ4V1Nfc0R0aUdUTjludGN0QzF5MW9OTl96ZUhtWGc?oc=5 |  |
| icfr | 매일경제 | 신외감법 적용으로 2020년 달라지는 규정. - 매일경제 | https://news.google.com/rss/articles/CBMiU0FVX3lxTFBXT3J2cVgzODYtbnFFZkVxcHVsNHYtd0R5LU54SmRyWXFBTy1UWnU1dHJQYUpoSW5tUlRUTGM2SHc3b0dtN3JPSnBxQUNTSUVwcXhR?oc=5 |  |
| icfr | 서울경제 | 카드·캐피탈사 순환근무 강화…금감원 내부통제 모범규준 정비 - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5yMmlfZHJmeGF0N3BFaW0tS1NmZUZXM2dEQXBCUmM5NHV5aEJwcXNCN0Z4bG5ZWlhsaGpuU3FGUDgwQlZ3NTRWM3R4QVRVUUcyVHfSAVNBVV95cUxPZ2JSaTVKelZ2S2NNQTQtNzRyaHQzODQ2THVqOWFOVHhVaEltN3NpdmRfR3VIaG9WZzRXanRaOWdndkJHYUFMWDRXUWh4NS1HWVFoTQ?oc=5 |  |
| icfr | newspim.com | '비외감법인' 데이터도 공개..."비상장기업 투자에 적극 활용" - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9RN0FQbk5JNG55OWZCTXN1bi1XLXNPUHR4WWJiUnZNSHl5eFk0M04yRGlYaTQ2Njd3bE5MbnRRenBIUm1RUGxGaVljRXNUWVZQVThxQVNhdk9FOUdP?oc=5 |  |
| icfr | news.imbc.com | 헌재 "이익 비례 벌금형에 상한 안 만든 외감법, 헌법불합치" - MBC 뉴스 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1TTXNDMDRGbEk2QlZGR3lRdGl3MFpfbGZvaUxrOTFGajRpMjcxUVBNT0hHbmI0aTJ0Q29pSU1QM3JEVVJPT28zWm11dU5zZ2FFblpxT2JoREgzWUdSWXE1UHNGa1NpbUc1VHV6MDZzOGFsbjRa0gF3QVVfeXFMTTBUWHhsMmxqODduNzVrSHRYVzFwd1BwV1F5YUgtUm1UOU1VTFJIaWZnWTNwTTZKY2lpSjlQX0xNX0p4SjZKRW41LVZlQks1Tmo2MS12b1RqYnlOTEhEN3JPU0ZmZ0JIaWhGRlZJYXNjanNVczA4cGs?oc=5 |  |
| icfr | paxetv.com | [1분 영상] 최운열 신임 공인회계사회장 "회계투명성 높이려면 신외감법 유지해야...감사 비용은 투자" - 팍스경제TV | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9tWWdmYkxZY2dXTDVBV2xJeFUtLXU0S213RklleTJDZUlCd0ZSQTFyc0FPdjVhYXBGZjBQTXNaUHNsYXpGMzZlMWNMNGMyVlZSNWc2WEd6c0NtX0VibnVjVXphVmdpbldj?oc=5 |  |
| icfr | kbanker.co.kr | BNK부산은행, ‘내부통제 혁신리더’ 발대식 개최... 금융사고 취약점 개선 나서 - DFT 대한금융신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5BNHZIeHhYT1VSZ2w1eEFfWUUxZEc0YXhGQ1FjNzJQbGk2ZmVSdC00aHNZVXpIQ1B6TlBja0hUb3k5WlNrenVHZDRtbzRSeHphb2YzMVpmNEo0Z3ZPR0dIX0swLUlIMnh4U19oc9IBcEFVX3lxTE1OZi1JSHF5WW1xRjNvT3RFaU8yMk9GRm9JOWxyOUhBUjBQX2tkb0sySndVcmt5RC10am5MREdaTTFJczNtYUEtSVZtdDVEUmladkp2UnNoNlM0ZUxkSzBOLWx2MThXSkxtMXVFOGwyWVM?oc=5 |  |
| icfr | etnews.com | 씨에이에스, 新외감법 대응 위한 내부회계관리시스템 'ControlWare' 재출시 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE03bTFIY0VhM3FDbE83bncta3kwdFFMNHFpY1NVb0lZV3drZWpOWUViNzZSekhXM0VxVmJCZ0VPSmdHQTlocUdkY3IzNlNTQQ?oc=5 |  |
| icfr | 매일경제 | 삼일PwC 윤훈수 대표 연임 신외감법 회계품질 강화 성과 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE83a3Z3OEV1NUlXYkduTHJ6SkRldDk1V0JyaVBXdTNqdlFJUnNhVkZybkdRekhNTHFUOVFNWGVvNTVyZzRwOVh6b1dxZU9jM0xQ?oc=5 |  |
| icfr | kbanker.co.kr | 신외감법 적용으로 엄격해진 회계감사, 감사의견이 ‘적정’ 아닌 경우 증가할 수 있어 작성에 주의해야 - DFT 대한금융신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1wLVB3U1FjWmQtSmEzRy04SENLSUxhbEZwYkZpZ0tMVDUzR3NfcW9waXo3dFVveC1Lb2ljMmlSSjJKWnVham5zLWphVDBibHF5SE1HNTNFUndHWUFyQ2FfTG5Pd0FTeEN5WElj0gFvQVVfeXFMTzJ3cmRERUp4d1BEU1otcUxRNWZkd0wzNFlWRzdpYjhkZGY4Q2Z2WjdoTUd5dXBMVE44SGVoRWNvREhOVUJTOVhpU3VGTWp6anhvcWVyaUVhZjFmZ1V0Z1FUdUtaeGpINEFRMmxSbWhZ?oc=5 |  |
| icfr | newsis.com | 외부감사인 선임 45일내로 단축…'新외감법'시행 본격화 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE9oc0dCbXI4OXR0SU9FSVdXM0ZQOXgxSHZNRGplVFhZX1pUZms0ZFpWWWZnX2RFbEVnWGlIWnBNc0JNUU9KOUxBS1EtczhhTGlOZnFQcEIyUTJkMWM5eTRtNNIBeEFVX3lxTFA3ZXU1SVRsUU4tMDd6ZzcxZnRYU0tIaEJWeUFZclVKVlpUT19HM0Q2QTBxbnRicjJQRHo3ajlxYWx3V3FLMnlrTWRUZS15T0dfTmtqc3NRazdnSGVrMUNPUm9LSWVBQ004TGNpRTZpY05abGpuWExWeA?oc=5 |  |
| icfr | fntimes.com | [프로필] 최운열 한국공인회계사회 회장…신외감법 주도한 전문가 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE4wWUZmaWJVbHVCRHNmQng0VFYxZG9kTGVuQmhqSmtlekt4MEZtODRIWTU0ZjhYczd1dzZIaWlCTzJBNURnWVJqRmp3ejA3end6ZUZMTzZtbkxYMmV6b2dCQWJKVGRjc2QxV2dUVUdSSWNydy1YdndvbzBZTWg?oc=5 |  |
| icfr | donga.com | 카드사 고위험업무 5년 초과 근무 못한다…여전업권 ‘내부통제 모범규준’ 시행 - 동아일보 | https://news.google.com/rss/articles/CBMidkFVX3lxTFB0NUVYMHh1RFBxTUpQTG9IbGVXRkRKRGQzcFdBanRCWUZsbkFlU0c2ZTVhYTdCWDZwRURKYkIyN1hIY1JtYjJyVnVBaW5VMWdteFNvZldWQkhlTHdrdVgyQlgzb1IzcW9uZlRtSGZXaXBkcnd4MFHSAWZBVV95cUxNMVltbFQybjRZSU5tN2w1X2ZOeWFnZ3gyVVFrTkJZTUNiU2NIZjQzc0JOYm40VlNibDVjYXZhTVNZRlgtMU1kWG05WUMzWVR2VXdoRk51QS1nc1JNR19MX3BEV0V5cGc?oc=5 |  |
| icfr | 일간NTN | 여전업권 금융사고 예방을 위한 '여전업권 내부통제 모범규준' 시행 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE5YVW5sNE1GN19VOTFHTVd6OGxFWE04LTA1d09Id25RTVd4VVhiU2pQdlAwRGlaUklEZjRzOU5oRDZJWmdDTGJ3ckU4U3Y5Z2t5OXVEUF8tdnY1WVFHQjFaeFYzYzVxa2RjbFE?oc=5 |  |
| icfr | fntimes.com | 금융당국 '회계개혁 평가·개선 추진단' 구성…"외감법 개선안 연내 도출" - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTFBGUXkzSDVpRXVnTXJFYk9nNmtHc0g5d2N1THZHNlJfYUpzTk1iLWlOR2ZQUWRjOW9GMFNnMXpZdVZuLTREd3htelFCd0JhZ0FOZjdwNE5fS1RBaktzcEJWZS0waUIzS0U0MUp0ZTk0VGg5OGRQaGQxbktwcTE?oc=5 |  |
| icfr | sejungilbo.com | [재계리포트] 新외감법 ‘그룹 연결회계관리’ 비상…더존비즈온 ‘EFIS 10’ 주목 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFAwMkJtZHdlX3lNSUxIMWRMMkNZb0tRbjJkNHF2Sm0zbm5GeFdjeGE0R2RRRFhyX3FSbXJRTXpPVmpBSHlKR0R2NzVPTGtES1pTZjhhd1hkbjNzQ0dXZGFxWVZ4dnZaelltNnZ1Zg?oc=5 |  |
| icfr | joseplus.com | 더존비즈온, 내부회계관리제도 시스템 ‘DICS’ 출시 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5YdU02NTVNcUpacFpVMVJmT1YxZnR5amRUOFk4Q1hXM2VuZ25MZUc4U2ItbEc4ZGpUVmlFZTQxZ2tDclQxaFlTakp5eVptTHdkQThsanc0TFjSAVNBVV95cUxNSTNmUGJpUVlGTXlxODlYR0h4RXJ5eVdwV3cyMVdTN1A5WllFcVQyMEVmZ2FJZFpqVWRpNUlQcjJpb0tnVWk1RktqdEdxMDd1aU81dw?oc=5 |  |
| icfr | zdnet.co.kr | "중견·중소기업도 '신외부감사법' 곧 적용...미리 준비해야" - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE94ODR2UVJKYTdMMjEwVWZRRW9vUlFQdkc0enB5RFBiVTgxRjBKUENtLTFUeXpneU5nZ1k5THlfa05PZWdZZTAyZFFVZFBmaEt6MFlJY2h3?oc=5 |  |
| icfr | sentv.co.kr | 한국거래소 코스닥 상장법인 회계지원으로 新외감법 대응 돕는다 - 서울경제TV | https://news.google.com/rss/articles/CBMia0FVX3lxTE8yYVhXZ1F0cTN4OWY4ckhBUWFuZHBoT2E1c29Zdmo4WWtYUDE5OWhONUc0TVlNT3lvbzgzcjNLWGNMd1k3ZVl3VVJDOXkxRU1qRFJXQ0tpYU1VRUR6LVVZZG9YMFJ6LVl1Tzlj?oc=5 |  |
| icfr | businesspost.co.kr | 회계사 영입경쟁에 몸값 오른다, 신외감법 도입에 M&A 활성화도 영향 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTFBKcW11cFF6SEtOWllzdXk1WDAyaF9Ib1V4RXNoRjlZOWFreTRfWkd5UGtwci05TzVJREE0SDhfV2lOZllIQV9RWm9rblNUM0FuMnR0RXBTSDdsWnN6MjZrbU5qQkE1Y0RiMV9Wc3AyWnloTlE?oc=5 |  |
| icfr | crowe.com | 감사전 재무제표의 제출 시행 안내(외감법, 2013.12.30 개정) - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTFB3dVdRS2NNTTdZdXQwam9iZ2JmU1ZBcENOMGhER2c1ajh3WWZtZUUtdjg5ckdaZVdJRlNGc1RycGQ4NHBjdHMyOFd6QThCMDRqNkxjd2d4RS0?oc=5 |  |
| icfr | newsis.com | 한국캐피탈, 내부회계관리제도 고도화 착수 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE9SdTRtUmJ0UUdyZ2FXclFzekhGM1lHT3BHVGd5MF9kRnhOS1JySFFLMmk2RXRpcC1SZUNfcl9MRmNYeVczOUZwcjJBT2I5dno1UWFfVHRPX2xMd1lWZW1XSdIBeEFVX3lxTE45RGlXZXltSnhFbGlRQ3ZENEt3YjhTVmJnX0hmTVI2cGtTa1ZhemxFOUlqWlRxTUZmOFFlQWVjaGUxd0MxVmJOQzdwM0Ryam1PZ3lPcG1XVy0taTFHWU92RlJCYjVGNTV4R2FENmk3aG9DRDBjcU1xTw?oc=5 |  |
| icfr | etoday.co.kr | 28개사 ‘내부회계관리’ 비적정…“내년엔 더 문제” - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBMOW1idWYtTDJmTzJCazdzXzF6dVRNbzRsYklQaHFSRkc1Zm1MVFRiX0hwZ1ltNHVJTFM4Y0JZYTh1OHc4Zmp5MnkwR2tSYUdYMmo2SA?oc=5 |  |
| icfr | sejungilbo.com | 전규안, “신외감법, 기업부담으로 작용한 측면, 기저효과 영향 보수정상화 과정이다” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBsRWt5LS1Yb21JWFRMNUJGdHdJSUdrbnE4UFktTTV5cjNQZWpFN2x0aXo5VW5RdjE5NUtvSXd1UEJ4Y2lUdmtDZU5Gc25NcHZoOUt3bmg4VVZDNUIzU2w3eTE0NDNQQkhkMXdQZg?oc=5 |  |
| icfr | 매일경제 | ‘新외감법’으로 상장사 회계법인 교체 쓰나미-삼성전자 감사인 누가?…빅4 판도(삼일·삼정·한영·안진) ‘흔들’ - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFA5cno2VzNKMGd0UlJ4UjI1Q3hSamxObEItQWNqYThZcElJYm4tR25UZGVOYkhVNUhYcXBMNlpGV1hLQ0hOQUZnck1jdFBHWXlLcXk4Vw?oc=5 |  |
| icfr | newsis.com | 금감원, '알기 쉬운 신외감법 가이드북' 개정판 발간 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBUTld5Y21uSHZJQ2lhMTlHMDRvNVBQVW1NaVRZbEtIdW5JcHppMHlEV2s4YTQxX2RYb3JrQmtWYS1DN3RZUlV4ZERXQmVuaGpqTURVQlpXbWJtS3pQTzZSddIBeEFVX3lxTE41OFRNcWhBbGlfVU02TVh6cXJnZmhCb04xTXdEaGlzNmUwYWMzNkI1MG11YkQ5TS1kTy1GaGxtdjdCTEZPV0FXeWtkVXRlai0tbmZUSDBUbFJvak03VWhqRkRENDQxOHFnSlhqbWprM21fT1J4M0MySg?oc=5 |  |
| icfr | 일간NTN | 외감법인 주주 500명 이상이면 정기공시 의무발생…"IPO 예정기업 유의해야" - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE90S3ctZnFaZkQ2T0t1VmVXRWNnS3Y4ZjUzVVJPalhHbUxuU0dtWkZiM1l0R1RHZlNsdU9SZXlMaE9hczI4al9rM2ZKazljbmhSN3lXVThzUkV1ZF9iZWpRemVPbENUa2RFd3c?oc=5 |  |
| esg | PwC | 지속가능성(ESG) 공시 제도화 확정 - PwC | https://news.google.com/rss/articles/CBMiqgFBVV95cUxQZFhyeXl2dTMtUEhMSDJRNHlmWGhZVFNuVGt2SzBTYnRzNTJhQ21NVlAzRHk3Ym9ESl9MbWZibnh4aG15V1lnLUdId0ZBY2RqR2VZd25QbjNhSlB5M19wQk5JcXdGVEdpRkFSYjZvRDFRSzRlNVNjSWtQQkV5UUlfSWJoVGFlVTh0MUsxYVZoQmp4MWhDTWxuX0c0V1EyV3B5SHBjX0dZRGNWZw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 미뤄졌던 ESG 공시 의무화, 2028년부터 단계적 시행 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1BdXB6anZGSm9NNDRObEsyRjJJbGJlOUxnWk8yOFVUVXRsLTAxU0FMUDMwMXo1TXZzakNuanlEeHBaWnpFLXRWR3lXZ0ZJemhIcEo1MDVDX3JONFNvN20w?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 또 연기…국회 일정에 당정 협의 보류 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE10b2lHcFJxSk1ZN0ZNMUZFLUxzajM4XzktSUZzU1NaQ1B2WDNGX194UF9EUnVOZTJPcjBjTC1FbDI2R0xGSWFQTUc5d01xZ2NVRWZQVEwzcXlQQXM0aFFUYTJmS09iSGZjX2c?oc=5 |  |
| esg | samsungsds.com | 2026년 ESG 공시 의무화 동향과 시사점 고찰 \| 인사이트리포트 \| 삼성SDS - Samsung SDS | https://news.google.com/rss/articles/CBMiigFBVV95cUxPUUJ2WkFSOUN6N25YS1RjUTRlWS1EeWx6MUdhSVlVdjdMeWV2NHNyRTFwTVpuWDRvUElPVm43ZXJXQ3pLQ0M4NFlLdTJyZURiOTYwb3VXTHRBUnJQMFFTU3ZMYjRUcUF2OXZsWHlrYWhWSmJIWHV1WWJpOGFoTGc0VWNmdnl4NnBXYkE?oc=5 |  |
| esg | ESG경제 | 정부·여당 ESG 공시 입법안 나왔다…제3자 인증 의무화 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE44WUtnTkREZjU4RzdtSFZIcG1PcUo2czNDX0RKdWFITEVsZXppZDk1QU5aS0JMdHRfTVFXOGR3WjVNc3R4eVNKZU9GeXVuNVplZkFIdjhwRmhTcGVxazZxeTNDSzRZbjQ4MUZmOQ?oc=5 |  |
| esg | lawtimes.co.kr | 금융위, 지속가능성(ESG) 공시 로드맵을 통한 제도화 방안 확정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9HODdkYURIX08xRXZZWV80VG1LOExsYUlhYnhpbUlFWlJ6enFCM3ExRUdkekhEY180Sk9OS3lqenJhQmZ0WHRuVENaVWEyWTZQQ1lUTTkyUFgyT2pxdC01ek1JRXpOWm1hZXhPNTBn0gFyQVVfeXFMUFdFT2FsVlNLc1UyZHRRQUdzOGgzN2FXSWs4dnpXdncxVlMwbUlvRThTNi1OZldobktzSkVvS01PUk1IRHNHWVFXdXh2WXVHZHBMaUlRb1RkeGFBbjJnOVFhZk5pNmloSXp4OFBIdlZpTFV3?oc=5 |  |
| esg | joongang.co.kr | 2028년부터 자산 10조 상장사 ESG공시 의무화…재계선 “기업 부담 가중" - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE00a0pwNnpEYU9UbzdhYUVGWThwVlY3OUlmRzVLaFM0azBDVkpHMGtDMVpPODZuZGJIbTJ4ZEI0XzRiMnV3aXpLbmk0T0QtcU95UXUyVWln?oc=5 |  |
| esg | etnews.com | ESG 공시 2028년 시행…10조 이상 코스피 상장사부터 의무화 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE1zeXdoTFhtdk1rRDQtalZveEFnakZ4WGZ1TkdmaGVjYUpFSTdrZXZFV2k4VTk3ZkVnYVpLdVkyTnlVdjhkbzh5MGNnRjBldw?oc=5 |  |
| esg | lawtimes.co.kr | 지속가능성(ESG) 공시 제도화 방안 확정에 따른 기업의 대응 전략 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFB2aGRwZ0x1V05meG5NY3I0ZFUtSmQ5bkZQSFN2c19wbzAxNjVZVzRNRElMSDdhWjJPeXdPRUd5Q2RBcWhwVWtQbkxka3FjQW1NOE9IR1dFeGtta3N3YVdOSDZzcTB3NFZjbVd3NHdn0gFyQVVfeXFMT1hzSVFtUURPX2hWY1VYeXYxS1I5OHUxQzE4enl0eFhLOGlFek5tdGxIUWRMNkpyYUdISm5mbmRXQ0V4WXJmT2xmR1J5eno3YW9pamo4MnpoVlkwZmVtLXh6WFRGRjJkd29iRVdJNzAyckRR?oc=5 |  |
| esg | 임팩트온 | 이웅희 위원, "ESG 공시 로드맵, 당정청 조율 단계"...상반기 발표 목표 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1FSV9UekJiTzFXSUd6SWYxOWpyY3RIMkFSajZFVC1GYWJhRjYtd3JCTTBkbEpQMWJkcWNpRjN3LV9HSDBCWnFlUE1BbTJpQTdGZDBfV2pwZV85SWN2YXJNN3Q1WmhaODlYYUE?oc=5 |  |
| esg | joongang.co.kr | [사설] ESG 공시 의무화…기업에 부담 떠안겨선 안 된다 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1hOUU4ajk1NHRSRnpIR2FqQ3FvWjNqOEJFc2kzZW40bjljbzVTdGg5d29zNkpQcTQtSWRMVkhsXzc0V1RWc1VsRWllN000NmtwS0NHT1Vn?oc=5 |  |
| esg | 임팩트온 | 한정애 의원, ESG 공시 의무화 법안 발의…사업보고서 공시·제3자 인증 의무화 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBvTG5aUFpieFNTQTRBMzNjcWk3X0tjQWlmYWdtT3A3SkhwcUhNZzdqLU5LLXBTeVllZk1IMkNEMGNyanRQNFh6cDlRZmNBZG9GX3RTUk0xZWprZG9icUk2MjBzOWZTMDhQcnc?oc=5 |  |
| esg | etnews.com | [人사이트] 박광빈 엔츠 대표 “상장 기업 ESG 공시 의무화…지금이 준비 적기” - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE5FbVZkS0xHcTZYNFNRYzJqZUFoeTJiUDRuX0dCR1gzN0pVV0g4eFlVaDlyRmxoSXRDcmZPMGNwY21wVmVTdmpiQU9iWWlCUQ?oc=5 |  |
| esg | 임팩트온 | 【데일리 ESG정책 브리핑】ESG 공시 로드맵 확정, 무인 자율주행차 안전기준 마련 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBUNkxVMHJJQmdhQ1JkVTlRbGxqcl9NclhBeHMzWnVIbWlTWVRXLUVsbm9uektFRm5IUDNTaUUzMGpFdE85em80V3p4X2pQMmdQVWsySmZabTZTeVFMVkpRcGwxNjJJVGVSMmc?oc=5 |  |
| esg | 한국경제 | ESG 공시 의무화 시대, '데이터'가 수익률 가른다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1ETFBnRTJ0eEttX3pfeU9UeE9CSHl0UnQzX3lhenlxVWllRGVQUnV4RDZLZ3BZTzg2WlNTLXNUSHJoWTl1eUl1NjBYd2pPVnc3SzhuTXlNaGZUdw?oc=5 |  |
| esg | electimes.com | ESG 공시 로드맵 확정…10조 이상 코스피 상장사부터 의무화 - 전기신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5XUnhUekpXVlVFZEFuR0ZtdldTYlhvX1A4Yk84UVZqc0xCLTVYQVlTT2wwLWZRUkNGb0FpWTZaeEJzUFNXWVpwYlFJQUhvTmR3aEtOS0FKeFVvQzBiVGJObkF4X3phc1VScmJMQdIBcEFVX3lxTE5HcHpjSzJTMnQyakNLT190LUVLX3ZGNXM0LWJKVzA1cXlHcjhVc1dWY1V4OGFrcG42REdfMWJRVmlXVUcwZ2JYTXE5ZE1BamduRllrbGZReTBqbjRUeWVQZUl2cEdfZ09CRVFRemlvS3Q?oc=5 |  |
| esg | etnews.com | '자산 10조' ESG 공시 의무화…상장사 부담 커진다 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTFAxclQ0TTYtZDdKc1VBMVhrVlhhZ0oycmdLU21rTHUwWk1UNTV0aUZzREZQa1FscWRVQU4yc0dFajJ4QVFpV1ZEUldBeW5YZw?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 확정, 사업보고서 공시로 시작...2029년 3171개사 영향권 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9iV29YRzlVTjJNb1JmalR6LTZLOXJlajZQeDdUN016eU1SSGNFZm9pWWVLYVhZcEk4OC1WejFaODdFZzFxVlF4aXpwd3pONHVncXp1UlBBQnlZanV6S3NJR19VQk5RQjZkbHc?oc=5 |  |
| esg | ESG경제 | ESG 공시 로드맵, 첫술에 배부를 순 없다 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBPX2hhTW1EMXNjREQ0VUNMX1JwMmNuWERxcm5QQ25RMkNvM0VaTXR6aGwwVmtvcXF1YnY3aWYtUGtsNW1ibFJ3QUtETlVEZ3AxU3lwU0tIam1XaHdvd3pTcXVBQ1BOYUktaWs4VA?oc=5 |  |
| esg | m.ekn.kr | ESG 공시 의무화 충돌…“글로벌 기준에 맞춰” vs “기업 부담 적게” - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9EWXdPc0xMbjZHaDlIS3JCaHlveDRwUXV4d0Qzenpud0gzdjRabWQzQW5zMmxyTVJzZmVqUTZYazRfb3h1dlcyaDJTNHJydGpNYnZsY3ZBQnhtVkk?oc=5 |  |
| esg | 한국경제 | 자산 10조 넘으면 ESG 공시 의무화…상장사 부담 더 커졌다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBwMjd4R2ZGNDZMejN3dFVaVy0td3k4LVRyMVBjZGw4RV9Bd1pGNWprbk1XVERmUnlYc2toaEZtUVNVRXg2T1BuQVFqZFpGdXRNWWgzQmJ4QnFEQQ?oc=5 |  |
| esg | 한국경제 | ESG 의무공시 본격화, 기업 밸류업 골든타임 왔다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBMMkdOYi1ka3NqWVdLWHZPalRkcWplcUhuOWw2ODJwSTF3SUtUd3AwTlhhc2ZQZElaczlkdjRwSnotLVFyLWtHaDRIdG9RcW12VDB0UlRNNFk5QQ?oc=5 |  |
| esg | hydrogennews.co.kr | ESG 공시 의무화 앞두고 '양극화'…중소 제조기업 지원 관건 - 수소신문 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5kdXpRWlJQTVRseXpxamJseDlTZ0NHOFNmRm0tYjFnMVhVcVc5RXR4SFRMUHVZZ3dLajYyX0pQMHBCWFlkS1FITkFHWmlxZlZ1eEljVWQza2Z0QjU0V2s2NXIxSF85RWtOSEdOMW9SU3XSAXRBVV95cUxPQi1BNnFqNThPQXhiQnp1SVlNTWJuYkhDMnBjTlJGYXJVX195V2hkbkpQSFpsQ1hLQlBsUTlRZHVJeE5jNElZY3NUTzhNT0pLeXl5d0F5R09rcG1INE56dE8xbnk0aXZqZFRnYkRBLXlSdjhmSQ?oc=5 |  |
| esg | 이데일리 | ESG 공시 의무화, 10조 이상 상장사로 확대…제도 안착 시험대 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9fZ280ZEZXcEFOWWxXV3Z5X2JXcGczQTRPcUNvTXVDdW5hQmlhZEVLTVhJZ0VRYnpJTHQ3cHdlMjg5QmlYZnBWN1BDU2hWZDlRMW5ub1lpMmk4QVFoODZpcndnVE1PcHU5Qmhsbmw1eU5iWHM?oc=5 |  |
| esg | edata.ekn.kr | 2028년 ESG 공시 의무화…10조 이상 기업부터 적용 - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9JT2doTTBTd2habVdUZVAwSWx6bWZnS0txQnF3SzF2U0ViU3d6TFMzOHBWa2FzMVBoUDY2cF9BRk1RQnZPekpZN2ZDMjdMYnNxcFg0ZjhFVElIY1FtbGc?oc=5 |  |
| esg | 임팩트온 | ISSB, 자연공시 의무화 대신 '권고' 택했다...10월 초안 공개 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE94NlVxeGhCUm9GM21Gc1Jibm1HWlN0dHVMb2ROYlJHSS1KbHFzNEtmT2JYc1lxS0ZGV3hFblc3cUFZUTBwZG5mMGRNY3YwYTJjMXVYa3ltbkxnSzR2XzNuMkJGcjJ6cUVVNkE?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 2028년부터 본격화되는 지속가능성 공시제도, 지금 무엇을 준비할 것인가 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFBjZ0hCNjdsZ18ySnhycVRpbW5jZk1CVkZrZzVVMnQwdUtNRW1PTjZEMjZDSGZCbXJEQTh6cWhfUmkyNWI5cHFNejczel9GVFpaMkhQWm5sN2l1RnRhemdR?oc=5 |  |
| esg | energydaily.co.kr | ESG 공시 '법정 의무화' 추진… 지속가능보고서 제출·검증 의무 강화 - 에너지데일리 | https://news.google.com/rss/articles/CBMickFVX3lxTE41X1hTNERSeFU0a3VfQ3duWjBQVTROSGxxcVFYem9MbVVnaTRfb3JtNGpNSmR2dk1RTmdOd0FPZGJkX2lPaWRnS203R2lYVUw4ZmFPc3JRVEtJUXk1RHVSNGI2YTRnZ3dNc0F3QUoyaW5NQQ?oc=5 |  |
| esg | CPA뉴스 | 2028년 시작되는 지속가능성(ESG) 공시 제도화 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9YWWlTdzE5aE13VmhNQk4yZUJtZ0c1OVFDSzEzTFdlTDM3WnlMTHUxVzVPMVdtTTd0RHNNUko4alpKZXJFcmVlM2x6elFHTmp0TDIzVjVERjdScWk4U3Uza2htRTJuNXBz?oc=5 |  |
| esg | lawtimes.co.kr | 금융위원회, 지속가능성 공시 로드맵 발표: ESG 공시 제도화의 본격 개막과 시사점 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVEVSX2pWYkx2QUFiakxBejZKeEE4R2NSUTdZTklmaDdSSzBldDd2ampaUnBadjlfWEgtU3FPcHBKNGc1SEM3b2tROFU4NWNZUzVpXzRvNEY1V1oyaHNfZnNIQy1IZjVoZHpHc3l30gFyQVVfeXFMTS1NcDE3Sm5xZVFlbjJ2ajJqVGNpWmRUVFM2X0tjM0tIdE9NSHp2NmtyNEcwc1JPU1o4MXdEVXJVWnJfdmJLN090T1JRU3JEai1aejhxMVhxQXpGdVJvY0xGSTA1NlJIcElPTUoyVlZnUFpR?oc=5 |  |
| esg | busan.com | 코스피 10조 이상 상장사, 내후년부터 ESG 공시 의무화 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1SUzNES21YX3JvS0hjM2RrSDRLMWY3T0VWOVBVV2k0UGZiM1NhalJ5MVltcHBPYmNqYlhPZzBuTDBPdDhBVmZOalo2cm5VVWV4SG5za3pieXg0c0J5OTRyMWp6NS1vOW0tS3V5NWM2ckNBeDhu?oc=5 |  |
| esg | greened.kr | ESG 공시 2028년 의무화…건설사 4곳 첫 대상 예상 - 녹색경제신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1nVjVuUEFfNndhRDNqdndTXy1VWHVwc05Xbk1zVFpCaHo4SjItamNJeWlpZE5faTVwOWlSb09iV2ROYVFHMHV4U3JzVlAwVDNiT0dVcWUwMkFVMldHY0dRQm92Y1V5ZWZn?oc=5 |  |
| esg | 임팩트온 | KSSB ‘2030년 병목’ 우려…“인증 앞당기고 스코프3 유예 분산해야” - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9hN1YtS0x6aXE5Y0xKZDRWM3AwTmpISnhXQWExOG5nTGdDbXhjT3pIRnduUTB0cl9wd1gxNzhmWFF6cDJ1VzNyWm9oLW52NG9Gbk12SjQ1Wnd2LVlRcE1ncEY1RTAwZFpuaFE?oc=5 |  |
| esg | ESG경제 | ESG공시 로드맵 확정 막판 진통...발표 5월 초로 연기 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Sd0U3WnpadDd3RUJXbGhrb001NW03SWZPYXI5SUlrX3VtVjBucGJDN1lYUU4taEpNSFZEVjVLaDJwRzNOcUwzSTBsV3JzVWoyZ01BeUp4ajhGbmxJVE9kOVB0NmpIa3RkZE1SQw?oc=5 |  |
| esg | socialimpactnews.net | 경제·환경 단체, ESG 공시 로드맵 '실효성 논란’ 제기…"국제 표준 준수해야” - 소셜임팩트뉴스 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5MWWUxdDB2Zm1PSWJWYUJ5aWZnc1pYWE1iVUJ5ekppZ1NrNUJBT3p2bzFFYUF1X0RCMl9hQ3JXSE5sT0V0alA3TnhTa1F2MVRFWldOckNVbzcyRWZYY1phcmthR3ZKeEN2ZmJraGI3eUU5bk0?oc=5 |  |
| esg | asiatime.co.kr | [윤영민 칼럼] ESG 공시 의무화, ‘지속가능성·기업 현실’ 균형 절실 - 아시아타임즈 | https://news.google.com/rss/articles/CBMiXkFVX3lxTFBBaFRTRG1qT2tKNnAybU10OGZZVWN3TW03MTNnREZBUWNCUkhjUFktZGRTMlp3eFEwR3VBcUdRb1ZGUmM4UkxlSi1YNlYtcXZkM0N2cnR3WGY1NGptQmc?oc=5 |  |
| esg | newstree.kr | 'ESG 공시' 2028년 전격 도입...'자산 10조 이상 상장사' 의무화 - 뉴스;트리 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE54SllKYmtLZ0JmSEMydXBsTmNZVExUSm9wU0JpeUl6bnNCZXg5S1JQdWduMTJ0WjhRbHBxOV9HYVhQbDZRX1dfZTF5YjVESkhaOGR3LVdwaE11ZjlL?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] ESG 경영의 주객전도, 보고서가 아닌 운영체계가 필요하다 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9tWktmcTYyVFQ0LXlXN01SNUFBUFB1S1MtY0NVaXVNMUpxd0d6aGFvd0EycU95Z0JzQW93Ul9OQllDRFBTcDFsUjdYZzhfLUVreE92LWFwSmtwd2tpaHJB?oc=5 |  |
| esg | ESG경제 | [해외브리핑] 싱가포르, ESG 공시기준 초안 공개...스코프1·2 먼저 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFB2d2RieWdDdXRHVU1aY2VlSkVIX1hQS2gtencwUkFZWVJwY094Yk0tcFlTZjliWVZ5YUhodU1McW5veTBNN0JRNTgtcDVqMG0tdjI2d0FzdGtUa1ZHTFNJeGt4eVhkaWdRQUV3cA?oc=5 |  |
| esg | hellot.net | ESG 공시 3년 유예에 안심? “지금이 공급망 데이터 준비 골든타임” - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE5iaGx6SGNQX1VPUDZ1cEJqcmg2T3FjM2JoRnV0d2hHWVRuYm8xaEhDd0FnVTItSHphSzVsWmpxd3djTVN5dWtGS0RtajZhTU9IT0ZySFFSbDh2R3pPLVFv?oc=5 |  |
| esg | entropytimes.co.kr | [황의 e법칙] 기후공시, ESG 공시 이제 법적으로 의무화한다 - 엔트로피타임즈 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE84OVItU3pNTmFmQ1lNdlJKM2hfQlYyemM1Y1VrZnFZOGh4Y0NibkpmdVA1WmNwYXczWE1iTXRVX0VBamxRbktBWERyZGpMN01kVnBrc2NYWVVReEZndHJtUEhMUQ?oc=5 |  |
| esg | yna.co.kr | 이억원 "연결자산 10조 이상 코스피 상장사부터 ESG 공시의무화" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBoQnh0am0tSlNDaGp3WlZvdHV6LUYyOWZYOXVkcEN4clo0S2dCYUJ4bmxROWJCZU1Sc2NQa2Jtd0hic0txM1NRaHo0dXlOSmxvWU9hWF9pR2VTZWPSAWBBVV95cUxQeGtfQmVIWGQ3ZVlhV2VRM19SbVRMWlUyWHBYMnFVLWlfbTdlaEE0VHpCQlR4dFI4VkxPV3BCNkNWWHlkeWgyTjdDQmtjclBfMWRDbmJETHQ0Q25YbkRJWks?oc=5 |  |
| esg | edata.ekn.kr | ESG 공시 의무화 충돌…“글로벌 기준에 맞춰” vs “기업 부담 적게” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5ud29WMHQ5RnNleWFLbDR2TFJfSzh2UXlZWjZoWndQUnp6NHI3NWJmaUlfOFgwcXFSM1liQ1E0MEZZZWhDMXRsZjhiT0g2SW91azQybGw1aGVDSUMxZ0E?oc=5 |  |
| esg | news.mtn.co.kr | ESG 공시 의무화 본궤도…기후·거버넌스 대응 주목 - MTN 머니투데이방송 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1ZYjdkVUM3UXFLc1I4MndSOGxjVlBTLVdzQUUtcEdaaU9JSUU3ZVNIY1RuSHRlX0JCMGZYa2NLQUNISG02UmlCWEYxRnBZblB2ZnJVZHhpcHJZejlDcl9TM2Z1QW0?oc=5 |  |
| esg | kbthink.com | "ESG 공시, 홍보가 아니라 책임"…2028년 의무화에 재계 '긴장' - KB Think | https://news.google.com/rss/articles/CBMickFVX3lxTE5abVIyYkJSajVjMEhXZ21uVFl3WThTNXlhVDlobDBIWVBZeDBiVzdDTWRzOU4xVFktVFdpWm9WVHJ2WXVZclRKUjNZX3B6NEgyUnhrR0VWZUdwTmZsSWVydEdxU0s5V0ZxNUZUR2ppdGMzQQ?oc=5 |  |
| esg | zdnet.co.kr | 코오롱베니트, ESG 공시 의무화 앞두고 통합관리 사업 확대…공급망 실사까지 지원 - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTFBWM0xPLW1iR3p4UmM4NkgzZTk5U1cxY0VoamZ0LWZsQ0JwM3ozdTBnbmQwamt2SDNpZy03VHVCOTkzeEhwWHdzblNXcU52dGxtY0Q5Z3VB?oc=5 |  |
| esg | seconomy.kr | ESG 공시 2028년 의무화···자산 10조 기업부터 ‘탄소 성적표’ 공개 - 공유경제신문 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9qMnQ5d3NHZXBuaEV3TV9nbUVLaW4zQ0VvN2owejZfcW1ZVHM5WmRVSVlJaV9XcEJFQzBXSE1TTmRjQzA0S1o3bDRkaUQzWnIwcTBXbFhMUTdCRG9lLVhfbG5tb3FqY3RmMUE?oc=5 |  |
| esg | safetimes.co.kr | ESG 공시 2028년부터 의무화 … '그린워싱' 책임 강화 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9ya3ltZnBNSTJMSjlvbmdSRHdCV243TTl0WGJXYXhMY0xoN2YteEdETDhIcVhIR2pqLXEzbU9TcmsyZ0pkWTJDOXYxMzVQMTh5TExOcFFhRERVOUV5YmdFNUU3X3YzWlFLS2hpR1Aya9IBc0FVX3lxTE5GYnNFWlNVc0RaN1lWVjJyN2JOdnRuSk5wQ1RpNzdxeHI0WDV5OUo3T0pzbUNQQ0FEb2dQOHR3bXJhQ2syYU52VUJyMEl0MGYxclJnampIZkdVQ01kM1hWVGZwZGJCWTkyNGNyT3dTVlVVSFU?oc=5 |  |
| esg | peoplepower21.org | [기자회견] 반쪽짜리 ESG 공시 로드맵 즉각 폐기하고 법정 공시 체계로 전환하라 - 참여연대 | https://news.google.com/rss/articles/CBMiU0FVX3lxTE9ZcW5FS2FNNVFac3l4ajRCb2EyLW9tLUhEY2Q5cUp4TzBZN1ZRTk5LTDhYTGNGWUhlODFETXlDUktGeTBDQlg5bHpXSkFsTUVIRGNN?oc=5 |  |
| esg | ESG경제 | 이억원 금융위원장, "ESG공시 일본보다 적극적인 안으로 확정" - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE83TWVDTHh5Y091YkphbVBfemk1R01QbXE2RXh3dWowb3JvTDBZdnhJVTZWZnZFWC1Ld2tXcUFnc2o1b0pXQmlFN2lNZlJGRS1LTUpfdW9kN1dvVVd2OHI0bnFNaU1GUTZINHdYVw?oc=5 |  |
| esg | newsfc.co.kr | '자산 10조' 코스피 상장사부터 ESG공시 의무화 - 금융소비자뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5renNiRTJnemsyc0NGTFdta0M4N1NiY0ZfZDcwbHY1dzJYSXRjaHRxMkpOZXVtT24wdXRYQ0NpVWxLTmdoSllyVFE0REc4cnNqQ0Z5RG5xUnZGMktCUk5McFVkd2hiRnBJekE?oc=5 |  |
| esg | lawtimes.co.kr | ESG 공시 제도화 관련 이슈리포트 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5EMkpMWHJyY2VNTVVVNmtTY3kwZWZYWVZiVUJJckppUG1jVXVKNTgtVVNNUUR3ZjhRM1ZET1lVQjhsRVZsRUhiSUdkSTg4Zk1zbURTVWRoYXNrc0hzMjFmNFI0RDhqSDlZNWU5NGFR0gFyQVVfeXFMTjVFZ25veU9tNzdSeXRNRmFEc0t5MlY0ZVBOaV9mUTctZW1JeG5DNnA4amE4TmZRVEFxa2FfN1RDNkN2ZmkzVXNpeWk4V21FOXdYaURLWmc5eTZ2SE9nV3dScVFzM3JmTVNsUWlvSjZkZTNn?oc=5 |  |
| esg | ESG경제 | [ESG 신간] 'KSSB 법정공시 전환 2026' 실전 가이드북 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBrUzRGU3pWdmpXamtLdlFab3psaXNSNWQ4UzVhTm12SDlsNkt1U2xxVFY0VFVGY2JScGxPX1o3cGRaY2JqSlJWT2QxRURKSGItTWVyLW4zY2h6bTNRYy1EOS1YUE9wUWJxamd5ZA?oc=5 |  |
| esg | energyprosumer.info | ESG 공시 의무화 대응 전문인력 양성과정 확대 편성 - 에너지프로슈머 | https://news.google.com/rss/articles/CBMiTEFVX3lxTE96QmpoQXJwVXRPcnlwN2VrRFZZZHpzSVZ1RzZiV2haajRTRmxDZklkRGVkVFhmRWszWmM0eE1JLUR1T1JqOTlVSHc3dmM?oc=5 |  |
| esg | 임팩트온 | 【단독】청와대, 국민연금 CIO 긴급면담…ESG 공시로드맵 전면 수정하나 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5EZEpERUZyWFJJZUd1dDY4blhENWMwajk3SU9kcGVzeDlsUzRLOG5PVkdRUTJEVnZITHNZcXZtNm1RN0l2aXpuZHQ5a25BRkExOVhMODV6czRtNjJDb2htbFJHQ3lrb214Umc?oc=5 |  |
| esg | bizwnews.com | 'ESG 공시' 의무화 앞둔 제약·바이오, '스코프3' 기준 마련 필요성↑ - 비즈월드 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1LeGhNM2VieHAzRGFlamR3YUJSWUFPbXZMbEhxbUNfQ09rcHJLMWVjdm1MMGk1bGFRTEYzUkplUF96alhzTTZETTgydU00SFF0ZEVGLVpBVlBQVHY4S1otTDdvZ3U5cEhuNVV3?oc=5 |  |
| esg | ddaily.co.kr | ESG 공시 2028년부터 의무화…자산 10조 이상 코스피 상장사부터 적용 - 디지털데일리 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1YUXNzRnlKOTl2ZEl1M2ZZaUE3UzFEUDdzM1hpTS0wOVZmZU04OGc1LTFLRkFyTHI3VVlVa2VHVm1CMnByMHF1d3htY3lmZXhsN0k5M01aRWVmQ1hDWEsxVzJlU3U?oc=5 |  |
| esg | ESG경제 | 금융위, 지속가능성 공시 로드맵 이달 발표 목표 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBIM3YtSXZjVkl3M0Rya2hPZWNjUlNTUGFDR0FXbTlfOG9aVkljRE1fUzJtMUxGb0c0UW1wUFpkbDJGME43MTQyU1V2Q2hpcXRRMUd6ZDUwb3doM0FxdzRPaGlUYlcwajhOZktSSg?oc=5 |  |
| esg | 머니투데이 | 당정 "2028년 10조 이상 코스피 상장사부터 ESG 공시 의무화" - 머니투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTE40a2ZmeHF1WGNwZjdZd0h4ZE13RXctbnpaOVZRTW1HdUxoTXBKTTZLTHZva1dJd1BKMkFMUmdsQk1aWDNxRGZrQXNNNTRJaGJ1N0E3YzhNNmJZcjdVSExMejZlTFRxUGZmYUtWR9IBckFVX3lxTE5HS2J3QlF6WkdwdWl6OGtDMVZGUm5JWkVVWnVCY3RJY0xCeUpmNFNpU1g5Mkg3Z3lTMWFoQmJTM2ZVcFl1RE9uOTRJbWRGWklsZlU3X01BeHAzaE5iMjhUaEVwV21haVBVcEZmSVljZUJIQQ?oc=5 |  |
| esg | 한국경제 | ESG 공시 로드맵 초안 공개...쟁점과 과제 남겼다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5fUHhtNHpadHZiaHFKSWx1V2Rkd19hZzhkUkp1b1dIUGpMc1ZFWnZMMzhtcjg4cjhTeTNnNlpsYzhRZFNUMzlhN25mbURURVhjT2JvcVVqZUV0Zw?oc=5 |  |
| esg | ESG경제 | 국회 정무위서 지속가능성 공시 로드맵 후퇴 지적 나와 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1GcHI4QTVOSEY0VUcxaXJEZzNSWW1wU2VRaEZYNXpwMkZ5Zk41aGpVWm1nSmJQLWdtRDU5dlpaZkwtTG9xNEdjaV80azh6Y09NOGZTbEp2UkRqZ2VLaUk5VzNRSkU2ZlA4c3pXOQ?oc=5 |  |
| esg | ESG경제 | [단독] ESG 공시 2028년 법정공시·2029년 검인증 의무화 법안 발의 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5IMl8tNnVMY0FDVnRMSDRSYkEwX29od3lMeXg5Q0tVX0pVbEx0VW42Z0d4TUF5elRZaG12UC1qTUlqeXB0QmFHTEs4LXpnNjluMUNPcnRERDYyQ1l5UjNLZG1DM05aTk84OC1ocQ?oc=5 |  |
| esg | biz.newdaily.co.kr | 'ESG 공시' 2028년부터 의무화 … 10조 이상 코스피 상장사부터 즉시 법정공시 - 뉴데일리 경제 | https://news.google.com/rss/articles/CBMie0FVX3lxTFBELUcwTnlJR2FLSEEzMURnNm1KQVVUNER1QjlWMG5oWURwaEVvTGw3UEJaU0dXMzN2UzNJSWxuM0h4ZmZVQnZibXZvOTRVTEpwencwSFhPQ201S21WYmJidTlLQmZDUWlxby04bkZrTzhnQ3h4dnh0WFVFUdIBgAFBVV95cUxQZndDcUlqNzdqaHo5N2otUUxDTV9yNTFfNVZVUG5wTzFnY0lweUZoUWIwYmtySVE4SkVUd0p6RjhtQU1xZzVqMUE3VzdJeWNmejJaSnlUUkxWRUxJQVFmNHBxVHdDV2Vkckx1MlRld25NMVl0eXNhTFVhdy00Wnpabg?oc=5 |  |
| esg | seouleconews.com | 2028년부터 ESG 공시 의무화…“자산 10조 이상 코스피 상장사부터” - 서울이코노미뉴스 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1uXzhoQlR2VmpvZjBVaGdmZ0VkRHZkSEhOZjBycjVMVjFOb2E0dzFfaUJFTGUxc2NfTThwaE5QZ21GZ0RYSEpmWjhaOFFha1g0OXZ2ZS1IT1J4eEZiWWQ1OUtuMFhWb3BqcHhZUjZB?oc=5 |  |
| esg | netzeronews.kr | 닻 올린 'KSSB 법정공시 전환' 실전 나침반 "눈길" - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1XdmdXS2VwaGRQaGI0Zi16Zm40bkZYOHZYX1A0VDJmQkYxUEFhUVpkRHFocDdfaDAwTUNmd3AzWEFhMVEzdExpZzUxbVFjdlhNcmVwOXhjYUplUno0V2UwOWRqVUJBUWNNYlE?oc=5 |  |
| esg | steeldaily.co.kr | ESG 공시 의무화 앞두고 전문인력 양성 확대 - 스틸데일리 | https://news.google.com/rss/articles/CBMicEFVX3lxTE9BWnJtOER4Q3gxV0JrNS10U244Tm9tQlUzcVVmZVVPdGtsVGptb0ZHb3VZNmlJTkhFUmRqOUJua0UzZmNMZUR2cUFfZDhDYzdSNWo2VVJKWVJKVVVJWXFHSE11WFVjbzZidHRBQmJ5VUnSAXRBVV95cUxOVmtJemJMYmNmSnpiOUNLdGw0NU9iS1g3NHhUVWZ6bnhDQkNWVGFpbUVLWGpPRUF5d2JJdHFEYmlDSHFzeXNTaWFPdWZaUVNtd21pZWJ3aTFuOXgwM3RFN3dIMDVxaTFpeXFvY09KOUY0TlpGZw?oc=5 |  |
| esg | dailyenews.co.kr | 2028년부터 연결자산 10조원 이상 코스피 상장사 ‘ESG 공시’ 의무화 - 데일리e뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5hMk8zYmhVcnF2ZkJsNjF3NDNJbkc1emcydW81Z0FyNGN5RmROVkgxanVqTjVuQ1l5WDNxTHNQRDBoYUlTbEJLWFVJcDBUXzFRYmtXeU40RndrZ3ZnaGtHUV9IU2hXLWJPMTVRemk0OA?oc=5 |  |
| esg | 임팩트온 | 스코프3 추정치 줄인다…에코바디스, 공급업체 실데이터 연동 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE80VVdfcHFzTXVLN1JTb0pZNk44cXQybm1wZ1UyeEluSEx3TzBabG0zUmhfTFd3T2hNQlJoS05PZXFBb3Q0UzV0Vl94Q1VkTjhFbEh6TVcxTE5WbkRTRldMM0VLcEhtWUdJZmc?oc=5 |  |
| esg | hankookilbo.com | 당정 "2028년 '10조 이상' 코스피 상장사부터 ESG 공시 의무화" - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE4yWXJVNm9pOHdLemdOMlZvX0VpRmJUUVREaXhUR1RNamVHRHY5YS1HRGtkT25yQWprbk5EUVZJdVFHcDdYRnk1M2hEUkIyemtPc2cxR2hJTDdZWld4YXpKdFE5RTRQLXdLWC1EMkZn?oc=5 |  |
| kifrs | 한국경제 | 회계기준원, 지속가능성기준 자문위원 10명 위촉…공시 이행지원 강화 | https://magazine.hankyung.com/business/article/202608126865b |  |
| kifrs | tfmedia.co.kr | 회계기준원, 지속가능성기준 자문위 신임 위원 10명 위촉 | https://www.tfmedia.co.kr/news/article.html?no=206420 |  |
| kifrs | 임팩트온 | 기후위험, 재무제표 주석까지 들어온다…회계기준원, 공시 사례 공개 | http://www.impacton.net/news/articleView.html?idxno=19406 |  |
| kifrs | ESG경제 | 재무공시와 기후공시 연계 강화...회계기준원, 기후위험 공시 사례 제시 | https://www.esgeconomy.com/news/articleView.html?idxno=15878 |  |
| kifrs | tfmedia.co.kr | 회계기준원 IFRS 20 간담회에 에너지 기업 ‘쫑긋’…IASB 부위원장도 참... | https://www.tfmedia.co.kr/news/article.html?no=204787 |  |
| kifrs | 일간NTN | 회계기준원 지속가능성기준위원회, 지속가능성 공시기준 첫번째 세트 의... | http://www.intn.co.kr/news/articleView.html?idxno=2049269 |  |
| kifrs | tfmedia.co.kr | 회계기준원 KSSB, 지속가능성 공시기준 첫 번째 세트 의결 | https://www.tfmedia.co.kr/news/article.html?no=201983 |  |
| kifrs | 매일경제 | 국제회계기준 해석委, 일탈회계 관련 기준개정 필요없다 의견 | https://www.mk.co.kr/article/11489251 |  |
| kifrs | 이데일리 | 한국회계기준원 "국제회계기준 해석위, 일탈회계 극히 예외적…기준개... | http://www.edaily.co.kr/news/newspath.asp?newsid=04060646642397208 |  |
| tax | 조세일보 | 채권최고액, 순자산가액 부채로 볼 수 있을까 [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575604&class=7&grp= |  |
| tax | 조세일보 | 부가세 '0원'이면 세금계산서 발급 안 해도 될까 [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575492&class=7&grp= |  |
| tax | sejungilbo.com | [절세톡톡] 매매계약에 따라 상가로 용도변경후 양도한 경우 부가가치세... | https://www.sejungilbo.com/news/articleView.html?idxno=59962 |  |
| tax | 조세일보 | 父 먼저 살던 임대주택에 자녀 전입…특례 기간은? [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575258&class=7&grp= |  |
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

## collect:tax_subject (53건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | news.kbs.co.kr | 1주택 종부세 공제 ‘거주 14억·비거주 12억’ 개정안, 국회 통과 - KBS 뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1jOWtRRlUtRng2QnVSak5jaTdkT1YxeVFmNnlGSE9iX0M1Mkp2VHdaMG5qTlV0TXpacWtlUUsxVExZTkpNeTVqRjZtRHB2ZDBxZFFlNFFaUUkyNGM?oc=5 |  |
| tax | 한국세정신문 | 한국세법학회, 16일 창립 40주년 학술대회…'판례 발자취와 새 과세 환경' 주제 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5VYVZIbGVvazFxRkNyRjcxMnk2MFY0SHYzQmNNYUJGb0E1SjVXSWtWNmRpZmc5Z1hZVmNBRlJUQ0Vwcmp4MjZUYjFZSDlqU000QWx3ZTBkRjRkSUFPTjROUy1lQnc?oc=5 |  |
| tax | webzine.kacta.or.kr | 세무사회, 2027년부터 바뀌는 개정세법 담은 ‘핵심개정세법’ 국민들에게 공개 - 세무사신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE54cVJsbUJRVUV6VzhNZDdERmNhTEpTZXB0d0hZaUlqQWZvaWEta25nek5vNDVyQVJvRnlnWTdOT010NHhMT3ItM2VyYldiOFlLZjNKRWRjN0V5eF8wN3UtTk5XUGtyZEU3STBiS09n?oc=5 |  |
| tax | opengo.center | 2027 새해 이렇게 달라집니다 — 제도·세법개정 총정리 - 열린정책뉴스 | https://news.google.com/rss/articles/CBMia0FVX3lxTFBzSVB4MWpKVjQyLVRfbElFOVVPaVNiRjBvSVZXTnZ3XzdKRWxxZkZQUUowRnZWNENMN1d3dm5lN1J0TVhnbW5nWFBZdHNYVUpLQ2xKNVRLblBkdFZ5bmUteXptUk5ta1VtbWlN?oc=5 |  |
| tax | yna.co.kr | 野의원모임 "부동산 세법개정안 수정해야…총선 연계 안돼" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzdXhCa01adXlFOGFCRVBMUkJIZW9EU2I3M0JjXzRsZ19Ka0tyQzlhdXhSS0NVSWR2akJlbEFkdUR3V1d6bXhqSlUtN28yTmZ0ZEJpZFRXTzdueDDSAWBBVV95cUxOT3hOTTBjTDFveG83VGYtWFdUZHRXU2Yzbk5FT0tlbUxranYxQXZnOG9nWXQ4cFMxY2Q5Vmk3Sm93aV9HVnFUY0VHWUg2cEU0V0FYd2tsajhxNEFIc3VsaEY?oc=5 |  |
| tax | donga.com | 국힘-개혁신당 “세법개정안 철회해야…다음 총선은 부동산 심판선거” - 동아일보 | https://news.google.com/rss/articles/CBMid0FVX3lxTE9NUjFGS2pzLXpPNHBCRjBsUWUtcXdSZ0RVajdvSDgwQ0FXNHI1Z0RtR3oxVXVMZDh0bTV3cU1rUnZ0dzczbVV2cnFmNFhjVVQ5bUsxZ2R3THdVcHdfakxNLURnWHhFbXVreGZranlfVEg1Y25NNlNN0gFmQVVfeXFMUHQzdkRLQ0YyOWs2VzNpNWtTSUxKRDBpVnNpdlVZR0NGQmpyZ2I0amtzNTBpZmZrVTI4T2FKZnJRTkVfeWJMUlgwTGJzOHJvYm9qZjd0MElTaHRRdGFVaGFCVnB3VkdB?oc=5 |  |
| tax | news.koreanbar.or.kr | [국회단상] 세법개정안과 ‘거주’의 정의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBYUmhtbTZ0UFVnckgyalZVakZIbTR6b0RoY0ZkckN0N2RvYzZYVDU4cUVpOGtKT1loUXB1aXhaSUFXMnZmeGw0YjQzbTJpR1NZUXRKVmlsQUl3N1dyemVwckk0eDdMQmV5ZmR6dDdTaw?oc=5 |  |
| tax | lawtimes.co.kr | 2026년 정부 세제개편안 – 가업승계 관련 개정사항 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBBNGJIZVlYa0tTNmc1NF9hYUZBVzVIcFRDc21aV0NUOTdtbmF1Ukw0VDQxNUY2T3k3b0ZQbTMwNGROTGpSTFdrTHZpT0JmTGR6NS1IQmQtYzF1cEpLLUdEY2h2WWFmdzk3UmJKX2930gFyQVVfeXFMTzNRUzY1VTZGZ091OHFLRzluTTJVQ2RLQmZENTVQNl9uZlJpdk5abXI0a2VmRlc1d05sUUduZ2d2akdfbTUwUUNCWW5hdGYwUnd6YmtGZGpVLXcwZGsydGhjMzlQdDlkS3pLT3kzeHhNZnhR?oc=5 |  |
| tax | newsis.com | 세법개정안 관련 입장 밝히는 박수민 의원 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1zU1RabUZhMDVpYzNPUG8wXzk0UEtlSXp0d1FCR3hxSk5SQ080OG50SG14VElTWGlPQ3QxZWVSb21EWkNxdjd0dHNIaWFwNFNraDl5V1dRTkYweGFDb292cQ?oc=5 |  |
| tax | yonhapnewstv.co.kr | [속보] 조정지역 일시적 2주택 처분기한 3년→2년 - 연합뉴스TV | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE9rcmtUNUlhbDJrbW9LMUQ5N1M3cDAwWDNDS0RIZHYzUmh2YlcxNVh0OGlhQlZhM0JqaThvUVhKb2Q2dEdtUnA0b2pacDVXNjcydEZfOEJ3WGVjVDRnd0hpb2hhQjVvX1k?oc=5 |  |
| tax | daenews.co.kr | 정부 세법개정안, 세수 얼마나 바뀌나…국회서 여야·전문가 토론:동아경제신문 & daenews.co.kr - 동아경제 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE9FcWU2RXNFenNRUnYyVUVzdFVjZHdvWGJhbEw2c2VWc0NmaWh2RHV5T29iRUlyVGtseHMyRHkxRlN3RG84QlHSAWJBVV95cUxNc2phRE9Fem1ZUUdTTndwOTlpNlBXNGpwVW1MTEhDeFhiR1hpNWVFU3pkVzFaUEh2UTNSLVJxSjhXdHBHTXNGRGF4TkZTVnVSc2pGSVBSeG9ZeERnNnd5QlBSUQ?oc=5 |  |
| tax | everynews.co.kr | 국힘·개혁신당 '수도권 주거 혁신포럼' 의원들 "부동산 세법개정안 전면 수정하라" - 에브리뉴스 EveryNews | https://news.google.com/rss/articles/CBMibkFVX3lxTFBFN2ZhWEk2ZTZqcnNhTWdaY0g3WDl5V09BWkkzZ0EzOWFWdVJPWDlPd1ZNUDZoUGhVSHpnSE41b3c5eWhfVUdESFlzNGhZdzh1QVJLUlk0aVF3cmZJSHNVV3c5Z3hsTnBSbWV6YmxB?oc=5 |  |
| tax | busan.com | 국세청, 재경부에 건의한 세법개정안, 반영률 18.7% 그쳐 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTFBKVUtHdkhVdjJxdHpONlM0VVhvQ0dDRktsMWh3UVdOMk0xbG9ZZjVpUUhYdk9LM0M3V3ZsZmtkV000Zm1XTEtybzJGem12bXUyTkVaQ3h4UGU1SXhGMWxiODl1N18zWmx1TWotSUpFWXppYXNK?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 수정 요구안 전달 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFAwUWVzQmFieGFSZUNxTEkteDhXSHdaMXEwN2tjX0o1TWFqaGt0VnlTQmNIX1YwRnNVbk1DVEk5UTZUZUtNSkFvVDBDdUZWVHZoN0V5cTVxc2FMS0XSAWBBVV95cUxPVF9HUnBTR25hQm1GdXFCMHk3Y3RydVgyZW9PRjAwakRfLWRYTlV5LUhWMDlOU2MwektHV0U4S1BxYUs3MUdyZm1WazdJNFVNR2xsTFNsYUdUMzVkWlpybEQ?oc=5 |  |
| tax | 한국세정신문 | 한국조세법학회·국회입법조사처, 30일 '세법개정안 쟁점' 추계학술대회 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1yMHdHRnYwQWhEN0s5V2ZxNG02aFloamNqalgtc19vdFNwQjI5UldRTXhtTzhyeDB1ZVNiU0FObndnM1p4WFJtWV9scnIyRHJwa05iWHF0eUtuUzdROTllOVNuMWE?oc=5 |  |
| tax | lawtimes.co.kr | (사)한국세법학회, 학회창립 40주년 기념행사 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVy1RLVBsSlYyTTVYYVFHc3Azb0xMYzQ3T3FmQ2wwU2IxcnlnYks0Nzd0UktwRjB5azVtbmNPYlR4Z1JHV0t5T3BiTkNDSVNubjNpRzFib2huVmdfeDE2YU9kcURXTFlaZzVKOU1R0gFyQVVfeXFMTTRtSVVZbW1zM0NlamJIMmJ6UlNyREZsWlctVW15SmdIaHpyakItMXV2el93cFRJc21CYUZ3VnRkU0pwQUlENFE3ZkZ1YXBlU1VuLUdyT3M2VWktUGphVGNrLUNIRXJTTlRGZndkRHNxY0lB?oc=5 |  |
| tax | newsis.com | 이재명 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFAyMk85NzNCbUEzZlpNM01laHVPdlk3OUFwcVRWODVIOGRiN2wtUmFPdEk1cjZRdTJzbUZPa2RFVTBjbmdoYXRLQ2FDSTJkNHZQWFYxeVNkVXlpTFF0SzNMTw?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 수정 요구안 전달 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9idkNrVVNVTWE1OWktdkc0M3Y5SW4tUUJnNXVNZ0UyakNlalR2RENhNTREMzNMZmVVU0Y3dGhNRm0tNlNCb19KOU5iSXQ5Q0pGa3gycmhka0tFa1HSAWBBVV95cUxNM0NYSlpORG9NNnpPNzFIRGJ6TndjTWh5TXZJVkU2YktXS285N1llWk4tSWhPSngyeU9KeFI3ZGM2UGs3WVNKd1hTWUxkb3M2Q3BwUG5FQmNjZjRMSG53VkE?oc=5 |  |
| tax | edata.ekn.kr | 실거주 1주택 종부세 공제 14억원으로…오세훈 “1주택자 노후 사다리 걷어차” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5xUndqSndoajhCaHhQS0YtNXFndFBfZmtqTjg4WElmdFNlTGFwR3BCMmlTcmdnUjVDdFFfYU00VkJOTUpwNXk4anIzMnptcGdhVHlQMGR4YWotWkRQbWc?oc=5 |  |
| tax | nongaek.com | [논평] 내년도 예산안·세법개정안, 공평과세 외면하고 복지지출 미흡 - 논객닷컴 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE80b05USlEyX1ZjUzIxS2RCRWxVVV95UkRWMFpkRmhlOTNyY3FfTEMtZ3pxZXcybUJmTDM1UDRxT1UyX20xUUlPZVdzRWFIUVpTR2NyVHhxdW5ndERhdnFSOFlVR1dUalHSAWtBVV95cUxQRHg2TS1nUk1sMV9QYUFfSUNTbGZXUHIwc1ladllUSW45THhURmN0RC1qZFpZVjBmZGNrc202bVZUTXdHQTA4U0FHWmVQYWdkVTdUSExwc0xvN3Zmb0tqamJZSGZhakxOSGtIVQ?oc=5 |  |
| tax | newsis.com | 수도권주거혁신포럼, 이재명 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFAyWjFiZlRDZjVhTXV6Zjlmc0tjMGI0N0VnV01MUTZ6ajlEc0hLaE03dVZJclU3ZnBZcVRFRlZTRFg4N0EwVTlBb2M1ZzZXN3YtV0QybWUwd0FROTdaaUFYRw?oc=5 |  |
| tax | contents.premium.naver.com | [2026 세제개편] 지금 안 팔면 세금만 4.5억 더 냅니다. 등록임대 아파트 매도 골든타임 총정리 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMiigFBVV95cUxQWDlDRG51cXFJa0EzNEE4QzMwY1RIQ0IyanVjZ1V2ZG14Qzd5a2x1Z3lZRnU1b1Y2N3Mtakx0eUFHTVhnODNXNWlJYzVrVml3aFJmUzhiMmJSLTNJRjZCblBkRmZhekwyTjBtM1NOTkplVU01QkZ6NnBucnBZTnNrXzZ4Z3E3TktILUE?oc=5 |  |
| tax | sejungilbo.com | [칼럼] 판례 80건을 해부하며 본 ‘세법 책’의 변화 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5tMFlsREN2MC01T09YUEYyOGVwTmNfRUdCc1gzSjJzSHZtUFdJNjlETjYwRGZHRnVFeUNiNm9IbkNlSXluMXZoRFkyU3FsX1NqVFNCOGo1eW1oRTkwb0VocGM5cTFJeUZPX2lzZw?oc=5 |  |
| tax | news1.kr | 수도권 주거혁신포럼, '정부 세법개정안 수정 요청' - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTE91YzhUMk9HQ2VaSkRfTTJNZVZvT0Z5Y0JuaGhXdXkyQTc0bWxyMkZCRnZpX05vUzV0dzdNZnZ0Q1dVdV82cTFoWjN4OA?oc=5 |  |
| tax | m.ignnews.kr | 고동진 의원, 부동산 세제개편안에 강남구민 의견 반영 촉구 - 강남포스트 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE5xU0FuX2xzZWJrSHU3a3dQampWd0ZkeVpCSG83eGVodnJSbmdlb0dJSFdQcVU3T1VydGEzTllRMWg4Rk1FcDNEYjEyY21BclR0MGoxNWZrbW5WUHZLVzFhcjhjTQ?oc=5 |  |
| tax | yna.co.kr | 정부 세법개정안에 대한 4대 원칙·8대 수정요구 발표하는 수도권주거혁신포럼 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9tcWxhSlUxNmlLRVJ5ZFkyUGpISy10XzRyakdhVjdPbWJ3MC1aWGdBclNTRER4c1ZkT2Z1VGNZd2J6dWllSERZelduTUZTdHBmZ3JYSmhZeHpaTHPSAWBBVV95cUxOU3NqdDRxQUtTZFlxS0J2akhEZ2Z6UXY5YXd4MjFTclB1VGdEdmJ5cDZKdms4eU9kZDA1MmVnMnRoS09IZjItbzlYQjBxVVJ5dUFocDFuc0dfckdOdXRuN2M?oc=5 |  |
| tax | sejungilbo.com | 국민의힘·개혁신당 수도권 의원 모임 “정부 세법 개정안, 국민 이사 발목 잡아…4대 원칙·8대 수정 요구” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1GWWZObzhTMTA5b2lQbjdNQkFZNTQ1cmlDeVVWbEZHWVk3Y3JjNmk2Nl9MbTFyOG5UcTdNYm9pd3V2TWQ5TklVRVhRTzBhaVZ0b2J4RTl5TGczWVJJcUwxQWEtSFRvcVNCaXBVUg?oc=5 |  |
| tax | ytn.co.kr | 등록임대 내년까지 팔아야 세금 혜택...일시적 2주택 특례기간 3→2년 - YTN | https://news.google.com/rss/articles/CBMiXkFVX3lxTFBKMDcxcW12TExTQ3htQ1ROUDR2VWtnYVczSEZBZ3BjaThNcm9SUFVZNXVhUXJEcUxNanQzWWJSMU5FOGQ2cjB6eFVJODhfUzBLVDRrWWg3MVdQbG43TXc?oc=5 |  |
| tax | jodaleconomy.com | 중견기업 돼도 감면 이어준다더니…수도권 제조 중기업은 처음부터 빠져 - 조달경제신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBUNDkzS3JTN013WXdfcVV0S3JkQ3Itcng1UDF5UWFCMTQ3cWp4ZlBqUVZIXzZvUGZuRVJlbmxSajVrZGx6WGVKSzV0Rk1YMFZQeW1uOFFQYUo1NHN4cjg0VkJTWmxVVUpNNmZ6SGpB?oc=5 |  |
| tax | news33.net | 국회예산정책처, 9일 2026년 세법개정안 토론회 개최…세수효과·세부담 쟁점 논의 - 창업일보 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9idnJUV05GRGV0LXQtZU1sM3lDTUdGeWJnek1HRFE1M2RVV2ktdUZaVWRZSFpoa1hBR0NINmg4ZFVkbTZmYXpic01PSEtIZlNxTVdBVU5oN244SWVTZ2JMVzhqb0Nqb0Zn?oc=5 |  |
| tax | sejungilbo.com | 국회예산정책처, 오는 9일 `26 세법개정안 토론회 개최 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5RRXJZOHc1RzlVakJaMnltS2VRVExTb3l2UHFpeGctSGR2SFJXdFBrWHY1dzAtVW1ob0doeDFBRmo1QWFTRDFwajU4YU1PcVctb1V6YzZNVV9wY2pBYi1VOXROWFRna1UxMllfTQ?oc=5 |  |
| tax | sisaissue.com | 이개호 국회의원, 임업인 조세 부담 완화 위한 세법 개정안 발의 - 시사의창 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE44RFFsYXFzQjdnZF84OFRTZnh1ekFHdHJrVkV5UGludnVqODY1bTJKSk1QLXlUaFJnVnFldW9ncWlsQllLdGdqdG1heG9ycTZWYThrMA?oc=5 |  |
| tax | newsnjoy.or.kr | "법 지키고 싶은데 방법 모르겠다"…개정 세법 앞 해외 선교 현장 고민들 - 뉴스앤조이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9hU3p2LTdMRW9YcTVfbkxPV1BnUlJORUt6V0ZySFFtT1dJUXBZbGFwbkNCVGJIbGNMc2NvX2h1b3VTYzlCcWFMamo5Rk9iNFRGQ2VvSThsS05MSFktV05ma0U1LU5LOVFRSWVMUlp3?oc=5 |  |
| tax | jejusori.net | 미래기금 이어 세제개편...제주 세입 낙수효과 혼돈 - 제주의소리 | https://news.google.com/rss/articles/CBMia0FVX3lxTE9sMjYzMlVwSzJRMFhCSjFaZGxIZlp5cDFYVjNrbE9UVmdCQ1BiQlV3eDhzcEdyWTh3S3FqenhiaWNGRWctYTJwb0lmWkcxQU0xd3VQUFFpT2pOZUkycDRPMnlVWXZ2aW5BMmdZ?oc=5 |  |
| tax | m.ysnewspark.com | 윤영석 의원, 서민보호 '5개 민생법안' 국회 통과 - 양산뉴스파크 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBMcERheEx0RkRHaldhejlXeFNfZ3BBcDV5YndodmVOZFRZbGpuZTBRVnNSM1B3SU5tdTdPWDlTMFZxSEg2M1pNWm5LYzJrbEZwenoxSmd2MGsteEpIN2s4Y0tIb2thWVRI?oc=5 |  |
| tax | newspim.com | 野 수도권 의원들 "주거 자유 제한하는 李정부 부동산 세제 개편 수용 불가" - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFA3STdKZWkyUHFCU2ktcDMtX1JuVWdjSjhsbFNNZ2RWbDZKNVBsR1owWC1TSUgyRWxneFlLa0JuMEQzOE5LcW5QZDNzS1BuQ1M3Q29FQnpPeWlDdTJL?oc=5 |  |
| tax | nodongilbo.com | 국회예산정책처, 2026년 세법개정안 토론회 개최 - 노동일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5Sc2Zjd0pLdFN1WVVVVUtkSUMwRXgyOGNUd3hsU0tsT1ZzY181TmlFb2hGSFRNekNBYmVNYWQ3NVROZUtUbG11X09WMW40cFJCRXpzTmszR0dVMEFNQnB2UXVQRzFISUZqalNRY3p3?oc=5 |  |
| tax | ignnews.co.kr | 고동진 국회의원, 세제개편안 보완 촉구 - 강남내일신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE54XzItSHlHS3phcWJ5cDVhaGxZNWVBdVhVNzRyRHRnYTZXZEtTMkFTeXUtV1lraC16bUJqaURfMUhycjhNM3daWjNNUkVpd3dUV0VweUZTeWZieUxyMXlqNkQtMUtlWnVCX0p3?oc=5 |  |
| tax | tfmedia.co.kr | etaxkorea - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE11TFpocHZhTGRIa2hWTHFyQjdaOVBSOGxhQnVRdmZxQkZUTVRraEtqdGU2U2JZY2cxcUpFT2xIOHZxdy1DYzkyQktVT3ZHY0VsN3kzRXB5a1ZNYUYzcUk1TQ?oc=5 |  |
| tax | homedubu.com | 2026 세제개편안 재경위 통과…월세·청약통장·종부세 달라지는 8가지 - 홈두부 | https://news.google.com/rss/articles/CBMiQEFVX3lxTE9fTlZxY1FLSEM0VWFlMHlDMWhVRUdrZzBOLWt3UW5JdUJlV2prQTVYeTNzOUMyWFNZdTlJSmR5SWc?oc=5 |  |
| tax | koreapolicenews.com | 강유정 후보자 ˝보좌진 전별금 지급은 유권해석·판례 근거˝…교통법규 위반·체납 의혹도 사과:경찰연합신문 - 경찰연합신문 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE92SklxZVVCTzRLTk9BeF9mQjZEQ0ZJall4d1YzcGFodUtHay1DRHRyX0l0MkdVa2dWTi1KME1fZDdJcW5ka1dETm00bnQzUGVv0gFsQVVfeXFMUEQ2UmRwV05McmVZYzl2X2wycnFRQ2Y0emxvZVJRdVNzclF0UmZkSkpKaWE0cjdYbktRbVVQN3VMUy11ZUJGUVlEUUZ5ZUFKcmxWM3ZUeTFMVUt3MVZwNklIS3Y2YVNkUHFZY2py?oc=5 |  |
| tax | onseoul.net | 고동진 의원, 이재명 정부의 부동산 세제개편안 관련 강남구민 의견 국회에 전달 - 서울자치신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1BWW9URzFQSURrQ3RaRGVXWE1XeUM3LXhqTXZVNDB3WHRkaUxNMURkNnNHczh5ei1yU0VNU2FHYjNwQWRjN2pEQnV1Q3dDWll4Vjh4czlhLU1ZZndIdXpfQTNaTkU1ZXdH?oc=5 |  |
| tax | 파이낸셜뉴스 | 직장·돌봄으로 집 비운 1주택자는? 부동산 세제개편안 국회 '심사대' - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1OMTVoUnJuZDhsd0tfMUtmZEQ1cWdoYmx6OFl3RXdqbHhXaGZqeWhDZU9sSjJ4Zjh2ZU9rd0tGaFNxRHM1dmRCVFdxYVJrRnF2MVNfMDdvMUZkZw?oc=5 |  |
| tax | sportsseoul.com | 국회예산정책처, ‘2026년 세법개정안 토론회’ 성료 - 스포츠서울 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFAxY2luMmRVY3NUUEZNdkVZQzVPUURuSXZYRW1uU3EtLTFRcXRDUGp6WTgxX0o2NzNaamducGdHbENLYlY4bU1iOUZHNThXUnNaMGMtNHU1S2U?oc=5 |  |
| tax | speconomy.com | 민주당, 부동산 대책 TF 가동…세제 개편 논의 - 스페셜경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1MaHJHMnlyV1V6amNhbzZnM01tcS1qS2pEV0NfMjEwMjVxRUdLOW9qNlZkQzFxRWFQTldZMjZjaklQeTdwYVdqblBIc1RsenlZenM2MUFCYUt0QkJKc2p5azZWclZaUERxclktZA?oc=5 |  |
| tax | taxwatch.co.kr | "질문은 고쳐주지만 세금계산은 아쉽다"…세무사들이 써본 세법 AI - 택스워치 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE5Zc25UbWgyV2liWlJoeGJHZW96S3NMakJvVl9DVndwUXZocXRNTldqUUg1c3JWMl9rcW1LYjBMWTZYRHFQRGRqZUFVTl94d1g5TGRBUkQ4Nlh6d0U3NnY0ZTN4Yw?oc=5 |  |
| tax | asiae.co.kr | [세법돋보기]가업상속 개편에 與野 제동…가상자산은 추가 논의키로 - 아시아경제 | https://news.google.com/rss/articles/CBMiggFBVV95cUxOUGkzT0doZG9acWxfZTBzMGs1N0J0SEh3eWVSNHJmM0tjc0stODN0TXc2bTl4MHg0MU5pZmZPbGVkZVlMMTRRNEZfbUd5VzB0cWtDNFpiZ29KR0hBSTBaQlREYzNSYWpEZnJ1ODJGaUZwRW83Wlh5cUNzc0lKcEdVNGJR?oc=5 |  |
| tax | sejungilbo.com | [절세가인] 자사주 소각 의무화, 2027년 세법 개정에 대비해야 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBHVHlrTHZnWlRLS045VkpRMzI5eWNuQkVmV0xYcl82LVIxaF9IWGNuWEVyN0FsdDgzTGVNWGl1QXlzZVR4SkZUU3lNbldidW1OUTZibWhrOWtHSzU1RFZ2VGp3NzF1ckxoOFJKbg?oc=5 |  |
| tax | christiandaily.co.kr | 샬롬나비, 세법 시행령 개정에 “해외 선교비 과세 우려” - 기독일보 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE5rYk12WWY2QzY2SktqY0s4UDYwTnc4azhpcXBpRDhienBKS1E3Zkprc2VwUklIal9pRGRKcW1CdmRSLU5BTUE2UmdFUjYwYjlHbVo0VWhBWdIBXEFVX3lxTE1QNE5tWFA0cWJLaEdOa19PbzVFNDQ0ejhuTzdXLUdWVTlaSm9YejZtV0hJb0E5ZkdBeEY5TC1QN2ozOE1YRFhWdjJUMUxGMll2WVpLV0cwcWNFSWZi?oc=5 |  |
| tax | 매일경제 | 2026년 세법개정안 토론회 - 매일경제 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE5GRjhGNk5UVWxaUTVnVFVlN0RUZTc1NmtwN2dnTF9qZm1wTExqbXFmWkc2cndORUs4S0hzLS0tWlRId0xGLWc?oc=5 |  |
| tax | sejungilbo.com | '장기보유' 지우고 '장기거주'로…내년부터 달라지는 `26년 개정세법 핵... | https://www.sejungilbo.com/news/articleView.html?idxno=61499 |  |
| tax | biz.heraldcorp.com | 종부세서만 5년간 10.5조…개정세법으로 세수 11.7조 는다 | https://biz.heraldcorp.com/article/10963637?ref=naver |  |
| tax | news.einfomax.co.kr | "세제개편안으로 수도권 임차 가구 부담 연 최대 3천130억 증가" | https://news.einfomax.co.kr/news/articleView.html?idxno=4449304 |  |

