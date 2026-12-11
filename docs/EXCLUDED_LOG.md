# 필터 제외 목록 (EXCLUDED_LOG)

생성 시각: 2026-12-12 07:27:00 +0900

이번 수집 실행에서 필터에 걸려 빠진 항목 전부다(2026-10-29부터 — 규칙과 사유 코드는
`docs/FILTER_RULES.md`). `excluded:…`는 정제 파이프라인(`main.build_data_json`),
`collect:…`는 수집 단계(각 어댑터)에서 빠진 것이다. 여기 없는데 안 보이면 필터가
아니라 메일·화면 표시 조건이거나, 그 소스가 실패해 전일 캐시를 쓴 경우다.
**과다 필터링 점검용**: 실제로는 우리에게 적용되는 항목이 있으면(오제외)
`sources/_config.py`의 해당 키워드를 빼거나 예외 조건을 추가할 것.

- 금감원 심사·감리지적사례 중 FSS/24xx 이전·공개번호 없는 행: 178건 (제목은 남기지 않음)
- 네이버 검색 결과 중 카테고리 미분류: 1498건 (제목은 남기지 않음)

| 사유 | 건수 |
|---|---|
| excluded:company_event | 5 |
| excluded:company_self_activity | 6 |
| excluded:corporate_pr | 2 |
| excluded:doc_variant_merged | 1 |
| excluded:duplicate_exact | 4 |
| excluded:financial | 4 |
| excluded:foreign | 2 |
| excluded:foreign_news | 1 |
| excluded:foreign_tax | 18 |
| excluded:industry_specific | 7 |
| excluded:industry_tax_program | 9 |
| excluded:local_gov_petition | 1 |
| excluded:manual_id | 2 |
| excluded:no_regulatory_signal | 118 |
| excluded:non_target_tax_subject | 1 |
| excluded:other_industry_tax | 42 |
| excluded:related_news_attached | 2 |
| excluded:similar_news_merged | 113 |
| excluded:smb_only | 8 |
| excluded:standard_setter_governance | 1 |
| collect:event_announcement | 35 |
| collect:incident | 2 |
| collect:law_name_mismatch | 7 |
| collect:no_category | 286 |
| collect:noise_keyword | 1 |
| collect:non_kifrs | 33 |
| collect:old_year | 8 |
| collect:out_of_scope | 210 |
| collect:out_of_window | 210 |
| collect:tax_subject | 59 |

## excluded:company_event (5건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 매일경제 | 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5mdFY1aERzd2ZQLUpWWHVjVWxVZEZHMWZFVTc3WHQ3MzQ4ckVHd3hpMlRTVHd6MFdUb2NvTlBaUmZzUTNCdUFqdC03bkZkR1FZNWc?oc=5 |  |
| kifrs | datatooza.com | 어반 원, SEC로부터 자산 인수 관련 재무제표 제출 면제 승인 - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTE90R2ZGOXdtcUxRRzZ4MENmYmxhaHNEZzdyVU9nekQyMndJVHVtUjFKTWxMQ2ZndUY3UEgxZDhSdk1BemhRdl9odFFvZV9XemFxcU9OR01RZmFHLUpSdUJodndHN2x6WkF1enVTV0YwUmZ3bHc?oc=5 |  |
| kifrs | yna.co.kr | 금융위, '회계기준 위반' 금양에 76억3천만원 과징금 의결 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFA3ZXAtQlFZQjUwUV9rbDZDZ0dodTF2MGw1MG9NS09xRUFJekhCQlcxVk4wWkJmZVRoYlkwR2xNdGJEbmVrdU5LRV9qZXpzbkNXVVVNeXlDc3BRZ0XSAWBBVV95cUxQVjBoZ29XNWttV2hfYkFPTG1KWjRuTXRadFBtQnhON29lekYyck5PelV1b3hnbHZVa291TmpZQmdRak1FNmhKLTFTWkZsOGJSZnBUQV91eG9kNXNiV0sxcHE?oc=5 |  |
| tax | financialreview.co.kr | [강동형 칼럼] 대손세액공제, 부도보다 대손확정일이 가른다 | http://www.financialreview.co.kr/news/articleView.html?idxno=46483 |  |
| icfr | thedailymoney.com | 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 | https://news.google.com/rss/articles/CBMickFVX3lxTE5KN1hXclZRei1LY3E2eFpla1V5R202cFFWb2xOVTF5VlNqZUhzZ0dqZG5qM2ROYVFCbll5TFpHOUZvSWMtOVJELWpzQkIwaThYalVWZjhrUDRSTkplY3VYTEhRY1JCX25RcW5CX0xRaTR6Zw?oc=5 |  |

## excluded:company_self_activity (6건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | ESG경제 | TNFD, ISSB에 자연 관련 공시 기준서 도입 촉구 | https://www.esgeconomy.com/news/articleView.html?idxno=17565 |  |
| esg | econonews.co.kr | 대한상의, 2028년 ESG 공시 의무화 앞두고 기업 대응방안 모색 - 이코노뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1oa0dFSXdCZmRFSE1ndjY2S0tNR3FqUFdPakZ6QUM5QnV2SmtWWXFfR2t3RXl1ZEtyRUJELWFuMXZvVDJfV0RueXNrVVl6OFFEZUxwVllFT09hMnpyekFEWThkeHVOd3dNc1Z2SHVtaw?oc=5 |  |
| kifrs | 한국세정신문 | 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5VRG5McUJSRjdzQXBoblpGYjBXaW4xTndXX0ZMTDhqbm5VQ0JrV1lQUzJKWDZtOWNrclV0ZjZZUFNYRW9UNEt3b3UwcFBtZjc4SXVSN0t3UHk3WmVPQTFFNkdNRm4?oc=5 |  |
| kifrs | futurechosun.com | 회계기준은 제각각, 보고는 중복…‘회계기본법’ 제정 목소리 나와 - 더나은미래 | https://news.google.com/rss/articles/CBMiUkFVX3lxTFBhZ3dNVjNHQldlUXYzVlltVzgwTGtmb1ZMWlh1SHZwNDBhemYtTkF6c1dPVmxyNHE1dlVuSTg1ck1yUHB4MzVqdlRjQ3R5R296RXc?oc=5 |  |
| tax | 한국세정신문 | 장상록 한국지방세연구학회장, '재개발·재건축 취득세 실무' 발간 | https://www.taxtimes.co.kr/news/article.html?no=277994 |  |
| icfr | mydailybyte.com | 엔비디아, 재작성 absence로 우려 완화…내부통제 취약점은 공시 - 데일리바이트 | https://news.google.com/rss/articles/CBMikwFBVV95cUxQNnJZSmVZLVZXZW0ybzlUb191bHB2T2E4azI3NnBTLUpFTFJ5NUt5WlhVd0gtMEpLYTJwb2F4ckVTdmhLMnpsVl9RSTZQNzgxeGowaGtmb3ZkMkVpcEhTaEw0WklYbG5fRGlORlM0YlI0ck0wMTJ5c0I1T19mM2M4NGEzbGY2NXJiSnp2UHEzZ1pWTlk?oc=5 |  |

## excluded:corporate_pr (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | tfmedia.co.kr | 회계기준원, 지속가능성 공시기준에 투자자 수요 반영…전문 위원회 확대‧강화 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFB5REltcVJCVXFjN1o0WHJPOUlxQ0hYSGdMS2VZcWhuaGtkMkdDWU5tZmpNa3dSdzhQVUxmNUNLcy1hTkRPV01fU2UyZGxXNGk3R0ZIQmZ0Sm1sWDE4WUZrQjNZTQ?oc=5 |  |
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

## excluded:financial (4건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | newspim.com | 금감원, PRS 회계처리 기준 명확화…증권사 채권 인식 기준 제시 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFBrUVZBR3FrcFpHbWlfaDhZZmZNQ2ZjeTN1dXlaOVdKWDF2SGRCQ2tHVmRad3FRdEtMNlpDbFdObnAzeE0yaC1PRm00eUZFd2ZIRWpWcTljTy11UGd4?oc=5 |  |
| kifrs | biz.sbs.co.kr | 증권사 PRS 회계기준 마련…위험·보상 양도자에 남으면 대출채권 - SBS Biz | https://news.google.com/rss/articles/CBMiU0FVX3lxTE5rRkFPd3JrYktZd21EeVNjSU1DT3NNb2M5ZWhxOHEydkR1NHBrOXlIMXdOejIzbUtBMWV6Zk1NNXhNYnNsQU9Ic0U2S1A4UzY3WEZJ0gFYQVVfeXFMUHlSWFNHdlI5ejl4alJ6eDgzLW1jYTA0NTVqRnZsWUdVSHhDNmhLYlBlRWoxaXZzMm9IRjNyOVZDdmVyTmo3aUNxX2tKdDRBR2lXeHZvdndrSA?oc=5 |  |
| icfr | efnews.co.kr | 금감원, 사모펀드 운용 증권사 내부통제 취약점 지적…투자자 이익 저해 우려 - 파이낸셜신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTFAxd00xd1A3TWNWU28zYWZnaFVzRmlDYXI0NVNTQXhiT0g2bVE0TWZ1U1FZSE96UGxpel9SUFdCVlBzS3I4eU1WbU1XOTY2MTVoTmdYZDlBamhLbmJEWmZ3aWdrZEk5Zw?oc=5 |  |
| icfr | newsworks.co.kr | 금감원, 증권사 발행어음·IMA 내부통제 '고삐'…모범규준·TF 가동 - 뉴스웍스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1vbk55YWxXWG1IdVdWeUQ4N3hRTENQNTJ2MU5vRHVoSUd3aEFWbzMtMEdSalNOQ0V0c295d3FFbENLQ1oyQWZLZEhwU2xianFXd2hkLUlQcmNIUHYtODg3LWhEblNvV0RVTHpubE1ya9IBc0FVX3lxTFBVWkwtM3MzbHl6RzhDaTRSd3BBVnRINjFTQWVhTms3UGQ1YjJpbU95NmFMd2JacXZnOFlSaHdRQzAyeVI3V05hVzB5amM0UE5qZXdxVVRhX2FpSHBmUzh1aU1mQVR4d3BYVmgyNnZTRDBuNDg?oc=5 |  |

## excluded:foreign (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | bloomingbit.io | 美 FASB, 가상자산 회계기준 개정 추진…대여·이전·공시 규정 손본다 - 블루밍비트 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE9NZmxKaHU3aEVtTU1kMWphRFpTY2NtazhsU1NUZWFuZnp2NW9ha0p2NzZqUGZ2ZXJSdTRIMTdYajI2XzlNb2hIUW4zaDk2QnRN?oc=5 |  |
| kifrs | biztribune.co.kr | [이슈+] 미 FASB "빌려준 코인, 재무제표에서 빼지 말라"...암호자산 회계 공개초안 - 비즈트리뷴 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1CWDhuWFY4LUJ0WS12aWxQcVZnTF9wc3VhZHFjWlE3ank2dUUzeWFmdFgzMW5WLUdFQVJ0RVNtSGZjaHFwVHNvWm95eFZDWUpxNlNpREgyY08xaHp6cVhpelcxd3ZwcWFhTEFVb2lIUkk?oc=5 |  |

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

## excluded:industry_tax_program (9건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 재정경제부 | 생산세액공제 시행준비 TF 킥오프회의 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080203&menuNo=4010100 |  |
| tax | ziksir.com | [CEO 직썰] 정의선 회장 "국내생산 세액공제, 국민 체감으로 이어져야" | https://www.ziksir.com/news/articleView.html?idxno=156217 |  |
| tax | cstimes.com | 정의선 현대차그룹 회장 "국내생산세액공제 토대로 EV 구매 부담 낮춰야... | https://www.cstimes.com/news/articleView.html?idxno=731051 |  |
| tax | businesspost.co.kr | 현대차그룹 회장 정의선 "국내생산세액공제 정부·국회 지원 감사, 전기... | https://www.businesspost.co.kr/BP?command=article_view&num=453959 |  |
| tax | 한국세정신문 | 국내생산세액공제 시행 준비 TF 킥오프…"내달 세부품목 발표" | https://www.taxtimes.co.kr/news/article.html?no=278180 |  |
| tax | 조세일보 | 국내생산세액공제 세부품목·공제단가, 내년 1월 나온다 | http://www.joseilbo.com/news/news_read.php?uid=581488&class=7&grp= |  |
| tax | 이데일리 | 국내생산세액공제 '옥석 가리기' 착수…내년 1월 지원 품목·공제 단가... | https://www.edaily.co.kr/News/Read?newsId=02335366645677208&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | news.einfomax.co.kr | 생산세액공제 지원품목·공제단가 내달 발표…범부처 TF 가동 | https://news.einfomax.co.kr/news/articleView.html?idxno=4448914 |  |
| tax | view.asiae.co.kr | 생산세액공제 품목·단가 내달 확정…7대 전략 분야 실무반 가동 | https://view.asiae.co.kr/article/2026121009432708457 |  |

## excluded:local_gov_petition (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | yitoday.com | 용인특례시, 중부권광역급행철도 사업 ‘청신호’…부가세 영세율 적용 받도록 세법개정 - 경기시사투데이 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1YNlNrbTBJX3VYX01PVTllQUhQazJwVG03NFZ6NlZDd0NoeU5lYTBkRnA5TlNCajJvSnlkaVBaLTNPbjczVFZtSXpQVk1YaVZXZlRPQjJCbDhHZzVGZmgyeXZxdlhRWlNsdUE?oc=5 |  |

## excluded:manual_id (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 공정한 표시와 IFRS 회계기준서의 준수 IAS 1 ‘재무제표 표시’[IAS 8 ‘재무제표의 작성 기준’] | https://www.kasb.or.kr/front/board/View016002.do?siteCd=002000000000000&seq=40688&ctgCd=016002&replySummary=Y | 결론이 '별도 기준 제정 없이 현행 규정으로 충분' — 바뀌는 게 없음 (KASB 질의회신 '공정한 표시와 IFRS 회계기준서의 준수', 10/30) |
| tax | 일간NTN | [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는? "사실판단 해... | http://www.intn.co.kr/news/articleView.html?idxno=2053355 | 주거용 오피스텔 임대·양도 부가세 — 제조업 법인과 무관 (일간NTN [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는?, 11/20) |

## excluded:no_regulatory_signal (118건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 임팩트온 | GRI, ISSB 병행 공시체계 제안…GRI 적용 기업 75% 재무적 중대성도 공시 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1NREx0aGR0ZkdSUkFtNXlWNUZ4MVV5YTFfaXU4VG5ITmdzbjJ2c254c2UxRHZJSmItUmZGcWdudHdTRy1CNGJUX2lOeEdDbGwyZWJyU0FPR1pMRGJXaHE4c1lsb004UWFwTkE?oc=5 |  |
| esg | 임팩트온 | 더씨에스알·동성회계법인, KSSB 기후공시 대응 포럼 개최…재무제표 연... | https://www.impacton.net/news/articleView.html?idxno=31092 |  |
| esg | ESG경제 | 한국 기업, ESG공시 외부 인증률 98% 세계 1위…정보 신뢰성도 1위일까 | https://www.esgeconomy.com/news/articleView.html?idxno=17717 |  |
| esg | ESG경제 | 지속가능성 공시, '과잉의 함정'에서 벗어날까? | https://www.esgeconomy.com/news/articleView.html?idxno=17715 |  |
| esg | ESG경제 | ISSB, 기후공시에서 GHG 프로토콜 LSR 표준 "적용 의무 없다" | https://www.esgeconomy.com/news/articleView.html?idxno=17670 |  |
| esg | 임팩트온 | KSSB “EU, ISSB 공시 인정하고 필요한 정보만 추가해야”…해외 공시매체 인터뷰서 밝혀 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1QTEJtQU9nQkpqX1BCR24zM1RuQlNhNGJqQXlTUmpCNWJtNVh0VkM0TS1TbFJmYW5GbHpGNWVzbTdSMUVJSElhOFk2LURqX1B2OWNhby1aTHRqWE5oS0FwazFqNWxRb1pVSGc?oc=5 |  |
| esg | 임팩트온 | 한국 기업 ESG 공시 아태 2위…자발적 공시 평가 반영하니 1위 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1nVEhIaldGUWdTUzdQQjVqNE5kZTREWDFkb25GX1BfdmpyRDFJRGxtOFAtdUdXc09sV0hvVlhhaXZ0UkdzV2VFZzRyUXRrTUs1dzhxU2NiQUN2aWxOTVpSM1BFYjR0OXN1VXc?oc=5 |  |
| esg | 임팩트온 | ISSB, 22일 자연공시 초안 공개…사업장 위치·가치사슬까지 평가 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5ibFRYdXJrMWtJRnhPUW1NTUR6bEZ1OWZ1ZUp4UmZIZ3hYNFUwZW5DUk4yZEhUSk5MVTZNdnQzaC1zajl0TzA5Tm9OTjI2SEdKaVE4WnN5NWFrVzRDYlp6MmtzbW5sU0dCX1E?oc=5 |  |
| esg | 한국경제 | ESG 공시 표류와 RE100 위기…한국 경제 골든타임은 지금[기고] | https://magazine.hankyung.com/business/article/202611172333b |  |
| esg | 한국경제 | “우리 기업의 공시 법제화 대응은?”…‘제1기 ESG 공시 클래스’ 성료 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1YLWl5aDBYcXFEd3V5cnc1enhiaWlSVXF6Rlk3TnhlaUVZMEFBWHNGRmthSVhackFNUkpVNElVRVQtMF9SZUw4c3p5ZUxXRnRHOHVLRTY5OXY1dw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 2026년 지속가능경영보고서로 읽는 ESG 공시 흐름 다섯 가지 | https://www.hellot.net/news/article.html?no=116966 |  |
| esg | biz.chosun.com | 인증기준도 안 정했는데 지정제부터…ESG 공시법 남은 과제는 | https://biz.chosun.com/stock/stock_general/2026/12/12/Y5YIROXEJ5CABKNT7EKHKHRV7A/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| esg | biz.chosun.com | 법무법인 바른, ESG 공시 라운드테이블 마쳐… 데이터 검증·내부통제 논... | https://biz.chosun.com/topics/law_firm/2026/12/11/5OEZBXMPGNFNHDNOB4BG6BNZCI/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| esg | mediapen.com | [ESG특별기고]자율에서 의무로의 전환, 표준화된 ESG 공시와 기업 고유의... | https://www.mediapen.com/news/view/1143706 |  |
| esg | lawtimes.co.kr | [공익을 위하여] ESG 공시 '세이프하버' 필요하다 | https://www.lawtimes.co.kr/news/articleView.html?idxno=230692 |  |
| esg | inthenews.co.kr | 삼성화재, 기후변화 대응평가 최고등급…지속가능경영 리더십 입증 | https://www.inthenews.co.kr/news/article.html?no=95716 |  |
| esg | newsmap.co.kr | 삼성화재, ESG 우수기업 2년 연속 선정…글로벌 수준 지속가능경영 리더... | https://www.newsmap.co.kr/news/articleView.html?idxno=6411 |  |
| esg | sisunnews.co.kr | 한국준법진흥원, 내년 1월 14일 '2027 준법·지속가능경영 ISO·ESG·CP 워크... | http://www.sisunnews.co.kr/news/articleView.html?idxno=251094 |  |
| esg | news2day.co.kr | 국회 금융입법 본격화...금융사 보안 책임·ESG 공시·디지털자산 규제... | https://www.news2day.co.kr/article/20261206500022 |  |
| esg | ccdailynews.com | 우석대 ESG국가정책연구소, 5일 'ESG 공시 제도화와 지역 중소기업의 대... | https://www.ccdailynews.com/news/articleView.html?idxno=2454931 |  |
| esg | netzeronews.kr | ISSB, 스코프3·금융배출량 디지털 공시체계 개편 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5maUMwMVNPaE1tN2tMRVlnUDQxMk5JVmhTNjFxVVVLRk80cVlhb0M5NlNMWkVPTVNucmhZQzZra3p3YWVEUGZMYzFRNTkxOWpSVVpiLTJab2JONUUtckJBV2oybXd3U2FSZmfSAW5BVV95cUxPeTk2RGtlRWlNb1QyT0pZUFBKTjItWXlUNGVKaW8xRUlYSmY5NWp1N1ZVQ0RkR0tqWmxndHctRS1EbXRwdndjcTF4cTBwdWJiU3VnNUdkeWlIQjFTLTBobWJNOENnZzJYNWpQT1VhQQ?oc=5 |  |
| esg | netzeronews.kr | 'ISSB 공시기준' 50개국 확산…한국 2027년 적용 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE02T0tUOC1hUWJtM0M5bTEyTzAwS0U4ekZmNTFuT2JsV3FFNkNtb1NUNDlRdlRkNkdkbFotZGE3MEZncGowY2ZrM1lvS1d2Z3djZHJfOGxUMWJLTFgzcXlweHFhSUM0OXJRbXfSAW5BVV95cUxQOV9tSkFGY2w0VGQ4b0dRUUZ6anhvM3R5S3lpZVpzc3NMRmZSeUZzTEFIRGNQbW5PS3FnSkEwcHdFcWxfeHBvdklsYkpmQnAtV2E2a1htX2p5eERydlU2QTYwdVF4blFtVWxwR2x0Zw?oc=5 |  |
| esg | kpenews.com | [ESG전략] 사회공헌 프로젝트 인정 한화호텔·최신 ESG 공시 기준 적용 ... | https://kpenews.com/View.aspx?No=4328948 |  |
| esg | seoulfn.com | 회계기준원, KSSB 공시기준 전문가 TF 가동···실무 쟁점 52건 논의 - 서울파이낸스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBycHhoWWZqWWRDeFVnV3k5UHZWYktkOFRyaUdodjBSV21ZRmhPSzZNaXk0b3JrVW5UbmFzaklYNmtTWFlza0ticG9fS2JRNnl0VFNYQndsLTVxZXY2VDZyRWtzeVdtWXdyTGc?oc=5 |  |
| esg | energydaily.co.kr | [초점] 환경정보 공개가 '기업 경쟁력'…ESG 공시·EU 공급망 규제 대응... | https://www.energydaily.co.kr/news/articleView.html?idxno=205428 |  |
| kifrs | 일간NTN | 한국회계기준원, IASB 위원 초청 K-IFRS 제1118호 ‘재무제표 표시와 공시’ 투자자 세미나 개최 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE43SzV1ZWNkVHBRQzZUUkJ4OW5zQWoyekgtQ2pvZ0FJTXQ4NHVLNjYwa0lPa1RqVHpMemJzRUNxLUJyeXpuT29LWGVJbFNLMWZtelJseHBfNWNoVTBuVVJtb2xoWlpEQ1oyY3c?oc=5 |  |
| kifrs | 임팩트온 | 더씨에스알·동성회계법인, KSSB 기후공시 대응 포럼 개최…재무제표 연계·내부통제 강조 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5OcTRvVlJwWHBoblRpTG1YZzEzdDFDZlo0NDhCeVh2R0o0UGdMbXZUQ3hBaFNZOUF6YWQ5ZWNGWEtVXzZGbmJaS1VhbENFZmRPbWJwYjRmUG5CQzBpTkFEOWtMbkVIckpBYlE?oc=5 |  |
| kifrs | 일간NTN | 한국회계기준원, 제9대 회계기준위원회 상임위원 선임 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTFBxNGhCdE9jdjB1WWp4WGdJd3BHNmxpVVRkMHBoaWdlc1NSbHlydTJIR0JyR0pLanJlVEtlcndHTmFkSjEyWnhiM2pnOHVLeUxPam04T1pNNUgycW9vREx1VklyREJ0WmdDT0E?oc=5 |  |
| kifrs | 조세일보 | 금감원, 회계법인·감사반 회계현안 설명회…감리 지적사례·감독방향 ... | http://www.joseilbo.com/news/news_read.php?uid=580980&class=18&grp= |  |
| kifrs | 일간NTN | 10분이면 연결재무제표‧현금흐름표 작성 완료 - intn.co.kr | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBEMjVPSUZRSlc1dXhiTzliQTVvanN2cnJrRTg2aWtOc0N3aUwzTFYwbTBzWDNjcVJvelFwOUdlb290cmNiTlhCazRvUHVPM1RERTVrSl9YNDlWdTFWdlVKQUVjbTNFWVYz?oc=5 |  |
| kifrs | CPA뉴스 | [재무제표 수다떨기] 중소기업 결산 부담 덜어주는 '회계처리 특례' 핵심 정리 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBKelZUejQ5TnZobWNMcmZGbWZ3YU1Yd2toSHI1VDUtanM1aW9pWjY5YU1QZFo3amNMZzk3Sk1PTlNDYWx4MWo5cWJwbFgzYjFmS05mNGZtM2pJVTJzdXVNRThfbzR0c1Jh?oc=5 |  |
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTFBzeU9rNU1EdHUxZlZPOGFLOFljdWxrLXE5bDlVS0xod0kxUXl1dm5TNXRFTzVVYVlpNUtfaFpzdERFNkxYdmIxTm5vdFZTUm5GWnJvQVM5SDBfaDhid29DXzk2YWJLRllWeEE?oc=5 |  |
| kifrs | 한국세정신문 | 한국회계기준원, KSSB 비상임위원에 김정일 대한상의 상근부회장 선임 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1QQkdfaGlxSmJXLWJ6ZWxsbmxpZVhYZHJHRWl4V0VIalhpZEJEYXJIUy1CSFQ1MzF3TEM5Y1JWdkxvVmkzZDNQSUpyVTNFSExWS2t6Q01Qem9VTkM1TzVheWpUS3Y?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑨] 손익 분류 개편, 현금흐름표는? - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5kYi13cTFSSkpCS0VXWXdpMHBNdkJsMkEzR3ZuSjBvWG9iUkpnRXJxNnJnNllROGhOZWlVTXJ6QXRZU3ZRZ2U0d3h1UGZNYjIwbXdobGpsVUxhcDFjbkZPT1NNbHdCM2xD?oc=5 |  |
| kifrs | 한국세정신문 | "재무제표 정정 또는 고의·중과실로 손실 내면 이미 지급한 성과보수 환수" - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5yN0FYRC1aQ3dWWHFDanRvN3pudVRibXBrYk42bDVpZ3hrZnkwMGlGYkZFWXpGZlQzNGpYQTZYeXJnSnZ1ZkRsdHZaMEpkS0ZMRUg3Y1F6ZnRlSGtDQ284MmVMTTE?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑧] 현금흐름표도 함께 바뀐다 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5OWVd5Z0VCYWFKcFRxZ2MydDVicTBORGU5YzhnTFpXQ1NLRFJ0ZHNLVzRKd3N2SEZuQlJqTFZWb1ZidWN2MGJfQmM5ZzdWZmVvVXBTcGNlNFRhT2ZTT2pqYnZ6bEc3aXJv?oc=5 |  |
| kifrs | 조세일보 | [진단] 제각각 회계기준, '회계기본법'으로 통일되나 - 조세일보 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1iZExnWDViSmtJa1VsVmpUS3MtTHpYcDNDQU1iWkFWMlBkYi1QMjljcW9za0MwUjE5Vmg4V2dkdDg5blhYZjFrNkhDRmRkbnZ2bjVla0pOR2xMenlvUEc4?oc=5 |  |
| kifrs | EY한영 | EY한영 설문조사, K-IFRS 제1118호 준비 완료 기업 16%에 불과 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE93b0lTOVNRRHk3am03YUdVT0hoVWQ4WHZfWTI4NFRZVmVidDV3Y2hJNEtneTBIMnFOb2w5WEItT0ZtT1BjMW14U2psY0xqcWd2d19feUs1cUNncnl5Ukg3N180U05ad1FlWGo2TXo4UzcyVVdub2pZSzlxNUdBdzg?oc=5 |  |
| kifrs | 머니투데이 | '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5UQk5sUEthSzR2NWZGT2RYVENpZG1XVE1YVF9ldV8wUWdvdUtVN1NuR25rSFpXYWFDMDZMNGNubzhWc0RYdkE3TXg1OHVET2djZHU5QTJGc0JnRVFJQnZiWGdPYnk3bUVi0gFuQVVfeXFMTW1PT2FNYjBhdjZQNjZYMWNxbTZJOGpkdGVaZ2RUUnFFU0R4cmt2WnZ0MDQxODQzaWUyNHREdm1XU1VkMlZmSDlQRzNSOW8xTWI4R21nSzhqQ1haQkFoNG5TNDBfd3NHQjVVWldjT3c?oc=5 |  |
| kifrs | 머니투데이 | "PRS는 대출" 금융당국, 회계처리 기준 손본다...기업은 자금조달 '비상' - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBUSmhWQWNlYi05cTZQSW1maE5WaXVMcW1FaEJheGxWYW9YMkN5dVRnWmQ5Y0RwLUdlZDZ5QzRJSHZCVGRTQWhidzE5VnpLT1VoUHZmdXNUWUlycTJ6Q1JtY3B2R0RhQjg50gFuQVVfeXFMTkg2anExMnltRDNqdDJuZnNveGxzM0FTUW5UYkdNZG53YVV4ZFdaSGtMcHQwUzE4M25fQXBTTjFJYVRfYnNpODM0NThBS3RrampVUWVQS2RfZHR2YWhZN0pyT2RTRlpOX2JQTFg5Y0E?oc=5 |  |
| kifrs | 파이낸셜뉴스 | 엔비디아, 젠슨 황 스캔들에 재무제표 뜯어고쳐야...'진퇴양난' - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBPZDAyYUVSMWJlSGEzVVNWLWJCUGstMXI5TTNJc0xNU3FDeGRFSjhKaGxhbFpNY0J2NllBbVZxNlFjNVNkbFo5WGViZ1VKNGsxakd4X28zNmZ5QQ?oc=5 |  |
| kifrs | 매일경제 | ‘회계처리기준 위반’ 해태제과식품, 거래 재개 첫날 급락…11%대 ‘뚝’ - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE51S0dscjIzU0MxMnhMZXB0elJqR3lfNnFHTzh5QzA2UzNhbUtVX0hhVnVHTzNIU01QZzV4YVZodnJSLW1vZmktQmcxOGRkWWhPeUE?oc=5 |  |
| kifrs | 한국경제 | 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... | https://www.hankyung.com/article/202611200435r |  |
| kifrs | 매일경제 | “글로벌 투자자들, 재무제표급 ESG공시 원해” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5wb2Z4TVdNX0NsQndNU08tQldGZ2JGOFhpTmVTM2x2b0FtY2xYOEVPWGFRaFdhTWw3Rk1jQWNnRHJ3WldSa3RyV1RldHRhLXZsaVE?oc=5 |  |
| kifrs | 머니투데이 | "삼성전자 700조 저평가, 손절 말고 버티세요"…재무제표 뜯어보니[부꾸미] - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9pRkMzckl3eFF6Q3dvZEpsMUF3SnBMY0VuM08wR25IdFlIUVJJNV9jOUFSckVGbUdWck52QmZ2cER6SWZZblozbkhhNkNFc1ExTDFxOVlJYzY5ZEQ0X2Rpcmltenhta2t00gFuQVVfeXFMUFpSSDdnYlpoZWNObVJTdkVCYUVsSS1NXy1GZDUzUl9iV1BmRTJqOUFuejBWUkw0a01yeEo0SlYzT0pWaWVlcThWRWF4dVlRNlFrUHdUUkZjeVlaeFpxVDNUanpHTDdmbHZWMzJwUkE?oc=5 |  |
| kifrs | 머니투데이 | "이런 회사는 거들떠보지도 마세요"…회계사가 경고한 재무제표 신호 \| 이대훈 회계사 - 머니투데이 | https://news.google.com/rss/articles/CBMiU0FVX3lxTE5JTkZueGtnejVfQkg5QkxUclVDUm8wVkRrVW9wamxneXp6R0lxdE9iRkpGell6N1dnTnhhTF91UlVlZ1EzQ3pIZl94MGZSbUhDcTVF?oc=5 |  |
| kifrs | mediapen.com | 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 | https://www.mediapen.com/news/view/1141837 |  |
| kifrs | pressian.com | 익산도시공단 부적정 행위 '얼룩'…회계처리 소홀에 정산 부적정 등 '무더기 적발' - 프레시안 | https://news.google.com/rss/articles/CBMia0FVX3lxTE9fZEpBMXVjNDhZcFlQbnVGRGlxclFuVm5lRGYybmJTd3ZpNHBzTGxJbnE5UWdTNTdrTUFzMnR1dG51Mm5RNFJzZll0VVB3eVhDYzM3SjJVR3NJR28zaWFDdXVvQjlmb0xBUldJ?oc=5 |  |
| kifrs | joseplus.com | 회계기준원, 회계기준위원회 상임위원에 김재호 회계기준실장 선임 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE02WFRCZnBNZXhhQVJLT2hKd0U2Slk3T1djSGZNdmY3bHRkM2lhU0xYVDdiVE8zdkp0WWxiSmFrdWhNbDJ3SVNTLUl0SEd4Unh0b2JJVlF2a2TSAVNBVV95cUxOVWdYS09ETTh0STZDbnJmb05fcjVUUWg2ZTZEelpHOXcxaU5DNWdGNDNFLWNROG52MWcwYXRMUTJtdmZTckhJMm5NbUhhaWdqbTBPZw?oc=5 |  |
| kifrs | newstomato.com | 울산 공공형어린이집, 기준 넘겨 돈 걷고 회계처리도 안 해 - 뉴스토마토 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBJNjdJMndaLVByZms4VlFoX2lEY0NRM3VyTUNYVUxvTGNaTjJjYWhxS3Jvb2JYd2pfU0xjY1EweEY0RFdqWGREajc2cWxwUzBUZ0ZhZms3dlN1a0dMR3l5SQ?oc=5 |  |
| kifrs | discoverynews.kr | 윤혜선 성남시의원, 체육회 이사회비 회계 처리 검증 촉구 - 디스커버리뉴스(DISCOVERYNEWS) | https://news.google.com/rss/articles/CBMickFVX3lxTE43ZjFqVzVKV0pXR0I5YngzeDhkajBySGZXNFFJMVdTU2lZMVl2NS1Ubmktb1l5ZXZiazZRN1RlbmJUY1VWSWpKenBsb3NzZ3dvZ01jVk0xUkhsLTd0aHVBMXhyTTFubElyX0Nya3VONUxXdw?oc=5 |  |
| kifrs | livebiz.today | [재무제표 이야기] 이름은 사라졌지만 가치는 남았다...'대우증권' - 생생비즈플러스 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9RQnFjZHhpTV9zOFFCZVdlU0RmNlQxZ2FpbEh3UXotUHQ2Y0ZXQ0RwWWYwRDVyQkV1Z3BnZzB5emZMN2Vfa3phSTRfVmFsNHZYMzJPNzJ5bnA4ZmVWSzJ6UUlvckRicnAyYlRUNw?oc=5 |  |
| kifrs | newsworks.co.kr | 재무제표만으론 부족하다…신한은행, 기업대출 심사 대수술 - 뉴스웍스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5TNTgySm1fUkVEdGtVZWx2STFrN0NwdDNsVG9nQ2FpVjdxSG9wQTltQzR5YnFoNUFsNWNmRnhSVDVfQ3FXekN1ZXpxcldFb1VxbGZCZGd3WU1oNVlYZEtvY243UnBNSmNyZ0N0S25SVQ?oc=5 |  |
| kifrs | webeconomy.co.kr | [생산적금융의 대전환②] 재무제표 너머 기업의 미래를 본다…신한금융의 '선구안' 혁신 - 웹이코노미 | https://news.google.com/rss/articles/CBMickFVX3lxTE1uTXEwUTdsYXJtem9uUnkySlhndHZ1UzZNM3plNFJUcERWQmpudWhTN1hfdjkwSHhMSzQ3NkZyVTNrb0Zvci1CbEpLLUlIUlZ0UVBqZHo5cXJCXzMtSnZKVGRhZ3dhSndfNkV1WWV3aks4Zw?oc=5 |  |
| kifrs | insite.newsworker.co.kr | [분석_상장유지 리스크] ⑦피델릭스] 이례적인 실적 급반등에도 경영 투명성 논란... 회계처리 위반에 회계·지배구조 신뢰 위기 - 뉴스워커 인사이트 | https://news.google.com/rss/articles/CBMidEFVX3lxTE5CSE50OFdvbHlJOElPaTE2dHJOenB2YzQxMDZFSG92bnlOMG05d1NhTTBneGV1dVVuQmxxVi1mMWxrdTlKZm83ZHNXWnlLc3JvVTFfWWJ6a2FTWVlRTklxWk0wbXRGS2JUc0dHRnhNWDBCVERi?oc=5 |  |
| kifrs | newspim.com | 엔비디아 덮친 회계 리스크…메가스피드 거래에 재무제표 재작성 가능성까지 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE82VFhoQmhoWTFQY0tOMVp5X2s3dEN4N3JXQjVCc3Y5azA1ekJwWXloMVJlNmhRd3lJX2Q0RWxLWFkyMElXQ1VDallWNkpHMUEwVDJVU0M1WDFmcEVi?oc=5 |  |
| kifrs | news.einfomax.co.kr | 영풍·고려아연 회계감리 직전 자리 뜬 증선위원…배경은 - 연합인포맥스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE81Q05HVEl1U0M0MXlBdV9ZVGcxOVk1R0hQUFBzMUdxdGtGajVjUEZkb1I1ZGNtRzJiOVM0Y1dZaTJRWHRLYjgxV3YyaDMtZTRjbFZCd3VHTkhYZnA1bEZSOXMzNGlUZnFJc3BQOHgyczI?oc=5 |  |
| kifrs | crowe.com | K-IFRS 제1118호 영향 관련 사전 주석공시 모범사례 마련 \| 한울회계법인 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE13d18yem9ReWp0R1hMQXhJaVctcGpyTzgxRm9XSXBNOXZxcnNZaDhfZVgzajBhR0gwNm9EQnBmZElrWWhsQ01mbE05dzc5NmVWbksxVVE5STk?oc=5 |  |
| kifrs | joseplus.com | 회계기준원, KSSB 공시기준 파일럿 테스트…전문가 TF 논의 착수 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE1RaUpIeDFhcmlxZnNlRzdmaGpSQlVFSmNZVW5SZEE1a3JEQVEtQzc0MGJBWlg4dVRiSF80ZmREakM4NGVqbTJYcFhQNURTVV9DZ0J5T3JBd2TSAVNBVV95cUxQVXlNZWU5R19CVWs4MUZ3S3lnTEhGRGxmTlZCcXcwM1I2RkpwMWhDN2x0TkNkTlhyaGdKZ0FoZmU1T1BxRElhZ1N3M09ZaTJqTDAzYw?oc=5 |  |
| kifrs | edata.ekn.kr | [기후경영 포럼] 윤나영 한국회계기준원 팀장 “온실가스 배출량 측정, 조직경계·산정기준부터 따져야” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9ZZ1ZfbmRGdGQ3aVVyQ2xjN3FLdlVieXNqNW85MXdCeEd6M0ZLT2ZDTUU3RnVid2xTQ2NXUVR4RDNsVGRWQUJUN3BSb0FhN3A3U0ZKbjNYd29fX19vVFE?oc=5 |  |
| kifrs | tfmedia.co.kr | 제9대 회계기준위 상임위원에 김재호 회계기준실장 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBWdFhiU0RQekZiVE9zb1VzYWNYODdpZzVSbmE0U2pkNlc4aHlGS21FUVdpang4bHJ0TXo3d1J1ZU5BNWRqVm1xZXpETlhLLU5GYmNJV3FwaFoxbkJrTXFyZlRYTQ?oc=5 |  |
| kifrs | biz.chosun.com | [단독] 10대 그룹 CFO 내달 회동…국제회계기준 발언권 확대 논의 - Chosunbiz | https://news.google.com/rss/articles/CBMihAFBVV95cUxPbm9pdFYyUTV6YUU2ZkpEdVFVNmwyOXcyeF9TV3dMazRZdTRsMEJvYVNrSlJpSG5oODZkb2lJQ0tsRGNjbktXXzZkdlJTalNiYWJBVDhrUmktM3FUT2k0eWJ4SHJBdHNCdDVnNmUtUklSWnVsOU01X1NLcjVqQmhiRHFZNk7SAZgBQVVfeXFMTlVZMGMxWGMwdXg3SktMZ0JMSmZacFR1Z0g2WlFBZXZscVBvck9qYmdDa01qMFlJUEVCNjhaX1VIMkVKdkV0OERYYkRpWTdkQU96SDEzX0NXbFppN0hUMG9waHlEbHdwd05YQXM5UUZXV3J3cno2TzZpNjBhcG9zaUwtQ21zU05rWWdYVExsZFJlOERuQzNSSzI?oc=5 |  |
| kifrs | yna.co.kr | 올해 두나무 흑자·빗썸 적자…"배경엔 회계기준 차이" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1rOWZja2JQMExkMFlCd0diYU4temNSR2JZTllYSlZTLVYyUTdBOERMQmFXeDNEdnA5SnRWQmw1YmlfXzRsdF9ndlpSOVJPbDlrNE5MczY3ejdpZmPSAWBBVV95cUxPb3ZnTksxNlMyY1FVYzE1a3h0c3ZFRFFQUzZxek16V3RubV95TmRyN1ZrYi1GejlteFphOExpeGdHVFU5TUdmRFA3Q24yR3k0b1FJSmN3cWQzT2FTOG1uUFo?oc=5 |  |
| kifrs | opinionnews.co.kr | 美 증권위, 엔비디아 회계 처리 방식 조사 - 오피니언뉴스 | https://news.google.com/rss/articles/CBMickFVX3lxTE9WeVlZRG8wdjhmVjFaMHYwQjNRcS1HbGhGc0RfQWF3eWJhb2FreXd2WjBtNDF6Q3pBZHdsT2Rlb1VQVWdkczF2ZDJXMkQyMzJSR0FtR1lXTkI4cmtlM090V2RMQWVBcndYX0YwcHhBb1hzQQ?oc=5 |  |
| kifrs | dailymedi.com | 셀바스헬스케어, 회계기준 위반…외부감사인 2년 - 데일리메디 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE4xaVlFekdIcGhMSndrR09HejgtSUlJY2ZodnRYRFpUTjhZRi11Q0JSbVBnUTA4RHhFNF9BQThOQVh4b0R4VE5qUVliV3hFVmItRUJadHZnLXZfX1N1b01Xd0hfdjF3QWpI?oc=5 |  |
| kifrs | snmnews.com | [현대제철 IR] 3분기 요약 별도·별도재무제표 - 철강금속신문 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBOWWEyWll4OHFHeG9MWHUyNUdYbksxcnRhZ09jQlFBdE9RUkJnRDk3d0RoWWtQSWhQcGpXU0gyNmJqZF9sUEpORjNDWVhKNkRQZnltamhiVXQzeUFjVDRXZzVvLUlCeEVkZnc?oc=5 |  |
| kifrs | news.bizwatch.co.kr | 상장사 회계감리 20년에 한 번꼴...이찬진 금감원장 "획기적으로 줄일 것" - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE05dWV0Ul9JcGNYOFN2b1drODJqNzNLNnRfMGNXYngzODk3d0I0eS10dTJJWHZ1VEZzZDRqRDRVOXFOM3M4RGFaRnlURGV0c3NwZDFsMnIxZUQ4U0RKMVVTZ2tlUjBBbHZPeFE?oc=5 |  |
| kifrs | joongang.co.kr | 기준 바꾸니 27조 흑자가 적자로…새 회계기준에 지주사 ‘비상’ - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE4ybk5IZk1jY3dMRTE3a21sWnlBZ0RYcVpPYnduMW56UzJhek1fellTTEdkMmJSelc1LVBIME55clJXYko5Z0lnbkpEakVFbmVkdmdzbHB3?oc=5 |  |
| kifrs | newspim.com | 증선위, 셀바스헬스케어·대우산업개발 회계처리 위반 제재 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE5xVHFZUm5oMzU2dGxzZ1ltTnpaS0pOQl90cm9vRGh1Q0NGTzFRVVhpSVlhWkZMaGlxZ1NENzVSRkZ2Ykt5WEtzYUdmZVZ4TkFCS0Y3OHlXOG9EZWsy?oc=5 |  |
| kifrs | yna.co.kr | 금융위, '회계처리 위반' 해태제과·관계자들에 13억 과징금 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBJYkpxaXBTcjhUQkZPcHVfay1mQnptQXRhMklhUVNBQ3VSZy1WYWpzeVp4eGdkMmF2bHhDclR6ZHMtMnNJQlNWYVFmb2tsWWxYYndaTEFrcVVHZUnSAWBBVV95cUxPelVLaldNY3hnelFDQzFqaVY0UDBDX3EwY2xkU0QzS3JBc0JBUm5STlFaVlhxRnlpN0FmbXNSQjdEd28zTXFCQWctb2JYN3JLWGZQcUZFdEM3MzJtOFhTTlk?oc=5 |  |
| kifrs | hellot.net | [이슈 포커스] 기업 반발에 탄소회계 기준 후퇴 논란…과학계·투자자는 “그린워싱 우려” - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFB4bmx2T2E5RnZBMmpMTGh2aVBrcHhsQWNoRHJlMy1SdjYyLUIxUU1JZ2cwSUtFYlFweUdSaHMyOE5yanVkSGVuOXhOeU1QVDVocXQ2bkhjcFR3cjVIRWQ4?oc=5 |  |
| kifrs | news.bizwatch.co.kr | [SFS 2.0]재무제표 밖 거래망까지 읽는다…AI가 넓힌 신용평가 - 비즈워치 | https://news.google.com/rss/articles/CBMia0FVX3lxTFBBOFR0QWktVXlHMWpfSjFlTVEzTk1kTm9QQzhjN2VTYWpOVFcwVnlMUnNxNXZ5MzRqOWJBNnY0aWlPY2JWZ2NGNWdkV3hlMXpRdmxjQmtucVc3aHVDRVgxMHlVNGJhRGtQVldr?oc=5 |  |
| kifrs | safetimes.co.kr | 금융위 '회계처리 위반' 금양에 과징금 76억 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE85NENZdTJ1VVl2Zl85aFlqUnVCa2tuZ19BWk1BRWpOUkhrQXZVVzNIR1djeEh1YkVBY0hld1FkOGtiTEtlS3lUd29DcVNDdF9XSGVKMUxLeUc5RlQwUXpwbkRkWjFDNWNqb3Q4RzJKa9IBc0FVX3lxTE1MdWw3dTRUX2o2eEtKNFg1Wlgyb2tSY193eml3cUJ6M2ZoZDNRNFVoLXgxRWZZblBJN2xqZklteFExdDEtaEppU0RvZ1I1ZFFUYTExaGVteUxxSkxhOVJQMzhqTlluMGs0MFpGLVdNQ2lpQjQ?oc=5 |  |
| kifrs | ebn.co.kr | '감독회계 포획'에 갇힌 K-IFRS17…보험사 회계 착시와 주주환원 훼손 | https://www.ebn.co.kr/news/articleView.html?idxno=1729955 |  |
| tax | 한국세정신문 | 조세심판원 "재산세 납부 의무자가 반드시 종부세 납세의무자는 아냐" | https://www.taxtimes.co.kr/news/article.html?no=277875 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(64) 토지의 무상사용과 재산세 비과세의 실질 | http://www.intn.co.kr/news/articleView.html?idxno=2054488 |  |
| tax | 한국세정신문 | 111일 만에 전입신고…실거주 확인 땐 취득세 감면 | https://www.taxtimes.co.kr/news/article.html?no=277876 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(67) 대도시 내 부동산 취득세 중과, '형식' 아닌... | https://www.intn.co.kr/news/articleView.html?idxno=3000354 |  |
| tax | 파이낸셜뉴스 | 여야, 이차전지 세액공제 확대 등 논의 | https://www.fnnews.com/news/202612081816455211 |  |
| tax | 서울경제 | 중고폰값 낮아질까…2028년부터 중고폰 매입가 약 3% 세액공제 | https://www.sedaily.com/article/20124004?ref=naver |  |
| tax | 머니투데이 | 중고 휴대폰 매입액에 세액공제…소비자 단말기 가격도 떨어질까 | https://www.mt.co.kr/tech/2026/12/09/2026120714105666081 |  |
| tax | 이데일리 | 전입신고 깜빡한 사위…장인·장모에 '재산세 폭탄'[세금, 그 후] | https://www.edaily.co.kr/News/Read?newsId=01079126645675568&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 이데일리 | 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” | https://www.edaily.co.kr/News/Read?newsId=03424326645674912&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 이데일리 | “형 집이 왜 내 집이야?”…잠깐 얹혀살았을 뿐인데 '재산세 2배'[세금... | https://www.edaily.co.kr/News/Read?newsId=01079126645650312&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | inven.co.kr | 강유정 후보자 "세액공제 대상 확대·공제율 상향 노력" | https://www.inven.co.kr/webzine/news/?news=324521 |  |
| tax | kyeongin.com | 경기도·도내 국회의원 ‘지방세제 개편’ TF 구성… 내년 상반기 입법... | https://www.kyeongin.com/article/1776507 |  |
| tax | daily.hankooki.com | 국내 배터리 생산량 반토막…업계 "세액공제 직접환급 필요" | https://daily.hankooki.com/news/articleView.html?idxno=1433411 |  |
| tax | aitimes.com | EU 전기요금 감세 논의 난항…유럽 전력업계, 부가가치세 인하 촉구 | https://www.aitimes.com/news/articleView.html?idxno=218220 |  |
| tax | jeonmae.co.kr | 부산시, 취득세 과세기법 개발… 400억 원 숨은 세원 발굴 | https://www.jeonmae.co.kr/news/articleView.html?idxno=1319945 |  |
| tax | kukinews.com | 지목변경 취득세 ‘계산식 빈틈’ 찾은 부산시…400억 세수효과, 전국 ... | https://www.kukinews.com/article/view/kuk202612070147 |  |
| tax | niceeconomy.co.kr | 반도체 시험시설 특례 통과…세수추계·부가세 빠져 | https://www.niceeconomy.co.kr/news/articleView.html?idxno=92163 |  |
| tax | hidomin.com | 인적용역 사업소득 원천징수세율 2%로 인하 | https://www.hidomin.com/news/articleView.html?idxno=732201 |  |
| tax | hidomin.com | 인구감소지역 주택 취득 세제 혜택 연장 | https://www.hidomin.com/news/articleView.html?idxno=732196 |  |
| tax | taxwatch.co.kr | 작년엔 안 됐는데 올해는 된다?…연말정산 체크포인트 | https://www.taxwatch.co.kr/article/tax/2026/11/27/0001/naver |  |
| tax | news.tf.co.kr | 다가오는 LG家 윤관 '법인세 불복' 2심…'세금 회피 검머외' 꼬리표 뗄까 | https://news.tf.co.kr/read/economy/2395881.htm |  |
| tax | koscaj.com | "하도급받은 공사액보다 더 큰 세금계산서는 가공거래" | https://www.koscaj.com/news/articleView.html?idxno=327682 |  |
| tax | kyeonggi.com | 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9VUkZjcmNGVThXaXFwdlpfS0pUVjVMQXJMYUJ4YnF5TVo0SjRHcXZiekNScnkzeWhaT25kWkhFTlhabGZZdmxnSllpU2YwWG53YjFfT3lzUWlSMkE?oc=5 |  |
| tax | thedailyeconomy.kr | 자사주 매각 시점이 가른 법인세…올해 판 기업만 세금 부담하나 - https://www.thedailyeconomy.kr/ | https://news.google.com/rss/articles/CBMicEFVX3lxTE5OZkZQdDdfWENValBPcHBjRkxjeHpXWWNZTTRBZGZQUXdPU1E2SkV5c0FxLVZOYmhlUzFFODA1Szc4OUg3NFZZRThCZ09GSG9OUzZ3Q1dJRVVXRHlSM2RnN2E5WnVIRV8xWV9Dd1l4TXM?oc=5 |  |
| tax | contents.premium.naver.com | [2026 세제개편] 지금 안 팔면 세금만 4.5억 더 냅니다. 등록임대 아파트 매도 골든타임 총정리 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMiigFBVV95cUxQWDlDRG51cXFJa0EzNEE4QzMwY1RIQ0IyanVjZ1V2ZG14Qzd5a2x1Z3lZRnU1b1Y2N3Mtakx0eUFHTVhnODNXNWlJYzVrVml3aFJmUzhiMmJSLTNJRjZCblBkRmZhekwyTjBtM1NOTkplVU01QkZ6NnBucnBZTnNrXzZ4Z3E3TktILUE?oc=5 |  |
| tax | news.tf.co.kr | 추미애표 지방세 개편 시동…4년간 14조1000억 원 재원 확보 입법화 - 더팩트 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE5SUHhJNDhtLW90RXdYQ1BHN0FJeE5ZX3BvV2MwTjBpQjFjNklDcWJLNVozb3lVZi1ySkhaYzVMMDY5a05LY2dwaU1XVm9ZeUVrdF96Y0VwVTQtT2_SAVZBVV95cUxOVWlaanZoOGhvOHJ3aWhjbWNfb2lqR1lpNWpXZFNiWmdpTTByRG8wN2dkeGZmMi15T05xMUN3NnFubFlVM1pDcmdpRkdZSnJYR3FkUHExQQ?oc=5 |  |
| tax | sejungilbo.com | [절세톡톡] 일시적2주택 취득세, 용도변경도 종전주택처분일까요? | https://www.sejungilbo.com/news/articleView.html?idxno=61088 |  |
| tax | sejungilbo.com | 사무장에게 상호 빌려주고 세금계산서 발급한 회계법인…심판원 "가산세... | https://www.sejungilbo.com/news/articleView.html?idxno=61223 |  |
| tax | fieldnews.kr | [단독] 국세청 조사대로 법인세 낸 인천공항공사, 4년치 환급 거부 뒤집... | http://www.fieldnews.kr/news/articleView.html?idxno=33316 |  |
| tax | updownnews.co.kr | 기아, 현대카드 포인트 부담분 부가세 환급 불발…"결정 존중·소송 취하... | https://www.updownnews.co.kr/news/articleView.html?idxno=319665 |  |
| tax | sejungilbo.com | [판세] 과세기간이 다른 여러 국가의 소득, 외국납부세액공제 계산방식... | https://www.sejungilbo.com/news/articleView.html?idxno=60678 |  |
| tax | sejungilbo.com | [판세] 사업 관련성 없는 지출의 매입세액공제 여부와 부가세법상 '수입... | https://www.sejungilbo.com/news/articleView.html?idxno=60677 |  |
| icfr | 한국경제 | 엔비디아, 분기보고서 지연 일단락…美 정부, 내부통제 조사 본격화 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBLTWgyOVZTNjZGZmlQTVRVVExZdFlpc3ZSd2N2S08welBmcDFiMzZKdVJwd1pUX2VUVTBvSVVfWFdCSnFBUC1BdHQ1V1BzNTFhalFEbGFhNnQtdw?oc=5 |  |
| icfr | 이데일리 | 엔비디아, 분기보고서 기한 내 제출 못해…"내부통제에 중대한 취약점" - 이데일리 | https://news.google.com/rss/articles/CBMigAFBVV95cUxNbkVMM1NobzNTejFmaEVZZ3pzd1pkWG5UME5MeUptV1lUQXRFRzNaWDhJWWx3YXBrd0hlVWpzdTJ2SXh6WWM4YUYzMnZsN1lXSERwN1B5OWN6UWVyZkNfTlpELWxoc0RWc3RmdUJTYk1kTjFjNGcyRFQxZ2ZRLWhtVA?oc=5 |  |
| icfr | 파이낸셜뉴스 | "내부통제 경험 나누고 취약점 보완"…기보, 5개 공공기관과 맞손 - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5sRTdPR2RaQWozMU5mSXk0angteXYzZWU1eG9rbFhqNlRqazlDMFlNbmE5U1ZEdENoMVBRQ2RhRGxxSjd0Z2tMX3Z4VVVHeGpxR0dzcmhvWGFCUQ?oc=5 |  |
| icfr | bloomingbit.io | 엔비디아, 내부통제 취약점 공시 후 3.5% 하락…128달러대 - 블루밍비트 | https://news.google.com/rss/articles/CBMiUEFVX3lxTFBwVmxLd044cDdUSnhwYWtTMWpTMVE4MUhmN3d5MGUxSjV3SUlIekZ1aHBzNW5VektCdVlFZDU5dXdyZTk3VHBCVlZtb0RhN3ln?oc=5 |  |
| icfr | tokenpost.kr | 엔비디아, 지연 10-Q 제출…내부통제 취약점 명시 - 토큰포스트 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE42MGlNTWl6NGU4MG05UEpwR0dsRWRCanpjM0EyTnpOOW4tMWg2ZEdMTkRxNHR4djhsbDRjN2lucTdTaTVFTm5qWFpzZWdRcG9feVVjOG1qZnFOV1HSAVtBVV95cUxONjBpTU1pejRlODBtOVBKcEdHbEVkQmp6YzNBMk56TjluLTFoNmRHTE5EcTR0eHY4bGw0YzdpbnE3U2k1RU5ualhac2VnUXBvX3lVYzhtamZxTldR?oc=5 |  |
| icfr | contents.premium.naver.com | 엔비디아 10-Q 제출, 숫자는 그대로인데 조사 기관은 셋… 내부통제 취약점이 투자자에게 뜻하는 것 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMilAFBVV95cUxPS0dkejRKeFdQZ1Z1ZDhkX19QU1JMTUwzem9DRVhUamdCdVB4SGNpd09ZRUloYWpzY1NBa3QzOTMxMVpKbGoxREhYV1ZSOHdXLUhhUk1kRGtmZTkzMnFpN1VhQjg1ZE5oQk1RbHV0YmlQQmZCWUhLc3JTU2tsZ3VUcktmcTNpMXZ1aTVJX281eDJiNDhY?oc=5 |  |
| icfr | news.hada.io | Nvidia, 내부통제의 중대한 취약점으로 분기 보고서 제출 지연 - GeekNews | https://news.google.com/rss/articles/CBMiS0FVX3lxTE1veGF4VXdXNVBtUmVlRlRjTERxMmEzNW1xWlVLb0tHZGFVOTljOURpLW5ZMWg3bXQ5Y2ZoRVlFOFhNWjBEQ0E1MmtHaw?oc=5 |  |
| icfr | unite.ai | NVIDIA, 재무 보고 내부통제 취약점으로 10-Q 제출 연기 - Unite.AI | https://news.google.com/rss/articles/CBMikAFBVV95cUxQQWpRekRudzhuTUtxYjBOTHpQaXZrckxBX3V3RXVnMkN6QzVZVkVodkdhMmsxdGxOdnpuSWdHR1dYOGQtakFjZXJJWEtlYlUzcTNCaDN6T1ByOGJNX2l2S3ZxUjFPcXloT3pFdk9CNWJxM0poVmdzaHE0VEFOZm5ZNy1WaGhmTTNVWm9BQlNiQ1k?oc=5 |  |
| icfr | insjournal.co.kr | GA 검사 대응, 정도영업이 답이다...③"서류만 갖춰선 부족", 상시 내부통제로 '취약점'부터 잡아야 - 보험저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1wNE1tMXlPTk1hQXNhbzcxdm1CbkFKbHBnNzk3VGRKc3FwX1c0cU1seVVWNmlKMVA0Uzl2dGR0cllJSHZpa2w4a3hpT0Z0TzhKby0yUm9OaUtieC03aGlnU2M1WXp1NmdVdGJzNnNfTQ?oc=5 |  |
| icfr | news1.kr | 최운열 한공회장, 세계에 신외감법 성과 알려…"韓 회계투명성 껑충" - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9ITUEzOUMwcWJBVFF4cWRyT2NmZ2xKeHh1V2o0RVhVVmF6T3RkYUxzMGlCRFVtZ0pqNkdMV1hpUTdRaWpCOXVIc0lQY0Q2NUZCcHRoR3pCdnZNTkVyZFpR?oc=5 |  |
| icfr | lawtalk.co.kr | 회사 재무제표를 부풀렸는데 외감법 위반으로 처벌되나요 - 로톡 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE5SNHVGNVhqcF9pRjBSSFEtUzNPWWtJQldRYVAyY1hXZW1xaFB3ZWdKd1JHcXhXQ2YwQWU4cVBnWXNPcHZwYlhmU3NMWk9fd2M?oc=5 |  |
| icfr | tfmedia.co.kr | etaxkorea - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBuWEU3UmFjZ0VRRVdWRi1DQURQVTFHaEJmVFczbXN0Y2JRZzVxd0VqZU5QWEFtd2FiLTZMT3JDOXdEQXV6S2hQMV9tX05pRnI5T05YbE5hZy1zZUxBWEdjdg?oc=5 |  |

## excluded:non_target_tax_subject (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | tfmedia.co.kr | [펜타곤의 택스노트] 증여세에서 공제된 보증금 채무, 취득세에서 인정... | https://www.tfmedia.co.kr/news/article.html?no=209643 |  |

## excluded:other_industry_tax (42건)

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
| tax | smedaily.co.kr | 정의선 "세액공제로 전기차 구매부담 경감 모색" | http://www.smedaily.co.kr/news/articleView.html?idxno=367234 |  |
| tax | sidae.com | 정의선 회장 "전기차 생산세액공제 감사, 성과로 보답할 것" | https://www.sidae.com/article/2026120814103848307 |  |
| tax | mdtoday.co.kr | 정의선, 전기차 세액공제 혜택 소비자 부담 경감 방안으로…협력사 동반... | https://www.mdtoday.co.kr/news/articleView.html?idxno=630221 |  |
| tax | seoul.co.kr | ‘전기차 세액공제’ 물꼬 튼 조정식, 화성 기아 공장 찾았다 | https://www.seoul.co.kr/news/politics/2026/12/08/20261208500195?wlog_tag3=naver |  |
| tax | view.asiae.co.kr | 정의선 "전기차 구매 부담 낮출 방안 모색"…생산세액공제에 감사 | https://view.asiae.co.kr/article/2026120814381632414 |  |
| tax | econovill.com | 국회의장 만난 정의선 회장, "전기차 세액공제 감사, 구매 부담 경감 모... | https://www.econovill.com/news/articleView.html?idxno=759985 |  |
| tax | newstomato.com | 정의선 “전기차 세액공제 국회·정부 감사…고객 부담 덜겠다” | http://www.newstomato.com/ReadNews.aspx?no=1323391&inflow=N |  |
| tax | kpenews.com | 현대차그룹 전기차 생산세액공제 탄력..정의선·조정식 화성 회동 | https://kpenews.com/View.aspx?No=4348548 |  |
| tax | m-economynews.com | 조정식 의장, 전기차 생산세액공제 입법 성과 공유...정의선 “구매 부... | https://www.m-economynews.com/news/article.html?no=74136 |  |
| tax | news1.kr | 정의선 회장 "전기차 생산세액공제 감사…고객 구매 부담 덜겠다" | https://www.news1.kr/industry/auto-industry/6379720 |  |
| tax | wowtv.co.kr | 전기차 생산세액공제 결실…정의선 "지원에 감사, 고객 부담 낮출 것" | http://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612080117&t=NN |  |
| tax | news.ifm.kr | 조정식 의장, 정의선 회장 만나 '전기차 세액공제' 성과 공유 | https://news.ifm.kr/news/articleView.html?idxno=486703 |  |
| tax | jemin.com | 중소 게임사 국내 제작비 10% 세액공제 신설…2027년 세법 개정 | https://www.jemin.com/news/articleView.html?idxno=850500 |  |
| tax | biz.heraldcorp.com | 내년 1월 반도체·전기차 등 국내생산세액공제 품목·공제단가 공개 | https://biz.heraldcorp.com/article/10965310?ref=naver |  |
| tax | newscj.com | [경제인사이드] 중국산 전기차 공세에 생산세액공제… 국산차 경쟁력 높... | https://www.newscj.com/news/articleView.html?idxno=3456154 |  |

## excluded:related_news_attached (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 | https://www.edaily.co.kr/News/Read?newsId=01207046645650968&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 관련 보도로 붙음: 2026년도 K-IFRS 제,개정 내용 설명회 개최 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE9nRjdudGFRU2U4Ung3OGVXVWFnQ0xuLWFpZjhQVWxVbV9iZWwtNURvem1KX3EzbWttUnRRYVpXZC1sZW5iLXNWdGdwSGZZbjVwODUyRFpiQnZZbkQzRjFDcHNGUQ?oc=5 | → 관련 보도로 붙음: 2027년 K-IFRS 제1118호 시행, 준비상황을 점검하세요 |

## excluded:similar_news_merged (113건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 임팩트온 | GRI, ISSB 병행 공시체계 제안…GRI 적용 기업 75% 재무적 중대성도 공시 | https://www.impacton.net/news/articleView.html?idxno=31020 | → 대표: GRI, ISSB 병행 공시체계 제안…GRI 적용 기업 75% 재무적 중대성도 공시 - 임팩트온 |
| esg | 임팩트온 | ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관... | https://www.impacton.net/news/articleView.html?idxno=31028 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | ESG경제 | 자본시장법 개정안, 지속가능성 공시 담당이사 서명 명문화…제도적 면... | https://www.esgeconomy.com/news/articleView.html?idxno=17726 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | ESG경제 | ESG 공시법 국회 소위 통과…당초 발의안과 달라진 점은 | https://www.esgeconomy.com/news/articleView.html?idxno=17697 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | 이데일리 | [단독] ESG 공시 의무화법 소위 통과…6년 연속 인증기관 이용 땐 금융위... | https://www.edaily.co.kr/News/Read?newsId=02945446645676552&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | eroun.net | ESG 공시 의무화법 정무위 1소위 통과… 2028년 자산 10조원 이상부터 단계 적용 - 이로운넷 | https://news.google.com/rss/articles/CBMiZkFVX3lxTFBLUm5yOGk1YVFZVF9VaVFhd2ZIRDlQTTFTa1J3OVJQSk0zNjU2VGRZWjQtaS1UZjFEUDlSQWFOalJjMVJ4ZGt5Z0ZiVTRWSXN1UXNfQU8wTnBQN1lNUFo3RGFXcnpyQQ?oc=5 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | hansbiz.co.kr | ESG 공시 의무화법 소위 통과…환경투자 위축 우려도 - 한스경제 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5rWTViYm5MbFMtS1Byc0dQTWFVeVEtVFh3bVd6UFpWdVVLQ0xjRVdQSE1XSGhlRHptYkd1akt4WkFfeGlrVUJwMEtzR1ltTm1JWnFXYjVJeHdXd2FPd2lfUEhVdnlOZXVRNVNKSjRwZ9IBb0FVX3lxTE5rWTViYm5MbFMtS1Byc0dQTWFVeVEtVFh3bVd6UFpWdVVLQ0xjRVdQSE1XSGhlRHptYkd1akt4WkFfeGlrVUJwMEtzR1ltTm1JWnFXYjVJeHdXd2FPd2lfUEhVdnlOZXVRNVNKSjRwZw?oc=5 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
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
| esg | newsis.com | "ESG 공시 의무화, 법적 리스크 선제 대응해야"…대한상의 콘퍼런스 개최 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1HREZHS3JxYURCOUFFYXlEaS12STdMWlJ3dl9nemtaZmt0b3dwTk52bFhKaGpuVWVyVkg2UW1uamJRRDNjT0JtV0JJb2t3ZkhtYTdYY1VWcTI1U3JRR3NVX9IBeEFVX3lxTE5oa09FeDhNRWJsUXRHUWU2V205RGRxanlERzJidnA1Nkpfa2s3aEpaUjNINndaRWdWY1d6TmluWmJWYkUzVm4wT3d4SFpNQ1VjTFRMRm1XV0FKQ0gtVV9pQ290dkpFTlA4TVoyNGR5Z3JiRjJoNU1lTA?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | hankookilbo.com | 2028년 ESG 공시 의무화… 기업들 탄소 관리·법적 리스크 대비해야 - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE0wLXdUWE9raFJpckwtOEVyTGpQenBUNXZDWW16UzdCTmJXeEZJemZZZmgtSF9mdkd0YWx4VVliNXRWeXg0NXEwYzFJSE5ZbFFlc05XaXl0X040ckdIVGdOSVJpU3d3eVdiX3dfem9B0gFzQVVfeXFMT2gwblVWcWk3dXVRN1lDY2w1Qy0wZFcxd0F6UUxFclhsYkJzTW11eDlxNjZ3TF9xWnNQSlZFeHZFWmptRlQ0bnFvcFhzMnNETG4taEtWVkFaZGVWSEVkMmxhVF81U19pV29uWFZYWExpM3BtZw?oc=5 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | dailian.co.kr | ESG 공시 의무화 1년 앞…기업들 "탄소 데이터·법적 리스크 지금 대비해... | https://www.dailian.co.kr/news/view/1721438/?sc=Naver | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | g-enews.com | 1년 남은 ESG 공시 의무화…"데이터 체계·법적 리스크 점검 서둘러야" | https://www.g-enews.com/view.php?ud=20261130083639310427fa31d75c_1 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | worktoday.co.kr | ESG 공시 의무화 1년 앞두고 기업 대응 본격화 … "탄소 데이터·법적 리... | http://www.worktoday.co.kr/news/articleView.html?idxno=92902 | → 대표: "ESG 공시 의무화 대비 서둘러야…탄소 데이터·법적 위험 관리가 핵심" - 파이낸셜뉴스 |
| esg | edata.ekn.kr | ESG 공시 의무화 코앞으로…기업별 데이터 관리 ‘제각각’ - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE4tMXlWRVBfMUpGeEtzWDZ3RjNjV2VRd2lyRThnVzRtcFlFNW92blhGZFNMSXN1Mk1icDZLVzlQWmIyblBJNDVCa0dkalVlMFQzblo5UF9NelBIZ0VwcEE?oc=5 | → 대표: 정일택 금호타이어 사장 "ESG 공시 의무화 선제 대응…데이터 관리 고도화" - 파이낸셜뉴스 |
| esg | ajunews.com | [로펌라운지] 바른 "ESG 공시, 이제 데이터 '신뢰성·검증'이 관건" | https://www.ajunews.com/view/20261211085910899 | → 대표: 법무법인 바른, ESG 공시 라운드테이블 마쳐… 데이터 검증·내부통제 논... |
| esg | ekn.kr | ESG 공시 의무화법 여야 접점 찾아…연내 처리 가능성↑[김연지의 ESG 오... | https://www.ekn.kr/web/view.php?key=20261207024159729 | → 대표: ESG 공시 의무화법 여야 접점 찾아…연내 처리 가능성↑[김연지의 ESG 오답노트] - 기후에너지데이터뱅크 |
| esg | ppss.kr | 국회, 금융사 해킹 과징금 '최대 매출 3%' 추진…ESG 공시·디지털자산법... | https://www.ppss.kr/news/articleView.html?idxno=325097 | → 대표: 금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화 |
| esg | econovill.com | 국회 금융입법 속도…해킹 과징금·ESG 공시·디지털자산법 처리 '주목' | https://www.econovill.com/news/articleView.html?idxno=759734 | → 대표: 금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화 |
| esg | hansbiz.co.kr | 삼성화재, 글로벌 수준 지속가능경영 리더십 입증 | http://www.hansbiz.co.kr/news/articleView.html?idxno=891661 | → 대표: 삼성화재, 기후변화 대응평가 최고등급…지속가능경영 리더십 입증 |
| kifrs | joseplus.com | 회계기준원, IASB 위원 초청 K-IFRS 제1118호 ‘재무제표 표시와 공시’ 세미나 개최 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFBOTGZHQncyWkZkNWphSDRhUGV1S3ZSNDYxWmxtRVpVUkV4SzVxaGV0eWZ1allzUnJ1REVBTXBsY1BLcGpoVU9JblZRWjZQcy1MSFh4Ym5RWEnSAVNBVV95cUxORWdjXzk0bGwzdHhMMzJMQjNCWm5Rb0xxTWctc2lOaFZmQ215Tl9iZS1ZTGlwckpUTjBmUnVmQ2h1V0ZEdHQtUHJrOUhBZEtCUnJ5QQ?oc=5 | → 대표: 한국회계기준원, IASB 위원 초청 K-IFRS 제1118호 ‘재무제표 표시와 공시’ 투자자 세미나 개최 - Daily NTN |
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 | https://www.intn.co.kr/news/articleView.html?idxno=3000418 | → 대표: 한국회계기준원, 투자자 전문위원회 확대 - intn.co.kr |
| kifrs | greened.kr | 새출발기금, 회계처리 오류로 과거 손실 600억 늘어…재무제표 다시 작성 - 녹색경제신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5VWExRb21kWUZMSWk4d0NUUVpqQ3UzQXdtOHZzY3QybEJ1Vk9NbDhVQ2RaWVlISUY2bE9tQkg4clltVEVfLWFvcm9PMDNicHdvdV9FNzIybVZoN3JtdXlTemRHZmxzc1Z1?oc=5 | → 대표: "재무제표 정정 또는 고의·중과실로 손실 내면 이미 지급한 성과보수 환수" - 한국세정신문 |
| kifrs | 한국경제 | 화우, 장석일 전 금감원 전문심의위원 영입…회계·감리 대응 강화 [로앤비즈 브리핑] - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBCVW1xY0w0Z3V6ZmNNdl95dVl0cXpURnV6SnlaVkpmMGdoM3VFbEk0VGZjN0NsMTBTdGxTYlRKNl9aZHg5Rmd4d0JQNkRtam51RTJabFE3dUc4Zw?oc=5 | → 대표: 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 |
| kifrs | view.asiae.co.kr | 화우, 장석일 전 금감원 전문심의위원 영입…회계감리 대응 강화 | https://view.asiae.co.kr/article/2026112613375378875 | → 대표: 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 |
| kifrs | yna.co.kr | 횡령 숨기고 매출 부풀려…증선위, 회계기준 위반 5곳 제재 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1MVW1wcUljVnRESDlvUjI4eFRLWGJ3bFVrUmNpbVd0VVJZa0F5R3hGXzVrX21XYU45VlU3VTRnMl8xNmdxZ3JIdGdMN28yZ20tbWZuQUxUWHN2UkXSAWBBVV95cUxNZlMyTkFGOFF4OWlBcGVYVDRpQll6YnpodThMQ3piSHBDMGU4VHllVmFaallmNmFCdTN5TnotTmhjOFdUeGZQVnhSTXpkczlBRmtEYnl4RDNLdUFNcUNTcHc?oc=5 | → 대표: '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 |
| kifrs | newsis.com | 금융당국, '회계기준 위반' 휴민로보틱스 등 5곳 감사인 지정 조치 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE52cVIwcHZXSjVQSU82LUU1cTFGaUpqUW1wQTJFeVVhVGZZbkNHVnBmUE45MEp6UWc4eFBGLXR2Znp0c1duTWRtcGJ4aGRaSHNfV2VBRzZNWkt1bTVkNDhlMNIBeEFVX3lxTE9KTklaaHJzMHFkUUVkbldnZ3NoZkU4bUFNOEVDZHpKVWdnV0dWNlFaVjlZSE5XSURNcl9JM1JUUHRXY0NUbkkyVjJJU211RW5pRTIxcXlMcWpTZlpONklENnR3MkRTd3o5eTlxeE5aTjZRSkZTc0JMZw?oc=5 | → 대표: '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 |
| kifrs | biz.chosun.com | 금융 당국, ‘회계기준 위반’ 휴민로보틱스 등 5곳 제재 - Chosunbiz | https://news.google.com/rss/articles/CBMigAFBVV95cUxQUjJtcDNuTFhnd2FYODBubHdGdUpRNkFrODcxbUUzNEtXN0FDX3I0VDV1amRpSi1KX2w2eWpPVlFwaVRqQUpzcllJaW53R2gwNU0tcWtHam9QN0Y3aHJzLUVtNEtzUC13RnIxMHpvT0VYN3VMQUNHSV9Ubm9aV0VDTNIBlAFBVV95cUxPSXlzZUM5YmsxbHhKQUk3SkJ6ZFJCZk5yb0F2dEZia015RHBJTmF4RFJLcVVDdmU4clpMNS1TYVJJbjd0NHptMFdhaXF4alFfcC1YZUpVSW9YbGlJeTZFYlFiZVRoUkx1c0dQYmszRGoyaVJ1ZkxZbGoyd1h6M29VWXkyQVdNY3JSeDRYWGRxdGk3dldo?oc=5 | → 대표: '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 |
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - edaily.co.kr | https://news.google.com/rss/articles/CBMigAFBVV95cUxQNWxObDM0QWZ5cW5EbS1oVXFjTnVDaUF2SXljLVNvaGw3TDBzekI2X1VibEcydm8wdGZaYkU4aTVGMHhGOER6NEh6YWc2aTBnQ1I1eXVNSXNjYjN1U1FEU0RSSlBGMTRONzh6S01SZzFKRExBak5SLTIzT0xxeG0wcw?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | ajunews.com | 금감원, 내년 새 회계기준 시행 앞두고 K-IFRS 설명회 개최 | https://www.ajunews.com/view/20261130073816481 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | ajunews.com | 금감원, 내년 새 회계기준 시행 앞두고 K-IFRS 설명회 개최 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBSWUhzU094bmMyaHd6Q0tUUWYyZ1gwVkVFRkRHOVRGa1ROYWFjdGVjbGpyb3oxZU8xajV2Q1dhSUM5b3NMeVFHNUN0SFQtdmw1SVlTQ19hLS1DQdIBWEFVX3lxTFBQbnkwYS10LXE3Wk1YalRUbTA5ZnZreEN3eVpEaFhXX1lQVzFUMVBQMnRnN29FNmxQQXFuUFpiVFZnVWNvN3RWZ3RiZXJtTTdaY1VRUU9OckI?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | dailian.co.kr | 실무사례까지…금감원, K-IFRS 제·개정 내용 설명회 개최 | https://www.dailian.co.kr/news/view/1720784/?sc=Naver | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | yna.co.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 | https://www.yna.co.kr/view/AKR20261128054000002?input=1195m | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | view.asiae.co.kr | 금감원, 내달 K-IFRS 제·개정 설명회…선착순 각 350명 | https://view.asiae.co.kr/article/2026112716555610618 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | yna.co.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBBaTBXQXdxd01sd0pMeTgtWjJpTUJYUFdpdmhUVFpYNDl0bGhqd09BWjdoZElDRkZ5NUx0clVQb2xfcUVPRUdMd1Y5bVBOUjByMnUtaVRfYkdJSGvSAWBBVV95cUxNYlFEbU1DRjU5czg3V0Z4U0dwcXU3ZXhYTVR3eGVXajlkLTVPWnNFSWh3cEJjWW90Q1hLekNLS0F0Z0U2Y0VGUW5kOVdCdnJUQy1kTGNlRnc5QThUT2xKbzQ?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 |
| kifrs | joseplus.com | 회계기준원, 투자자 전문위원회 12인으로 3인 확대. - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFBIaHFndzBsVnRHVzdQV1VGLU5QRjdIQWhfYVFmdkdmeHN5eDVISTNPcTcwZ0kwRnM4MkhVU2U3c0pJQUp4T3hTdVFSVlhfa2hvcW9XR3BiZkzSAVNBVV95cUxPUUwzT3BBMUs4SXl3UGVheW11Rmlad25HcEpRMnpBZFU2aE8tZEtkdUhWMlF3Umt0Rm1ySXpJVHFzWjhHc3gtWHdTeGtfS1Q3M25POA?oc=5 | → 대표: 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1OV0dfRDczcDMwdGljSGJHd0JmRWp6d1U3SzZfMHhaTGM1c1IxV0phY0JES0J2THVlVGpoSUU0REotUW41RTBnS1phOEdOT0U5Z1pPbGxENHFuY1dncWtNYtIBeEFVX3lxTE9OZE1oLUU0R1RQcjEzdWxfNXFzQlh0SlU5czdEMHJqOFVWZUhIcWtvRXM4QjhETEVvbXVzNEZyT0VINXh6TkRDd29zWlhxUElCSEM2cUJRMF9lLXBmSGkwdWZ6TzBWcVd0LWpSSGxpeTByaW9sOUt1Tw?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | econovill.com | "내년 회계기준, 어떻게 달라지나"…금감원, 내달 K-IFRS 설명회 | https://www.econovill.com/news/articleView.html?idxno=758832 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 | https://www.newsis.com/view/NISX20261128_0003887122 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | pointdaily.co.kr | 새 'K-IFRS' 도입 대비…금감원, 내달 제·개정 설명회 연다 | https://www.pointdaily.co.kr/news/articleView.html?idxno=327957 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | asiatime.co.kr | 금감원, 내달 회계기준 개정 설명회…실무 대응 지원 | https://www.asiatime.co.kr/article/20261127500383 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | news1.kr | 금감원, 내달 K-IFRS 개정 설명회…기업 회계 실무자 등 대상 | https://www.news1.kr/finance/financial-policy/6369594 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | news1.kr | 금감원, 내달 K-IFRS 개정 설명회…기업 회계 실무자 등 대상 - 뉴스1 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBxU3lva0d3WDJRcHlZSXlHNXlWSlZjY3hxRGZaZ0ltUVEtWm5IUjZZbi03X0JwOHk4V2NoX1U4TmVNX1ctUFNRTE5uc1B6RjBOVHl3MGNGTkdXN080Nl9oeEExUQ?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | etnews.com | 금감원, 2027년 새 회계기준 시행 앞두고 설명회 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE9qQUZNQldEb2hZX2RCblF2QUxCSlRuRC12Z0JRNTV5V1JkMTRaaWdSQnVNcEctZkp0RktKcS1ZcHlqSXFZSG9LR2dfcXJZZw?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | 이데일리 | 내년 K-IFRS 제1118호 의무 적용…금감원 "기업들, 도입 준비 철저히 해야" - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5ld2NBM0dGUjlxX25jVjFiQmV3cVdPQ0FLYzFUQU8yX2lqUEItQ0JJZ0hEdVBVai1rNmlrZXc5b2stUHhoYWdkdDZpQTAyTWdBM3ZnQUNYX3ZMMjI0cXNKUjBRcjN0UjJXYWNkYkdvSzNOT2c?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | yna.co.kr | 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9HdzNlalNOQ0Z1V1Bvc3htT0dPUTdRUG9xQWtTZmx4Ty1YdGRVNHEwZHM1RmZnMDNNYy1ta3k4Rkp4c1c5ak5abFRaemlkMVJxSndadFVYbXBWV2PSAWBBVV95cUxNMmJYczY2eWxWNlcybDIyMGlQbFJleWNWRUZJMi1Sb0V5d2EyTzlWcm5mbER2WXdzOGpRQ0JHREtubElCVl9PV3ZtN1I0N0JYTmpfY19YYjhPZkQxelRwM0o?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | insnews.co.kr | 금감원, 내년 새 회계기준 시행… 기업 준비상황 점검 당부 - 한국보험신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5PTnlLYzlLQklteE1MaW50MjZwRV9RQkRtZDAyal9rdVpCc1pvNXk0M2tCS2hLOVpFa18tVDFmd0VQTDh6bmVBZGR3dkdIU1VFR0ZrWWFrOFpRRkZ1a0Z1eUxsNG9UOG5ncjZF0gFvQVVfeXFMT3dydTBxd2xRSzI3ekVzdF9GVEdtakV1TURuT0VTOEFSbkloTURQV0UzX0F2NWk2MVFqYVBFaDdZN0M2V2xTOGhwR3N1RTB6QnNWUlhNLU9RNkVEbUpmZk12cXlUb3NXUmJJc2dWcFFn?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | g-enews.com | 금감원 "내년 K-IFRS 제1118호 본격 적용…기업들, 점검 철저히" - 글로벌이코노믹 | https://news.google.com/rss/articles/CBMiiAFBVV95cUxPOGFldExqZEFIdGQycE1SbC05ZHV2Z1JaajVGU2YwOWtuSkJ2bmc5aFFSQmJEdGlSVG91anA4RXIyanNELXJDOEd3bkVFclVVRGlSa3E5V01Tb3lyOFZOVVpzQjZYSHo0MUlzSjlEd3dBeTdKeHh5dHlGNUc0VEcxZzFIdW5HRHhB?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | viva100.com | 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 | https://www.viva100.com/article/20261202500859 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | etoday.co.kr | 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공... | https://www.etoday.co.kr/news/view/2655696 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | yna.co.kr | 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBtMWMxOHl0eVNxNlgtS3FWQlpfZDJlRTJ1M1FZR3Q3bmlOQlRqVW5ILTNtcWw4TWVwYnFsUEtfbGdQbTdRZDBGYkZmMnlRMktpbjRKLWV6eG9IOWvSAWBBVV95cUxNUUVMZ2g4Z0Q1RHJqX09zSGt6RTkwVUMxa1dPYndMdmp3RGpMc2xheUtDdTRoY2lBRzdYVkNQOWpJckxHLXNHSmdLNVhPUGxyQ1ZqUVBiX3laU25lYUljQUM?oc=5 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | g-enews.com | “상장 유지하려 매출 뻥튀기”…금감원, 회계심사·감리 지적사례 11건... | https://www.g-enews.com/view.php?ud=20261202151400494923c501012_1 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | news1.kr | 관리종목 피하려 매출 뻥튀기…회계심사·감리 지적사례 공개 | https://www.news1.kr/finance/financial-policy/6373458 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | srtimes.kr | 금감원, 상반기 회계심사·감리 지적사례 11건 공개 | http://www.srtimes.kr/news/articleView.html?idxno=219278 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | yna.co.kr | 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 | https://www.yna.co.kr/view/AKR20261202067000002?input=1195m | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | dt.co.kr | 관리종목 피하려 매출 부풀리기…상반기 회계·감리 지적 사례 공개 | https://www.dt.co.kr/article/12098433?ref=naver | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | pointe.co.kr | "연결서 손상처리하고 별도선 누락"…금감원, 2026년 상반기 회계감리 ... | https://www.pointe.co.kr/news/articleView.html?idxno=88755 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | view.asiae.co.kr | "매출 부풀리고 재고 수량 조작" 금감원, 회계감리 위반 사례 11건 공개 | https://view.asiae.co.kr/article/2026120209124294393 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 | https://www.tfmedia.co.kr/news/article.html?no=208000 | → 대표: 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 |
| kifrs | kr.investing.com | 미국, Nvidia 범죄 아닌 사업 관계 조사…재무제표 재작성 위험도 - Investing.com 한국어 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1yZkY3Y3EzRm9xQnJUdEd4OHNrbXZrNXVkSWFKMTFIQXRCYzdzSXdTNkZhRk1JSkFKX2ZSem1MbXdFcDV1czRnQldPVFN1MkhyeGdLTzBsTzFSS2kyeWktbmJkSW14SzdxT3c?oc=5 | → 대표: 엔비디아 덮친 회계 리스크…메가스피드 거래에 재무제표 재작성 가능성까지 - 뉴스핌 |
| kifrs | jemin.com | 엔비디아(NVDA) 회계 리스크 확산…젠슨 황 논란에 재무제표 수정 가능성 - 제민일보 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTFBRWHczMkJ4R3FuT0trRkI3dGg3Rjg5Qm1OSkpBUUp1TlZvN1h0Q2JsYXIwTlNJNm1YVnk4b05ZdnZqSDJNYk0wbHJtcnZ5dy1GM0RrWmV5R0xYNjhzVGpER01WZGJkT0E?oc=5 | → 대표: 엔비디아 덮친 회계 리스크…메가스피드 거래에 재무제표 재작성 가능성까지 - 뉴스핌 |
| kifrs | industrynews.co.kr | 두나무·빗썸 실적 '희비'…가상자산 평가손실 '회계기준'이 좌우해 - 인더스트리뉴스 | https://news.google.com/rss/articles/CBMickFVX3lxTFBfTndtNzZCY2tiYk1BWjdCX1EzSnN0ZkVrX1F5WF9oQVVlcE5QOHVQU19QQVNIZkE0T0k0T2RUM3lfREhHY0VLYk9qbnF3T1FRVl9lMVdJRnBsazltSWlyaUYtcEJVZU80Y0lBenFYZ25UQQ?oc=5 | → 대표: 올해 두나무 흑자·빗썸 적자…"배경엔 회계기준 차이" - 연합뉴스 |
| kifrs | tfmedia.co.kr | 금융위, '회계처리 위반' 해태제과에 9억 과징금·감사인지정 3년 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE1nVW9jUjhaYTVIc1p6ZjFubzYwSEFsUDl4Zkw3dkpKN2hoeHJoUHFBVDFVa3kwZm5XSEpwM0lXcUd3ZjRiZkhVcThYYlNRa0dfOFZCdUFENUpLVGFWclp2UTNvcw?oc=5 | → 대표: 금융위, '회계처리 위반' 해태제과·관계자들에 13억 과징금 - 연합뉴스 |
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
| tax | journal25.com | 용인 JTX, 부가세 영세율 적용 길 열려…세법개정안 국회 상임위 통과 - 저널25방송 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5tU0lkREc0RGlLWEVzS2U1T2VQd0FxeHdGaVlqVmhlUlhTbjkwb3MzaWY0MTVIMzhUWk9KUXBnNHhTNWtoTkZvRENpMUt0WVFNcnZQNHd2UlhGcGdDSFU1ck0xYkxKUW9TOHptMQ?oc=5 | → 대표: 임종득 의원 대표발의 '조세특례제한법 개정안' 국회 본회의 통과 |
| tax | gukjenews.com | 임종득 대표발의 조세특례제한법 개정안 2건 본회의 통과…농업·지방소... | https://www.gukjenews.com/news/articleView.html?idxno=3771889 | → 대표: 임종득 의원 대표발의 '조세특례제한법 개정안' 국회 본회의 통과 |
| tax | newsian.co.kr | 서삼석 의원 대표발의 면세유 지원법 국회 통과…어업·섬 여객선 면세... | https://www.newsian.co.kr/news/articleView.html?idxno=102564 | → 대표: 임종득 의원 대표발의 '조세특례제한법 개정안' 국회 본회의 통과 |
| tax | dailian.co.kr | 소공연, 카드매출 세액공제 연장 환영…“상시화해야” | https://www.dailian.co.kr/news/view/1723305/?sc=Naver | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | pinpointnews.co.kr | 소공연, 신용카드 매출 세액공제 1년 연장 '환영'...상시화 촉구 | https://www.pinpointnews.co.kr/news/articleView.html?idxno=510975 | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | m-i.kr | 소공연, 신용카드 매출 세액공제 1년 연장 환영 | https://www.m-i.kr/news/articleView.html?idxno=2026977 | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | yna.co.kr | 소공연 "신용카드 매출 세액공제 우대 연장 환영…상시화해야" | https://www.yna.co.kr/view/AKR20261203168500030?input=1195m | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | sentv.co.kr | 소공연, 신용카드 매출 세액공제 1년 연장 환영…“상시화 필요” | https://www.sentv.co.kr/article/view/sentv202612030233 | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | biz.chosun.com | 소공연, 카드 매출 세액공제 연장 환영…상시화 요구 | https://biz.chosun.com/industry/business-venture/2026/12/03/DR57XIADWJHALELDTLL2DDDOEI/?utm_source=naver&utm_medium=original&utm_campaign=biz | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | newsis.com | "카드 매출 세액공제 유지에 안도…항구화 해야" | https://www.newsis.com/view/NISX20261203_0003894504 | → 대표: 소공연 “신용카드 매출 세액공제 1년 연장 환영…상시화 필요” |
| tax | viva100.com | 2028년부터 중고폰도 매입세액 공제 받는다 | https://www.viva100.com/article/20261208500577 | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | koit.co.kr | 중고단말에 매입세액 공제 적용, 구입비 부담 완화 | https://www.koit.co.kr/news/articleView.html?idxno=210313 | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | news1.kr | 중고폰 매입세액 공제 길 열렸다…단말기 구입비 부담 완화 기대 | https://www.news1.kr/it-science/mobile/6379402 | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | etnews.com | 중고폰 매입세액 공제 2028년 도입…판매가 인하 기대 | https://www.etnews.com/20261208000145 | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | yna.co.kr | 내후년부터 중고단말 매입세액 공제…안심거래 세 부담 완화 | https://www.yna.co.kr/view/AKR20261207132300017?input=1195m | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | digitaltoday.co.kr | 정부, 중고폰 유통 활성화 나선다…부가세 공제 특례 도입 | https://www.digitaltoday.co.kr/news/articleView.html?idxno=721086 | → 대표: 내후년부터 중고폰 매입세액 공제… 안심거래 사업자 부담 완화 |
| tax | yna.co.kr | 국회의장 만난 정의선 "세액공제 도입, 국회·정부 지원에 감사"(종합) | https://www.yna.co.kr/view/AKR20261208112151001?input=1195m | → 대표: 정의선 회장 "세액공제 도입, 국회·정부 지원에 감사" |
| tax | nocutnews.co.kr | 국회의장, 기아 공장 찾아…정의선 "세액공제 지원 감사" | https://www.nocutnews.co.kr/news/6618625?utm_source=naver&utm_medium=article&utm_campaign=20261208161650 | → 대표: 정의선 회장 "세액공제 도입, 국회·정부 지원에 감사" |
| tax | pointe.co.kr | 부산시, 지목변경 취득세 숨은 세원 찾아 400억 세수 효과 | https://www.pointe.co.kr/news/articleView.html?idxno=88951 | → 대표: 부산시, 취득세 과세기법 개발… 400억 원 숨은 세원 발굴 |
| tax | news.ifm.kr | 추미애 지사 '지방세제 개편안' 국회로…지방소비세율 25.3%→40.3% - 경인방송 뉴스 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE0yTlpFX243TktMVXNrRWxyUGF4ZjVRNUMzQ1J6Vm5JTFhYM3BLR04zNjFGWkVMeXp5SG9JTE90WHZnajloQkRXNjB6dl82eC1tWURISjV5d3BjYXM2c1FWNVdON0vSAWhBVV95cUxNNWdtNnZSYW0wN0hDR2QzUFRuNFVVOE1WeFBlTXZnSDNjRVRKa2ZaWW5pNHZkbnNkLXZ1b3B6UXRNc0N6NGJWTWpPYXR6RFFXdTllcUNYVFVPMWlJeVhoZmxRT1FXenhNZg?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| tax | yna.co.kr | 추미애 제안 '지방세 3대 과제', 국회 입법 착수 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE5RbENMMG1vdm8wdDdZbDE5Q1ZfbWtDNzd5UTRTU2pMc2IzYVpoOE9fejJzamlfcUw5eHdjd1VCRmJlS0Fmc3M4bHJ0bGpvNF9GZHY0VTJwU0VjME3SAWBBVV95cUxOWTdJRzBnckZva3pINjQwNXdCZ3RNTVFjNGdSOFFXekw5X3Q0YVl1eENBbUwxaUNkT29sbERHQXpRYThhVGk4aWFpNTNMZUZSV0xZUjNnVGYzOGw3UzU2a3A?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| tax | newspim.com | 추미애 지사 제안 '지방세제 개편 3대 과제' 국회 입법 본격화 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFBWdVA4T0p0YVN4LUdhWTZfUnZTdjhhM2FRV0o1ZVROaXU2cUJRTVRZRG9jMEtkVEh1YW8wZzdycWJFVTYtVWc0S2FpXzQxMjN6N1RfYTFKZS1LMHhi?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| tax | suwon.com | 추미애 지사 제안한 지방세제 구조 개편안 국회 입법 절차 돌입 - 수원신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE0wNzAwdTRPSEJuYmlseURxMU1ZcTdCNHBWNURCTmF6NHJwVlhHNnBaT0RTMlREZkNRZ0V1VHh0XzFDa1BrMDRtanRnbU42TmI5QWpqRnBDNzFyNXR1dUtEUjRfSFNCdw?oc=5 | → 대표: 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 |
| icfr | mydailybyte.com | 엔비디아, 내부통제 취약점 공시와 핵심 인재 상실 위험에 3.5% 하락 - 데일리바이트 | https://news.google.com/rss/articles/CBMikwFBVV95cUxNYldQSlFrNURGd3R2S0w3aFhYa2c4VFl0TjBxdzF2RmJSM1BhSDNiNkc1UWpIbkZjZENUQWN2WVF2elRjZU5jUFVNeXIwaFBoVDRwcVhiMUdzNDE1YjJTV2tFNkJDTTFjTjlmOGxFNWhyTmVhWWFPeDkyclVqck1Kc3ZVYVlvX0ZnYnpfQk9VWWxWQ00?oc=5 | → 대표: 엔비디아, 내부통제 취약점 공시 후 3.5% 하락…128달러대 - 블루밍비트 |
| icfr | ceoeconomy.com | 엔비디아, 젠슨 황 조사 속 10-Q 제출 연기…내부통제 취약점 공개 - CEO Economy | https://news.google.com/rss/articles/CBMitAFBVV95cUxPWDJzajE5bk5KSzRaR3V1aWZCNEdTWnFIME16ZTVJU1JHazRpTzRORXc3THRXU1U4eUJ4M1paNUpkZ0FVRy1uaEl6a2tHLThDNVFpbnd3YnlBTzA2dDdYVFF5WFNuMDYxVUhZV3R5eUNlanhieTQzNV9fXzVvaUJMR3EwaV9MNG1hdFBhc2Ruc2p5N082c2xkbE5DVXN6TlZyMVJ5N3VtYnZzNWNZNlQyR2RTeWI?oc=5 | → 대표: 엔비디아, 지연 10-Q 제출…내부통제 취약점 명시 - 토큰포스트 |
| icfr | blockmedia.co.kr | “젠슨 황 논란에 흔들리는 엔비디아”…美 당국 조사에 내부통제 취약점까지 - 블록미디어 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5tQWZ6YUpYYWlOVzRfUG04Z0xMRkRXdXpjOHVRZHhsZmVqbHdlRU1ISnQ0VkpZaENKTkFfTXd6TkNCM0NqdFJBajM4WWpzQmUwcTZkT3hRRFU?oc=5 | → 대표: 엔비디아 10-Q 제출, 숫자는 그대로인데 조사 기관은 셋… 내부통제 취약점이 투자자에게 뜻하는 것 - 네이버 프리미엄콘텐츠 |
| icfr | mstoday.co.kr | 엔비디아 내부통제 논란…황 CEO 연봉 1달러? - 엠에스투데이 | https://news.google.com/rss/articles/CBMicEFVX3lxTFB1cVN1OU9SSVhacWlXRUkwb2N4MDlVM01POXhRdUpaSjZrazhBNkpnZVhyU3loclJfclNqa0VlbTk4ZWZwb0c3bkh0OXF3Q2dEVmRUOV9BeVdPc2hET0VBWmNSNVpwZ1JCbGxEamVEZ1TSAXBBVV95cUxQdXFTdTlPUklYWnFpV0VJMG9jeDA5VTNNTzl4UXVKWko2a2s4QTZKZ2VYclN5aHJSX3JTamtFZW05OGVmcG9HN25IdDlxd0NnRFZkVDlfQXlXT3NoRE9FQVpjUjVacGdSQmxsRGplRGdU?oc=5 | → 대표: 엔비디아 10-Q 제출, 숫자는 그대로인데 조사 기관은 셋… 내부통제 취약점이 투자자에게 뜻하는 것 - 네이버 프리미엄콘텐츠 |
| icfr | news.einfomax.co.kr | 엔비디아, 지연된 분기 보고서 제출…내부통제 미비 인정(상보) - 연합인포맥스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1RQU1FUTh3ZDEtZERyZzFOWGJseERVTk43VEZibUZaV3pPTnVZTUlBOFFhY2tLaEthNURkZWp2M25PaWFrTmhRUHI2UHUyaWdCN05feXM0UkZMdjdrUXFxREtQLVhwLVJhSkViVzZLdmE?oc=5 | → 대표: 엔비디아 10-Q 제출, 숫자는 그대로인데 조사 기관은 셋… 내부통제 취약점이 투자자에게 뜻하는 것 - 네이버 프리미엄콘텐츠 |
| icfr | contents.premium.naver.com | 엔비디아 10-Q 제출 연기, '중대한 내부통제 취약점' 공시… 저는 12월 9일 마감까지 새로 사지 않습니다 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMilAFBVV95cUxOME1laWQzZWc0QlRKMm1yTzItOEdNQWNtaFB1X3ExblEzUDh0eDlXWkNBM21sM2IyMnZMdElocjI0Y1FTcDg4VUJHOXBMTzFyX2haUDFGZVp3UGRadFFSNTR1LUFESTFuajhVa0FGQ254VDNBVklRbGFfTGVLWGNrUVVnc3QyWkVrOWFSREIzVWdJT0hq?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | tokenpost.kr | 엔비디아, 분기 보고서 지연…내부통제 취약점 공개 - 토큰포스트 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9RRUJTd052cTRrcExpZU1BMTRLeFpxYVdZQl9aTU85Y1VlOVo4bzJBbHpCTm4wT05kdkVnSEZLblJ4b1RJX2V6U3NaZUpJYmtfVTlfY19aNE_SAV5BVV95cUxQbWtva2t6cDJwQnlFbjR0WVdid3JjbFhESm95cWpXbDZoUWRZTkxpeXVfRWl3dEVNWVN6UFFEMDBzcXhzcWw0SnNZMjl6X3dfcmJRTEpSRERJSkhGWTBR?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | slist.kr | 엔비디아, 분기보고서 제출 지연…재무 내부통제 '중대 취약점' 발견 - 싱글리스트 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE52NXNERnF3WGVnT0h4SVJ6VUhzMEUydFpwb2VLN3ZQRjdyTjFKeWVQUHVEYkdxeXNuSGUzWlBWMU54cUt2RjVrX2toOEJUWG51M01TZF9MOFVxT3dYSTJzd1F2czVkUQ?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |

## excluded:smb_only (8건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 한국채택국제회계기준과 일반기업회계기준 개정 공표 | https://www.kasb.or.kr/front/board/comm010View.do?seq=2217 |  |
| kifrs | joseplus.com | 한국회계기준원, 한국채택국제회계기준 및 일반기업회계기준 개정 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5IUkF2LVh4RTlPQUVZMlFkOE0zYWRGVXd5ZUJJYVFCSDhvV0Y2cnFPUnZvcHZFb0ZESzg2aFRmVzJBTUY4MUc5RGg1UktTLXV6TkJ4MkVVN0HSAVNBVV95cUxPTGNVUnIyNEVNeVBmR0JscnR0SmlkcFZERFN2cVNhc3VGS3FUNEF3cXZaajNaNVFUVXd5bGVzT3pGSEd2X3pKc3JaWWR5TXAtM0cxWQ?oc=5 |  |
| kifrs | popcornnews.net | 회계기준원, 국제·일반기업회계기준 개정…내년부터 시행 | http://www.popcornnews.net/news/articleView.html?idxno=142495 |  |
| tax | naeil.com | 소상공인 카드매출 세액공제 1년 연장 | https://www.naeil.com/news/read/611235?ref=naver |  |
| tax | etnews.com | 소상공인연합회, 카드 매출 세액공제 1년 연장 '환영'…상시화 촉구 | https://www.etnews.com/20261203000340 |  |
| tax | ajunews.com | 중소기업 졸업해도 세제 혜택 3년 더…소상공인 카드매출 부가세 우대 ... | https://www.ajunews.com/view/20261203143231823 |  |
| tax | biz.heraldcorp.com | 소상공인 근로장려금 최대 360만원…카드매출 세액공제 1년 연장 | https://biz.heraldcorp.com/article/10958210?ref=naver |  |
| tax | imaeil.com | 부동산 중개수수료 요율표는 상한…부가세 10%, 간이과세 중개업소는 4... | https://www.imaeil.com/page/view/2026101018554473359 |  |

## excluded:standard_setter_governance (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 한국회계기준원 | 2026년 제9회 지속가능성기준위원회(IFRS 재단 정관 개정 공개초안에 대한 검토의견) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1133 |  |

## collect:event_announcement (35건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 2026년 제12회 회계기준위원회(2026년 제11회 회계기준위원회 회의록 등) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1135 |  |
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
|  | 금융감독원 | 금융위원회, 제5차 금융업권 생산적 금융협의체 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228598&menuNo=200218 |  |
|  | 재정경제부 | 2026 글로벌 인프라 수주지원 협력 컨퍼런스 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080195&menuNo=4010100 |  |
|  | 재정경제부 | 권대영 제1차관, 서비스산업총연합회 창립 14주년 기념행사 축사 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080199&menuNo=4010100 |  |
|  | 금융위원회 | 대전환위 보도참고 > > 자본시장 대전환위원회 국제자문단(IAC) 위원 위촉 관련 정정드립니다. | https://www.fsc.go.kr/no010101/88334?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 대전환위 보도참고 > > 자본시장 대전환위원회 국제자문단 위원 위촉,  글로벌 투자자 시각으로 자본시장 개혁 박차 | https://www.fsc.go.kr/no010101/88326?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
| kifrs | 머니투데이 | 상장협, 코스피 회계담당자 워크숍…K-IFRS 1118호 대비 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5xekt1ZklkaEpObnJKV2FodzNpM3llSkhNZGRlLUwtVkVadjRYTklkdUw5dXlJT2hlcmVmbWlrQXNLRWtISmxhTkptNEFta0xwME5TYzJHaXJvS3BJUENQVEZhTXB5TWd40gFuQVVfeXFMTTMwUzJUVEhQd3hReUl6d3otd2wzdVMyUUZLNERKdl9hRHN2SmU0aXZ0N1pyMjhmc05tSlp1UExpVy1HclJJR1BCcG00dTlRLTJ6RXNiSzVEYzFEdWhndXRNWHlxTVVTUVhQWmkzR3c?oc=5 |  |
| tax | 한국세정신문 | [프로필]조세심판원 고위공무원 승진자(1명) - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1qajBlSS1sNTQ0cFpIZEo3aG95MXYySTRHZGg4eU9LT1l3em5YLWxhVGRTMEdjc011dEF1bzd3dC00bW5PcXVjMlM2cGhpNGN6UkJZMk5pbFhRSjl1QzY1XzRJejk?oc=5 |  |
| tax | sejungilbo.com | ‘한국 세법학 40년’ 돌아본다…한국세법학회, 16일 창립 40주년 기념식 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBvWmZPdElVbGJ2M01fMmdvZlJ6WU41bUQ3ZDdaa0hHR3NxR0VadXE4NE93RndXenhyTjJ3OEpXWllydDhMNFo1a2hmSDVsNTBVd0c3eDFiTzktWGJyVTZuZ2ZoTVEySXNVSkRycw?oc=5 |  |
| esg | todayenergy.kr | 더씨에스알-동성회계법인, 'KSSB 기후공시' 대응 웨비나 성료 | https://www.todayenergy.kr/news/articleView.html?idxno=306836 |  |
| esg | swtvnews.com | 마크스폰, ‘2027 지속가능경영보고서 준비 전략’ 무료 웨비나 개최 | https://www.swtvnews.com/news/newsview.php?ncode=1065594473366003 |  |
| esg | e2news.com | 마크스폰, '2027 지속가능경영보고서 준비 전략' 무료 웨비나 개최 | http://www.e2news.com/news/articleView.html?idxno=336872 |  |
| esg | gosiweek.com | 한국준법진흥원, ‘2027 준법·지속가능경영 ISO·ESG·CP 워크숍’ 1월 ... | https://www.gosiweek.com/article/1065595857670447 |  |
| esg | thepublic.kr | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 강화 | https://www.thepublic.kr/news/articleView.html?idxno=328481 |  |
| esg | news1.kr | "ESG 공시 정교화"…KCC, 지속가능성보고서 12년 연속 수상 | https://www.news1.kr/industry/sb-founded/6366089 |  |
| esg | smartbizn.com | 한샘, ESG 공시 기준 선제 반영···지속가능성보고서상 2년 연속 수상 | https://www.smartbizn.com/news/articleView.html?idxno=160624 |  |
| esg | thefirstmedia.net | 한샘, 지속가능성보고서상 2년 연속 수상…글로벌 ESG 공시 기준 반영 | http://www.thefirstmedia.net/news/articleView.html?idxno=214622 |  |
| esg | thefirstmedia.net | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 고도화 | http://www.thefirstmedia.net/news/articleView.html?idxno=214593 |  |
| esg | the-pr.co.kr | KCC, 지속가능경영 12년 내공…보고서상 연속 수상 | https://www.the-pr.co.kr/news/articleView.html?idxno=63488 |  |
| esg | bizwnews.com | KCC, '12년 연속 우수보고서상' 수상…"지속가능경영 경쟁력 입증" | http://www.bizwnews.com/news/articleView.html?idxno=153071 |  |

## collect:incident (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 일간NTN | 증선위, 5개사 회계기준 위반 적발…감사인지정·수사기관 통보 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE8tbERqeFNDSFNMVy1BN3h2MlRfYjBHR0ZHWE9TSVFERy0ySkR2Z2gzQnFzNFM4ODc3T1dXSUdRRDQtV01WbDJfcTNUMzR4d2kxdWhxZ1FlSENyWU9IV0RMSXBSc2pRMVlnQWc?oc=5 |  |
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

## collect:no_category (286건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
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
|  | 금융감독원 | 금감원장, 임원회의(9.15.) 당부사항 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228620&menuNo=200218 |  |
|  | 금융감독원 | 주택공급 금융지원 프로그램 및 PF 사업장 매각설명회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228616&menuNo=200218 |  |
|  | 금융감독원 | 보이스피싱으로 인한 카드결제 피해 예방 및 구제를 강화하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228611&menuNo=200218 |  |
|  | 금융감독원 | 2026년 상반기 자동차보험 사업실적(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228597&menuNo=200218 |  |
|  | 금융감독원 | 보험권 소비자보호,보상담당 부서장 확대 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228414&menuNo=200218 |  |
|  | 금융감독원 | 기후금융 협업체계를 강화하여 우리경제 탄소감축과 녹색전환을 충실히 지원하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228399&menuNo=200218 |  |
|  | 금융감독원 | 26년 3분기 혁신금융서비스 지정 정기신청 개시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228070&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 테크파인더 쇼케이스 2026 참가기업 공개모집 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=228069&menuNo=200218 |  |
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
|  | 재정경제부 | 2026년 원화표시 외국환평형기금 채권(원화외평채) 우수기관 선정 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080213&menuNo=4010100 |  |
|  | 재정경제부 | [보도참고]아세안+3 거시경제조사기구(AMRO) 2026 한국 연례협의 결과 발표 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080202&menuNo=4010100 |  |
|  | 재정경제부 | 확대 거시경제금융회의 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080200&menuNo=4010100 |  |
|  | 재정경제부 | KSP 업계 라운드 테이블 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080190&menuNo=4010100 |  |
|  | 재정경제부 | 우리 청년 5명, 글로벌 기후 금융 무대에 진출 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080193&menuNo=4010100 |  |
|  | 재정경제부 | 경제협력개발기구(OECD) 고위급 투자위원회의 참석 및 주요인사 면담 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080176&menuNo=4010100 |  |
|  | 재정경제부 | 비상경제장관회의 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080181&menuNo=4010100 |  |
|  | 금융위원회 | 금융위원회, ｢정부혁신 국민제안창구｣로 국민의 목소리를 듣습니다. | https://www.fsc.go.kr/no010101/88352?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 대전환위 보도참고 > > 자본시장 대전환위원회 국회와의 소통 본격화 - 자본시장 대전환 방향에 대한 공감대 형성 및 국회와의 소통협업 의지 공유 | https://www.fsc.go.kr/no010101/88348?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 주택공급 통합지원센터 개소‧민간정비현장 밀착지원으로 사업 전 주기 맞춤 지원 | https://www.fsc.go.kr/no010101/88344?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 전금업·온투업 등 중소 금융사가 최근 심화되는 침해위협에 효과적으로 대응토록 보안규율과 지원제도를 획기적으로 개선하겠습니다. | https://www.fsc.go.kr/no010101/88342?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 2026년 11월 가계대출 동향(잠정) 및  ｢가계부채 점검회의｣ 개최 | https://www.fsc.go.kr/no010101/88341?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 국민성장펀드 출범 1주년을 맞아  1년간 성과를 점검하고, 2027년도 운용방향과 3차 주력 프로젝트를 논의하였습니다. | https://www.fsc.go.kr/no010101/88337?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 사업보고서 등에 대한 조사·감리결과 조치 - 제22차 증권선물위원회(’26.12.9.) 조치 의결 | https://www.fsc.go.kr/no010101/88332?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 상장폐지 등 회피 목적의 부정거래행위에 대한 조치 - 제22차 증권선물위원회(12.9.) 의결 | https://www.fsc.go.kr/no010101/88331?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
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
|  | 정책브리핑(금융위원회) | 금융위원회, ｢정부혁신 국민제안창구｣로 국민의 목소리를 듣습니다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793322&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |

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

## collect:out_of_scope (210건)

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
|  | 정책브리핑(외교부) | 난민 보호를 위한  우리 인도적 지원에 내실을 더하다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793442&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | (참고자료)산업부, AI 해킹부터 AI 안경까지... 기술유출 신종 위협에 민·관 공동 대응 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793441&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(기획예산처) | 사회적 리더들의 미래 이야기, 미래를 그리는 대담 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793438&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | (참고자료)산업부 장관, 한국자원경제학회 '에너지산업대상' 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793440&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | (참고자료)13차 최고가격, 리터당 60원 인하 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793439&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 알레르기 유발물질 미표시 양념육 회수 조치 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793436&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 과학적 산림토양 데이터로 취약지 선제 관리 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793435&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 글로벌 보호무역 파고, AEO로 넘었다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793437&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 시민 참여 기후위기 침엽수 보전 성과 한자리에 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793433&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농림축산식품부, 2027년 공동영농 확산지원 사업대상자 공모 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793431&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청장, 겨울철 화목보일러 안전 사용 당부 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793425&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농촌 일손 부족 문제, 현장에서 답을 찾다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793430&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리, 청소년 대상 마약 예방 캠페인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793429&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 강원 산간지역 폭설 피해 선제적 예찰 나서 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793423&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 도전하는 청소년이 흔들림 없이 나아가도록, 마약 예방 캠페인 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793426&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리 주재 청년정책 관계장관회의 겸 청년정책조정위원회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793428&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | (동정) 남재헌 해수부 차관  패류업계 현장의 목소리 듣는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793421&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | (동정) 남재헌 해수부 차관 굴 생산 현장 찾아 생산·출하 동향 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793413&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(경제사회노동위원회) | 12.11.(금) 경사노위 ｢사회적 대화 2.0 자문단｣ 전체 자문회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793416&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [부처합동] 도전하는 청소년이 흔들림 없이 나아가도록, 마약 예방 캠페인 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793414&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 한-메콩 협력의 비전, 함께 구체화하고 현장의 성과로 잇다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793412&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 자원봉사자의 헌신을 예우하고, 현장의 목소리에서 나눔의 가치를 찾다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793418&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 2026년 지역개발사업 우수사례 3건 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793411&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 범정부 국제역량 강화를 선도할  글로벌 정책 리더 42명 배출 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793410&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 중기부·산업부, 현대차그룹과 함께 8.5조원 규모 미래차 전환·협력사 상생협력 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793408&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 인공지능(AI)과 지식재산(IP)의 융합,  지식재산 전략의 새 체계를 열다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793409&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 보건복지 정부혁신 위해 국민이 내는 개선 아이디어 듣는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793406&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 정보생태계 회복탄력성 구축 정보무결성 강화 국제 컨퍼런스 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793404&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 2026년 소비자중심경영(CCM)  지정확인서 수여 및 우수기업 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793402&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 외교부, 2026년 하반기 재외국민보호 현장대응부처 실무협의회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793401&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 제4차 한·호·일 인도-태평양 대화 개최(12.11.) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793400&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 청년과 함께 뛰는 외교부 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793398&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | 우주항공청 과장급 인사(12. 14.자) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793399&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 현장 중심의 소나무재선충병 방제 관리 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793396&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 모든 산림기관이 손잡고 '더 청렴한 산림행정' 실천한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793394&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 기본소득으로 되살아난 농어촌 활력, '농어촌 기본소득 성과 공유' 워크숍 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793392&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, 알뜰폰 업계 정보보호  민관 합동 긴급 점검 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793407&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 「2026 국민 공공외교 공모 사업」 성과발표회 및 시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793391&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 조달청 시설공사 주간('26.12.14.~'26.12.18.)입찰 동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793390&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(원자력안전위원회) | 원안위, 「국가방사능감시센터」 출범 앞두고 현장 의견 청취 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793388&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, '2026년 AI 이삭이·애즈티스(ASTIS) 활용 경진대회' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793386&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 연구실도 팀플레이 시대! 농촌진흥청, 혁신연구실 뽑았다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793384&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, 전국 도 농업기술원장 12월 업무협의회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793382&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, 비·우박 겹친 양파 재배지 찾아 생육 상황 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793380&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 국내 뎅기열 토착화 막기 위해 중앙-전국 검역소-지자체 한자리에 모인다(12.11.금) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793373&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | "배우고, 심고, 함께 키운다" 새내기 농업인 정착 돕는 멘토링 성과 확산 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793378&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 반려견 디엔에이(DNA)에 새겨진 노화 흔적, 몸집·성별 따라 다르다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793376&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리 주재 국가시험 공정성 확보 TF 2차 회의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793372&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 자격증 대여, 아르바이트가 아니라 불법입니다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793368&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 버려지던 '억센 식방풍', 건강·가공 식품으로 농가 소득 높인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793364&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | '청년농업인 식량산업포럼 성과공유 전진대회' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793362&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 국방과 민간의 기술협력, 미래 성장동력으로 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793375&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 우박 피해 본 감귤 과수원, 부패 등 2차 피해 막아야 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793360&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 중기부, 규제영향평가로 중소기업 규제비용 연간 약 680억 원 절감 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793370&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 국립식량과학원, 맥류 파종 지연 현장 찾아 대응책 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793358&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 사회연대경제기업, 세계 무대로 성장의 길 넓힌다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793369&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 프랜차이즈산업,  혁신과 상생으로 글로벌 도약 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793374&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 지역에서 시작한 도전, 로컬의 새로운 가능성을 열다 '모두의 창업' 로컬트랙 TOP 13 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793341&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, 기후 위기 시대 한반도 식량안보 해법 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793356&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 겨울철 양계 관리, 병아리 들인 뒤 첫 일주일 보온 유지가 중요 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793354&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 산업부·중기부, 현대차그룹과 함께 8.5조원 규모 미래차 전환·협력사 상생협력 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793345&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 2026년 농촌지도 분야 우수 지방 공직자·농촌진흥기관 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793352&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 마늘·양파 농가, 월동 피해 예방을 위해 '배수·보온·예찰' 중요! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793350&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 국산 품종 '홍산' 마늘, 이상기후 대비 겨울나기 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793348&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | "강한 엘니뇨로 기온 변동 큰 겨울" 꿀벌 월동 환경관리 기술 실증 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793346&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 겨울철 딸기 잎끝마름 증가 우려, 습도·뿌리 환경 관리 중요 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793339&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 농촌진흥청, 2027년 연구개발사업 신규과제 공모 및 사업 설명회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793337&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 2026년 제57차 위원회 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793343&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 겨울철 도로결빙 교통사고 주의, 맑은 날에도 방심은 금물 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793336&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 2025년 일자리행정통계 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793334&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | 아세안 우주 인력  한국 우주 현장 찾는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793333&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "적극행정을 위한 공직자의 성과, 수상으로"… '적극행정국민신청' 우수 유공 시상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793332&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 송미령 농림축산식품부 장관, 제주 우박 피해상황 점검 및 농가 위로 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793331&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 지역 맞춤형 외국인정책, 중앙과 지방이 힘을 모은다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793427&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 정부혁신 국민제안 창구 개설 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793330&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(기획예산처) | 제11차 확대간부회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793329&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 2026년, 500만이 참여한 ｢전 국민 인공지능 경진대회｣ ｢전 국민 인공지능 축제｣로 대미를 장식하다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793325&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 인플루엔자 주간 입원환자 7년 만에 '최다', 어르신·어린이 등 고위험군 예방접종 시급(12.11.금) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793326&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 북부지방산림청, 임업직불금 받을 기회 더 넓어진다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793328&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 주거복지사, 공인중개사도 이웃 지키는 복지 안전망 역할 수행한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793321&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 주거복지사, 공인중개사도 이웃 지키는 복지 안전망 역할 수행한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793320&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 2026년 12월 1일 ~ 12월 10일 수출입 현황 [잠정치] | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793319&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 우리나라, OECD 환자보고지표조사(PaRIS) 연구 참여 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793318&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 「2026년 응급의료기관 평가」 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793317&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | "암 퇴치, 국제사회가 함께" 이형훈 제2차관, G7 보건장관회의 참석해 다자협력 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793316&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 지역 필수 의료의 든든한 버팀목, 지역거점공공병원 41곳 중 15곳 A등급 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793315&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | AI 대전환·지방분권·초고령 시대, 미래 사회보장이 나아갈 방향 모색한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793308&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 국립소방연구원, 구조대원의 아이디어가 현실로··· 구조기술 연구협력단 첫 구조장비 실증! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793371&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 인공지능으로 과학문제 풀고 연구동료 만든다… 「AI Co-Scientist Challenge Korea 2027」 경진대회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793306&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | "7대 미래 전략기술 사업의 돌파구가 될 극한 소재" 『극한 소재 실증연구 시설』 본격 착공 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793305&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국가보훈부) | 전국 보훈관서장 회의 11일 세종서 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793304&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국가보훈부) | 세종시 6.25참전유공자 명비 11일 제막, 2165명 이름 각인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793303&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 주민 삶의 변화를 이끈 지방의회 우수 의정활동, 전국으로 확산한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793314&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 공공서비스는 더 공정하게, 행정은 더 똑똑하게 국민의 목소리에서 정부혁신 출발한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793312&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 지역에서 시작하는 기본사회,  주민의 삶을 바꾸는 지역 기본사회정책 10건 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793310&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 인도 니파바이러스 감염 환자 6명 발생, 연말 연시 방문객 각별한 주의 당부(12.11.금) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793307&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 누구나 어디 살든, 충분한 돌봄 누리도록 「제1차 지역 돌봄 통합지원 기본계획(안) 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793298&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | 국가공무원 7급 공채시험 최종합격자 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793300&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | "퇴직공무원 도움 필요한 새로운 현장 찾는다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793299&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 한국장애인고용공단, 2026 지역사회공헌 인정제 보건복지부 장관상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793420&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 폴리텍대학, 800개 작품 중 뽑힌 8팀, '캡스톤 프로젝트 작품대회' 본선 격돌 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793419&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 2026년 원화표시 외국환평형기금 채권(원화외평채) 우수기관 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793292&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 휴머노이드부터 AI·데이터까지 산업현장 바꾼 올해 최고의 규제혁신은? | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793297&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 팥 터지는 달콤한 한국형 과학, 국립과천과학관에서 즐기는 '동지 팥티' | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793403&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 2026년 중앙-지방 지역통계·데이터 협의회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793301&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 세계 물 위기 대응에 한국의 해법 더해, 2026 유엔 물 회의 폐막 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793291&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 전력망 건설이 지역주민의 소득으로··· 고창·장성에서 상생기반 전력망 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793290&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | '27년 문화선도산단 선정 합동 공모 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793289&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 질병관리청, 2026년 감사원 자체감사활동 평가 최우수 기관 선정(12.11.금) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793288&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | 국민권익위원회 인사 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793287&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "현금 납부 이외에 계좌이체도 가능해야"… 사립대학 증명서 발급 수수료 납부 방식 '개선' | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793286&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "청년의 열정이 정책의 결실로", 국민권익위, 제3기 2030청년자문단 마무리 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793285&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "군 복무기간, 명확히 표시돼야"…고충민원 처리 계기로 병적증명서 관련 규정도 개정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793284&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 국민과 정부 잇는 소통 창구, '2026 대한민국 정책기자단' 활동 마무리 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793283&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | '인제 하추리산촌마을'과 '상주 함창명주마을',  2026년 유엔관광기구 '최우수 관광 마을'로 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793282&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | 식약처, 비·무알코올 표시 제품 알코올 함량 및 표시·광고 점검결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793281&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 소방청, 국민안전을 책임질 항공·법무 분야 전문인재 선발 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793280&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | '27년 문화선도산단 선정 합동 공모 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793279&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 국가무형유산 '경주교동법주' 최경 보유자 별세 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793277&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 국가무형유산 「매듭장」 보유자로 박선경, 임금희 씨 인정,  「선자장」 보유자로 김대성, 박계호 씨 인정 예고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793295&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국가유산청) | 국가유산으로 사회적 가치를 창출하는 우수기업 한자리에 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793293&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(재외동포청) | 차세대동포 교류 넓히고, 입양동포 지원 강화한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793302&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(인구전략위원회) | 인구위, 새로운 인구전망 토대로 범정부 인구전략 이행에 박차 - 장래인구추계 발표 계기 관계부처 합동회의 개최 - | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793366&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, LG 계열사* 대상 침해사고 조사 착수  * LG CNS, LG에너지솔루션, LG전자 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793276&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 기후대응위, 2026 기후위기대응 정의로운 전환 포럼 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793239&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 배경훈 부총리, 출연연구기관장들과 소통의 시간 가져 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793236&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 교육부 소관 법안 「고등교육법」 국회 본회의 통과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793238&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 이용철 법무부장관, 청주교도소 정책현장 방문 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793237&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림항공본부, 규제합리화 현장지원센터 운영 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793235&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 범부처가 힘을 모아 K-이니셔티브 확산을 수출·수주 성과로 이어나간다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793231&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국가교육위원회) | [보도자료] 국가교육위원회 2026년 제14차 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793233&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(원자력안전위원회) | 제2026-20회 원자력안전위원회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793232&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "국가기간 전력망 확충, 속도 붙는다" 송전선로 관련, 장성군 지역 '집단 갈등' 풀어내 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793225&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | "무연분묘 개장공고, 온라인 공고로 국민 부담 줄인다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793224&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국민권익위원회) | 국민권익위, 「2026 국민참여 청렴콘텐츠 공모전」 시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793223&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 김용석 대광위원장,"서울 9호선 4단계 연장, 안전하고 차질 없이" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793230&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 북극항로 시범운항으로 북극해 운항의 핵심 데이터 축적 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793221&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | '통합물관리 시대, 농업용수 역할 재조명' 제23회 농어촌물포럼 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793220&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | '자살예방, 이제는 지방정부 핵심 과제로' 전담조직 만들고 확실한 보상 제공 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793218&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 불교계와 손잡고 천년 사찰림 보전·관리 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793215&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국가기후위기대응위원회) | 2026 기후위기대응 정의로운 전환 포럼 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793219&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 구조금·치료비에 국선변호사·심리상담까지 범죄피해자 회복 더 두텁게 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793216&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | '자살예방' 우수 지방정부 36곳 선정 특별교부세 총 23억 5,400만 원 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793217&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | '자살예방' 우수 지방정부 36곳 선정 특별교부세 총 23억 5,400만 원 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793227&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | "받지 못한 산재보험급여 찾아주는 감사" 근로복지공단, 감사원 자체감사사항 콘테스트 '우수상' 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793212&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 북부지방산림청, 도급사업 안전보건협의체 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793210&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 체외진단의료기기 허가심사 규제개선 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793211&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | [과학과 자연의 만남] 국립과천과학관-삼양라운드힐㈜ 업무협약 체결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793213&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 제48차 유네스코 세계유산위원회 후속 국제전문가 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793208&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(기본사회위원회) | 기본사회위원회, 교육·문화 현장에서 기본사회 실현을 위한 정책 방안 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793204&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 중소기업·소상공인 판로 확대를 위한 신규 데이터홈쇼핑 채널 정책방안 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793201&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 제5차 주택공급 정례브리핑, "내 집 어디에 있나" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793196&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(개인정보보호위원회) | 개인정보위, 2027년도 예산 1,099억 원 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793193&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(원자력안전위원회) | 월성 4호기, 정기검사 중 임계 허용 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793192&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 인공지능서비스 이용자 선택권 보장 제도 민관이 함께 마련한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793190&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(통일부) | 「인도협력 플랫폼 학술회의」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793184&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 'AI가 만들고 사람이 승인한다' NCS 개발·개선, 산업변화에 더 빠르게 대응 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793186&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 일·생활 균형, 산업단지에서도 길을 찾다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793185&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 내년 1분기, 첨단연구장비 기술개발 단계별 이행안 마련 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793180&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | [보도참고]아세안+3 거시경제조사기구(AMRO) 2026 한국 연례협의 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793187&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 인체면역결핍바이러스(HIV) 감염 및 C형간염 예방·관리를 위한 업무협약 체결(12.10.목) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793183&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 청년의 첫걸음 기회가 내일을 여는 열쇠입니다. "내일을 여는 청년의 날" 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793179&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 중앙-지방정부가 함께한 지역 중대재해 예방 1년, 현장의 경험을 나누다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793178&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(교육부) | (한국교육과정평가원) 2027학년도 대학수학능력시험 채점 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793174&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | '품질 인증으로 사회서비스 질 높인다!' 제공기관 29개소에 품질인증 부여 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793171&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(개인정보보호위원회) | 개인정보위, 현장 전문가와 함께 긴급 기술지원체계 본격 가동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793173&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, 제조 인공지능 혁신의 거점이 될 '경남 이노베이션아카데미' 신설 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793205&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 지역이 그리는 인공지능 전환, 5극3특 균형성장 이끈다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793167&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 주택공급 통합지원센터 개소·민간정비현장 밀착지원으로 사업 전 주기 맞춤 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793170&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | 우주항공 연구개발과제 수행기관 간담회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793177&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(우주항공청) | 국내 우주보험시장 활성화를 위해 민관 소통의 장 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793176&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 정부, K-푸드 수출 가로막는 비관세장벽 해소에 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793175&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 백두대간 보호·관리 강화를 위한 제도개선 구체화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793164&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 일자리를 찾는 간절함이 범죄의 덫이 되지 않도록 거짓 구인광고 "예방부터 차단까지" 총력 대응 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793162&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 지역에서 시작한 인공지능·디지털 혁신,  전국으로 확산한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793159&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 차관보, 아세안 연계성 강화를 위한 우리의 기여 및 상호 호혜적 협력 강조 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793153&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 제19회 국가정책조정회의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793160&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 한눈에 보는 2027년 중소기업 수출지원사업   - 총 8,053억원 규모...전년 대비 1,114억원 증액 - | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793157&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | P9권총 사회적 수용성 논의를 거쳐 훈련사격 등 현장 검증으로 안착 중 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793158&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | APEC 스타트업부터 해외 한인 창업가까지… 컴업으로 이어지는 글로벌 창업 생태계 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793156&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 국민과 함께 영화로 소통하는 인권의 장, '제15회 경찰청 인권영화제' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793151&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 'K-브랜드·첨단기술', 국가가 함께 지킨다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793150&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [부처합동] 정부, K-푸드 수출 가로막는 비관세장벽 해소에 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793149&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 정부, K-푸드 수출 가로막는 비관세장벽 해소에 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793148&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 경기 안성 방역지역 내 돼지농장 예찰 검사에서 구제역이 추가 확인되어 방역관리 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793145&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 인공지능·융합교육의 결실을 나눈다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793134&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 2026년 방과후 돌봄·교육 시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793133&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 교육부,  「영유아 사교육 관련 매체 제작.송출 지침」 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793132&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 지역사회와 함께 만든 어린이 안전, 올해를 빛낸 우수사례는? | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793142&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 주민이 만든 지역의 변화, 전국 주민자치 우수사례 경연의 장 열린다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793140&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 취업·자격증 준비에 필요한 '군 경력증명서',  청년의 사회진출 서류를 정부24에서 한 번에! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793138&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 현장 문제를 인공지능(AI)으로 푸는 'AI챔피언 고급과정 인증자' 43명 탄생 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793136&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 부산 이전 해운기업에 대해 선박 확보부터 직원 정착까지 지원한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793203&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 장래인구추계: 2025~2075년 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793131&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 아디다스코리아(유)의 대리점법 위반행위에 대한 건 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793130&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 취업·자격증 준비에 필요한'군 경력증명서', 정부24에서 한 번에! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793144&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | K-신기술로 산업 이끈 주역들 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793129&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | '세미콘 재팬 2026' 계기 한-일 반도체 투자협력 기회 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793128&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 한-에스토니아, 연구개발(R&D)･에너지 등 전략분야 협력 방안 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793127&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-12&endDate=2026-12-12&srchWord=&period= |  |

## collect:out_of_window (210건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융위원회 | 「보험업감독규정」 일부개정고시안 규정변경예고 (게시 2026-09-11) | https://www.fsc.go.kr/po040301/view?noticeId=4171 |  |
|  | 금융위원회 | 「자본시장특별사법경찰 집무규칙」일부개정훈령안 행정예고 (게시 2026-09-04) | https://www.fsc.go.kr/po040301/view?noticeId=4170 |  |
|  | 금융위원회 | 「자본시장조사 업무규정」일부개정고시안 행정예고 (게시 2026-09-04) | https://www.fsc.go.kr/po040301/view?noticeId=4169 |  |
|  | 금융위원회 | 「단기매매차익 반환 및 불공정거래 조사·신고 등에 관한 규정」일부개정고시안 행정예고 (게시 2026-09-04) | https://www.fsc.go.kr/po040301/view?noticeId=4168 |  |
|  | 금융위원회 | 「전기통신금융사기 신고포상금에 관한 규정」일부개정고시안 규정변경예고 (게시 2026-09-03) | https://www.fsc.go.kr/po040301/view?noticeId=4167 |  |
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
| kifrs | lawtimes.co.kr | 지평, ‘AI회계감리대응센터’ 확대 개편 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE05MDRqekxIcGRMRFZhMmdwVnM0OWZ3R2lMRGhka0NDWU1EblRBMFplYXc2bldHUDJvMnJtaG0tSnFaX2U3ckt1WXY1U2FxNk1zVm1yb0lUb09Mb2o5elV4S3ZNWVRfSUJPdmxvRHhR0gFyQVVfeXFMUFhvWmtXbVVXc2lzOTFnYnp6bGFkWnc3T2kzcC03bFVzam5Sb25NNWZsSmt6Q29WVmUyZ0EtYVY4SC1IVlB5QmtXTVIxR005WDVzdDYwcDhramd6dXRGOGh5eHdZRnVrTTBoYV9FNzBFbnVn?oc=5 |  |
| kifrs | PwC | GAAP 2026.06 - PwC | https://news.google.com/rss/articles/CBMiYkFVX3lxTE10WnRURVJhbE95UUxFdUVuVnlWakhCaEhMaXVxczhhdjlnbzJXQ251by1aUEd5NlpHTG9mbkZyMlBGREppZk9xYXNpVDRBc25ZdkhOVFgxQlBidTVIR3J4UzdR?oc=5 |  |
| kifrs | lawtimes.co.kr | 「2026년 재무제표에 대한 중점심사 회계이슈 사전예고」 발표 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBfbVVSbWFCOXVUa0JiekQyWVFwNmx3UWtJa1ViUGRteU1GQWZVM05ld2FKaUg5VkpKZEhMRk5lQ2JHTThUcnhEV0haQVYtMTMxd2tHeWlJYjlNa1Q5dHcyTzIzYzZFVzlIcE40aUtB0gFyQVVfeXFMUHlsUnhFOFZVRUlnSzJaeDVXWWhqaldGNlVTZ2xud25WdEdWVUM0Q3Y1WkZ6MHVZZTVUXzhleE82UU1UbENkam4xQzE4WUZWbmEwU3RrTzRaaHZFbk9mVjRveU1kcFFrb2lXZXBrWnRld1FB?oc=5 |  |
| kifrs | news.bizwatch.co.kr | 회계감리 중징계 영풍…내부통제 시스템 허점 논란 - 비즈워치 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5aNFQ0V2JXaVMtOVBoRVNNV2RZNE1GYS1mcE1Gd0J2NDA2YnhGaUV3cFJmZldxRDh3eUdNdkxvRktUNEFkQ1NkMVFCaVpBZG9TenNBYVR0Y09KUkZnS0poeUxQNjhEaXhKVVVSVg?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑥] 두 개의 영업이익 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5FRUxaZW9oYmNpYTBhR3h5d0VOQ0NtQmxKU0NHTTFsc3ltYkhTQURmNmV6TGMwNnBtOE85QjFvT1l5Sk9zRHpUX1lwZUYycTVsY1NYRW9seGpuN0QxaDZqdVZLeGczMk1i?oc=5 |  |
| kifrs | news.kbs.co.kr | 금양, 회계처리 위반…“행정소송 맞대응” - KBS 뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE8yTHV4QVF4ODRCdkZraVFaV0ljWkV1Wk5QOFVQRUF3SEZRaXhrNll0bU9ONkxuZTBzaHhNOUtLTDRXVFR5bFZMWWlTM21YSHRrOVJaTHlabWphRzg?oc=5 |  |
| kifrs | joongang.co.kr | 법무법인 지평, ‘AI회계감리대응센터’ 확대 개편 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE9vMHpYaEZibllYVUpNMThST2MxRi1ZelNUd3BBWG5qbVM4M2lSNEttSDRzRG5Vd3NrWGxyTFp0VHpBajV3Qll6ZmJIU3dtT2x3OGlpdU5n?oc=5 |  |
| kifrs | crowe.com | 2026년 재무제표에 대한 중점심사 회계이슈 사전예고 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5lYjFWby1TbVI5SWdPLTdTQXdhX3lfdi1GektuUG5LQ0FLMDlDbWVsYm11S3o0ZDlXeEIwTlVxZzlmYVdDajVSUWJDY3FVSGZxSG1Ublg2M2E?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈- ②] 손익계산서, 이렇게 달라진다 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5IdHFEOXBDenRyV1dVZ1loZ3FhZWMzSG5WOU1VZTZMNm9mYmRETU50U2I4NS1NME50eW9MYkJ6UUhkQk5HbDQ4Ym9IZk1fVHJZWTFvRTcxSEJJbDhZUXVxVVFjZDZpalE2?oc=5 |  |
| kifrs | 매일경제 | 한국회계기준원 “지속가능성 공시 이행지원 강화”…2028년 법정공시 논의 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTFAwLTNLemxMVlBZa2kwOTN2RHc3WmR4TTEwM0JHbmN1eXVJdkxJZGFjcl9xQTlEalI4YkVXVHh2QmpuTDZxWXNTZHBiTWJhTTJSdFE?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑤] 업종별 영업손익, 어떻게 달라지나 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9SVjZJemtScFBjbHlLSTBXWXR0ZVpzU29NVVZlTzczMXlsXzFwalhyZHdyVGNCeWNkRjRtMHlPbkJrQ1k4eld2bnZ5THZyaXZIOGRIQVczbjNFekZLYmFhMktTM2JJUHVx?oc=5 |  |
| kifrs | yna.co.kr | 감사 전 재무제표 제출 위반 76건…전년보다 24건↑ - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9lODhfd3R3TUpXOFZneW5tMjJ0OEVEeXBMWExHS1F1MzNOdExVUlNsdTFwYVpFZTRxLXNTZzZoZzRmQnhhYW5ZZlhtUjJJM1M4YXA0ZWNCbU5ubzjSAWBBVV95cUxNUWMwYlBCMlpvS2R1a2dOaVdCYkRqcE04YXNwb0JCSC0xb3NSc05OM194Z2dCcVhiSFU1elMzQklVZHNCc2dtRG1wMk5kSTJmMW1rVWZWdDFQcjZrZFVRTno?oc=5 |  |
| kifrs | CPA뉴스 | 한국공인회계사회, 『공익법인회계기준 실무사례와 해설』 발간 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFB1T0FfdnRKR0ExSkF3WmpfeE04WFlIc0Y2bFNSOGRxS3g1Um1uUjJycWgwUHk4a3hsd01DZnM1SzI1NGlmd3dQQk5TT3ktQklMWFg4aEd5OEZZbzdIVExsdUdsWTFfaFVl?oc=5 |  |
| kifrs | etnews.com | 금융위, 영풍 회계 기준 위반에 역대 최대 과징금 204억 부과 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE5vREM2cVZSaUxLbUJIdC1qbWVaLUE1Zk5rT0pwRzJyWFVaYUFLY2wxMnd4SGwyUGN4OXBiSzY1Si1oLU1qMGhobnR6dV9xZw?oc=5 |  |
| icfr | 한국경제 | 외감법은 경찰, 자본법은 중수청…분식회계 수사 차질 불가피 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8wOF91b3FKNTlVV3FUM3J2amdHek9VS29CTHZ1N3d3NFJiOWtOakNkRVRPSzhFd3ZKMHM3RkRmcW9QeE9hRFV4NHNhbmQ5Q0RSNUpIbEYyOG9zUQ?oc=5 |  |
| icfr | newsroad.co.kr | "내부통제 효과적" 자평한 빗썸 경영진…감사·회계법인은 "취약점 발견" - 뉴스로드 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5Cdzl4cjBaTmg1YmMwNTFrUm16YmVUcW9lTlBfcU1YWFBXR3kzeGkzWEtibERzajFnMG92Wk9oYWh6Y3FHRTdDNEJJVkNVZWxXLVdLYWpTUm5CWThiTGV0cURIcldhZDRMYU04?oc=5 |  |
| icfr | mediapen.com | 신외감법 후 외부감사 기업 증가…지난해 4만 2891사 - 미디어펜 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1scWRLWExwNnFZVlItbzk2QnhHMGo4VkdGc0Y5Y2dseDMtOGFxNDB0LWhTalFDV3J2ODNudEFnTllWZS1odGEweG52dU0zVGlLRFpNVdIBWEFVX3lxTE9KMnZUVy1CTWIybHRmSFFvZ1lqWkJibTIyNzN5eWg2V3lVeVRlLWhYaXJ2VnRKSmVOMXR4b1FxQVpnTnFya3kzV2tLbEh3OUJ4X2hSUVhiTEI?oc=5 |  |
| icfr | news.koreanbar.or.kr | ‘통과 목전’ 비밀유지권부터 외감법까지… 변협 추진 입법, 어디까지 왔나 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9rRC1majFwY1RhWm1sblJhbnFmcXppU2owcjhmRmZOcmxNb3drX3MwWTNPR0Q5VjFUTGNLWXRaOC1ZZmJNWVhTT2VlV3UySWh0UmVXQTRmMTg1bXRxVlo2S0g5VWZ4Y0xJdC1oY201VQ?oc=5 |  |
| icfr | specialtimes.co.kr | 빗썸, 내부통제 평가 엇갈려… 비트코인 오지급 사고의 진실은? - 스페셜타임스 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5YeWg4TlFGQ1EyMTNiMkpiYjROMTR2cXpBcHRkbGw1TDlINEdxNkRNdVpFQzVUUHhkbm1kTEI5TUk5S2FFMnZDd214S0J4Wmt6OVNkQVA3MzlNbndZWW5GYTc1eFpmYV8wc3RNZEFyUnRiaUk?oc=5 |  |
| icfr | 한국세정신문 | 회계사회장 후보 3人 "신외감법 유지, 강한 회계사회, 선발인원 축소" - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9QRlJacHRzOGxrbld4TDlxWTN4RW1xMFYwV1ZHaHd2c1VVWGtIZmVhSjM0ZzZsdnFXd3VZdXptWDRhcnVxV01TYnFCQ1hMUTJsMmJobUMtVEthcFlqbnl2RE90X0s?oc=5 |  |
| icfr | 매일경제 | 내부회계관리제도 모범규준 규정화된다 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE5jbEMtcmhHcFdSd2lSYU9xbWtFY21HVnI2bTNwcXcxUnVSUmZJaktVSzZzelZEM2xYOUgxZVNkbkZkNU9yU0t6emU3NnJvdDhr?oc=5 |  |
| icfr | dealsite.co.kr | 여전업권, 금융사고 사라지나…'내부통제 모범규준' 시행 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE01R0VBYjlSdExiWjN3MUE3NFFaUU5zSEJFck1fTUFfZG16WVk1WmZYYXNGRkxSOVlpdWNxV21YSDU0aE80R0RvNVRfbjhTclE?oc=5 |  |
| icfr | news.koreanbar.or.kr | “기업 외부 감사인에 변호사 반드시 포함”… 이정문 의원, 외감법 발의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5ET254R1JIeWVNLWFKNlBVTUNJdkdzdHJqSTVKTURkeVZMYkxpc2RxZzlSU0p2a3pXbWxCNFQ0U0tRbVpaWk9zajZEYWZwSW5UQmY1ZFlnSmxpUFdqT2YxWFI3Wkp2R2RsUFljS2FDYw?oc=5 |  |
| icfr | EY한영 | EY한영 설문조사, 국내 기업들 신외감법 도입 효과 확연… 83% 회계투명성 개선 체감 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE1SVm4xNGFDcVUzcDBKZWVPb09fd05NcFB5RmpuOW9jeVVrVXMtTjhOQU80MHZEWHJCUVh5VE9pMGJBeU1QYk1UWU1DZVBnUjQ4ZGNvTDhvb1V5ZkRiTDZ5ZnBVT2FtWFdGOEc3dE5VN09mLWZVbmQ4aXZLdVE1ZDQ?oc=5 |  |
| icfr | dealsite.co.kr | 더코디, 회계조작 정황에 외감법 위반 의혹까지 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE1lVFFZeTZTYjczY0ZEWURUMHlDT1U3UjE5Mk1UVUExaDg1bDFJektIZDdwY25iRGxVWEliRWo1NEphSzRNYmdNdWdCQUpjQlU?oc=5 |  |
| icfr | news.bizwatch.co.kr | '신외감법 아버지' 최운열, 한공회 회장 당선 - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1ETWIzSm5ORHhWOFBHZ3BCYmt2N1laVVVIQXRPaDJVWmEyYXNYc1B5RmJYSUhZaWdwdDFnV2dmekY1bG9aQjZzazQ0Q1NEY1BNM0h1dlVoMnVEVkdhVzhXTUtyaDJsNDNtNkE?oc=5 |  |
| icfr | safetimes.co.kr | '한국판 삭스법' 완화될까 … '신외감법' 5년만 누더기 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1TSjE4VU1MTkcybmtWUFhvYTM4U0tJS19EZlhWMy12Y2FhLTZJRnRHcy1uQkVaNUZqMDJkLWRnVm4yWEYwWGpvSkhYN1FkOTdQTGRkU3JoYUhDd3JmVFhHREpqWFZWaDFlTm8xejNIZ9IBc0FVX3lxTE9YYUxEcFBCLW1xZ19RcTEwX1hzamVlY0QySi1yQ2RrOHNWVGNjbUdJYTg2eEtkd0N0Y2RDT1lUVEI1ckZ2Q0tvM2FBTVBMYV93NnVQSWNVcXNXejg3VWdtNWR5SFE0aFlDbGJSVnFBVmQ4LTQ?oc=5 |  |
| icfr | biz.chosun.com | 신외감법 효과 끝났나… 회계법인, 성장세 주춤 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxQUm1NS2l2eUNoQmVvMGxQTmIzdDRMRmhWcnBDRkhSMDl3MFdkVGZTNUI2cXRUVENWVkdtRGw0anhYWU1rZk5BRE9vYXhkMG8ycklqbmY1WlBRVk4wcVpPRUw2cVJWeXotSGVvZTltUHk0RFdMcHhVRzNhY3hXNF9zQ1VqZkprMVpF0gGcAUFVX3lxTFBvOXhIVjJnMVdEd2F2bVNnZnRZdkY5ZFJRZU5ESVN0cnlvMk9aYmd5cjlKbTZWTDV2TEF6dG1nTGk5a1daQi0xOE91bno4RUltazMtZUFocEk2d0NkM1h2XzBxYTZ6eHgyMTFQOFNBYW42VUpVZUF4Vlo3cUcyVTZHbWEwLUVLb0J6MDk5OW5uc0tjTVhhZzc0RmlRZg?oc=5 |  |
| icfr | news.koreanbar.or.kr | 서울변회 “외감법 개정안 발의 환영… 국회 조속한 통과 필요” - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5MdnZCcEdDV09IaWw1VTFJcGVzMlUwMjl5X0V1cm5FMUF6V1VTSnhVZkRZS0NOS2NnUmRlOWtmNTN2Ql9pX3g5RUJRMjhFVlRlcURfbGRNbTF1NlRZdGRaSDV6M2d2MVJlMjl6TXY0MA?oc=5 |  |
| icfr | 한국경제 | 新외감법 4년 만에…회계사 몸값, 상장사보다 더 뛰어 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8tT01TR29FZkUtcHpOSmVST2VFZEV5RUh4d2tFT3hQcTktMUFfRnFwbUF4dnpLQTNKODRXUEI3QTVGbW5OMWVXRkliR3huY09CTEVneHZId3VaZw?oc=5 |  |
| icfr | 이데일리 | 국내 기업들 83% "회계투명성 개선 체감"...신외감법 도입 효과적 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE01cF9QZC1aZEw0WDJzWTNlNmJ5eXFwZU13dW9ndmFOMHRtWTR0NFlrbzJFTTRacVhEZUM3Nms0NmtsdFl5MlFQN3BnU2lTSlZMWF9YeW96RENNLXAwbU1mRUVhWDRoNll0XzZ0SHo5RDdwUUU?oc=5 |  |
| icfr | joongang.co.kr | "5년 간 감사비용만 2배" '신외감법', 정부는 "일부만 보완" 왜 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1CWGlXei1TcmFmakl1RUhIbmh0R3pJS2xIWmY4cFh4V3ppT2tvOHUtcjdLaTl0VDBuUTBhWENyX3dFcVhtTE92VDU0RmVWT3NBWE9IakVR?oc=5 |  |
| icfr | ESG경제 | 공인회계사회 새 회장에 최운열 전 의원 당선..."신외감법 유지해야" - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5wczU3VWVubFMtUTdpOUI4Sm5XQUozYW9mVjRwQVY5TlEtRE5heC1nSnZrWV8waWZjNktsX2MxZk14TC1sRTdCdUxhbDdtZldlQkhsRElIVFBya25mLW5PLUFMd2xpR3c0X3VV?oc=5 |  |
| icfr | 매일경제 | 윤훈수 삼일회계 “외감법 3년 기업 회계 투명성 제고 기여” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTFA4VjhHOTRoUnJKU1JHaE1pY2ZsY2IxRFJ3b2hqVmJwUU1pV3JTTXNLeFJ5dmwzVnRTQWw4ZWxvZVBqc0pScUpicnp2TW9xRGc?oc=5 |  |
| icfr | 머니투데이 | 신외감법 주도했던 회계전문가…'회계기본법' 제정까지 힘 싣는다 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9zZ2tGSkR1eU54TFk4RnYyTUlzcFhjbWNDdlpuTHkxNUppQnVQdHhQcjRtY1RsT2JkT0xudVpxdlVHSG9MSW9nWDhNa3FvRS1pUl9qTFlRcUtQMkRUY3hqSHphMTNRN0Yz0gFuQVVfeXFMTTlSZmpjcWZ5eDdQZTVwRjZPQzBmSXFScEN0bFlyanVlLUlTdGN2Mi10alpTZTd5ckVxei0zTGxWLUNPQTVISTNhb05PeUpXaFFwcXRHTzdUYm1xRG5zSDRLcUxsUXlVcy14LUhqQUE?oc=5 |  |
| icfr | fortunekorea.co.kr | 글로벌 기업 깜깜이 실적 드러날까… 금융위 외감법 개선 검토 - 포춘코리아 | https://news.google.com/rss/articles/CBMickFVX3lxTE9GQnJfSm5OMk5pOWVUUC14aFBrQUJUZEJuMnVzLS01MU0tM3M5UzA5RzNPTnVfS21iUzI1QzZxNmU0a09iUG1RU0ZEY1hPdUtzNEFDME9pS1JqdmlFZkhULXUyWXh6ejZ5WU8xWTRmMFhYUdIBdkFVX3lxTE1Md0FkSEpRTmxlZENOUXBSRmtDMzBoZjl6dE1xTi1QcmtsN0d0OTR0NXhyVjdGUGpGSlc3dXpoRnNBQldzcWlzU2NzRlhsdlJieGhUS3o0ZUtFcnFTLWdCdmtDbmdaOVVIR0RRMU10LURKRXBIUlE?oc=5 |  |
| icfr | tfmedia.co.kr | 기업 재무담당자 70% 이상, 신외감법 ‘긍정적’…회계투명성 대폭 개선 - 조세금융신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5BeFRkTl9qUGNmOTNkX1R6UlcwYXZzYTFIc3NHdklsRGZ1N2NUd00yRjVmYUI5TDdNSVRwZlhxY0gxMHhqWjlnbk9NUWJqeG1UZU1uYThRSlM5R014YlJBRjB6N0lXUQ?oc=5 |  |
| icfr | m.ekn.kr | 금융당국, 여전사 내부통제 모범규준 시행...동일부서 5년 초과근무 금지 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzUkZ2RFlzUjE5OUZ4b3ZxOURwN3ZORVo1UWFXTDBrckdQREVSMmVpbUFkU0VqQzlHNkVVVjBvLWRPUURzenpUNkVjZXBrTlpMblpmMDdmWXFjcnc?oc=5 |  |
| icfr | 매일경제 | "신외감법 시행 3년…외국인 투자자도 기업 투명성 개선 인정" - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE4wVlVodXJlT256M0hxZEJESVQtX1J0S0I2aUk5b3VNUlFscHZ4NEhzcU1XQnhxcmlIczFkeVRyalo3X1h0MGNlRV9YS3B4b0k?oc=5 |  |
| icfr | lawleader.co.kr | 서울변호사회, 공정·투명한 기업내부통제 ‘외감법 개정안’ 환영 - 로리더 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5GQ3FKc2taY0MzOHA0Wkh0eWRMdVEtT2JxWDB4TERqV2xHVmFQUTlUclhId3lNdkg2dmxYQVg5Z29veko5Y1p4OTlDU2pjWFQ1UVhLMzY2eGVia29veG1aUUZ4WDZCU3ljRXctVER30gFyQVVfeXFMTUM5OS1lWURseGwtS1JlT0hRNWt3N1JXT0NwSkUtT3NESGNBQk5jWUVqbk1pZ0F3QWdxZzBQWUsxcXgzM1FGS2czTGVxbzVBaFBTWHp5N21yRDczYzhOUnA3Z0R0RVIxWFp5MjZSSFJVbXdn?oc=5 |  |
| icfr | 한국경제 | "감사부담 커져" "회계 투명성 제고"…기업·회계업계, 신외감법 두고 갈등 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE12UzNmVWRqM3RlaWtGT3hJbjRDakh4eS1obXR2a3d3dEt2d3l1ZktzT3dKbHk2Tm1BSzlEb1hSWGRJV3NOTjNGM0JwZzRpT2ZNTEJRc3ZqWXdVdw?oc=5 |  |
| icfr | skkuw.com | 신외감법, 얼룩진 회계부정 지울 수 있을까 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBQUkRSQWdfMzd6aHpxOG84TDhqYXFyeVNJUzJnYjQ5eF8wc2pPdU9Pa0hFVC1sbTIzWnZhd3NiWGl5T1hzbGhlUmtaLTEwX29rLUZRaXV6eDhfbjhRS3Y1SUo2ckTSAWhBVV95cUxQc2tHUFNoSWM1U2c4ZzF0WkZuTU5JVlZPbEJHaGxqQ1BvNDhZMk9qU1o1SjFnT0M3YTRPbEJiZS0wcHlRNTNZU1p4a0tKZ3FoOWNWd0I1czNiRHZqVm80aklhZjdYbEg3aw?oc=5 |  |
| icfr | newspim.com | BNK부산은행, '내부통제 혁신리더' 발대식 개최... 금융사고 취약점 개선 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE5mdW5ReWZNTkJCb3dmZVBSWmJMRFlXMHNNTkpGa1g2MW1DVDQ2TXhsbmNZdnFZbzQ0ajhNYXJheUo3TFYwdlpNZjFrYzhfMU8zVjBfVUpvQlM4RkFm?oc=5 |  |
| icfr | businesspost.co.kr | 카드사 준법감시조직 확대, '여전업권 내부통제 모범규준' 시행 앞두고 긴장 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9XcUxKY1p0b2VRblVXa2txOXp6OHpwcmRtVXQwMXpqNzI3a25KMFVaeVRqNFhiRWFBd3ZsX19rV0tJQmJDN3l6cHUtN3h4OGhhZVc2N3VKZDQwRjI1MU5fN1NMTjdXaUp0d1ZNdTVOY25IQTA?oc=5 |  |
| icfr | lec.co.kr | 서울변호사회 “주식회사의 투명한 통제 위한 외감법 개정안 환영” - 법률저널 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE93X2E3MGZnZXpIZHBVRVVaT2d0MGxkU0pBbVJGd3k1c3RPazliZ1NnMGJYLWNZTXQ1Z3JJR3FTN2pRSFYzNDFFMlYxZG5KNjB5VG5BLWhxYmd5aWIwT0xOVkM3bktxdw?oc=5 |  |
| icfr | skkuw.com | 양날의 검 신외감법, 좋게 쓰려면 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9pb05fYnpsS1lVRWNJcEdocHRMdDF2LVc3ODVrOFp5YWttRHVEdDYyV1FwSERlZzcxUEFLQnF0emhvNnFpYW11U1hROWlEM0VwMGR1Um1pa0xRajlxSVktM0VEQ2rSAWhBVV95cUxNOTN1dzB0OG02SEJDY2J2WHVaVGF1eHdyVnBEYS1jN3JORE1kbUhSbW8zbTUzT09xWm5zVDRXdU1UZ0V0T0YxcVRXZXV3Nm04elpZRE9obzVLM3BmZkxtUFNzd3NYSDN0Vw?oc=5 |  |
| icfr | crowe.com | 신외감법 시행 이후 과징금 부과현황 및 시사점입니다. - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ONmp6d3VTVEVzdFBQUUprMEFZaXh3SzJ1Wml1dHdHWV9DR2NBQVpsZHJhMU5PSUtWOEwwN1RDbEthcnBYTGcxTHo1Q3hnOXFKeHZIclhiTEE?oc=5 |  |
| icfr | core.asiae.co.kr | [Why&Next]‘회계사의 꽃’ 파트너 승진, 신외감법 도입 후 최저수준 전락 - 아시아경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE1GQ0paYVh4cms0bTZZVFotNGI5OUI2cnpILU9TVi1qZmZ1MHFlbnRrZnhRNUJ6Y280OGl4TFV0QkpTOGtOV0UtM2Y2Q1JvdmVJTmxLLUxobk9jLV9CM3locm1B?oc=5 |  |
| icfr | shinailbo.co.kr | 금융위, 회계부정 제재 강화 후속조치…외감법 시행령·감사규정 개정 입법예고 - 신아일보 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5xOVVmSHk2NlJVUW9kS0VWeVZoNlo4LW1EOWdzNHR4c2NDS0tJdkhFblBtQnhuOEthMS1YMHBmNUJvTHEzeGhuYURSa0g3VEs5cExaR1R1a0VjYmlzbWt4ZnM4a0FZRzk0OG4tRzh3TQ?oc=5 |  |
| icfr | newspim.com | 보험사는 내부통제 강화 '사각지대'...금감원 모범규준 늦어져 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE1manRvX1l0SFRSSHNlRHFtOEhBdmczbUJ0V3c2dWtEWFR0M2RTdF9KVlFWeUFIbm5mcDhrZjBCS2lRY01FNVd5ell1ZjVLS0Fod2ptYTFPcS16V2Zf?oc=5 |  |
| icfr | asiae.co.kr | [단독]기업 부담만 키운 신외감법.."4년간 감사보수 84.1% 올랐지만 품질은 '미미" - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5RMHZERGlUd2hxZmhqQjV6X3VTcjBBb1c5RG9UU3E3MldUd3VKTUxtTFBMdUt0YXFoYVFmSkJUZU1PdGpUemtDQktTWlpLUnktaEgtM1VPa3lvdUVkejJNbQ?oc=5 |  |
| icfr | etoday.co.kr | 여전사도 준법감시 인원 의무화된다…내부통제 모범규준 시행 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE5FQjRaZWtNTGJlSnBSUm5rRU9GczQ5cnVuVEtkeDRKaU4tVVduUUNmVFhxRENMV2FJMkRaZkZOVVJ5aGtYY194TGI5NzNKSXR3T2Zzdg?oc=5 |  |
| icfr | fetv.co.kr | 여전업권 금융사고 막는다...'내부통제 모범규준' 시행 - fetv.co.kr | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBaNWE0bVktN1dWMkpHWWJVOUdMdDB1a2pYQnNYRXZYQ2d3a0F5VWpJU3FmSmlab3hqWm1OSG12d3FRUlVoMm5saFdiVlRqYkZ0czZKQ2M5ZHVfWVRXWlZZRVhzdF9wZEJ2?oc=5 |  |
| icfr | newsis.com | 초유의 오스템임플란트 횡령, '신 외감법 무용론' 번지나 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SR1lOd2VmanJnVW9FQXRwSVJYUlIzSkNnRndGNEcyRmlxUGxiUUE4VHkyZUwxbFZOMk1wMWZ0dXh3QUlkOXlUWHNvYlh2Qm80QlhOMGlydTJvTXNyQVF3N9IBeEFVX3lxTE1CUVJtSHR0MHpJa2JOZ1dtODNsZUp4ZlEtZ0g0ZEFpNDVzNHM5RlZndGdpS2xoc3hDcUVuOUsybGxVQUotSzJmdlRadEdPX1lhMlVMTzN2RzJaakNuWmJrZko3ajBfbmVNVXZ6eWpOemh4ZVNrOWEzcQ?oc=5 |  |
| icfr | 한국세정신문 | 금감원, 상장사 내부회계관리제도 평가·보고기준 마련 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBvVVdNMHBLV3hMUzBpZTRsejB5VEp5d0w0UkhLbkxObXJGVk5mN3lDYW8tNUYzdlQ1UDd0cmZQZWsyczRXSWkyMXRINXc1VUQ1djJhODBHaGtoeC01eVE5eVFQS2g?oc=5 |  |
| icfr | kukinews.com | 여전사 내부통제 모범규준 제·개정…금융사고 예방 차원 - 쿠키뉴스 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE9sWllyQ2szS3JSdkFpNDVTZDZ0Y1BDUnlqX2V5QWVodnF2eU5UeS1DQzc3M19RallkaU5vMHdvWl84ZFU0cGR5ckJmaUdLeV9fRlprYlJWOXJHQTlpdVZYaFptNA?oc=5 |  |
| icfr | investchosun.com | 두산에너빌리티, 회계 논란…신 외감법 이후 강화한 제재에 치열한 공방전 예고 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPd3hmMGM1TkJ4dFQwVkt5a3hmYmdZbmctQy1GYnpoR2JyUGN1MURsVWFyUWhtVENCaF9wUk1wZW5sYWhXSmp2OTBLeHFQN0pPRk5ESnZHTndNXzJzbmFjc1E4aTlzcXJOLUNKV3I0UVhhNXdFVS1wbUMtYmR3TElGVTRCMA?oc=5 |  |
| icfr | newspim.com | '신외감법 도입' 회계사 인력난 가속도...시간제 고용도 나와 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9jN0V1bGFpbDFpcGJOcTRFR0JOR0lCT0ZKUy0yS21MQ1NQYVUwbHY0RWFKRUs4M0cwUVJsZEhuR2tGUjlLUlBDeU4zRjlWRFhpUjg5Ukc0VGY5UzNX?oc=5 |  |
| icfr | biztribune.co.kr | 금감원-여신금융협회, 금융사고 예방 '여전업권 내부통제 모범규준' 시행 - 비즈트리뷴 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1lVGxvUjhBejhNT0I0M1R1QkY2czc3VUxBWWFoZjAyeEJycXJtNGxIMFdHaFppOVlSX3RrU3lqOUdtYkE0cGZmRlNJaVBIZW10ZVB3VnJQTFRYOU5WYkZ0WDlSN1pPRDBmVEJoVEZDdVQ?oc=5 |  |
| icfr | ceoscoredaily.com | 금감원, ‘여전업권 내부통제 모범규준’ 마련 - CEO스코어데일리 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5uT1g3UWpVTlBNRkRaZ0lXdFpDT1RuekF3QmIwVlE2NFJaTTJYRmZSaU5fRERFUWdoaldUc3BYZ05pU3h6RldDSFA3cUxpME1nMzRtMG1QWmdrNU1jcUgzRDM2WmdnZw?oc=5 |  |
| icfr | crowe.com | 내부회계관리제도 위반에 대한 점검결과 및 유의사항 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ER3ZUdU1Wb1FkYjhrSWhCSUtWOWZ5dHllWU5tMHpPQ3NXSlRRNi1PM3BnNDliZjY0TXEtNkZNdHlyRFM4SVB6M3RMRFpvendjN241alBNc2M?oc=5 |  |
| icfr | fntimes.com | [프로필] 최운열 한국공인회계사회 회장…신외감법 주도한 전문가 - 한국금융신문 | https://news.google.com/rss/articles/CBMifEFVX3lxTE4wWUZmaWJVbHVCRHNmQng0VFYxZG9kTGVuQmhqSmtlekt4MEZtODRIWTU0ZjhYczd1dzZIaWlCTzJBNURnWVJqRmp3ejA3end6ZUZMTzZtbkxYMmV6b2dCQWJKVGRjc2QxV2dUVUdSSWNydy1YdndvbzBZTWg?oc=5 |  |
| icfr | ddaily.co.kr | 외감법 개정 `특수`, 상장기업 IT거버넌스 고도화 사업 본격화 - 디지털데일리 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBVNmlvMV85bmo4a2otSjFkTTFFcFIxZVR6WDF2Vm91c1JiRjJ3OFF0RDBmMG92ZDVWcXFxRlBHcTRrem40NTF3QmZzMWEwRy1xYnUyUi1nMllVMDRLZndyY3BlSUk?oc=5 |  |
| icfr | newscj.com | 금감원, 여전업 내부통제 모범규준 4종 제·개정 - 천지일보 | https://news.google.com/rss/articles/CBMiakFVX3lxTFB0QTlNOVN0VHVIT0FTSjljVGVFaGkxV1BCYzRZZnFWNFpCZWMweHFnN000WExSTXhlN1FYTlhZRlZHa0xDcElIa3l2cWF5LXdITktTYjNZQVNYOWNFT3ZPbEEyaXM2MWp5R2c?oc=5 |  |
| icfr | 서울경제 | 카드·캐피탈사 순환근무 강화…금감원 내부통제 모범규준 정비 - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5yMmlfZHJmeGF0N3BFaW0tS1NmZUZXM2dEQXBCUmM5NHV5aEJwcXNCN0Z4bG5ZWlhsaGpuU3FGUDgwQlZ3NTRWM3R4QVRVUUcyVHfSAVNBVV95cUxPZ2JSaTVKelZ2S2NNQTQtNzRyaHQzODQ2THVqOWFOVHhVaEltN3NpdmRfR3VIaG9WZzRXanRaOWdndkJHYUFMWDRXUWh4NS1HWVFoTQ?oc=5 |  |
| icfr | khan.co.kr | 은행권, 내부통제 모범규준 마련...고위험 비예금상품 판매시 손실위험 정확히 설명해야 - 경향신문 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBUQ0l5TDdIX0ZNeVBKcWROYW9vZ0liZWJ1bzNGaVZhdHlDdUdYWm1xSWMtWkhQSUJ2LVMyOWQ3NU4xRWhCQ3R3VVBsMWJhMklxYUpJTEhaZ2d0d9IBX0FVX3lxTFA5X21XQUxJSnI1Um9ZaGNScHFsOFYtQ2xRQjMwa0hUQjJoeU5NeWtpVURONTVnSkd0cTYtN2ZZSFpmd0RLTWRRa2NpSzdSdmFzbU9IMG1TT0dzYU9CT3Fz?oc=5 |  |
| icfr | 매일경제 | “외부감사 대상인지도 모르는데”…감사인 선임부터 하라는 외감법 - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBfb3RIa3ZJZXVfMGlqNXVPSzh1bXhyMDdxRXY5Zm9tM2xselczNFhncmwwWGk3VE1McW5RZ1cwY0tydHBEdW5oRWpfUm9JMEVINFdhUg?oc=5 |  |
| icfr | 매일경제 | 삼일PwC 윤훈수 대표 연임 신외감법 회계품질 강화 성과 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE83a3Z3OEV1NUlXYkduTHJ6SkRldDk1V0JyaVBXdTNqdlFJUnNhVkZybkdRekhNTHFUOVFNWGVvNTVyZzRwOVh6b1dxZU9jM0xQ?oc=5 |  |
| icfr | paxetv.com | [1분 영상] 최운열 신임 공인회계사회장 "회계투명성 높이려면 신외감법 유지해야...감사 비용은 투자" - 팍스경제TV | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9tWWdmYkxZY2dXTDVBV2xJeFUtLXU0S213RklleTJDZUlCd0ZSQTFyc0FPdjVhYXBGZjBQTXNaUHNsYXpGMzZlMWNMNGMyVlZSNWc2WEd6c0NtX0VibnVjVXphVmdpbldj?oc=5 |  |
| icfr | 한국경제 | 회계기준 위반 내부감사에 과징금…외감법 개정 후 첫사례 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5lQlUwNGVxRFhSVUUzSlRnemExbzQ2M0Zka3ZMS0pna0RFOFZVODRiLWJwN1Z1dF8ydS1JaEdFdXhHeVlUM3c3UHpXZ05oamt6a0NBY000a1NEdw?oc=5 |  |
| icfr | news.imbc.com | 헌재 "이익 비례 벌금형에 상한 안 만든 외감법, 헌법불합치" - MBC 뉴스 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1TTXNDMDRGbEk2QlZGR3lRdGl3MFpfbGZvaUxrOTFGajRpMjcxUVBNT0hHbmI0aTJ0Q29pSU1QM3JEVVJPT28zWm11dU5zZ2FFblpxT2JoREgzWUdSWXE1UHNGa1NpbUc1VHV6MDZzOGFsbjRa0gF3QVVfeXFMTTBUWHhsMmxqODduNzVrSHRYVzFwd1BwV1F5YUgtUm1UOU1VTFJIaWZnWTNwTTZKY2lpSjlQX0xNX0p4SjZKRW41LVZlQks1Tmo2MS12b1RqYnlOTEhEN3JPU0ZmZ0JIaWhGRlZJYXNjanNVczA4cGs?oc=5 |  |
| icfr | etnews.com | 씨에이에스, 新외감법 대응 위한 내부회계관리시스템 'ControlWare' 재출시 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE03bTFIY0VhM3FDbE83bncta3kwdFFMNHFpY1NVb0lZV3drZWpOWUViNzZSekhXM0VxVmJCZ0VPSmdHQTlocUdkY3IzNlNTQQ?oc=5 |  |
| icfr | 매일경제 | 신외감법 적용으로 2020년 달라지는 규정. - 매일경제 | https://news.google.com/rss/articles/CBMiU0FVX3lxTFBXT3J2cVgzODYtbnFFZkVxcHVsNHYtd0R5LU54SmRyWXFBTy1UWnU1dHJQYUpoSW5tUlRUTGM2SHc3b0dtN3JPSnBxQUNTSUVwcXhR?oc=5 |  |
| icfr | byline.network | ‘신외감법’ 적용받는 유한회사 – 글로벌 빅테크 기업들 - 바이라인네트워크 | https://news.google.com/rss/articles/CBMiTEFVX3lxTFA5WXBCTzF6LXIyb3R6MDNzazViYWVBNzVjOHVCMlJncXdyUTdxQmdmMTFPNVpNckVFYXBlTVp5TkFZY0MxcWROUy1NdDk?oc=5 |  |
| icfr | ajunews.com | [경계불문 DX] 신외감법 시행에 ERP 회사 더존비즈온 바빠졌다 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5DUVhuQ0cyWmN2YmtERDB3aWRYTmVGMGlfek8yQ3lQTVpkTFdMLTZKVkpqZDN6RnhpQUhLcTVUa19CdlROS25TdUdkcU9rc0IyNkRYMUhKM2tIQdIBWEFVX3lxTE5NT1pQdWFtT0RrNS1SbG1Fdmx1SmhJYlVMcjQzSmpMenpNbFhtUWVNZldfc3FyekduZTkyakl0YTlHZ0R4MkZxN002Zy02cWV4cTlGMGlfR1Y?oc=5 |  |
| icfr | zdnet.co.kr | "중견·중소기업도 '신외부감사법' 곧 적용...미리 준비해야" - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE94ODR2UVJKYTdMMjEwVWZRRW9vUlFQdkc0enB5RFBiVTgxRjBKUENtLTFUeXpneU5nZ1k5THlfa05PZWdZZTAyZFFVZFBmaEt6MFlJY2h3?oc=5 |  |
| icfr | newsis.com | 금감원, '알기 쉬운 신외감법 가이드북' 개정판 발간 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBUTld5Y21uSHZJQ2lhMTlHMDRvNVBQVW1NaVRZbEtIdW5JcHppMHlEV2s4YTQxX2RYb3JrQmtWYS1DN3RZUlV4ZERXQmVuaGpqTURVQlpXbWJtS3pQTzZSddIBeEFVX3lxTE41OFRNcWhBbGlfVU02TVh6cXJnZmhCb04xTXdEaGlzNmUwYWMzNkI1MG11YkQ5TS1kTy1GaGxtdjdCTEZPV0FXeWtkVXRlai0tbmZUSDBUbFJvak03VWhqRkRENDQxOHFnSlhqbWprM21fT1J4M0MySg?oc=5 |  |
| icfr | 일간NTN | 여전업권 금융사고 예방을 위한 '여전업권 내부통제 모범규준' 시행 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE5YVW5sNE1GN19VOTFHTVd6OGxFWE04LTA1d09Id25RTVd4VVhiU2pQdlAwRGlaUklEZjRzOU5oRDZJWmdDTGJ3ckU4U3Y5Z2t5OXVEUF8tdnY1WVFHQjFaeFYzYzVxa2RjbFE?oc=5 |  |
| icfr | sejungilbo.com | [재계리포트] 新외감법 ‘그룹 연결회계관리’ 비상…더존비즈온 ‘EFIS 10’ 주목 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFAwMkJtZHdlX3lNSUxIMWRMMkNZb0tRbjJkNHF2Sm0zbm5GeFdjeGE0R2RRRFhyX3FSbXJRTXpPVmpBSHlKR0R2NzVPTGtES1pTZjhhd1hkbjNzQ0dXZGFxWVZ4dnZaelltNnZ1Zg?oc=5 |  |
| icfr | news2day.co.kr | “新 외감법, 부담 가중” 경제인 앓는 소리 진짜였다… 감사 보수액, 4년새 2배 '훌쩍' - 뉴스투데이 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5Jd2hPSnlTb2h1bmhZbXFvSmI4d1JrZEQwTzV3eFZfX0V5c201YWF6Nlk3YmdhQjlnejN1UjB5TDQ4V1Nfc0R0aUdUTjludGN0QzF5MW9OTl96ZUhtWGc?oc=5 |  |
| icfr | donga.com | 카드사 고위험업무 5년 초과 근무 못한다…여전업권 ‘내부통제 모범규준’ 시행 - 동아일보 | https://news.google.com/rss/articles/CBMidkFVX3lxTFB0NUVYMHh1RFBxTUpQTG9IbGVXRkRKRGQzcFdBanRCWUZsbkFlU0c2ZTVhYTdCWDZwRURKYkIyN1hIY1JtYjJyVnVBaW5VMWdteFNvZldWQkhlTHdrdVgyQlgzb1IzcW9uZlRtSGZXaXBkcnd4MFHSAWZBVV95cUxNMVltbFQybjRZSU5tN2w1X2ZOeWFnZ3gyVVFrTkJZTUNiU2NIZjQzc0JOYm40VlNibDVjYXZhTVNZRlgtMU1kWG05WUMzWVR2VXdoRk51QS1nc1JNR19MX3BEV0V5cGc?oc=5 |  |
| icfr | newspim.com | '비외감법인' 데이터도 공개..."비상장기업 투자에 적극 활용" - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9RN0FQbk5JNG55OWZCTXN1bi1XLXNPUHR4WWJiUnZNSHl5eFk0M04yRGlYaTQ2Njd3bE5MbnRRenBIUm1RUGxGaVljRXNUWVZQVThxQVNhdk9FOUdP?oc=5 |  |
| icfr | biz.sbs.co.kr | 씨에이에스, 외감법 개정따라 내부회계관리운영 소프트웨어 재출시 - SBS Biz | https://news.google.com/rss/articles/CBMiU0FVX3lxTE9CdDhZWEJKNm1ZdWRTcDM0RndZMkY5dGo0cjZCU3RucHBFM1BVeUk3cVFzMEF6WGdMWC0yNEsycTNJRWtTYlltcXNIa0pjaTZDaHhn0gFYQVVfeXFMT3lNY1Y5VUxSOHVnU0ZiWEZyb1M1V1ZMVElxZnIyU0U4TlEtTHE5aHVwekdxU2p5amVVcDYtaWpzcHBqUl9JT3RyM0RELVpKTmJ1RzJYSGszUg?oc=5 |  |
| icfr | 서울경제 | 신외감법의 힘…韓 회계투명성 또 9계단 '점프' - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE91YWN4Y0JacHlWUWZsQ3BYS0U0THhjWGlCZTR0UlVpM2lLTXZoMVp4N040emliUVRBS1dCNFpRaloxNDBHU1dLU1ctbnNNTlNDZXfSAVNBVV95cUxPeWx1UmYzZnVmOEVFYllZc2NuZTQ5MFZ2MTNmSjROeml0cFk1OEVQMzdlT3ozell3c0JLanlBTkpQS3ZuYlJ5Wmc2anFfWjVRb25pcw?oc=5 |  |
| icfr | sentv.co.kr | 한국거래소 코스닥 상장법인 회계지원으로 新외감법 대응 돕는다 - 서울경제TV | https://news.google.com/rss/articles/CBMia0FVX3lxTE8yYVhXZ1F0cTN4OWY4ckhBUWFuZHBoT2E1c29Zdmo4WWtYUDE5OWhONUc0TVlNT3lvbzgzcjNLWGNMd1k3ZVl3VVJDOXkxRU1qRFJXQ0tpYU1VRUR6LVVZZG9YMFJ6LVl1Tzlj?oc=5 |  |
| icfr | sejungilbo.com | 전규안, “신외감법, 기업부담으로 작용한 측면, 기저효과 영향 보수정상화 과정이다” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBsRWt5LS1Yb21JWFRMNUJGdHdJSUdrbnE4UFktTTV5cjNQZWpFN2x0aXo5VW5RdjE5NUtvSXd1UEJ4Y2lUdmtDZU5Gc25NcHZoOUt3bmg4VVZDNUIzU2w3eTE0NDNQQkhkMXdQZg?oc=5 |  |
| icfr | 매일경제 | ‘新외감법’으로 상장사 회계법인 교체 쓰나미-삼성전자 감사인 누가?…빅4 판도(삼일·삼정·한영·안진) ‘흔들’ - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFA5cno2VzNKMGd0UlJ4UjI1Q3hSamxObEItQWNqYThZcElJYm4tR25UZGVOYkhVNUhYcXBMNlpGV1hLQ0hOQUZnck1jdFBHWXlLcXk4Vw?oc=5 |  |
| icfr | etoday.co.kr | 28개사 ‘내부회계관리’ 비적정…“내년엔 더 문제” - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBMOW1idWYtTDJmTzJCazdzXzF6dVRNbzRsYklQaHFSRkc1Zm1MVFRiX0hwZ1ltNHVJTFM4Y0JZYTh1OHc4Zmp5MnkwR2tSYUdYMmo2SA?oc=5 |  |
| icfr | zdnet.co.kr | 더존비즈온, 내부회계관리제도 시스템 'DICS' 출시 - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE5ZWDVfQU95b2dIdy1LZE1MZWxXRUNPY3gzTUxjLUNMdDVjU0draEpfMWZJOEJzN1gtb05BVUZiNE1xODV3LW5TTmR0VnA1YnJYV1ZhbEZB?oc=5 |  |
| esg | PwC | 지속가능성(ESG) 공시 제도화 확정 - PwC | https://news.google.com/rss/articles/CBMiqgFBVV95cUxQZFhyeXl2dTMtUEhMSDJRNHlmWGhZVFNuVGt2SzBTYnRzNTJhQ21NVlAzRHk3Ym9ESl9MbWZibnh4aG15V1lnLUdId0ZBY2RqR2VZd25QbjNhSlB5M19wQk5JcXdGVEdpRkFSYjZvRDFRSzRlNVNjSWtQQkV5UUlfSWJoVGFlVTh0MUsxYVZoQmp4MWhDTWxuX0c0V1EyV3B5SHBjX0dZRGNWZw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 미뤄졌던 ESG 공시 의무화, 2028년부터 단계적 시행 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1BdXB6anZGSm9NNDRObEsyRjJJbGJlOUxnWk8yOFVUVXRsLTAxU0FMUDMwMXo1TXZzakNuanlEeHBaWnpFLXRWR3lXZ0ZJemhIcEo1MDVDX3JONFNvN20w?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 또 연기…국회 일정에 당정 협의 보류 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE10b2lHcFJxSk1ZN0ZNMUZFLUxzajM4XzktSUZzU1NaQ1B2WDNGX194UF9EUnVOZTJPcjBjTC1FbDI2R0xGSWFQTUc5d01xZ2NVRWZQVEwzcXlQQXM0aFFUYTJmS09iSGZjX2c?oc=5 |  |
| esg | ESG경제 | 정부·여당 ESG 공시 입법안 나왔다…제3자 인증 의무화 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE44WUtnTkREZjU4RzdtSFZIcG1PcUo2czNDX0RKdWFITEVsZXppZDk1QU5aS0JMdHRfTVFXOGR3WjVNc3R4eVNKZU9GeXVuNVplZkFIdjhwRmhTcGVxazZxeTNDSzRZbjQ4MUZmOQ?oc=5 |  |
| esg | lawtimes.co.kr | 금융위, 지속가능성(ESG) 공시 로드맵을 통한 제도화 방안 확정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9HODdkYURIX08xRXZZWV80VG1LOExsYUlhYnhpbUlFWlJ6enFCM3ExRUdkekhEY180Sk9OS3lqenJhQmZ0WHRuVENaVWEyWTZQQ1lUTTkyUFgyT2pxdC01ek1JRXpOWm1hZXhPNTBn0gFyQVVfeXFMUFdFT2FsVlNLc1UyZHRRQUdzOGgzN2FXSWs4dnpXdncxVlMwbUlvRThTNi1OZldobktzSkVvS01PUk1IRHNHWVFXdXh2WXVHZHBMaUlRb1RkeGFBbjJnOVFhZk5pNmloSXp4OFBIdlZpTFV3?oc=5 |  |
| esg | samsungsds.com | 2026년 ESG 공시 의무화 동향과 시사점 고찰 \| 인사이트리포트 \| 삼성SDS - Samsung SDS | https://news.google.com/rss/articles/CBMiigFBVV95cUxPUUJ2WkFSOUN6N25YS1RjUTRlWS1EeWx6MUdhSVlVdjdMeWV2NHNyRTFwTVpuWDRvUElPVm43ZXJXQ3pLQ0M4NFlLdTJyZURiOTYwb3VXTHRBUnJQMFFTU3ZMYjRUcUF2OXZsWHlrYWhWSmJIWHV1WWJpOGFoTGc0VWNmdnl4NnBXYkE?oc=5 |  |
| esg | lawtimes.co.kr | 지속가능성(ESG) 공시 제도화 방안 확정에 따른 기업의 대응 전략 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFB2aGRwZ0x1V05meG5NY3I0ZFUtSmQ5bkZQSFN2c19wbzAxNjVZVzRNRElMSDdhWjJPeXdPRUd5Q2RBcWhwVWtQbkxka3FjQW1NOE9IR1dFeGtta3N3YVdOSDZzcTB3NFZjbVd3NHdn0gFyQVVfeXFMT1hzSVFtUURPX2hWY1VYeXYxS1I5OHUxQzE4enl0eFhLOGlFek5tdGxIUWRMNkpyYUdISm5mbmRXQ0V4WXJmT2xmR1J5eno3YW9pamo4MnpoVlkwZmVtLXh6WFRGRjJkd29iRVdJNzAyckRR?oc=5 |  |
| esg | joongang.co.kr | 2028년부터 자산 10조 상장사 ESG공시 의무화…재계선 “기업 부담 가중" - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE00a0pwNnpEYU9UbzdhYUVGWThwVlY3OUlmRzVLaFM0azBDVkpHMGtDMVpPODZuZGJIbTJ4ZEI0XzRiMnV3aXpLbmk0T0QtcU95UXUyVWln?oc=5 |  |
| esg | etnews.com | ESG 공시 2028년 시행…10조 이상 코스피 상장사부터 의무화 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE1zeXdoTFhtdk1rRDQtalZveEFnakZ4WGZ1TkdmaGVjYUpFSTdrZXZFV2k4VTk3ZkVnYVpLdVkyTnlVdjhkbzh5MGNnRjBldw?oc=5 |  |
| esg | 임팩트온 | 이웅희 위원, "ESG 공시 로드맵, 당정청 조율 단계"...상반기 발표 목표 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1FSV9UekJiTzFXSUd6SWYxOWpyY3RIMkFSajZFVC1GYWJhRjYtd3JCTTBkbEpQMWJkcWNpRjN3LV9HSDBCWnFlUE1BbTJpQTdGZDBfV2pwZV85SWN2YXJNN3Q1WmhaODlYYUE?oc=5 |  |
| esg | 임팩트온 | 한정애 의원, ESG 공시 의무화 법안 발의…사업보고서 공시·제3자 인증 의무화 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBvTG5aUFpieFNTQTRBMzNjcWk3X0tjQWlmYWdtT3A3SkhwcUhNZzdqLU5LLXBTeVllZk1IMkNEMGNyanRQNFh6cDlRZmNBZG9GX3RTUk0xZWprZG9icUk2MjBzOWZTMDhQcnc?oc=5 |  |
| esg | electimes.com | ESG 공시 로드맵 확정…10조 이상 코스피 상장사부터 의무화 - 전기신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5XUnhUekpXVlVFZEFuR0ZtdldTYlhvX1A4Yk84UVZqc0xCLTVYQVlTT2wwLWZRUkNGb0FpWTZaeEJzUFNXWVpwYlFJQUhvTmR3aEtOS0FKeFVvQzBiVGJObkF4X3phc1VScmJMQdIBcEFVX3lxTE5HcHpjSzJTMnQyakNLT190LUVLX3ZGNXM0LWJKVzA1cXlHcjhVc1dWY1V4OGFrcG42REdfMWJRVmlXVUcwZ2JYTXE5ZE1BamduRllrbGZReTBqbjRUeWVQZUl2cEdfZ09CRVFRemlvS3Q?oc=5 |  |
| esg | edata.ekn.kr | 2028년 ESG 공시 의무화…10조 이상 기업부터 적용 - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9JT2doTTBTd2habVdUZVAwSWx6bWZnS0txQnF3SzF2U0ViU3d6TFMzOHBWa2FzMVBoUDY2cF9BRk1RQnZPekpZN2ZDMjdMYnNxcFg0ZjhFVElIY1FtbGc?oc=5 |  |
| esg | 임팩트온 | 【데일리 ESG정책 브리핑】ESG 공시 로드맵 확정, 무인 자율주행차 안전기준 마련 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBUNkxVMHJJQmdhQ1JkVTlRbGxqcl9NclhBeHMzWnVIbWlTWVRXLUVsbm9uektFRm5IUDNTaUUzMGpFdE85em80V3p4X2pQMmdQVWsySmZabTZTeVFMVkpRcGwxNjJJVGVSMmc?oc=5 |  |
| esg | joongang.co.kr | [사설] ESG 공시 의무화…기업에 부담 떠안겨선 안 된다 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1hOUU4ajk1NHRSRnpIR2FqQ3FvWjNqOEJFc2kzZW40bjljbzVTdGg5d29zNkpQcTQtSWRMVkhsXzc0V1RWc1VsRWllN000NmtwS0NHT1Vn?oc=5 |  |
| esg | ccej.or.kr | [공동기자회견] 금융위원회는 반쪽짜리 ESG 공시 로드맵을 즉각 폐기하고 국제 기준에 부합하는 법정 공시 체계로 전환하라 - 경제정의실천시민연합 | https://news.google.com/rss/articles/CBMiR0FVX3lxTE1LQk5PUE9HQUtOM3pKNFFYRlY2OHdpSWt3LUpCajlNdl9xY2ZWdDVBUENEaEdOSmV2eV9FS1BWbFNlVUp4T2xr?oc=5 |  |
| esg | 한국경제 | ESG 공시 의무화 시대, '데이터'가 수익률 가른다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1ETFBnRTJ0eEttX3pfeU9UeE9CSHl0UnQzX3lhenlxVWllRGVQUnV4RDZLZ3BZTzg2WlNTLXNUSHJoWTl1eUl1NjBYd2pPVnc3SzhuTXlNaGZUdw?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 확정, 사업보고서 공시로 시작...2029년 3171개사 영향권 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9iV29YRzlVTjJNb1JmalR6LTZLOXJlajZQeDdUN016eU1SSGNFZm9pWWVLYVhZcEk4OC1WejFaODdFZzFxVlF4aXpwd3pONHVncXp1UlBBQnlZanV6S3NJR19VQk5RQjZkbHc?oc=5 |  |
| esg | 이데일리 | ESG 공시 의무화, 10조 이상 상장사로 확대…제도 안착 시험대 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9fZ280ZEZXcEFOWWxXV3Z5X2JXcGczQTRPcUNvTXVDdW5hQmlhZEVLTVhJZ0VRYnpJTHQ3cHdlMjg5QmlYZnBWN1BDU2hWZDlRMW5ub1lpMmk4QVFoODZpcndnVE1PcHU5Qmhsbmw1eU5iWHM?oc=5 |  |
| esg | hydrogennews.co.kr | ESG 공시 의무화 앞두고 '양극화'…중소 제조기업 지원 관건 - 수소신문 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5kdXpRWlJQTVRseXpxamJseDlTZ0NHOFNmRm0tYjFnMVhVcVc5RXR4SFRMUHVZZ3dLajYyX0pQMHBCWFlkS1FITkFHWmlxZlZ1eEljVWQza2Z0QjU0V2s2NXIxSF85RWtOSEdOMW9SU3XSAXRBVV95cUxPQi1BNnFqNThPQXhiQnp1SVlNTWJuYkhDMnBjTlJGYXJVX195V2hkbkpQSFpsQ1hLQlBsUTlRZHVJeE5jNElZY3NUTzhNT0pLeXl5d0F5R09rcG1INE56dE8xbnk0aXZqZFRnYkRBLXlSdjhmSQ?oc=5 |  |
| esg | CPA뉴스 | 2028년 시작되는 지속가능성(ESG) 공시 제도화 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9YWWlTdzE5aE13VmhNQk4yZUJtZ0c1OVFDSzEzTFdlTDM3WnlMTHUxVzVPMVdtTTd0RHNNUko4alpKZXJFcmVlM2x6elFHTmp0TDIzVjVERjdScWk4U3Uza2htRTJuNXBz?oc=5 |  |
| esg | etnews.com | '자산 10조' ESG 공시 의무화…상장사 부담 커진다 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTFAxclQ0TTYtZDdKc1VBMVhrVlhhZ0oycmdLU21rTHUwWk1UNTV0aUZzREZQa1FscWRVQU4yc0dFajJ4QVFpV1ZEUldBeW5YZw?oc=5 |  |
| esg | 한국경제 | 자산 10조 넘으면 ESG 공시 의무화…상장사 부담 더 커졌다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBwMjd4R2ZGNDZMejN3dFVaVy0td3k4LVRyMVBjZGw4RV9Bd1pGNWprbk1XVERmUnlYc2toaEZtUVNVRXg2T1BuQVFqZFpGdXRNWWgzQmJ4QnFEQQ?oc=5 |  |
| esg | ESG경제 | ESG 공시 로드맵, 첫술에 배부를 순 없다 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBPX2hhTW1EMXNjREQ0VUNMX1JwMmNuWERxcm5QQ25RMkNvM0VaTXR6aGwwVmtvcXF1YnY3aWYtUGtsNW1ibFJ3QUtETlVEZ3AxU3lwU0tIam1XaHdvd3pTcXVBQ1BOYUktaWs4VA?oc=5 |  |
| esg | energydaily.co.kr | ESG 공시 '법정 의무화' 추진… 지속가능보고서 제출·검증 의무 강화 - 에너지데일리 | https://news.google.com/rss/articles/CBMickFVX3lxTE41X1hTNERSeFU0a3VfQ3duWjBQVTROSGxxcVFYem9MbVVnaTRfb3JtNGpNSmR2dk1RTmdOd0FPZGJkX2lPaWRnS203R2lYVUw4ZmFPc3JRVEtJUXk1RHVSNGI2YTRnZ3dNc0F3QUoyaW5NQQ?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 2028년부터 본격화되는 지속가능성 공시제도, 지금 무엇을 준비할 것인가 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFBjZ0hCNjdsZ18ySnhycVRpbW5jZk1CVkZrZzVVMnQwdUtNRW1PTjZEMjZDSGZCbXJEQTh6cWhfUmkyNWI5cHFNejczel9GVFpaMkhQWm5sN2l1RnRhemdR?oc=5 |  |
| esg | 임팩트온 | ISSB, 자연공시 의무화 대신 '권고' 택했다...10월 초안 공개 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE94NlVxeGhCUm9GM21Gc1Jibm1HWlN0dHVMb2ROYlJHSS1KbHFzNEtmT2JYc1lxS0ZGV3hFblc3cUFZUTBwZG5mMGRNY3YwYTJjMXVYa3ltbkxnSzR2XzNuMkJGcjJ6cUVVNkE?oc=5 |  |
| esg | 한국경제 | ESG 의무공시 본격화, 기업 밸류업 골든타임 왔다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBMMkdOYi1ka3NqWVdLWHZPalRkcWplcUhuOWw2ODJwSTF3SUtUd3AwTlhhc2ZQZElaczlkdjRwSnotLVFyLWtHaDRIdG9RcW12VDB0UlRNNFk5QQ?oc=5 |  |
| esg | 임팩트온 | KSSB ‘2030년 병목’ 우려…“인증 앞당기고 스코프3 유예 분산해야” - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9hN1YtS0x6aXE5Y0xKZDRWM3AwTmpISnhXQWExOG5nTGdDbXhjT3pIRnduUTB0cl9wd1gxNzhmWFF6cDJ1VzNyWm9oLW52NG9Gbk12SjQ1Wnd2LVlRcE1ncEY1RTAwZFpuaFE?oc=5 |  |
| esg | lawtimes.co.kr | 금융위원회, 지속가능성 공시 로드맵 발표: ESG 공시 제도화의 본격 개막과 시사점 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVEVSX2pWYkx2QUFiakxBejZKeEE4R2NSUTdZTklmaDdSSzBldDd2ampaUnBadjlfWEgtU3FPcHBKNGc1SEM3b2tROFU4NWNZUzVpXzRvNEY1V1oyaHNfZnNIQy1IZjVoZHpHc3l30gFyQVVfeXFMTS1NcDE3Sm5xZVFlbjJ2ajJqVGNpWmRUVFM2X0tjM0tIdE9NSHp2NmtyNEcwc1JPU1o4MXdEVXJVWnJfdmJLN090T1JRU3JEai1aejhxMVhxQXpGdVJvY0xGSTA1NlJIcElPTUoyVlZnUFpR?oc=5 |  |
| esg | m.ekn.kr | ESG 공시 의무화 충돌…“글로벌 기준에 맞춰” vs “기업 부담 적게” - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9EWXdPc0xMbjZHaDlIS3JCaHlveDRwUXV4d0Qzenpud0gzdjRabWQzQW5zMmxyTVJzZmVqUTZYazRfb3h1dlcyaDJTNHJydGpNYnZsY3ZBQnhtVkk?oc=5 |  |
| esg | ESG경제 | ESG공시 로드맵 확정 막판 진통...발표 5월 초로 연기 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Sd0U3WnpadDd3RUJXbGhrb001NW03SWZPYXI5SUlrX3VtVjBucGJDN1lYUU4taEpNSFZEVjVLaDJwRzNOcUwzSTBsV3JzVWoyZ01BeUp4ajhGbmxJVE9kOVB0NmpIa3RkZE1SQw?oc=5 |  |
| esg | greened.kr | ESG 공시 2028년 의무화…건설사 4곳 첫 대상 예상 - 녹색경제신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1nVjVuUEFfNndhRDNqdndTXy1VWHVwc05Xbk1zVFpCaHo4SjItamNJeWlpZE5faTVwOWlSb09iV2ROYVFHMHV4U3JzVlAwVDNiT0dVcWUwMkFVMldHY0dRQm92Y1V5ZWZn?oc=5 |  |
| esg | newstree.kr | 'ESG공시' 10조원 이상부터 의무화?…금융위 최종안에 촉각 - 뉴스;트리 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE44ajRzUW42eTRmVzNnME0zZzJvOHBVaHhxdDBpVk9DWFpfa3NXMWktN2pQTjlsWFlJWmExRmFUUlQwTkNVYzRFa0pPUWZNRW43OUxZVDZraHUxVHR1?oc=5 |  |
| esg | ESG경제 | [해외브리핑] 싱가포르, ESG 공시기준 초안 공개...스코프1·2 먼저 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFB2d2RieWdDdXRHVU1aY2VlSkVIX1hQS2gtencwUkFZWVJwY094Yk0tcFlTZjliWVZ5YUhodU1McW5veTBNN0JRNTgtcDVqMG0tdjI2d0FzdGtUa1ZHTFNJeGt4eVhkaWdRQUV3cA?oc=5 |  |
| esg | peoplepower21.org | [기자회견] 반쪽짜리 ESG 공시 로드맵 즉각 폐기하고 법정 공시 체계로 전환하라 - 참여연대 | https://news.google.com/rss/articles/CBMiU0FVX3lxTE9ZcW5FS2FNNVFac3l4ajRCb2EyLW9tLUhEY2Q5cUp4TzBZN1ZRTk5LTDhYTGNGWUhlODFETXlDUktGeTBDQlg5bHpXSkFsTUVIRGNN?oc=5 |  |
| esg | socialimpactnews.net | 경제·환경 단체, ESG 공시 로드맵 '실효성 논란’ 제기…"국제 표준 준수해야” - 소셜임팩트뉴스 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5MWWUxdDB2Zm1PSWJWYUJ5aWZnc1pYWE1iVUJ5ekppZ1NrNUJBT3p2bzFFYUF1X0RCMl9hQ3JXSE5sT0V0alA3TnhTa1F2MVRFWldOckNVbzcyRWZYY1phcmthR3ZKeEN2ZmJraGI3eUU5bk0?oc=5 |  |
| esg | hellot.net | ESG 공시 3년 유예에 안심? “지금이 공급망 데이터 준비 골든타임” - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE5iaGx6SGNQX1VPUDZ1cEJqcmg2T3FjM2JoRnV0d2hHWVRuYm8xaEhDd0FnVTItSHphSzVsWmpxd3djTVN5dWtGS0RtajZhTU9IT0ZySFFSbDh2R3pPLVFv?oc=5 |  |
| esg | busan.com | 코스피 10조 이상 상장사, 내후년부터 ESG 공시 의무화 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1SUzNES21YX3JvS0hjM2RrSDRLMWY3T0VWOVBVV2k0UGZiM1NhalJ5MVltcHBPYmNqYlhPZzBuTDBPdDhBVmZOalo2cm5VVWV4SG5za3pieXg0c0J5OTRyMWp6NS1vOW0tS3V5NWM2ckNBeDhu?oc=5 |  |
| esg | kbthink.com | "ESG 공시, 홍보가 아니라 책임"…2028년 의무화에 재계 '긴장' - KB Think | https://news.google.com/rss/articles/CBMickFVX3lxTE5abVIyYkJSajVjMEhXZ21uVFl3WThTNXlhVDlobDBIWVBZeDBiVzdDTWRzOU4xVFktVFdpWm9WVHJ2WXVZclRKUjNZX3B6NEgyUnhrR0VWZUdwTmZsSWVydEdxU0s5V0ZxNUZUR2ppdGMzQQ?oc=5 |  |
| esg | entropytimes.co.kr | [황의 e법칙] 기후공시, ESG 공시 이제 법적으로 의무화한다 - 엔트로피타임즈 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE84OVItU3pNTmFmQ1lNdlJKM2hfQlYyemM1Y1VrZnFZOGh4Y0NibkpmdVA1WmNwYXczWE1iTXRVX0VBamxRbktBWERyZGpMN01kVnBrc2NYWVVReEZndHJtUEhMUQ?oc=5 |  |
| esg | energyprosumer.info | ESG 공시 의무화 대응 전문인력 양성과정 확대 편성 - 에너지프로슈머 | https://news.google.com/rss/articles/CBMiTEFVX3lxTE96QmpoQXJwVXRPcnlwN2VrRFZZZHpzSVZ1RzZiV2haajRTRmxDZklkRGVkVFhmRWszWmM0eE1JLUR1T1JqOTlVSHc3dmM?oc=5 |  |
| esg | news.mtn.co.kr | ESG 공시 의무화 본궤도…기후·거버넌스 대응 주목 - MTN 머니투데이방송 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1ZYjdkVUM3UXFLc1I4MndSOGxjVlBTLVdzQUUtcEdaaU9JSUU3ZVNIY1RuSHRlX0JCMGZYa2NLQUNISG02UmlCWEYxRnBZblB2ZnJVZHhpcHJZejlDcl9TM2Z1QW0?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] ESG 경영의 주객전도, 보고서가 아닌 운영체계가 필요하다 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9tWktmcTYyVFQ0LXlXN01SNUFBUFB1S1MtY0NVaXVNMUpxd0d6aGFvd0EycU95Z0JzQW93Ul9OQllDRFBTcDFsUjdYZzhfLUVreE92LWFwSmtwd2tpaHJB?oc=5 |  |
| esg | newsfc.co.kr | '자산 10조' 코스피 상장사부터 ESG공시 의무화 - 금융소비자뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5renNiRTJnemsyc0NGTFdta0M4N1NiY0ZfZDcwbHY1dzJYSXRjaHRxMkpOZXVtT24wdXRYQ0NpVWxLTmdoSllyVFE0REc4cnNqQ0Z5RG5xUnZGMktCUk5McFVkd2hiRnBJekE?oc=5 |  |
| esg | ESG경제 | 이억원 금융위원장, "ESG공시 일본보다 적극적인 안으로 확정" - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE83TWVDTHh5Y091YkphbVBfemk1R01QbXE2RXh3dWowb3JvTDBZdnhJVTZWZnZFWC1Ld2tXcUFnc2o1b0pXQmlFN2lNZlJGRS1LTUpfdW9kN1dvVVd2OHI0bnFNaU1GUTZINHdYVw?oc=5 |  |
| esg | safetimes.co.kr | ESG 공시 2028년부터 의무화 … '그린워싱' 책임 강화 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9ya3ltZnBNSTJMSjlvbmdSRHdCV243TTl0WGJXYXhMY0xoN2YteEdETDhIcVhIR2pqLXEzbU9TcmsyZ0pkWTJDOXYxMzVQMTh5TExOcFFhRERVOUV5YmdFNUU3X3YzWlFLS2hpR1Aya9IBc0FVX3lxTE5GYnNFWlNVc0RaN1lWVjJyN2JOdnRuSk5wQ1RpNzdxeHI0WDV5OUo3T0pzbUNQQ0FEb2dQOHR3bXJhQ2syYU52VUJyMEl0MGYxclJnampIZkdVQ01kM1hWVGZwZGJCWTkyNGNyT3dTVlVVSFU?oc=5 |  |
| esg | newstree.kr | 'ESG 공시' 2028년 전격 도입...'자산 10조 이상 상장사' 의무화 - 뉴스;트리 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE54SllKYmtLZ0JmSEMydXBsTmNZVExUSm9wU0JpeUl6bnNCZXg5S1JQdWduMTJ0WjhRbHBxOV9HYVhQbDZRX1dfZTF5YjVESkhaOGR3LVdwaE11ZjlL?oc=5 |  |
| esg | yna.co.kr | 이억원 "연결자산 10조 이상 코스피 상장사부터 ESG 공시의무화" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBoQnh0am0tSlNDaGp3WlZvdHV6LUYyOWZYOXVkcEN4clo0S2dCYUJ4bmxROWJCZU1Sc2NQa2Jtd0hic0txM1NRaHo0dXlOSmxvWU9hWF9pR2VTZWPSAWBBVV95cUxQeGtfQmVIWGQ3ZVlhV2VRM19SbVRMWlUyWHBYMnFVLWlfbTdlaEE0VHpCQlR4dFI4VkxPV3BCNkNWWHlkeWgyTjdDQmtjclBfMWRDbmJETHQ0Q25YbkRJWks?oc=5 |  |
| esg | dailyenews.co.kr | 2028년부터 연결자산 10조원 이상 코스피 상장사 ‘ESG 공시’ 의무화 - 데일리e뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5hMk8zYmhVcnF2ZkJsNjF3NDNJbkc1emcydW81Z0FyNGN5RmROVkgxanVqTjVuQ1l5WDNxTHNQRDBoYUlTbEJLWFVJcDBUXzFRYmtXeU40RndrZ3ZnaGtHUV9IU2hXLWJPMTVRemk0OA?oc=5 |  |
| esg | ESG경제 | 금융위, 지속가능성 공시 로드맵 이달 발표 목표 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBIM3YtSXZjVkl3M0Rya2hPZWNjUlNTUGFDR0FXbTlfOG9aVkljRE1fUzJtMUxGb0c0UW1wUFpkbDJGME43MTQyU1V2Q2hpcXRRMUd6ZDUwb3doM0FxdzRPaGlUYlcwajhOZktSSg?oc=5 |  |
| esg | seconomy.kr | ESG 공시 2028년 의무화···자산 10조 기업부터 ‘탄소 성적표’ 공개 - 공유경제신문 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9qMnQ5d3NHZXBuaEV3TV9nbUVLaW4zQ0VvN2owejZfcW1ZVHM5WmRVSVlJaV9XcEJFQzBXSE1TTmRjQzA0S1o3bDRkaUQzWnIwcTBXbFhMUTdCRG9lLVhfbG5tb3FqY3RmMUE?oc=5 |  |
| esg | netzeronews.kr | 한정애 의원, 'ESG 공시 의무화' 법안 발의 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE53MnVvandUR3lCRjExelB4MUhjVTBtRHU1eXlvVWcxTTFwQndfNzAwbHZXcUJscWN6QTY2VXEzbWpjQXlST3Q5ZkFNVlY1TjNHZEloQ0s0N1daOUtfVVRic1RYTG10ZjEwMFHSAW5BVV95cUxPTnl3czhTNWJlaWxSd0lYV1hJUW5CblZyV0ZfNDhNeGwxYkxGYTBPdnQxV2RUeFFMQ0V1dmgwN1hMOS0yVjh2MVZJMWEzRW0zVC1CZFNmUFlia19reFpQSm5lck5tS3RaM1ppaHU4Zw?oc=5 |  |
| esg | lawtimes.co.kr | ESG 공시 제도화 관련 이슈리포트 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5EMkpMWHJyY2VNTVVVNmtTY3kwZWZYWVZiVUJJckppUG1jVXVKNTgtVVNNUUR3ZjhRM1ZET1lVQjhsRVZsRUhiSUdkSTg4Zk1zbURTVWRoYXNrc0hzMjFmNFI0RDhqSDlZNWU5NGFR0gFyQVVfeXFMTjVFZ25veU9tNzdSeXRNRmFEc0t5MlY0ZVBOaV9mUTctZW1JeG5DNnA4amE4TmZRVEFxa2FfN1RDNkN2ZmkzVXNpeWk4V21FOXdYaURLWmc5eTZ2SE9nV3dScVFzM3JmTVNsUWlvSjZkZTNn?oc=5 |  |
| esg | ESG경제 | [ESG 신간] 'KSSB 법정공시 전환 2026' 실전 가이드북 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBrUzRGU3pWdmpXamtLdlFab3psaXNSNWQ4UzVhTm12SDlsNkt1U2xxVFY0VFVGY2JScGxPX1o3cGRaY2JqSlJWT2QxRURKSGItTWVyLW4zY2h6bTNRYy1EOS1YUE9wUWJxamd5ZA?oc=5 |  |
| esg | zdnet.co.kr | 코오롱베니트, ESG 공시 의무화 앞두고 통합관리 사업 확대…공급망 실사까지 지원 - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTFBWM0xPLW1iR3p4UmM4NkgzZTk5U1cxY0VoamZ0LWZsQ0JwM3ozdTBnbmQwamt2SDNpZy03VHVCOTkzeEhwWHdzblNXcU52dGxtY0Q5Z3VB?oc=5 |  |
| esg | 임팩트온 | 【단독】청와대, 국민연금 CIO 긴급면담…ESG 공시로드맵 전면 수정하나 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5EZEpERUZyWFJJZUd1dDY4blhENWMwajk3SU9kcGVzeDlsUzRLOG5PVkdRUTJEVnZITHNZcXZtNm1RN0l2aXpuZHQ5a25BRkExOVhMODV6czRtNjJDb2htbFJHQ3lrb214Umc?oc=5 |  |
| esg | ESG경제 | [단독] ESG 공시 2028년 법정공시·2029년 검인증 의무화 법안 발의 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5IMl8tNnVMY0FDVnRMSDRSYkEwX29od3lMeXg5Q0tVX0pVbEx0VW42Z0d4TUF5elRZaG12UC1qTUlqeXB0QmFHTEs4LXpnNjluMUNPcnRERDYyQ1l5UjNLZG1DM05aTk84OC1ocQ?oc=5 |  |
| esg | ESG경제 | 국회 정무위서 지속가능성 공시 로드맵 후퇴 지적 나와 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1GcHI4QTVOSEY0VUcxaXJEZzNSWW1wU2VRaEZYNXpwMkZ5Zk41aGpVWm1nSmJQLWdtRDU5dlpaZkwtTG9xNEdjaV80azh6Y09NOGZTbEp2UkRqZ2VLaUk5VzNRSkU2ZlA4c3pXOQ?oc=5 |  |
| esg | ddaily.co.kr | ESG 공시 2028년부터 의무화…자산 10조 이상 코스피 상장사부터 적용 - 디지털데일리 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1YUXNzRnlKOTl2ZEl1M2ZZaUE3UzFEUDdzM1hpTS0wOVZmZU04OGc1LTFLRkFyTHI3VVlVa2VHVm1CMnByMHF1d3htY3lmZXhsN0k5M01aRWVmQ1hDWEsxVzJlU3U?oc=5 |  |
| esg | seouleconews.com | 2028년부터 ESG 공시 의무화…“자산 10조 이상 코스피 상장사부터” - 서울이코노미뉴스 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1uXzhoQlR2VmpvZjBVaGdmZ0VkRHZkSEhOZjBycjVMVjFOb2E0dzFfaUJFTGUxc2NfTThwaE5QZ21GZ0RYSEpmWjhaOFFha1g0OXZ2ZS1IT1J4eEZiWWQ1OUtuMFhWb3BqcHhZUjZB?oc=5 |  |
| esg | 임팩트온 | 스코프3 추정치 줄인다…에코바디스, 공급업체 실데이터 연동 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE80VVdfcHFzTXVLN1JTb0pZNk44cXQybm1wZ1UyeEluSEx3TzBabG0zUmhfTFd3T2hNQlJoS05PZXFBb3Q0UzV0Vl94Q1VkTjhFbEh6TVcxTE5WbkRTRldMM0VLcEhtWUdJZmc?oc=5 |  |
| esg | netzeronews.kr | 닻 올린 'KSSB 법정공시 전환' 실전 나침반 "눈길" - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1XdmdXS2VwaGRQaGI0Zi16Zm40bkZYOHZYX1A0VDJmQkYxUEFhUVpkRHFocDdfaDAwTUNmd3AzWEFhMVEzdExpZzUxbVFjdlhNcmVwOXhjYUplUno0V2UwOWRqVUJBUWNNYlE?oc=5 |  |
| esg | 한국경제 | ESG 공시 로드맵 초안 공개...쟁점과 과제 남겼다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5fUHhtNHpadHZiaHFKSWx1V2Rkd19hZzhkUkp1b1dIUGpMc1ZFWnZMMzhtcjg4cjhTeTNnNlpsYzhRZFNUMzlhN25mbURURVhjT2JvcVVqZUV0Zw?oc=5 |  |
| esg | ESG경제 | [단독] 민주당, 금융위에 ESG공시 로드맵 강화 요구...“법정공시·대상확대 해야” - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5rZXVmOFVQTFhmcThaV25oRm55UGxUalllN1gzenVUVnh1NjJpTlljZ3FYZ2h4MWpGd0dsM1dyRXpudUdnWTJuX0VoU3lfODdwN2V2NjQ3OF8xa1lFWlRYQ2d0UkhMMVliWE9peQ?oc=5 |  |
| esg | 파이낸셜뉴스 | "연결자산 10조 이상 상장사, 2028년부터 ESG 공시 의무화" - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5VM1A4bkktLWJNd3BFVUxDcEtrTnVXYnZDOEtiZUNpZ3RrM0VPWnE3MGJzbmZEaWtoR1FlZWF1VWo0OUY4NUFFNXYxZ0ZrRWFFaWUzUUVjYkU3UQ?oc=5 |  |
| esg | bizwnews.com | 'ESG 공시' 의무화 앞둔 제약·바이오, '스코프3' 기준 마련 필요성↑ - 비즈월드 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1LeGhNM2VieHAzRGFlamR3YUJSWUFPbXZMbEhxbUNfQ09rcHJLMWVjdm1MMGk1bGFRTEYzUkplUF96alhzTTZETTgydU00SFF0ZEVGLVpBVlBQVHY4S1otTDdvZ3U5cEhuNVV3?oc=5 |  |
| esg | thedailyeconomy.kr | ESG 공시, 2028년부터 대폭 확대…자산 10조 이상 코스피 기업 의무화 - https://www.thedailyeconomy.kr/ | https://news.google.com/rss/articles/CBMicEFVX3lxTE1jZm5pSjVVaVN2aEl4YmZuOFI3MkpCYlNrNEtCT1NEYVJJOGdMWnNCOXBCSXpFbG1id2pWZERGTUE3U1hYbl94d0JZQmJHY0NzNnBBdTJqMDcwTExYWGJBZ3pNNkZxMUpYbi1jekdZUjg?oc=5 |  |
| esg | ESG경제 | ICGN, 한국 ESG공시 로드맵 환영…“다른 시장에 모범사례로 소개” - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBTLTY2U1hGTkZOWWYteWlnNWR0enZjQUY4YVdIb1hYNEZubmhNaGIyX2NUR2NPZUtsTjdCbVNzYmhmODdjUV9PWGpiQWxHVVNmOGJta0VSbzNmRHFxMV9HcXYxWUNjUzFXZlNtZg?oc=5 |  |
| esg | greenpostkorea.co.kr | 4대 금융지주 ‘2025 ESG보고서’ … KSSB 도입 등 "업계 최초" 경쟁 치열 - 그린포스트코리아 | https://news.google.com/rss/articles/CBMidkFVX3lxTFBYTkk4Si1fYThuZk9xdnBYeEE1MG1TTVhQS1RSdTR0Rk9SdVhGYlZvT3E2R2ZXSjlreDR2RTVNZkpvV1BZRGZlMDJIX293RElqM1lieUZrYVZjRER3SWctai0wT19uQTVoTFd5a2NDYzI3aTBmanfSAXpBVV95cUxNZE9FRGVwd1pjMENfc1FlbXZSdVB1aHF5TmppaUpzOXdlVjZkNG9ZVDJfVDczSGhrV1NUMmREM3RYT0VCZGpvMkhzcXNOSnJPWVJ5T1ZqMDRJeTdHa1BjYWxjQ2MteWZ3ekJRX2tzS3ZRYURHUS1zb1lXUQ?oc=5 |  |
| esg | energydaily.co.kr | 정부, ESG 공시 의무화 대비 전문인력 1000명 양성…온실가스·LCA 교육 대폭 확대 - 에너지데일리 | https://news.google.com/rss/articles/CBMickFVX3lxTE1TMGZfeld5VU1iOFMtZUZScXVtOW5LdFNaRzdfTWZ6blgydmlOcmtUN016NmdhdkpqcExYUnNIaEVDaE9HalVvenVRZ0FBY2xmWU5Mb1gtNFBCSU1lb24zakVpa0ZxUzkwWlZJcVlpZzc5Zw?oc=5 |  |
| esg | ESG경제 | 민병덕 의원 법정공시 직행' ESG공시 의무화 법안 발의…통과 가능성은? - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9aLWtTa1F3RjZ1UWphYWFycHlndlRVaUV6TEVjOEJhWl9NUGwyTTBHU2Z3QldleDVwT3c3aHUtV2JuV01ibndwZ21oRGdwODZySWc1Q1V2VzBoVGQwRjlTMUNZMmNEcHBaRG1nQg?oc=5 |  |
| esg | 이데일리 | 이억원 "연결자산 10조 이상 코스피 기업부터 ESG 공시 의무" - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5YTjEwbmxBTWlJZUlPSkVCQ3JaTzJhOEZUUlVDaXh5LUx1cUZVXzE3QVYzUVFoaU1UU2ljMWhlRTZhRHFrODNKWUdRWTdFWUkwTjREanRHaEQwcmNoS0VkZXl1X0ZOTEZWNjI4RTFURTZkcUU?oc=5 |  |
| kifrs | 한국경제 | 회계기준원, 지속가능성기준 자문위원 10명 위촉…공시 이행지원 강화 | https://magazine.hankyung.com/business/article/202608126865b |  |
| kifrs | tfmedia.co.kr | 회계기준원, 지속가능성기준 자문위 신임 위원 10명 위촉 | https://www.tfmedia.co.kr/news/article.html?no=206420 |  |
| kifrs | 임팩트온 | 기후위험, 재무제표 주석까지 들어온다…회계기준원, 공시 사례 공개 | http://www.impacton.net/news/articleView.html?idxno=19406 |  |
| kifrs | ESG경제 | 재무공시와 기후공시 연계 강화...회계기준원, 기후위험 공시 사례 제시 | https://www.esgeconomy.com/news/articleView.html?idxno=15878 |  |
| kifrs | tfmedia.co.kr | 회계기준원 IFRS 20 간담회에 에너지 기업 ‘쫑긋’…IASB 부위원장도 참... | https://www.tfmedia.co.kr/news/article.html?no=204787 |  |
| kifrs | 일간NTN | 회계기준원 지속가능성기준위원회, 지속가능성 공시기준 첫번째 세트 의... | http://www.intn.co.kr/news/articleView.html?idxno=2049269 |  |
| kifrs | tfmedia.co.kr | 회계기준원 KSSB, 지속가능성 공시기준 첫 번째 세트 의결 | https://www.tfmedia.co.kr/news/article.html?no=201983 |  |
| kifrs | 매일경제 | 국제회계기준 해석委, 일탈회계 관련 기준개정 필요없다 의견 | https://www.mk.co.kr/article/11489251 |  |
| kifrs | 이데일리 | 한국회계기준원 "국제회계기준 해석위, 일탈회계 극히 예외적…기준개... | http://www.edaily.co.kr/news/newspath.asp?newsid=04060646642397208 |  |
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

## collect:tax_subject (59건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | yna.co.kr | 野의원모임 "부동산 세법개정안 수정해야…총선 연계 안돼" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzdXhCa01adXlFOGFCRVBMUkJIZW9EU2I3M0JjXzRsZ19Ka0tyQzlhdXhSS0NVSWR2akJlbEFkdUR3V1d6bXhqSlUtN28yTmZ0ZEJpZFRXTzdueDDSAWBBVV95cUxOT3hOTTBjTDFveG83VGYtWFdUZHRXU2Yzbk5FT0tlbUxranYxQXZnOG9nWXQ4cFMxY2Q5Vmk3Sm93aV9HVnFUY0VHWUg2cEU0V0FYd2tsajhxNEFIc3VsaEY?oc=5 |  |
| tax | news.koreanbar.or.kr | [국회단상] 세법개정안과 ‘거주’의 정의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBYUmhtbTZ0UFVnckgyalZVakZIbTR6b0RoY0ZkckN0N2RvYzZYVDU4cUVpOGtKT1loUXB1aXhaSUFXMnZmeGw0YjQzbTJpR1NZUXRKVmlsQUl3N1dyemVwckk0eDdMQmV5ZmR6dDdTaw?oc=5 |  |
| tax | 한국세정신문 | 한국세법학회, 16일 창립 40주년 학술대회…'판례 발자취와 새 과세 환경' 주제 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5VYVZIbGVvazFxRkNyRjcxMnk2MFY0SHYzQmNNYUJGb0E1SjVXSWtWNmRpZmc5Z1hZVmNBRlJUQ0Vwcmp4MjZUYjFZSDlqU000QWx3ZTBkRjRkSUFPTjROUy1lQnc?oc=5 |  |
| tax | donga.com | 국힘-개혁신당 “세법개정안 철회해야…다음 총선은 부동산 심판선거” - 동아일보 | https://news.google.com/rss/articles/CBMid0FVX3lxTE9NUjFGS2pzLXpPNHBCRjBsUWUtcXdSZ0RVajdvSDgwQ0FXNHI1Z0RtR3oxVXVMZDh0bTV3cU1rUnZ0dzczbVV2cnFmNFhjVVQ5bUsxZ2R3THdVcHdfakxNLURnWHhFbXVreGZranlfVEg1Y25NNlNN0gFmQVVfeXFMUHQzdkRLQ0YyOWs2VzNpNWtTSUxKRDBpVnNpdlVZR0NGQmpyZ2I0amtzNTBpZmZrVTI4T2FKZnJRTkVfeWJMUlgwTGJzOHJvYm9qZjd0MElTaHRRdGFVaGFCVnB3VkdB?oc=5 |  |
| tax | lawtimes.co.kr | 2026년 정부 세제개편안 – 가업승계 관련 개정사항 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBBNGJIZVlYa0tTNmc1NF9hYUZBVzVIcFRDc21aV0NUOTdtbmF1Ukw0VDQxNUY2T3k3b0ZQbTMwNGROTGpSTFdrTHZpT0JmTGR6NS1IQmQtYzF1cEpLLUdEY2h2WWFmdzk3UmJKX2930gFyQVVfeXFMTzNRUzY1VTZGZ091OHFLRzluTTJVQ2RLQmZENTVQNl9uZlJpdk5abXI0a2VmRlc1d05sUUduZ2d2akdfbTUwUUNCWW5hdGYwUnd6YmtGZGpVLXcwZGsydGhjMzlQdDlkS3pLT3kzeHhNZnhR?oc=5 |  |
| tax | opengo.center | 2027 새해 이렇게 달라집니다 — 제도·세법개정 총정리 - 열린정책뉴스 | https://news.google.com/rss/articles/CBMia0FVX3lxTFBzSVB4MWpKVjQyLVRfbElFOVVPaVNiRjBvSVZXTnZ3XzdKRWxxZkZQUUowRnZWNENMN1d3dm5lN1J0TVhnbW5nWFBZdHNYVUpLQ2xKNVRLblBkdFZ5bmUteXptUk5ta1VtbWlN?oc=5 |  |
| tax | daenews.co.kr | 정부 세법개정안, 세수 얼마나 바뀌나…국회서 여야·전문가 토론:동아경제신문 & daenews.co.kr - 동아경제 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE9FcWU2RXNFenNRUnYyVUVzdFVjZHdvWGJhbEw2c2VWc0NmaWh2RHV5T29iRUlyVGtseHMyRHkxRlN3RG84QlHSAWJBVV95cUxNc2phRE9Fem1ZUUdTTndwOTlpNlBXNGpwVW1MTEhDeFhiR1hpNWVFU3pkVzFaUEh2UTNSLVJxSjhXdHBHTXNGRGF4TkZTVnVSc2pGSVBSeG9ZeERnNnd5QlBSUQ?oc=5 |  |
| tax | busan.com | 국세청, 재경부에 건의한 세법개정안, 반영률 18.7% 그쳐 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTFBKVUtHdkhVdjJxdHpONlM0VVhvQ0dDRktsMWh3UVdOMk0xbG9ZZjVpUUhYdk9LM0M3V3ZsZmtkV000Zm1XTEtybzJGem12bXUyTkVaQ3h4UGU1SXhGMWxiODl1N18zWmx1TWotSUpFWXppYXNK?oc=5 |  |
| tax | yonhapnewstv.co.kr | [속보] 조정지역 일시적 2주택 처분기한 3년→2년 - 연합뉴스TV | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE9rcmtUNUlhbDJrbW9LMUQ5N1M3cDAwWDNDS0RIZHYzUmh2YlcxNVh0OGlhQlZhM0JqaThvUVhKb2Q2dEdtUnA0b2pacDVXNjcydEZfOEJ3WGVjVDRnd0hpb2hhQjVvX1k?oc=5 |  |
| tax | everynews.co.kr | 국힘·개혁신당 '수도권 주거 혁신포럼' 의원들 "부동산 세법개정안 전면 수정하라" - 에브리뉴스 EveryNews | https://news.google.com/rss/articles/CBMibkFVX3lxTFBFN2ZhWEk2ZTZqcnNhTWdaY0g3WDl5V09BWkkzZ0EzOWFWdVJPWDlPd1ZNUDZoUGhVSHpnSE41b3c5eWhfVUdESFlzNGhZdzh1QVJLUlk0aVF3cmZJSHNVV3c5Z3hsTnBSbWV6YmxB?oc=5 |  |
| tax | sejungilbo.com | [칼럼] 판례 80건을 해부하며 본 ‘세법 책’의 변화 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5tMFlsREN2MC01T09YUEYyOGVwTmNfRUdCc1gzSjJzSHZtUFdJNjlETjYwRGZHRnVFeUNiNm9IbkNlSXluMXZoRFkyU3FsX1NqVFNCOGo1eW1oRTkwb0VocGM5cTFJeUZPX2lzZw?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 수정 요구안 전달 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFAwUWVzQmFieGFSZUNxTEkteDhXSHdaMXEwN2tjX0o1TWFqaGt0VnlTQmNIX1YwRnNVbk1DVEk5UTZUZUtNSkFvVDBDdUZWVHZoN0V5cTVxc2FMS0XSAWBBVV95cUxPVF9HUnBTR25hQm1GdXFCMHk3Y3RydVgyZW9PRjAwakRfLWRYTlV5LUhWMDlOU2MwektHV0U4S1BxYUs3MUdyZm1WazdJNFVNR2xsTFNsYUdUMzVkWlpybEQ?oc=5 |  |
| tax | 한국세정신문 | "소득세 기본공제 소득요건, 100만원→400만원으로 상향" - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE94VHNiM0U2YlhFRkc4N0xJeFdJN1JSOWZHcHBkRDNrOUJDNFdRNWUzTXFWZkdmclN1Sy1VaDlpVm9NemlvWGVaZlpOZ0lXcTFJZjZHeUFUbFBxOC15eGJ1Z0UxN1k?oc=5 |  |
| tax | sejungilbo.com | 국민의힘·개혁신당 수도권 의원 모임 “정부 세법 개정안, 국민 이사 발목 잡아…4대 원칙·8대 수정 요구” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1GWWZObzhTMTA5b2lQbjdNQkFZNTQ1cmlDeVVWbEZHWVk3Y3JjNmk2Nl9MbTFyOG5UcTdNYm9pd3V2TWQ5TklVRVhRTzBhaVZ0b2J4RTl5TGczWVJJcUwxQWEtSFRvcVNCaXBVUg?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 수정 요구안 전달 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9idkNrVVNVTWE1OWktdkc0M3Y5SW4tUUJnNXVNZ0UyakNlalR2RENhNTREMzNMZmVVU0Y3dGhNRm0tNlNCb19KOU5iSXQ5Q0pGa3gycmhka0tFa1HSAWBBVV95cUxNM0NYSlpORG9NNnpPNzFIRGJ6TndjTWh5TXZJVkU2YktXS285N1llWk4tSWhPSngyeU9KeFI3ZGM2UGs3WVNKd1hTWUxkb3M2Q3BwUG5FQmNjZjRMSG53VkE?oc=5 |  |
| tax | 한국세정신문 | 한국조세법학회·국회입법조사처, 30일 '세법개정안 쟁점' 추계학술대회 - 한국세정신문 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9ick41SlRLc2VZTzd0ZE9aU2pHa2ZZeGpTQ3hpUWcwQ0doSE8zQWVveFhaWm9oX0hySHh2MnBNLUlpdHo5QXNqU2lPLVY2VEIzRlB1R3dfZDJkd3JjZWNr?oc=5 |  |
| tax | sejungilbo.com | 국회예산정책처, 오는 9일 `26 세법개정안 토론회 개최 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5RRXJZOHc1RzlVakJaMnltS2VRVExTb3l2UHFpeGctSGR2SFJXdFBrWHY1dzAtVW1ob0doeDFBRmo1QWFTRDFwajU4YU1PcVctb1V6YzZNVV9wY2pBYi1VOXROWFRna1UxMllfTQ?oc=5 |  |
| tax | yna.co.kr | "국세청 세법 개정 건의에 재경부 80% 퇴짜…재탕 174건"(종합) - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFB6UUFHY0dqdE41eEpQMml4TE1fRDI3aVcwMG5IMTlmZGxyWTJrQUdPVURyLWFkRHo2WXQzUjFaZzZYYnFLS0I4UHZRS1VwVDQyeXUxUmRlYk1sQzDSAWBBVV95cUxOeDlrTWJMLVFFUHdRdGFKSnZYenV2UWl2UnZxTUtyamE4YUNfSjVfSzNHY2U4eEQ1X096RGc2aE9BN3dMUGlnaE56N1I2c2c0bkZkVTR0a1lJR1pUQWxUSGk?oc=5 |  |
| tax | 한국세정신문 | 올해 달라진 종합부동산세 법령 내용은? - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1xNGZxZWs5NUszSWFZQ29MYXJpTDJrOTE3UjZOOEQ4aDRoWHl2TjU4NnhRaVVZb2FlQVZNUmJ2UkZjR2R6YTRETTRUSXhHbmlNMVZfallMdkNLbmxsTlg2ZW4xQXE?oc=5 |  |
| tax | newsis.com | 세법개정안 관련 입장 밝히는 박수민 의원 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1zU1RabUZhMDVpYzNPUG8wXzk0UEtlSXp0d1FCR3hxSk5SQ080OG50SG14VElTWGlPQ3QxZWVSb21EWkNxdjd0dHNIaWFwNFNraDl5V1dRTkYweGFDb292cQ?oc=5 |  |
| tax | lawtimes.co.kr | (사)한국세법학회, 학회창립 40주년 기념행사 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVy1RLVBsSlYyTTVYYVFHc3Azb0xMYzQ3T3FmQ2wwU2IxcnlnYks0Nzd0UktwRjB5azVtbmNPYlR4Z1JHV0t5T3BiTkNDSVNubjNpRzFib2huVmdfeDE2YU9kcURXTFlaZzVKOU1R0gFyQVVfeXFMTTRtSVVZbW1zM0NlamJIMmJ6UlNyREZsWlctVW15SmdIaHpyakItMXV2el93cFRJc21CYUZ3VnRkU0pwQUlENFE3ZkZ1YXBlU1VuLUdyT3M2VWktUGphVGNrLUNIRXJTTlRGZndkRHNxY0lB?oc=5 |  |
| tax | news33.net | 국회예산정책처, 9일 2026년 세법개정안 토론회 개최…세수효과·세부담 쟁점 논의 - 창업일보 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9idnJUV05GRGV0LXQtZU1sM3lDTUdGeWJnek1HRFE1M2RVV2ktdUZaVWRZSFpoa1hBR0NINmg4ZFVkbTZmYXpic01PSEtIZlNxTVdBVU5oN244SWVTZ2JMVzhqb0Nqb0Zn?oc=5 |  |
| tax | webzine.kacta.or.kr | 세무사회, 2027년부터 바뀌는 개정세법 담은 ‘핵심개정세법’ 국민들에게 공개 - 세무사신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE54cVJsbUJRVUV6VzhNZDdERmNhTEpTZXB0d0hZaUlqQWZvaWEta25nek5vNDVyQVJvRnlnWTdOT010NHhMT3ItM2VyYldiOFlLZjNKRWRjN0V5eF8wN3UtTk5XUGtyZEU3STBiS09n?oc=5 |  |
| tax | wikileaks-kr.org | 국회 예산정책처, 9일 ‘2026년 세법개정안 토론회’ 개최 - 위키리크스한국 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBHVm1IeTZrc0NYZTluU2tjakR2d2Z4WEFrRzRtVzg1bnVkNlNKRTZobnhlV1BCY1VDc1ZSMDkwU0JXRWJUUGpYRFNUN01zYWM2dC1VVGdFbTB5Mk4zQjlHMklBRDYyNFU3MGNZZlE3Qzc?oc=5 |  |
| tax | m.ignnews.kr | 고동진 의원, 부동산 세제개편안에 강남구민 의견 반영 촉구 - 강남포스트 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE5xU0FuX2xzZWJrSHU3a3dQampWd0ZkeVpCSG83eGVodnJSbmdlb0dJSFdQcVU3T1VydGEzTllRMWg4Rk1FcDNEYjEyY21BclR0MGoxNWZrbW5WUHZLVzFhcjhjTQ?oc=5 |  |
| tax | yna.co.kr | 정부 세법개정안에 대한 4대 원칙·8대 수정요구 발표하는 수도권주거혁신포럼 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9tcWxhSlUxNmlLRVJ5ZFkyUGpISy10XzRyakdhVjdPbWJ3MC1aWGdBclNTRER4c1ZkT2Z1VGNZd2J6dWllSERZelduTUZTdHBmZ3JYSmhZeHpaTHPSAWBBVV95cUxOU3NqdDRxQUtTZFlxS0J2akhEZ2Z6UXY5YXd4MjFTclB1VGdEdmJ5cDZKdms4eU9kZDA1MmVnMnRoS09IZjItbzlYQjBxVVJ5dUFocDFuc0dfckdOdXRuN2M?oc=5 |  |
| tax | jejusori.net | 미래기금 이어 세제개편...제주 세입 낙수효과 혼돈 - 제주의소리 | https://news.google.com/rss/articles/CBMia0FVX3lxTE9sMjYzMlVwSzJRMFhCSjFaZGxIZlp5cDFYVjNrbE9UVmdCQ1BiQlV3eDhzcEdyWTh3S3FqenhiaWNGRWctYTJwb0lmWkcxQU0xd3VQUFFpT2pOZUkycDRPMnlVWXZ2aW5BMmdZ?oc=5 |  |
| tax | newsnjoy.or.kr | "법 지키고 싶은데 방법 모르겠다"…개정 세법 앞 해외 선교 현장 고민들 - 뉴스앤조이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9hU3p2LTdMRW9YcTVfbkxPV1BnUlJORUt6V0ZySFFtT1dJUXBZbGFwbkNCVGJIbGNMc2NvX2h1b3VTYzlCcWFMamo5Rk9iNFRGQ2VvSThsS05MSFktV05ma0U1LU5LOVFRSWVMUlp3?oc=5 |  |
| tax | m-i.kr | 주철현 의원, 임업인 세 부담 완화 위한 세법 3건 발의 - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBCWFBscDZNY2R3VHprNVVDcXhrS09xTHowQVJsb3ZTRm9aSURjYW5xTFcxVW5KbTdPejk2Q2FSQ3pzd2NrcWVBTDRJbTdWc0pfNEQ2OU5FRDFVbHFXc0c4OHdUWXU?oc=5 |  |
| tax | nodongilbo.com | 국회예산정책처, 2026년 세법개정안 토론회 개최 - 노동일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5Sc2Zjd0pLdFN1WVVVVUtkSUMwRXgyOGNUd3hsU0tsT1ZzY181TmlFb2hGSFRNekNBYmVNYWQ3NVROZUtUbG11X09WMW40cFJCRXpzTmszR0dVMEFNQnB2UXVQRzFISUZqalNRY3p3?oc=5 |  |
| tax | newsis.com | 수도권주거혁신포럼, 이재명 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFAyWjFiZlRDZjVhTXV6Zjlmc0tjMGI0N0VnV01MUTZ6ajlEc0hLaE03dVZJclU3ZnBZcVRFRlZTRFg4N0EwVTlBb2M1ZzZXN3YtV0QybWUwd0FROTdaaUFYRw?oc=5 |  |
| tax | jodaleconomy.com | 중견기업 돼도 감면 이어준다더니…수도권 제조 중기업은 처음부터 빠져 - 조달경제신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBUNDkzS3JTN013WXdfcVV0S3JkQ3Itcng1UDF5UWFCMTQ3cWp4ZlBqUVZIXzZvUGZuRVJlbmxSajVrZGx6WGVKSzV0Rk1YMFZQeW1uOFFQYUo1NHN4cjg0VkJTWmxVVUpNNmZ6SGpB?oc=5 |  |
| tax | newspim.com | 野 수도권 의원들 "주거 자유 제한하는 李정부 부동산 세제 개편 수용 불가" - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFA3STdKZWkyUHFCU2ktcDMtX1JuVWdjSjhsbFNNZ2RWbDZKNVBsR1owWC1TSUgyRWxneFlLa0JuMEQzOE5LcW5QZDNzS1BuQ1M3Q29FQnpPeWlDdTJL?oc=5 |  |
| tax | nongaek.com | [논평] 내년도 예산안·세법개정안, 공평과세 외면하고 복지지출 미흡 - 논객닷컴 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE80b05USlEyX1ZjUzIxS2RCRWxVVV95UkRWMFpkRmhlOTNyY3FfTEMtZ3pxZXcybUJmTDM1UDRxT1UyX20xUUlPZVdzRWFIUVpTR2NyVHhxdW5ndERhdnFSOFlVR1dUalHSAWtBVV95cUxQRHg2TS1nUk1sMV9QYUFfSUNTbGZXUHIwc1ladllUSW45THhURmN0RC1qZFpZVjBmZGNrc202bVZUTXdHQTA4U0FHWmVQYWdkVTdUSExwc0xvN3Zmb0tqamJZSGZhakxOSGtIVQ?oc=5 |  |
| tax | hankookilbo.com | 미래기금·세제개편 심사 평행선…예산안 처리 D-3 먹구름 - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9SS3lZYlA1UVE1WjlZSVlWcXFwa3dRczRYM0pDM2lfalJkOHNHYnlsUk5nSHg3VjkzcmRSV3Ywak15cXB6TnlMWTdnR1MxZ1ZOTTdGU3dncURxN3pERXZqLXM0NzJnS3Nqc0hPSWFn0gFzQVVfeXFMTXVTNnljUDJIdFFGU0hEQmJlR0dOZGhqa2Ywd2RrVEkwV09UeEVVLXhPekpBbm1scWx6YVE3YXZyRFpacEFyNE5jYkw2RDlsZUJ4WDZPc0NpSG54QllYbTE3c3haeG81a1ZOcTFscWdJelQ2VQ?oc=5 |  |
| tax | ignnews.co.kr | 고동진 국회의원, 세제개편안 보완 촉구 - 강남내일신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE54XzItSHlHS3phcWJ5cDVhaGxZNWVBdVhVNzRyRHRnYTZXZEtTMkFTeXUtV1lraC16bUJqaURfMUhycjhNM3daWjNNUkVpd3dUV0VweUZTeWZieUxyMXlqNkQtMUtlWnVCX0p3?oc=5 |  |
| tax | 머니투데이 | "빌라 전셋값 1억 뛰었다"...실거주 중심 '세제 개편', 與도 추가 수정론 - 머니투데이 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5SNnMzY1RuWWgzd3NvN3A3RkgyQWZLblNvQnVJNjltNWdSOWt0Y3dsMS0wSnhwT1hneG1zaGxMa0ZaaURrMkRNdnNCemI4UWJPWTNnaktGakJrYko2T25GWU8zYUEzR08wX2Vj0gFwQVVfeXFMUDFGck1ybVJSVWxRTUpwa1NpVzJqM0Nka3VmNHhrNDhZVkRUbURXbUVzNkZGSnVwUUdneEtRNTg2NWFsMTdtU2lsbmtEZU9jWXpjWFN0R1JVYl9reDFTT2tfVjNZVDdWbldPb1doMWJRdw?oc=5 |  |
| tax | sisajournal.com | 등록임대 내년까지 팔아야 중과 피한다…상생임대 특례 종료 - 시사저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5xbG0tS1lZTEVaVWpVdTlTSWpKRlBpdlZMTGwtbGpXRWMyUWkyYU5PU3BneEg3QWxhRmlMaGdFRzJZaDZrbHJLQmtObHdqdk42WU95NkFCVHhLSjNzVTNIZHNlZXB2eXNaR3JpVWhMRdIBc0FVX3lxTE1uSXJUSXhxckp1ZkJwT1FUaGJ5bkE1UHd6NzZQMGQxd0ozSHRuYmVJRDdLWE05MHZXamxEWEpWZmxDVERBMTFTeTJwTVJ4cWVCUlJWSHJhQ2xFYk52Zml1QnhSbExPMFBOQVhrbXoxUnZPTDg?oc=5 |  |
| tax | sisaissue.com | 이개호 국회의원, 임업인 조세 부담 완화 위한 세법 개정안 발의 - 시사의창 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE44RFFsYXFzQjdnZF84OFRTZnh1ekFHdHJrVkV5UGludnVqODY1bTJKSk1QLXlUaFJnVnFldW9ncWlsQllLdGdqdG1heG9ycTZWYThrMA?oc=5 |  |
| tax | ysnewspark.com | 윤영석 의원, 서민보호 '5개 민생법안' 국회 통과 - 양산뉴스파크 | https://news.google.com/rss/articles/CBMia0FVX3lxTE9yaDFEVGxFUUs5YTM3R004S1czbUlpV1dLUDR1a3p5UDUybUxSR2wzLVhPbEpoNG9lX1BqU2k0Qkc2SVRLekVaLTdueWlfMm9YQWUxcHdmc3h1TndFQ2pfVkpONU51enVqeE5N?oc=5 |  |
| tax | news1.kr | 수도권 주거혁신포럼, '정부 세법개정안 수정 요청' - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTE91YzhUMk9HQ2VaSkRfTTJNZVZvT0Z5Y0JuaGhXdXkyQTc0bWxyMkZCRnZpX05vUzV0dzdNZnZ0Q1dVdV82cTFoWjN4OA?oc=5 |  |
| tax | christiandaily.co.kr | 샬롬나비, 세법 시행령 개정에 “해외 선교비 과세 우려” - 기독일보 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE5rYk12WWY2QzY2SktqY0s4UDYwTnc4azhpcXBpRDhienBKS1E3Zkprc2VwUklIal9pRGRKcW1CdmRSLU5BTUE2UmdFUjYwYjlHbVo0VWhBWdIBXEFVX3lxTE1QNE5tWFA0cWJLaEdOa19PbzVFNDQ0ejhuTzdXLUdWVTlaSm9YejZtV0hJb0E5ZkdBeEY5TC1QN2ozOE1YRFhWdjJUMUxGMll2WVpLV0cwcWNFSWZi?oc=5 |  |
| tax | homedubu.com | 2026 세제개편안 재경위 통과…월세·청약통장·종부세 달라지는 8가지 - 홈두부 | https://news.google.com/rss/articles/CBMiQEFVX3lxTE9fTlZxY1FLSEM0VWFlMHlDMWhVRUdrZzBOLWt3UW5JdUJlV2prQTVYeTNzOUMyWFNZdTlJSmR5SWc?oc=5 |  |
| tax | sejungilbo.com | [절세가인] 자사주 소각 의무화, 2027년 세법 개정에 대비해야 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBHVHlrTHZnWlRLS045VkpRMzI5eWNuQkVmV0xYcl82LVIxaF9IWGNuWEVyN0FsdDgzTGVNWGl1QXlzZVR4SkZUU3lNbldidW1OUTZibWhrOWtHSzU1RFZ2VGp3NzF1ckxoOFJKbg?oc=5 |  |
| tax | onseoul.net | 고동진 의원, 이재명 정부의 부동산 세제개편안 관련 강남구민 의견 국회에 전달 - 서울자치신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1BWW9URzFQSURrQ3RaRGVXWE1XeUM3LXhqTXZVNDB3WHRkaUxNMURkNnNHczh5ei1yU0VNU2FHYjNwQWRjN2pEQnV1Q3dDWll4Vjh4czlhLU1ZZndIdXpfQTNaTkU1ZXdH?oc=5 |  |
| tax | tfmedia.co.kr | etaxkorea - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE11TFpocHZhTGRIa2hWTHFyQjdaOVBSOGxhQnVRdmZxQkZUTVRraEtqdGU2U2JZY2cxcUpFT2xIOHZxdy1DYzkyQktVT3ZHY0VsN3kzRXB5a1ZNYUYzcUk1TQ?oc=5 |  |
| tax | it.chosun.com | 교보생명 지주전환 늦추나… 세법 개정에 시간 벌수도 - IT조선 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1qcy16Tk5wQlBhNF9NbHc5TF9Gbk0tdGFTbVdWajZIQ3lBaTdlQ2M3LUpjQ1JQa2hVdFhoZ0x1MzdPeEgxRlB5dG9mdk1jVlFQVEx5OWRiRDlGVW1aSWQ1LXJSMzdhV1NjNENPMFpEQmrSAXRBVV95cUxQdEliQTlXb1JZb3FHYXZCMFlIVWxmQjJLXzZyM3BtS2ZXWkRlN0hJRU5jY1F4ZzF6ekNsalFfVEJBakpsc0gxYnBBakFWT2VORVlSZkltQ21jbXNwV3ZJbUFFMFZ1c2tLN05VOUlPZlZJX05meA?oc=5 |  |
| tax | 파이낸셜뉴스 | 직장·돌봄으로 집 비운 1주택자는? 부동산 세제개편안 국회 '심사대' - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1OMTVoUnJuZDhsd0tfMUtmZEQ1cWdoYmx6OFl3RXdqbHhXaGZqeWhDZU9sSjJ4Zjh2ZU9rd0tGaFNxRHM1dmRCVFdxYVJrRnF2MVNfMDdvMUZkZw?oc=5 |  |
| tax | etaxnews.com | [국회 세법심사] 국세청, 세무플랫폼 행정지도 근거 신설…세무사 세무대리는 제외 - 이택스뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1INXpzcXNia1BUMDVzWHFuakRtUkoyUlZvQkZrZzZicW1BWkZqd0ZONVlMTmZ1RDNycUs2NDNkM1VDandFMmNEU1lXMDdMS294Y3htSDFqWUljcFRPbG5UOHZuWXFkVEJlREE?oc=5 |  |
| tax | sportsseoul.com | 국회예산정책처, ‘2026년 세법개정안 토론회’ 성료 - 스포츠서울 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFAxY2luMmRVY3NUUEZNdkVZQzVPUURuSXZYRW1uU3EtLTFRcXRDUGp6WTgxX0o2NzNaamducGdHbENLYlY4bU1iOUZHNThXUnNaMGMtNHU1S2U?oc=5 |  |
| tax | asiae.co.kr | [세법돋보기]가업상속 개편에 與野 제동…가상자산은 추가 논의키로 - 아시아경제 | https://news.google.com/rss/articles/CBMiggFBVV95cUxOUGkzT0doZG9acWxfZTBzMGs1N0J0SEh3eWVSNHJmM0tjc0stODN0TXc2bTl4MHg0MU5pZmZPbGVkZVlMMTRRNEZfbUd5VzB0cWtDNFpiZ29KR0hBSTBaQlREYzNSYWpEZnJ1ODJGaUZwRW83Wlh5cUNzc0lKcEdVNGJR?oc=5 |  |
| tax | sejungilbo.com | '장기보유' 지우고 '장기거주'로…내년부터 달라지는 `26년 개정세법 핵... | https://www.sejungilbo.com/news/articleView.html?idxno=61499 |  |
| tax | biz.heraldcorp.com | 종부세서만 5년간 10.5조…개정세법으로 세수 11.7조 는다 | https://biz.heraldcorp.com/article/10963637?ref=naver |  |
| tax | sejungilbo.com | 세무사회 "국회 통과 세제개편안 민생 개선 환영…장특공 폐지 세부담 ... | https://www.sejungilbo.com/news/articleView.html?idxno=61453 |  |
| tax | dkilbo.com | 임이자 대표발의 세법 개정안 5건 국회 통과…서민·농어민 부담 완화 | https://www.dkilbo.com/news/articleView.html?idxno=563253 |  |
| tax | 한국세정신문 | 세무사회, '2026 핵심 개정세법' 자료 국민과 기업에 무료 제공 | https://www.taxtimes.co.kr/news/article.html?no=278177 |  |
| tax | daejonilbo.com | [알기 쉬운 부동산] 부동산 세제개편안에 따른 내집 매매전략 | https://www.daejonilbo.com/news/articleView.html?idxno=2319692 |  |
| tax | journalist.or.kr | 상증세법, 신문사는 공제 제외… 승계 앞둔 매체들 타격 입나 | http://www.journalist.or.kr/news/article.html?no=62264 |  |
| tax | 조세일보 | 채권최고액, 순자산가액 부채로 볼 수 있을까 [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575604&class=7&grp= |  |

