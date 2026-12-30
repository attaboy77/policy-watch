# 필터 제외 목록 (EXCLUDED_LOG)

생성 시각: 2026-12-30 22:12:15 +0900

이번 수집 실행에서 필터에 걸려 빠진 항목 전부다(2026-10-29부터 — 규칙과 사유 코드는
`docs/FILTER_RULES.md`). `excluded:…`는 정제 파이프라인(`main.build_data_json`),
`collect:…`는 수집 단계(각 어댑터)에서 빠진 것이다. 여기 없는데 안 보이면 필터가
아니라 메일·화면 표시 조건이거나, 그 소스가 실패해 전일 캐시를 쓴 경우다.
**과다 필터링 점검용**: 실제로는 우리에게 적용되는 항목이 있으면(오제외)
`sources/_config.py`의 해당 키워드를 빼거나 예외 조건을 추가할 것.

- 금감원 심사·감리지적사례 중 FSS/24xx 이전·공개번호 없는 행: 178건 (제목은 남기지 않음)
- 네이버 검색 결과 중 카테고리 미분류: 1442건 (제목은 남기지 않음)

| 사유 | 건수 |
|---|---|
| excluded:blog_community | 1 |
| excluded:category_cap | 13 |
| excluded:category_cap_tier4 | 1 |
| excluded:company_event | 2 |
| excluded:company_self_activity | 15 |
| excluded:corporate_pr | 1 |
| excluded:doc_variant_merged | 1 |
| excluded:duplicate_exact | 11 |
| excluded:financial | 5 |
| excluded:foreign_news | 5 |
| excluded:foreign_tax | 19 |
| excluded:google_url_unresolved | 1 |
| excluded:industry_specific | 8 |
| excluded:local_gov_petition | 1 |
| excluded:manual_id | 1 |
| excluded:no_regulatory_signal | 96 |
| excluded:non_target_tax_subject | 1 |
| excluded:nonprofit | 1 |
| excluded:org_staffing | 2 |
| excluded:other_industry_tax | 6 |
| excluded:public | 1 |
| excluded:related_news_attached | 3 |
| excluded:religious | 1 |
| excluded:similar_news_merged | 144 |
| excluded:smb_only | 3 |
| excluded:standard_setter_governance | 1 |
| collect:event_announcement | 28 |
| collect:incident | 2 |
| collect:law_name_mismatch | 7 |
| collect:no_category | 283 |
| collect:noise_keyword | 2 |
| collect:non_kifrs | 33 |
| collect:old_year | 8 |
| collect:out_of_scope | 204 |
| collect:out_of_window | 172 |
| collect:tax_subject | 74 |

## excluded:blog_community (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | blog.naver.com | [新회계제도 시대 개막] '수익성 출렁' 현대차, 환차손에 영업익 21% 감소 : 네이버 블로그 - Naver Blog | https://news.google.com/rss/articles/CBMijwFBVV95cUxON055Z3FSRzk2aV9sZ1hGemdaOGVZcjJwc2Z1WWhYOUpaYUpNU09FRk9SNXpfbHpiTG9GYV9ndHJvakRoQVBlNldrZmFsOVJ1bFhROXB5OUdTbWJSOXdONmV3Z2NPNUk4dzREcURiSl9CVXY1ak5fdHc2SWg4U05oZzRfc1QzaHZaNGpabng5cw?oc=5 |  |

## excluded:category_cap (13건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | tfmedia.co.kr | 회계기준위, ‘IFRS 19 자회사 공시’ 국내 도입 않기로 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE1uY3NwYVpRRFByS1AxeGNkTmpsb2tGLVVlSUJxSEZrRTBoOGVuU2NFSzBaZ2U0VEhiRGNtMHVZUlVYd3FJcVB5NXlIYXQ4RFFidEp3c1BQdDlGdHNYZDdhRGthOA?oc=5 | 뉴스 카테고리당 15건 상한 |
| kifrs | crowe.com | 2024 회계연도 감사前 재무제표 점검결과 및 유의사항 안내 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9PMGFBdkdxUDFfUlpCVEw2YUZmQkNpSjN1Q0FuMnltZDBWbVFpMHlteTNiSzBrSjIxRWxDWUZSVWYtSHc2UEVnVW83WHVKN3Z5TjVSOWhUcW4?oc=5 | 뉴스 카테고리당 15건 상한 |
| kifrs | biz.chosun.com | 내년부터 K-IFRS 1118호 도입…금감원, 기업에 사전준비 주문 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxPem92cmstLVM2NjhYa25fWHlES3J3TUVqeVhTY3NLQll6UzlHZEdXQmpEaExhNjNyVnN6b1ZBX3h4cVpxZGdoXzdjTzZpUGRITTg0SUE2YzZzX1EwX0MwYkkybTNXM3N2dHVXZE4zaklpTTRpQlVSdUxMbmtVZE5HVlJPTmVlQ0Jv0gGcAUFVX3lxTE9DSDQzaEs3Uy1kRTEtZ0QwdWRwMzVPdXpWMTdlT1JpaGVrejNyMlIwZXg3cFdGTGlqb0lZVmhMZkl3djNuNy1BbE5FTVRxRmYwdGdveHY1X3hRSVFLSFdDVmVJaEE2TE5YX3lpZ2lPTFdpZWN2YTIyT1JIUWwzOVpVRU54RDRFa0Q2OWYtZWZlQ0VzMC1saXZlRUNUTA?oc=5 | 뉴스 카테고리당 15건 상한 |
| kifrs | biz.chosun.com | [단독] 10대 그룹 CFO 내달 회동…국제회계기준 발언권 확대 논의 - Chosunbiz | https://news.google.com/rss/articles/CBMihAFBVV95cUxPbm9pdFYyUTV6YUU2ZkpEdVFVNmwyOXcyeF9TV3dMazRZdTRsMEJvYVNrSlJpSG5oODZkb2lJQ0tsRGNjbktXXzZkdlJTalNiYWJBVDhrUmktM3FUT2k0eWJ4SHJBdHNCdDVnNmUtUklSWnVsOU01X1NLcjVqQmhiRHFZNk7SAZgBQVVfeXFMTlVZMGMxWGMwdXg3SktMZ0JMSmZacFR1Z0g2WlFBZXZscVBvck9qYmdDa01qMFlJUEVCNjhaX1VIMkVKdkV0OERYYkRpWTdkQU96SDEzX0NXbFppN0hUMG9waHlEbHdwd05YQXM5UUZXV3J3cno2TzZpNjBhcG9zaUwtQ21zU05rWWdYVExsZFJlOERuQzNSSzI?oc=5 | 뉴스 카테고리당 15건 상한 |
| kifrs | junggi.co.kr | 2027년 K-IFRS 제1118호 시행…기업, 도입 점검 필요 - 중기이코노미 | https://news.google.com/rss/articles/CBMiakFVX3lxTE41S2l3VmRscy1LUlowVVNJaW5BdExCQ3FIQ0Y1N3Zlb0FhSW1qSXpBVzZSVXRpRFJzdHNKN2RqTlhxSEk0Rm9SSkpRaks0d0JHNV9VVDFBUGZYeE9keW5WNVVtM3hMdGhVVHc?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | m-i.kr | ESG 공시 의무화 1년 앞으로…경제계 "면책 장치 보완해야" - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBham5EQXRPSWRPT0IybjdKSmZPLS1yb05CVk0wNjdybEdwelZjUFgzSU8xZm1jVEpYYVBQYWVTQlJwUDNUUWhBNGtjcUtBZktDRDNobmJyNXhUQ0NOWmpDWnU3c1E?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | netzeronews.kr | 'ISSB 공시기준' 50개국 확산…한국 2027년 적용 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE02T0tUOC1hUWJtM0M5bTEyTzAwS0U4ekZmNTFuT2JsV3FFNkNtb1NUNDlRdlRkNkdkbFotZGE3MEZncGowY2ZrM1lvS1d2Z3djZHJfOGxUMWJLTFgzcXlweHFhSUM0OXJRbXfSAW5BVV95cUxQOV9tSkFGY2w0VGQ4b0dRUUZ6anhvM3R5S3lpZVpzc3NMRmZSeUZzTEFIRGNQbW5PS3FnSkEwcHdFcWxfeHBvdklsYkpmQnAtV2E2a1htX2p5eERydlU2QTYwdVF4blFtVWxwR2x0Zw?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | m-i.kr | ESG 공시 의무화·탄소 규제 대응…대·중소기업 공급망 상생 해법 모색 - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5MZUlrWUhhZjZmenNFXy16Nko2cFJmc0J6WW9fOWlNM2t5V0xfWUM2NmZ6ZG9NOF9sWTFyY2Q0VEhLSVR2eWpRcWNzY3dVX2Q4dTNqMlYtSlgxeHg4aFIzV3hPTXY?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | mediaccbb.com | 금융 책임 강화와 ESG 공시 의무화 본격 논의 - 미디어시시비비 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1ueWtyeVlWa2dJQ0I1eFM1ZnE2NEZQLTZPWnpxT2hFa09RUUM2M3lVMndLNEtVOEVwdzk2VU1Rek5aMnNsVDRTZnUtRmZoM0FvZUdPajk3MjA2V2VsRXQyMHQ1TFJVZVI4eWRLTWgyUdIBaEFVX3lxTE9CQ25STGc2ajNqY1BqNjZ6S0RMRGRqS05fdDA3eW5mNnYyVEF5eXNwTGtVd1ExbmswMWxLOURMaEJxRkkwcnJqOXhQaVBCT3dnWjVmaXdzOGdCcWd1Rk9Gb3lEUC1Xa1J1?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | ilyoweekly.co.kr | ESG 공시 의무화 앞당긴다…2028년부터 자산 10조 원 이상 코스피 상장사 대상 - 일요주간 | https://news.google.com/rss/articles/CBMieEFVX3lxTE9tM2VPcjk5RndzVUdSS1RNWTVMay1mdXI0dWJKQzBwNjBFNzJDblZGSDd2eUJkSjlHaExWNFR5QnlET1FhNHViZWpXd3dyTXM4RHMyMWNpM3A1N2huRFdxajRIRk1hbWRCdmk0bk1UWUlzTVJna0ZfYtIBckFVX3lxTFAxaVRNRERPRkp3cWYyUDJEcEtlcUdUUndiM1dTeW9waGpTNHBvdlVDTjBkQjRmYy1DX2I4S3pMbC1ZS3JGdFdic2lJV2xYUlk4enhlZFoyS2RHby1CUnJvVVBRbVhKeUxGalM3TzlQUVdnZw?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | hansbiz.co.kr | 탄소배출량 90% 빠진 ESG 공시…누구를 위한 3년 유예인가 | http://www.hansbiz.co.kr/news/articleView.html?idxno=894268 | 뉴스 카테고리당 15건 상한 |
| esg | lawtimes.co.kr | ESG 공시 의무의 확대와 기업의 법률 리스크 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9oQlZhZUV3cmlOLWZfdUtsY3hoRno5aWVNVnl2ekdaVkJoVGFoM1VzbThCZl9GdzQyNlNNRFkxYWpjY1Faa2gxTjI3Z18wQVlvaDVfOFZERzlmSUl3ODFpS1gtZlZ4M0lvVXc3WTVn0gFyQVVfeXFMTmItVW9pTWJ3blJ3RlNBLXNGa3ZzOVc0RUtYV0F5dFYyNGNhWDRjQlo5Q3R0ZWFRNzJsLU05RmNSWnBFZUpheG1oV2x0Zjk1ekRlWE1XTElhUGVjc1pPLWl4Z3JwNG1wd0hGdnU5cW90MFlB?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | lawtimes.co.kr | ISSB 자연 관련 공시 실무지침 공개초안 발표 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE13RElVekpCckdac3A3N2FULVQweFJHZkRhT0NFRmhJOVNqZ0E0TFpMa0RtSlJSZ00xTzlQUnBMYnhRTGNFSmt4T3Z5VlFJTGVNNl9JRHBTbjR6UkdMZVBwZ3NtTnhjMHV6ekpGc2930gFyQVVfeXFMT25BSGZqNnJOYTg0cXBPVm9YSFl5bndTN1NIUFFuSnZsN0pLZEtuM2F3REtjdEJFSm8zMEdHYWNWOGlxaWxRak41Rzg3SXh2MEpxbFF2a2JmOW9TU3V4cU9GRjk3ZmhrMmdEU0JKQ2RxS3VB?oc=5 | 뉴스 카테고리당 15건 상한 |

## excluded:category_cap_tier4 (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 매일경제 | 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5mdFY1aERzd2ZQLUpWWHVjVWxVZEZHMWZFVTc3WHQ3MzQ4ckVHd3hpMlRTVHd6MFdUb2NvTlBaUmZzUTNCdUFqdC03bkZkR1FZNWc?oc=5 | 종합 경제지 카테고리당 5건 상한 |

## excluded:company_event (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 임팩트온 | GRI, 금융업 공시표준 3종 확정…대출·투자·보험인수 영향까지 공시 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBpcXlqWEtjdEg1SjU2LThva1BfVjIxNFY1dWhaWVpEODJxY1ZWOU9ZYTNvRnNYS09PMF8xenhvOXZ5am85alI4clBuWHJmVUZ5TDhvendLYlpNWHdmb3FPVkk0ci1JaEsyWEE?oc=5 |  |
| icfr | thedailymoney.com | 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 | https://news.google.com/rss/articles/CBMickFVX3lxTE5KN1hXclZRei1LY3E2eFpla1V5R202cFFWb2xOVTF5VlNqZUhzZ0dqZG5qM2ROYVFCbll5TFpHOUZvSWMtOVJELWpzQkIwaThYalVWZjhrUDRSTkplY3VYTEhRY1JCX25RcW5CX0xRaTR6Zw?oc=5 |  |

## excluded:company_self_activity (15건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 한국세정신문 | 장상록 한국지방세연구학회장, '재개발·재건축 취득세 실무' 발간 | https://www.taxtimes.co.kr/news/article.html?no=277994 |  |
| kifrs | 한국세정신문 | 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5VRG5McUJSRjdzQXBoblpGYjBXaW4xTndXX0ZMTDhqbm5VQ0JrV1lQUzJKWDZtOWNrclV0ZjZZUFNYRW9UNEt3b3UwcFBtZjc4SXVSN0t3UHk3WmVPQTFFNkdNRm4?oc=5 |  |
| esg | ESG경제 | TNFD, ISSB에 자연 관련 공시 기준서 도입 촉구 | https://www.esgeconomy.com/news/articleView.html?idxno=17565 |  |
| esg | news.ifm.kr | 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE05RnpOSkM1UUl6TEZvMHRkOUMya0FhZUVlWm5hZkRHbmFlSW85SWFiTzFjSnp2VFcxYWFRU1lNRmwteDBCOEd3aWFTSnRGTUJrYkdQRHNLWGxJSm4xcG5CSkQyWGbSAWhBVV95cUxQVkM1dzd4NE1XVVZmN2FweC1mbXNETDh2a192ZXQ1cncxQ2dfdllZMGIxaUhBMHl4SlVEaGd1aXN5QWctSWd0bGlJVGo0bFMyX3NWaDNQUW1nS0wxS0VKeXJ0VWtVaWdwTQ?oc=5 |  |
| esg | fntoday.co.kr | 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 | https://www.fntoday.co.kr/news/articleView.html?idxno=413383 |  |
| esg | ftoday.co.kr | 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBKRGk1RzVjcjFBd3pLakpUdnpzVWlPbkxTZHczUTY0a0p0aEFYam5ERW9TZzFNeGgzUnZ1WllfanNGLXNSbVV6QWk2TFAzbWVnZmZFYWdZbVhPNHdzZjN5UWxrRzNtZnNuUkHSAW5BVV95cUxPR2NzamNDS1lrdWdMZ3FsVEpaRS1tZjNtei0tckRGenVoeDRNRXFreFVXalVCNUIxRXFlY1RHTlNiZV94YkZpSC1vMUlES1ZVU3hDTnN3SThUREN5bl9XSDFOZG1fZ000UzRmeVRSdw?oc=5 |  |
| esg | pointdaily.co.kr | 하나금융, ESG 공시 영역 넓힌다…AI 거버넌스·생물다양성까지 확대 | https://www.pointdaily.co.kr/news/articleView.html?idxno=331775 |  |
| esg | newsis.com | 하나금융, 기후변화 넘어 AI·자연자본까지…ESG 공시 확대 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5helQyWmtUNjJ2TU5fZFl1cHQ0U1lHX1luNEVZUnJENmh3a1hIQm4tUXJyVGdGOUg4SENHUGdhUktzekhIZXpEQkROTzJlUDlwVFhsOEZCNWVfVjVpenozV9IBeEFVX3lxTFB3UGtEUGJNTHJONWRlc0pOTWZ2LU1lOHhYUGJxdmFXS19KQnh6bGxob0FDaEJ0ZVhpVzFhRGxhTEY0c0RBMlI3T1pkY1MyZDhrRVlpdDNrSm42MHBJRXBZUVRnbTRuWDVMWlRxZ1QzMlQxQWltSEk0RA?oc=5 |  |
| esg | financialpost.co.kr | 하나금융그룹, 기후변화에 AI·자연자본…ESG 공시 강화 | https://www.financialpost.co.kr/news/articleView.html?idxno=271614 |  |
| esg | ziksir.com | 하나금융, ESG 공시 영역 확장…AI 거버넌스·자연자본 위험관리 강화 | https://www.ziksir.com/news/articleView.html?idxno=158983 |  |
| esg | digitaltoday.co.kr | 하나금융, 지속가능성 공시에 AI 거버넌스 추가…소비자 보호 강화 | https://www.digitaltoday.co.kr/news/articleView.html?idxno=726257 |  |
| esg | asiatime.co.kr | [은행 뉴스브리핑] 하나금융, 지속가능성 공시 보고서 2종 발간 | https://www.asiatime.co.kr/article/20261230500482 |  |
| esg | megaeconomy.co.kr | 원림, 첫 지속가능경영보고서 발간…친환경 포장재로 ESG 경영 체계화 | https://www.megaeconomy.co.kr/news/newsview.php?ncode=1065592325764003 |  |
| esg | auto.danawa.com | 넥센타이어, 지속가능경영 성과 · 로드맵 담은 ESG 보고서 발간 - 다나와 자동차 | https://news.google.com/rss/articles/CBMiXkFVX3lxTFBhMFBScy1XWV9JeXlUU2l2MklQeDN4NnJRTlRha3FPS2R5VVRYa25oZlNvdU4zTkdKXzNPNk1pT3FBYlpVNXFEa0REVVJKaHJOa1laSENULThuMURxTFE?oc=5 |  |
| icfr | mydailybyte.com | 엔비디아, 재작성 absence로 우려 완화…내부통제 취약점은 공시 - 데일리바이트 | https://news.google.com/rss/articles/CBMihgFBVV95cUxOcW9WNHBrcU9Ta3Y5SEQ2ZlZEZTJvVmRzbE5pcnVlOURJejBmc2pQa2RQamtKV1V6Y3NNeXl3UGtOaEh5VVhyeEJYUTNsQnJURjN2ejY5aTdQZlA2TC05TUhOazNlLXhZb1FwRXJHNnBkckJhcW9QSkVRMjZzQko2Z0ItSFFQQQ?oc=5 |  |

## excluded:corporate_pr (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | weekly.hankooki.com | 공무원연금공단, ‘공공기관 ESG 가이드라인’ 지속가능경영보고서 발간 - 주간한국 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5MTFlTTG9DQUpDei1pLV9pOU1PV3F5bWxWU1lLRkJEV21mX2xXNEg5X0RKaUdTREZjZ09MN0t4T2FFZDE4clFUeU9IS3padHg3UHpidXphSXQwVUJaWnljNDBXaGVxWVRjRUlWdllyWTTSAXRBVV95cUxPMDFSSEVwcDhEaE9HaWdxYTFoOTVzVzRndXd5eTNEWHVqYnRnVUpid3p2bFFWU0sxWWJvTEZrQzFwanN4SWFkTnU1aVY5aTlKbzNpdTZDdmdPZGEzVlpqalMzd1RIdW5rVDVrTE1jRnJDVGkyTg?oc=5 |  |

## excluded:doc_variant_merged (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | 금융감독원 | 내부회계관리제도 평가·보고 지침 Clean ver. ('24.12.23 개정) | https://www.fss.or.kr/fss/bbs/B0000155/view.do?nttId=189616&menuNo=201177&pageIndex=1 | → 대표: 내부회계관리제도 평가·보고 지침 ('24.12.23 개정) |

## excluded:duplicate_exact (11건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | 내부회계관리제도운영위원회 | 모범규준 | https://www.k-icfr.org/sub/menu/guideline.asp |  |
| icfr | 내부회계관리제도운영위원회 | 중소기업 내부회계관리제도 설계 및 운영 적용기법 전문(2021.5.11. 제정) | https://www.k-icfr.org/sub/menu/guideline.asp?rWork=TblRead&rNo=38&rGotoPage=1&rSchText=&rType=1 |  |
| icfr | 내부회계관리제도운영위원회 | 내부회계관리제도 설계 및 운영 적용기법 전문(2021.5.11. 개정) | https://www.k-icfr.org/sub/menu/guideline.asp?rWork=TblRead&rNo=36&rGotoPage=1&rSchText=&rType=1 |  |
| icfr | tfmedia.co.kr | etaxkorea - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBuWEU3UmFjZ0VRRVdWRi1DQURQVTFHaEJmVFczbXN0Y2JRZzVxd0VqZU5QWEFtd2FiLTZMT3JDOXdEQXV6S2hQMV9tX05pRnI5T05YbE5hZy1zZUxBWEdjdg?oc=5 |  |
| esg | news.bbsi.co.kr | 하나금융, KSSB·TNFD 보고서 발간…ESG 공시체계 고도화 | https://news.bbsi.co.kr/news/articleView.html?idxno=4127877 |  |
| esg | eroun.net | 하나금융, KSSB·TNFD 보고서 발간…ESG 공시체계 고도화 | https://www.eroun.net/news/articleView.html?idxno=101030 |  |
| esg | newsdream.kr | 하나금융그룹, KSSB·TNFD 보고서 발간…지속가능성 공시 확대 | http://www.newsdream.kr/news/articleView.html?idxno=125359 |  |
| esg | whitepaper.co.kr | 하나금융, KSSB·TNFD 보고서 발간…지속가능성 공시 확대 | http://www.whitepaper.co.kr/news/articleView.html?idxno=270200 |  |
| esg | newsinside.kr | 하나금융그룹, KSSB·TNFD 보고서 발간…지속가능성 공시 확대 | https://www.newsinside.kr/news/articleView.html?idxno=5082751 |  |
| esg | econonews.co.kr | 하나금융그룹, KSSB·TNFD 보고서 발간…지속가능성 공시 확대 | http://www.econonews.co.kr/news/articleView.html?idxno=449430 |  |
| esg | press9.kr | 하나금융, KSSB·TNFD 보고서 발간 | https://www.press9.kr/news/articleView.html?idxno=91213 |  |

## excluded:financial (5건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | newspim.com | 금감원, PRS 회계처리 기준 명확화…증권사 채권 인식 기준 제시 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFBrUVZBR3FrcFpHbWlfaDhZZmZNQ2ZjeTN1dXlaOVdKWDF2SGRCQ2tHVmRad3FRdEtMNlpDbFdObnAzeE0yaC1PRm00eUZFd2ZIRWpWcTljTy11UGd4?oc=5 |  |
| kifrs | kbthink.com | 금감원 "증권사 PRS, 주식·파생상품 아닌 대출채권" - KB Think | https://news.google.com/rss/articles/CBMickFVX3lxTFB3SVpiaGFIZVFwSGVEQVpFSDhKZi1IWktiUWtjaEFLYTE4S3dvcDc2LWpvczdpZ2ptMUs0NkVvRXVsVllFX1JRM0JZTDV2al9xRlNEakx5TmwwV2txcVBtX1FfUUNtN0NqamxUcDVMUjYxQQ?oc=5 |  |
| kifrs | core.asiae.co.kr | 기업이 위험 떠안는 PRS…금감원, 증권사 회계처리 대출채권으로 - 아시아경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTFBIVHZBUVFtM2tfMGVndHR2Vld4Tm9CMVc2ZzExTENYaVNPNmZHSEtSdGVoelJpc1ZSc1NzWjZtcGxmaTBKdjBaS1VwaDFPMGdoNWtNTzdZNWoxaTc2U3BoVEdR?oc=5 |  |
| kifrs | g-enews.com | 금감원·회계기준원, “증권사 PRS, 대출채권으로 분류해야” - 글로벌이코노믹 | https://news.google.com/rss/articles/CBMiiAFBVV95cUxQVXJMaUVwdFd0aExSY0xzNU16VlhVY1hiMEQyMEpyQktzSHBVVUEySFE1RHFIRER3Sm8zQjZ4VzZKVlNEejhLSnd0WURnemllLTFKU1R6ZFlmRHY4NnlvdHJ4RWRiRi04REVHeWhGbzNwbzBJWVhkUUlSbWlzTTRPWXhWbFVKak8w?oc=5 |  |
| icfr | efnews.co.kr | 금감원, 사모펀드 운용 증권사 내부통제 취약점 지적…투자자 이익 저해 우려 - 파이낸셜신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1jc1N5UlFhczZWUHNqaUdaM2drOU9CR2lGMWg4Q0lQdXhiTWd1eG1vUl9IU2pfV3AybFFrMHdGVmt6dEFUWHZyVk40azE0a1JYUlNLRHBvWWNqUU5KSVg0M2RIQmYzZGhnaXA4?oc=5 |  |

## excluded:foreign_news (5건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | jemin.com | 러시아 상원, USDT 부가세 22% 면제 승인…9월 거래분까지 소급 | https://www.jemin.com/news/articleView.html?idxno=855192 |  |
| tax | digitaltoday.co.kr | 러시아, USDT 거래 부가세 22% 면제 추진…9월부터 소급 적용 | https://www.digitaltoday.co.kr/news/articleView.html?idxno=724064 |  |
| tax | jemin.com | 스위스 의회, 37조원 규모 '국방기금' 신설…재원 마련 부가가치세 인상... | https://www.jemin.com/news/articleView.html?idxno=853353 |  |
| tax | wikitree.co.kr | 러시아 하원, USDT 부가세 22% 면제법 통과…거래 첫날 체결 0건 시장 숨... | https://www.wikitree.co.kr/articles/1184543 |  |
| esg | news2day.co.kr | [ESG 인사이드 (100)] EU ESG 공시 완화의 역설과 국내 기업의 선택 | https://www.news2day.co.kr/article/20261201500172 |  |

## excluded:foreign_tax (19건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 파이낸셜뉴스 | 베트남, 부가세 감면 5년만에 종료 | https://www.fnnews.com/news/202612271807544620 |  |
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
| esg | womaneconomy.co.kr | ESG 공시 의무화 앞두고 기업 실무 점검···상장협, 대응 교육 강화 - 여성경제신문 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5EQ01FU3hUMFIzMFljSktfbnJRVHEzaTJoQ3MyTV8yYTBDeW9IN1BnN1dzWjJUaHlKMU1ETHNId1Ixc1VSSnRIU2RmWEQ5NXRhWWhwZnpjOXhTRHNvOHhyc2RyZk5aSGdGZ0FYWml0QXBKZWfSAXdBVV95cUxORHJkdFQzVVNjXzJjR1VKX2NlRTJpOF9Ea05CeDZqRHNhUVFqMWQtdVlUYTczUVF4VDJBM1JDSkxBOVpaVTl6ZHhWSDRlUlpDaF9Mc1B4dllzS29mYm5fM0JhRndxalVBSnZJcE53RXVheDJpSml6OA?oc=5 |  |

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
| tax | sateconomy.co.kr | [단독] 수협 전산용역 면세 종료…일선 조합 24억원 부담 추산 | https://sateconomy.co.kr/news/view/1065580314225136 |  |

## excluded:local_gov_petition (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | suwonnews.co.kr | 용인특례시, 중부권광역급행철도(JTX) 사업 ‘청신호’…부가세 영세율 적용 받도록 세법개정 - 수원뉴스 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBfUzYwcUhVLUF4dk5vQzItc1dGQ3hkQkZNT29HMFEzaUZ1TkhEaTBUdmZIZEU2dWt1WWgzcmRGRVlLTGVhTWVodEo5Z1RNYUtxVTY0aTNnNkdfdTc2VEIxYnlBclNQM0k3RU4xZkRB?oc=5 |  |

## excluded:manual_id (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 공정한 표시와 IFRS 회계기준서의 준수 IAS 1 ‘재무제표 표시’[IAS 8 ‘재무제표의 작성 기준’] | https://www.kasb.or.kr/front/board/View016002.do?siteCd=002000000000000&seq=40688&ctgCd=016002&replySummary=Y | 결론이 '별도 기준 제정 없이 현행 규정으로 충분' — 바뀌는 게 없음 (KASB 질의회신 '공정한 표시와 IFRS 회계기준서의 준수', 10/30) |

## excluded:no_regulatory_signal (96건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 조세일보 | 세금계산서 '작성일' 대신 '공급일'⋯문학관 입장료 면세 [2027 새해부터... | http://www.joseilbo.com/news/news_read.php?uid=582717&class=7&grp= |  |
| tax | 조세일보 | 음식점 의제매입세액 우대공제 2년 연장⋯카드 공제도 유지 [2027 새해부... | http://www.joseilbo.com/news/news_read.php?uid=582678&class=7&grp= |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(64) 토지의 무상사용과 재산세 비과세의 실질 | http://www.intn.co.kr/news/articleView.html?idxno=2054488 |  |
| tax | 머니투데이 | 배당 길 열리는 보험사… 법인세 부담 '변수' | https://www.mt.co.kr/finance/2026/12/29/2026122819452962732 |  |
| tax | 이데일리 | "신혼집 미리 샀을 뿐인데"…3년 뒤 취득세에 가산세까지[세금, 그 후] | https://www.edaily.co.kr/News/Read?newsId=01079126645682456&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 이데일리 | 법인세 폭탄에…ICO 빗장 풀려도 국내 발행 주저하는 코인 재단들 | https://www.edaily.co.kr/News/Read?newsId=04428006645678848&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 이데일리 | 전입신고 깜빡한 사위…장인·장모에 '재산세 폭탄'[세금, 그 후] | https://www.edaily.co.kr/News/Read?newsId=01079126645675568&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 이데일리 | “형 집이 왜 내 집이야?”…잠깐 얹혀살았을 뿐인데 '재산세 2배'[세금... | https://www.edaily.co.kr/News/Read?newsId=01079126645650312&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | taxwatch.co.kr | 국세청은 왜 법인세·부가세 패소에 민감할까 | https://www.taxwatch.co.kr/article/tax/2026/12/22/0002/naver |  |
| tax | kpinews.kr | [부동산 연말정산②] 강남 집값 잡은 李 정부…대출·세금·금리 '3단 압... | https://www.kpinews.kr/newsView/1065594088359274 |  |
| tax | sejungilbo.com | 어림잡아 넣은 '예상 비용'엔 취득세 못 물린다…감사원 "다시 계산해라... | https://www.sejungilbo.com/news/articleView.html?idxno=61771 |  |
| tax | thescoop.co.kr | 종부세 '신규 면세' 주택 4채 중 3채는 서울, 그중 1채는 강남3구에 있다 | https://www.thescoop.co.kr/news/articleView.html?idxno=312782 |  |
| tax | hansbiz.co.kr | 월세 세액공제 최대 238만원…새해 달라지는 금융제도 | http://www.hansbiz.co.kr/news/articleView.html?idxno=898652 |  |
| tax | cbci.co.kr | 프리랜서 원천징수 3.3%→2.2%…2027년 1월 1일 지급분부터, 12월에 받으... | https://www.cbci.co.kr/news/articleView.html?idxno=639116 |  |
| tax | sejungilbo.com | 김선교, 운송사업용 자동차 부가세 환급 특례 `30년까지 연장 추진 | https://www.sejungilbo.com/news/articleView.html?idxno=61648 |  |
| tax | topstarnews.net | 연말정산 혜택, 국민연금 활용법 | https://www.topstarnews.net/news/articleView.html?idxno=16306165 |  |
| tax | fieldnews.kr | [단독] 통일교 '천원궁' 취득세 환급 심판청구 기각…신고 땐 '박물관',... | http://www.fieldnews.kr/news/articleView.html?idxno=34074 |  |
| tax | thedailyeconomy.kr | 자사주 매각 시점이 가른 법인세…올해 판 기업만 세금 부담하나 - https://www.thedailyeconomy.kr/ | https://news.google.com/rss/articles/CBMicEFVX3lxTE5OZkZQdDdfWENValBPcHBjRkxjeHpXWWNZTTRBZGZQUXdPU1E2SkV5c0FxLVZOYmhlUzFFODA1Szc4OUg3NFZZRThCZ09GSG9OUzZ3Q1dJRVVXRHlSM2RnN2E5WnVIRV8xWV9Dd1l4TXM?oc=5 |  |
| tax | taxwatch.co.kr | 작년엔 안 됐는데 올해는 된다?…연말정산 체크포인트 | https://www.taxwatch.co.kr/article/tax/2026/11/27/0001/naver |  |
| tax | sejungilbo.com | [절세톡톡] 일시적2주택 취득세, 용도변경도 종전주택처분일까요? | https://www.sejungilbo.com/news/articleView.html?idxno=61088 |  |
| tax | jeonmae.co.kr | 부산시, 취득세 과세기법 개발… 400억 원 숨은 세원 발굴 | https://www.jeonmae.co.kr/news/articleView.html?idxno=1319945 |  |
| tax | kukinews.com | 지목변경 취득세 ‘계산식 빈틈’ 찾은 부산시…400억 세수효과, 전국 ... | https://www.kukinews.com/article/view/kuk202612070147 |  |
| tax | news.tf.co.kr | 다가오는 LG家 윤관 '법인세 불복' 2심…'세금 회피 검머외' 꼬리표 뗄까 | https://news.tf.co.kr/read/economy/2395881.htm |  |
| tax | koscaj.com | "하도급받은 공사액보다 더 큰 세금계산서는 가공거래" | https://www.koscaj.com/news/articleView.html?idxno=327682 |  |
| kifrs | 일간NTN | 적자 숨기려 재고자산 부풀린 제조업체…금감원 회계감리서 적발 | https://www.intn.co.kr/news/articleView.html?idxno=3001284 |  |
| kifrs | 일간NTN | 한국회계기준원, 제9대 회계기준위원회 상임위원 선임 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTFBxNGhCdE9jdjB1WWp4WGdJd3BHNmxpVVRkMHBoaWdlc1NSbHlydTJIR0JyR0pLanJlVEtlcndHTmFkSjEyWnhiM2pnOHVLeUxPam04T1pNNUgycW9vREx1VklyREJ0WmdDT0E?oc=5 |  |
| kifrs | 일간NTN | 금융위, 회계처리기준 위반 기업·관계자·회계법인에 과징금 부과 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTE96RnFjY3VHVXk1R0xLM1gwUzJHQk1Hc0VaZ0JWWW5uNG81U0ljQm0tSHBrQXlTZ0VMWmZpaWZ1UURuaFZtbS1ZRFdMMFdsQ0pwZkFjSlhGSUc5V3A2MEhlQnBVVVBKS1IyT1E?oc=5 |  |
| kifrs | 일간NTN | 종속기업 지분 70% 보유하고 100% 가치로 손상평가…"당기순이익 과대계상" - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE41bTdWaVBpVmdOcVNIa0FlY2xnR1Y0MEJ3dUU5cnpHaDVJSUhwY1RqWlM5aGVWT24yT05qbkhmV0JleU9HdGxpTG1TRVZRZ0lrbjhYR01mdEFaT2N0OThWNEpIQ2gySnJwbmc?oc=5 |  |
| kifrs | CPA뉴스 | [재무제표 수다떨기] 중소기업 결산 부담 덜어주는 '회계처리 특례' 핵심 정리 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBKelZUejQ5TnZobWNMcmZGbWZ3YU1Yd2toSHI1VDUtanM1aW9pWjY5YU1QZFo3amNMZzk3Sk1PTlNDYWx4MWo5cWJwbFgzYjFmS05mNGZtM2pJVTJzdXVNRThfbzR0c1Jh?oc=5 |  |
| kifrs | 조세일보 | 한경협, 글로벌 회계기준 변화 대응…주요 그룹 CFO 한자리에 - 조세일보 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9JeEtaZUtKMnBubzBQVDFkTzc2UTBaVkZqbnBHVEtTZWFHVmFweXptWkFmUVNYNjJCTnVSMVZLWGxTbjROZWd3RXlKdTNJMXF1ZW4ta21xSlpydXVobkRJ?oc=5 |  |
| kifrs | 조세일보 | 금감원, 회계법인·감사반 회계현안 설명회…감리 지적사례·감독방향 ... | http://www.joseilbo.com/news/news_read.php?uid=580980&class=18&grp= |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑨] 손익 분류 개편, 현금흐름표는? - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5kYi13cTFSSkpCS0VXWXdpMHBNdkJsMkEzR3ZuSjBvWG9iUkpnRXJxNnJnNllROGhOZWlVTXJ6QXRZU3ZRZ2U0d3h1UGZNYjIwbXdobGpsVUxhcDFjbkZPT1NNbHdCM2xD?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑧] 현금흐름표도 함께 바뀐다 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5OWVd5Z0VCYWFKcFRxZ2MydDVicTBORGU5YzhnTFpXQ1NLRFJ0ZHNLVzRKd3N2SEZuQlJqTFZWb1ZidWN2MGJfQmM5ZzdWZmVvVXBTcGNlNFRhT2ZTT2pqYnZ6bEc3aXJv?oc=5 |  |
| kifrs | 조세일보 | [진단] 제각각 회계기준, '회계기본법'으로 통일되나 - 조세일보 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1iZExnWDViSmtJa1VsVmpUS3MtTHpYcDNDQU1iWkFWMlBkYi1QMjljcW9za0MwUjE5Vmg4V2dkdDg5blhYZjFrNkhDRmRkbnZ2bjVla0pOR2xMenlvUEc4?oc=5 |  |
| kifrs | 매일경제 | ‘회계처리기준 위반’ 해태제과식품, 거래 재개 첫날 급락…11%대 ‘뚝’ - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE51S0dscjIzU0MxMnhMZXB0elJqR3lfNnFHTzh5QzA2UzNhbUtVX0hhVnVHTzNIU01QZzV4YVZodnJSLW1vZmktQmcxOGRkWWhPeUE?oc=5 |  |
| kifrs | 머니투데이 | "PRS는 대출" 금융당국, 회계처리 기준 손본다...기업은 자금조달 '비상' - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBUSmhWQWNlYi05cTZQSW1maE5WaXVMcW1FaEJheGxWYW9YMkN5dVRnWmQ5Y0RwLUdlZDZ5QzRJSHZCVGRTQWhidzE5VnpLT1VoUHZmdXNUWUlycTJ6Q1JtY3B2R0RhQjg50gFuQVVfeXFMTkg2anExMnltRDNqdDJuZnNveGxzM0FTUW5UYkdNZG53YVV4ZFdaSGtMcHQwUzE4M25fQXBTTjFJYVRfYnNpODM0NThBS3RrampVUWVQS2RfZHR2YWhZN0pyT2RTRlpOX2JQTFg5Y0E?oc=5 |  |
| kifrs | 매일경제 | 경제인협회, 국제회계기준위원장 초청 주요그룹 CFO 간담회 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE9mcmdRZ1BpdDUxU3ZWdF9wcUZENjgySklpc2k2S0x0MGNSck5IVzY0XzMzT3RNakRHNFJ5eDhuaENNY2JhTUl6ZXR3NjhSN1dtTmc?oc=5 |  |
| kifrs | 이데일리 | 같은 실적 내도 이익 반토막…지주사 회계기준 변경 쇼크 온다 - 마켓인 | https://news.google.com/rss/articles/CBMickFVX3lxTE11MGEtdGtmZEFidkk3QUtpR0JhUGVDSHR5MmZzSVJJNGxfMG5kdUVQUnl5ODBDb2w1SHB5OVkxbmxhZVlSc0N3US1PakNUTWF0bEk3NTdMeGF1aGRsS0lKYk1WWG5FamF6SFlFSnd6X0t4UQ?oc=5 |  |
| kifrs | 머니투데이 | 회장 횡령 숨기고 회계처리…대우산업개발 과징금 13억 부과 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE90X3Y3MXRQd0xhcW5BbWIzb1MxUFZsZG04cGlvaWlQel82cjdwWWljQUo1TnUxRFlQNVEtTC1oaWV5U1dMOERIQU9aQklXeXNFMnZnS0Zsc2pmYnEtMU9DMU5QVHZmbzkx0gFuQVVfeXFMTWJkN0Zmcl95cU9Jaktibk1mQkdycFYyZEpsSDY0RGFPS2xxRnh6RmdfVVNCOHNGajB5N0piMmZ2YWlQM2lySnZ3RllkdlZSa1hTNXpqM1MxalFkLS1mVENjZTNHNEpsVTQ2ci1nM2c?oc=5 |  |
| kifrs | 매일경제 | “글로벌 투자자들, 재무제표급 ESG공시 원해” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5wb2Z4TVdNX0NsQndNU08tQldGZ2JGOFhpTmVTM2x2b0FtY2xYOEVPWGFRaFdhTWw3Rk1jQWNnRHJ3WldSa3RyV1RldHRhLXZsaVE?oc=5 |  |
| kifrs | 머니투데이 | '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5UQk5sUEthSzR2NWZGT2RYVENpZG1XVE1YVF9ldV8wUWdvdUtVN1NuR25rSFpXYWFDMDZMNGNubzhWc0RYdkE3TXg1OHVET2djZHU5QTJGc0JnRVFJQnZiWGdPYnk3bUVi0gFuQVVfeXFMTW1PT2FNYjBhdjZQNjZYMWNxbTZJOGpkdGVaZ2RUUnFFU0R4cmt2WnZ0MDQxODQzaWUyNHREdm1XU1VkMlZmSDlQRzNSOW8xTWI4R21nSzhqQ1haQkFoNG5TNDBfd3NHQjVVWldjT3c?oc=5 |  |
| kifrs | job-post.co.kr | 오늘이엔엠 2185원…과세 취소 반영한 3분기 재무제표 - 잡포스트 | https://news.google.com/rss/articles/CBMibkFVX3lxTE16REZ6LU9RSVZiSFNtZDFuM3p6ejZRQUxjNl94UFZuSFlFazV3MmZBR2hicEkyR1U0aWpLeWZJaUdYRWpGLVJMTEVtd2p6SVVLTGZlc1dCcEdlakVvbkF2bndBYTRtblkwUWRDeHZB0gFyQVVfeXFMTk5RTm5XelRqaDJoU1dxaVMta0xCNTZWZjlmY0Itc1hEZHo2UkZ2MHd3Y204MkVrV2JZVEkzRkNzV05DV3laVDN3Rm51a3pWdFM1bkFZZnFoZ3JheTIwMnNWNFMtWTU5SXQxN0lWSmM0Z0J3?oc=5 |  |
| kifrs | datatooza.com | 엑스웰, 자회사 매각 프로포마 재무제표 공시…매각 이익 1290만 달러 추정 - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9lN0ZIRTAweUdkQUpPWDR1RUdDUTBFaS1PWGlwNE5FbXF4cUJwX3hmZzFqR0JlWXE1Mm01QkFiYUNrRVJqaHBabmRneXJmRjhKVjZqVFU1STNheDAwTzJsbFJKNkhXMmtPdGpoVktGQl8yc0U?oc=5 |  |
| kifrs | mediapen.com | 공장 팔고 생산라인 바꾸는 배터리 3사…새 회계기준은 변수 - 미디어펜 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE9kdTF3ODhXc1FfX1pYWkd0b1R3Z3FGN2tNdXluenMwTF96dGtydUpfLTFXeU95SWtNRkVXZjB2WFVHSm9GaUpuenBBTXVNekg4LUU0Y9IBWEFVX3lxTFBrbG1vQVlBM2dWTVF0SWE5UHJzMHhleGZkSzBjWmJpZnlId1JVY0VRakxOMFdBenRpbEMzclNCOHpTMUpiZ2JPajZFckZpT19namdSa0ptSG4?oc=5 |  |
| kifrs | livebiz.today | [재무제표 이야기] 해 넘어가는 두나무·네이버파이낸셜 합병...가상자산 폭락에 속 타는 두나무 - 생생비즈플러스 | https://news.google.com/rss/articles/CBMibEFVX3lxTE0xVjRFS09mSlpGdTdZUDFWYi15eHRVdVRfNE5VWXNmMVZDbF83WWQ5RmFxYUtBMlM5TUR2Y0lDd2xkQnJ2VzdDci1PNWhpc1gtSUk2bTNiSnJFa0dqZEVEaHpXNlZLdnRrNGdnMw?oc=5 |  |
| kifrs | ibtomato.com | 박순철 법무법인 지평 AI회계감리대응센터장 - IB토마토 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBITFh6TGVHLW1STV9mekdhM2RvaWxRR2dzTUQ4a2RlbEJMMHA1QVA0WVUyOUtjZUsxR25QOUQtMDk4NWJubV9vcGxnNTdid21GTEVaMWhZU21ydE9SNG9TWTVOSXpKR3RVQ1E?oc=5 |  |
| kifrs | aptn.co.kr | 민간개방화장실 지원에 대한 회계처리방법 - 아파트관리신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBhWkZDMndwbG04UHljTmpHMXNjY2pLM2hlV0JPMHphU2lTT1NkSjRpSzlxRlZyWHlnbkRRR0llbXRVeTE0ZldvNkdQNXM5eXhDWG1kdklSSHhoMDlPM01DTDRWd3l3V0pJ?oc=5 |  |
| kifrs | m.viva100.com | 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE95WVBmTDJPY1B5OVV0bmV4dGFRamVfeFN3RE1OY2k5X1ctbko5bmxoaWlDcktrM1FyNG9VU1g2TTVWRV9PcmRrUlctUTJCOEdWeGJ0M1NPRQ?oc=5 |  |
| kifrs | mediapen.com | 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 | https://www.mediapen.com/news/view/1141837 |  |
| kifrs | fetv.co.kr | [2027 회계지도] 효성, 별도 영업익 93% 투자손익으로 이동 영향은 - FETV | https://news.google.com/rss/articles/CBMiaEFVX3lxTFB5bzd0aWoteGdGWWZXYWJMNUJITEJMaGhOeGtqT09oaGlId0Mwa0wxT3BKRkdKYVk3WDlVcmxWOG5EYlR6Yzd4M1NwZVJJNDZhbVdQMHJWejg4M0RhSS1OekR4clgwQmtf?oc=5 |  |
| kifrs | edata.ekn.kr | [기후경영 포럼] 윤나영 한국회계기준원 팀장 “온실가스 배출량 측정, 조직경계·산정기준부터 따져야” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9ZZ1ZfbmRGdGQ3aVVyQ2xjN3FLdlVieXNqNW85MXdCeEd6M0ZLT2ZDTUU3RnVid2xTQ2NXUVR4RDNsVGRWQUJUN3BSb0FhN3A3U0ZKbjNYd29fX19vVFE?oc=5 |  |
| kifrs | core.asiae.co.kr | 삼성전자·SK·현대차 재무 임원들, 글로벌 회계기준 수장과 마주 앉았다 - 아시아경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE5zWnRUVDNSeDRNWWVrWGQ0Njl0UzVjN0I1U0ZzX2dZTDUwVjBSMlRHMUFQaGJHT3Zjd0VzNHJsQTdYbVgzT2RNYzdiWmFaT0tub0hpVFFuejdMRmNmdzVxc0hn?oc=5 |  |
| kifrs | news.bizwatch.co.kr | 23년 만에 회계감리 조직 늘린 금감원...'20년 점검주기' 확 줄인다 - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5Eb1lmMlJsOWpBMUtCQTVVbl9aZmRuQ3ZRSmh0MWdobGpiZnZ5TkI1RkpfQ0lBOWVsSzJPZXlaeW9ZZS1nc2VLVjUyY0lvSjZ3MmZsU0s2M0VxbVBLbTM3Q3dhd1FmaGd3c1E?oc=5 |  |
| kifrs | yna.co.kr | 올해 두나무 흑자·빗썸 적자…"배경엔 회계기준 차이" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1rOWZja2JQMExkMFlCd0diYU4temNSR2JZTllYSlZTLVYyUTdBOERMQmFXeDNEdnA5SnRWQmw1YmlfXzRsdF9ndlpSOVJPbDlrNE5MczY3ejdpZmPSAWBBVV95cUxPb3ZnTksxNlMyY1FVYzE1a3h0c3ZFRFFQUzZxek16V3RubV95TmRyN1ZrYi1GejlteFphOExpeGdHVFU5TUdmRFA3Q24yR3k0b1FJSmN3cWQzT2FTOG1uUFo?oc=5 |  |
| kifrs | yna.co.kr | 금융위, '회계처리 위반' 해태제과·관계자들에 13억 과징금 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBJYkpxaXBTcjhUQkZPcHVfay1mQnptQXRhMklhUVNBQ3VSZy1WYWpzeVp4eGdkMmF2bHhDclR6ZHMtMnNJQlNWYVFmb2tsWWxYYndaTEFrcVVHZUnSAWBBVV95cUxPelVLaldNY3hnelFDQzFqaVY0UDBDX3EwY2xkU0QzS3JBc0JBUm5STlFaVlhxRnlpN0FmbXNSQjdEd28zTXFCQWctb2JYN3JLWGZQcUZFdEM3MzJtOFhTTlk?oc=5 |  |
| kifrs | eiec.kdi.re.kr | 2025회계연도 결산 국가재무제표 분석 - KDI 경제교육정보센터 | https://news.google.com/rss/articles/CBMia0FVX3lxTE12NzMzNXZqVld1QmE1U3oyeTdqYTZELWwwdU9WQjJ5VGh4d2FrdU5acUxYRXduMS1KWTlHd1Y1MDJ3VmozTjE0aWpwYzBibGJlNkZqVTBudVhqZF8ycFNPcDExd3RKeTNyX3Bv?oc=5 |  |
| kifrs | yna.co.kr | '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBlWi1sVUpRM1UyVkI4d0pnT1VOb2JFQ3V4NlE3SnExYU9DelBONXhGcHMtdUNSaklsTGs2d3Fhb3k5VmIxSlNZVFpjbUJYclJGRlhmcVREcHFlMFnSAWBBVV95cUxNNW9pWS1jTjF5WWIxYXFySEh2NlFuaFVfdVE0S2RBVWhFU0gya0RGRE55dlR3WnNXUTJCQThVMlF0UzJtR2Q0QUJPd2o5c2FHQzUwLTFsdFBMMnJuOV85QkI?oc=5 |  |
| kifrs | tfmedia.co.kr | 제9대 회계기준위 상임위원에 김재호 회계기준실장 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBWdFhiU0RQekZiVE9zb1VzYWNYODdpZzVSbmE0U2pkNlc4aHlGS21FUVdpang4bHJ0TXo3d1J1ZU5BNWRqVm1xZXpETlhLLU5GYmNJV3FwaFoxbkJrTXFyZlRYTQ?oc=5 |  |
| kifrs | kbthink.com | 영풍·고려아연 회계감리 직전 자리 뜬 증선위원…배경은 - KB Think | https://news.google.com/rss/articles/CBMickFVX3lxTFBvZk5jYWlwZDU5VWM5MFQxbTFSVFpzbVdBZDRCTUpvWnVLVzF3elhLd2ltZGswRG5DTEtKRHNqcTN2X2NtTUdyRWNoejM2R0Jwd09Za24zdmJuQmpQeWdna0Vxb29vdElIWEx1S3Nsc0ZWQQ?oc=5 |  |
| kifrs | joongang.co.kr | 기준 바꾸니 27조 흑자가 적자로…새 회계기준에 지주사 ‘비상’ - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE4ybk5IZk1jY3dMRTE3a21sWnlBZ0RYcVpPYnduMW56UzJhek1fellTTEdkMmJSelc1LVBIME55clJXYko5Z0lnbkpEakVFbmVkdmdzbHB3?oc=5 |  |
| kifrs | junggi.co.kr | 상장회사 재무제표·내부회계 감사의견 동반 개선 - 중기이코노미 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBrUWtxdS00QlBvQjdDdGxaeUNqS1hwMzVlTUs5eExsVDBNOGlLWDlKUVF5clJIcHJWX2gxSlRVWk5NZ0FLZkZ6UDdHNXYwMF85Qkt0Z2dUWUFvZU5XVTlBX2YzRVVQajN0dWc?oc=5 |  |
| kifrs | newspim.com | 엔비디아 덮친 회계 리스크…메가스피드 거래에 재무제표 재작성 가능성까지 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE82VFhoQmhoWTFQY0tOMVp5X2s3dEN4N3JXQjVCc3Y5azA1ekJwWXloMVJlNmhRd3lJX2Q0RWxLWFkyMElXQ1VDallWNkpHMUEwVDJVU0M1WDFmcEVi?oc=5 |  |
| kifrs | hidomin.com | “좋은 회사는 재무제표부터 다르다” - 경북도민일보 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9hRXJJZDlCZVBjOGMtNGpwLVY3MEdteUpzeUlFSkZJS2FodWNnckhCaXVjRWpqdDNPSnNVU2dUUExPek16TUNCRFcxcWhhZ29ldnRja1VXQVBud3hTNDdLdWNRVVdjbWZMSmc?oc=5 |  |
| kifrs | snmnews.com | [현대제철 IR] 3분기 요약 별도·별도재무제표 - 철강금속신문 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBOWWEyWll4OHFHeG9MWHUyNUdYbksxcnRhZ09jQlFBdE9RUkJnRDk3d0RoWWtQSWhQcGpXU0gyNmJqZF9sUEpORjNDWVhKNkRQZnltamhiVXQzeUFjVDRXZzVvLUlCeEVkZnc?oc=5 |  |
| kifrs | news.bizwatch.co.kr | 상장사 회계감리 20년에 한 번꼴...이찬진 금감원장 "획기적으로 줄일 것" - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE05dWV0Ul9JcGNYOFN2b1drODJqNzNLNnRfMGNXYngzODk3d0I0eS10dTJJWHZ1VEZzZDRqRDRVOXFOM3M4RGFaRnlURGV0c3NwZDFsMnIxZUQ4U0RKMVVTZ2tlUjBBbHZPeFE?oc=5 |  |
| kifrs | hellot.net | [이슈 포커스] 기업 반발에 탄소회계 기준 후퇴 논란…과학계·투자자는 “그린워싱 우려” - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFB4bmx2T2E5RnZBMmpMTGh2aVBrcHhsQWNoRHJlMy1SdjYyLUIxUU1JZ2cwSUtFYlFweUdSaHMyOE5yanVkSGVuOXhOeU1QVDVocXQ2bkhjcFR3cjVIRWQ4?oc=5 |  |
| kifrs | tfmedia.co.kr | etaxkorea - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5Pd25aMWhNbi1hckQwZGdXMWRyNWx6blBCSV96ZG5wcUNLVXlYZlJNRnlRdG5zTTg0X0pELXhUbjJyT1VXcXBPWHRSakQ1TjlFMjF4VWY1OTNuSVA1QTBwUA?oc=5 |  |
| esg | 임팩트온 | KSSB “EU, ISSB 공시 인정하고 필요한 정보만 추가해야”…해외 공시매체 인터뷰서 밝혀 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1QTEJtQU9nQkpqX1BCR24zM1RuQlNhNGJqQXlTUmpCNWJtNVh0VkM0TS1TbFJmYW5GbHpGNWVzbTdSMUVJSElhOFk2LURqX1B2OWNhby1aTHRqWE5oS0FwazFqNWxRb1pVSGc?oc=5 |  |
| esg | 임팩트온 | ISSB, 22일 자연공시 초안 공개…사업장 위치·가치사슬까지 평가 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5ibFRYdXJrMWtJRnhPUW1NTUR6bEZ1OWZ1ZUp4UmZIZ3hYNFUwZW5DUk4yZEhUSk5MVTZNdnQzaC1zajl0TzA5Tm9OTjI2SEdKaVE4WnN5NWFrVzRDYlp6MmtzbW5sU0dCX1E?oc=5 |  |
| esg | 임팩트온 | ISSB, 자연위험 노출 자산 금액·비율 공시 제안…공급망 위치도 반영 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5CaDVvOUluQ2JzNGRGNUxQaWctYVY0eEdyS0ZWTXQ3S3d6RmlZaG1CaWdJTkh6NFVuQktFYWZ5UUdVWnl2eWw1VGJDNjFELU9LTy1Ua2ptRFFabVR3aXNpLWhxQ3lsRFFla3c?oc=5 |  |
| esg | ESG경제 | 지속가능성 공시, '과잉의 함정'에서 벗어날까? | https://www.esgeconomy.com/news/articleView.html?idxno=17715 |  |
| esg | 한국경제 | “우리 기업의 공시 법제화 대응은?”…‘제1기 ESG 공시 클래스’ 성료 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1YLWl5aDBYcXFEd3V5cnc1enhiaWlSVXF6Rlk3TnhlaUVZMEFBWHNGRmthSVhackFNUkpVNElVRVQtMF9SZUw4c3p5ZUxXRnRHOHVLRTY5OXY1dw?oc=5 |  |
| esg | m.ekn.kr | 하나금융지주, ESG 공시에 ‘AI 거버넌스’ 담았다 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBXUjcyVWRxRVlCWEZtdW93bm5mM1lYdmNjVGdIZklpcm4xSHhxR3dDVFdSOVVENzhHazZ5aVBUOHBoY3pxaTBIOGpEamF2akxFbjhlTDE3OElYeG8?oc=5 |  |
| esg | wsobi.com | 금융권, ESG 공시체계 고도화·초전햇빛소득마을 정책자금 지원·외국인 특화 플랫폼 ‘브라보코리아’ 성과 공개 - 여성소비자신문 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE1fSVR0NUZKaEJ3LVlBN1hWaGpyUlUxR19XeWxqQTRXbUlTb3RvSW8zMTNYbzZ6S0RleDB3WUhzN2U1MXlkSTBVekZ0OFhkYU8yU3RxZlFwRldZV3BfQnd3bzI5WDl4YTA?oc=5 |  |
| esg | stnsports.co.kr | 그라운드에서 금융까지... 하나금융, 스포츠 ESG 넘어 지속가능경영 가... | https://www.stnsports.co.kr/news/articleView.html?idxno=327098 |  |
| esg | kfenews.co.kr | 하나금융, ESG 공시체계 고도화 | https://www.kfenews.co.kr/news/articleView.html?idxno=670939 |  |
| esg | e-science.co.kr | 하나금융, AI 거버넌스부터 철도 61km 생태환경 분석까지…ESG 공시 진화 | https://www.e-science.co.kr/news/articleView.html?idxno=143431 |  |
| esg | dt.co.kr | 하나금융, ESG 공시 판 키운다…자연자본·생물다양성까지 공개 | https://www.dt.co.kr/article/12103133?ref=naver |  |
| esg | socialimpactnews.net | BSI, IFRS재단 ISSB 공식 교육 파트너 프로그램 참여 계약 - 소셜임팩트뉴스 | https://news.google.com/rss/articles/CBMic0FVX3lxTFAwRmpqajhuZHNnU2hvRTUwY3Nhb3U4VkUzOFBZWjE3VVdBOC1QVGM3emNzTDZVSVZoSnJRa3ZnRXNkTGVmR01IRVc5WF9yVHJsaFhkU3F6cFdnQjNCRmF1bkNvM050aUlqeFF3YnVsQndPVlXSAXdBVV95cUxPYmJzZlpVUVYwRUJuV0VxT2RZMG1oSXR6bTFVOUdVYXBTeUVpYnhiMWtTRjgzc2ZTSXFjM2k2V1g3WTdRV215RWt1eUxhdThmZC1YUnFsRVJGQkpVTmlMYzBNV1VXaEltQzdxaEU2SE1BeGNMaWRBSQ?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 2026년 지속가능경영보고서로 읽는 ESG 공시 흐름 다섯 가지 | https://www.hellot.net/news/article.html?no=116966 |  |
| esg | ajunews.com | [로펌라운지] 바른 "ESG 공시, 이제 '추적 가능한 데이터'가 경쟁력" | https://www.ajunews.com/view/20261217092323154 |  |
| esg | joseplus.com | 회계기준원, KSSB 공시기준 파일럿 테스트…전문가 TF 논의 착수 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE1RaUpIeDFhcmlxZnNlRzdmaGpSQlVFSmNZVW5SZEE1a3JEQVEtQzc0MGJBWlg4dVRiSF80ZmREakM4NGVqbTJYcFhQNURTVV9DZ0J5T3JBd2TSAVNBVV95cUxQVXlNZWU5R19CVWs4MUZ3S3lnTEhGRGxmTlZCcXcwM1I2RkpwMWhDN2x0TkNkTlhyaGdKZ0FoZmU1T1BxRElhZ1N3M09ZaTJqTDAzYw?oc=5 |  |
| esg | kihoilbo.co.kr | [ESG와 녹색경영] ESG 경영의 지속가능성 공시는 녹색경영의 출발 | https://www.kihoilbo.co.kr/news/articleView.html?idxno=3044191 |  |
| esg | etnews.com | [ESG칼럼] AI 전환과 맞물리는 ESG 공시, 어떻게 대응할 것인가 | https://www.etnews.com/20261211000241 |  |
| icfr | 서울경제 | 우리금융, AI로 내부통제 취약점 찾는다…통합 플랫폼 가동 - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTFBmY0Y1bnhxWG41d09uc21lZHNPTWNJRHFxeW9RdUNhbnFvNlFxVUQ0NDgxVE5JM0pqZHFEdWt1X3F5SEg0U1Jsb2ZjT19rYkg1RmfSAVNBVV95cUxQME9Zay1kVi1JSWRsWmxzc3RfZVY1Zl9aRy1XMkREX19HYzctSFpNN3dtZzJtUkR6WUJaTnNhb01RT3N2RjV5cnNrVDFiVlRQWldKWQ?oc=5 |  |
| icfr | 머니투데이 | 엔비디아 공시 지연과 내부통제의 중요성[MT시평/김범준] | https://www.mt.co.kr/opinion/2026/12/29/2026122309442346754 |  |
| icfr | 이데일리 | 엔비디아, 분기보고서 기한 내 제출 못해…"내부통제에 중대한 취약점" - edaily.co.kr | https://news.google.com/rss/articles/CBMigAFBVV95cUxNbkVMM1NobzNTejFmaEVZZ3pzd1pkWG5UME5MeUptV1lUQXRFRzNaWDhJWWx3YXBrd0hlVWpzdTJ2SXh6WWM4YUYzMnZsN1lXSERwN1B5OWN6UWVyZkNfTlpELWxoc0RWc3RmdUJTYk1kTjFjNGcyRFQxZ2ZRLWhtVA?oc=5 |  |
| icfr | 한국경제 | 엔비디아, 분기보고서 지연 일단락…美 정부, 내부통제 조사 본격화 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBLTWgyOVZTNjZGZmlQTVRVVExZdFlpc3ZSd2N2S08welBmcDFiMzZKdVJwd1pUX2VUVTBvSVVfWFdCSnFBUC1BdHQ1V1BzNTFhalFEbGFhNnQtdw?oc=5 |  |
| icfr | datatooza.com | 애너벡스, SEC 집행국 소환장 받아…"내부통제에 중대한 취약점" - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTFA4bDdDenR3bjVXY0NPV0FnMzUwaDRXbVpSZXp2RENRNDBrekp6dlBRbW5udlpwRmJ6S09HX2pnOUJrQ29yajZ2cUxZN2lMQ3NiQUtHZEhBOHp2NnluMVA0OWM3VzV2T3I5YVF5WFNkWGxucm8?oc=5 |  |
| icfr | etoday.co.kr | S&P, 엔비디아 신용등급 AA-로 강등⋯“내부통제 중대한 취약점” [마켓핫] - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE53dk8tNVVYdnkzcXlJVkVfQV9fU0EyeWE3dzQ0ekZLUE81QUpYV25JZTh5QmVuSmx3cGwzT1ZPY0lfZDRPN05haTNiczRCN3UzLXdnRQ?oc=5 |  |
| icfr | bloomingbit.io | 엔비디아, 내부통제 취약점 공시 후 3.5% 하락…128달러대 - 블루밍비트 | https://news.google.com/rss/articles/CBMiUEFVX3lxTFBwVmxLd044cDdUSnhwYWtTMWpTMVE4MUhmN3d5MGUxSjV3SUlIekZ1aHBzNW5VektCdVlFZDU5dXdyZTk3VHBCVlZtb0RhN3ln?oc=5 |  |
| icfr | insjournal.co.kr | GA 검사 대응, 정도영업이 답이다...③"서류만 갖춰선 부족", 상시 내부통제로 '취약점'부터 잡아야 - 보험저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1wNE1tMXlPTk1hQXNhbzcxdm1CbkFKbHBnNzk3VGRKc3FwX1c0cU1seVVWNmlKMVA0Uzl2dGR0cllJSHZpa2w4a3hpT0Z0TzhKby0yUm9OaUtieC03aGlnU2M1WXp1NmdVdGJzNnNfTQ?oc=5 |  |
| icfr | news1.kr | 최운열 한공회장, 세계에 신외감법 성과 알려…"韓 회계투명성 껑충" - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9ITUEzOUMwcWJBVFF4cWRyT2NmZ2xKeHh1V2o0RVhVVmF6T3RkYUxzMGlCRFVtZ0pqNkdMV1hpUTdRaWpCOXVIc0lQY0Q2NUZCcHRoR3pCdnZNTkVyZFpR?oc=5 |  |
| icfr | enewstoday.co.kr | 신외감법, ‘감사 품질·투자자 보호’ 개선 효과 미비 - 이뉴스투데이 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBETExmZXlycGxuSndvSW5tRENIdmdVeFVya1RSOHZZdmlUb2lsUXVvMFVCWHpoTDJWQXEtNWF1X2htRG1fWHRuRDB3VGFxUjUyaG5La3FhMW1uYTkxZjN1YTAweFVZOHdiZ19FejdxelrSAXRBVV95cUxPOEFoSERVakpVNHBWMFc3d0VycnRMSkxoanFtSFhmUS1BTndKclpYaFlQTzhqQlZTWkkzOHcwUlNKQWhjWXJfWkJJQWxvMnh3ZmxxcTQ0dFpqQjZsc2Z4TmNyeWVXYjdsWi1lbTdhRUNPeDVOUw?oc=5 |  |
| icfr | lawtalk.co.kr | 회사 재무제표를 부풀렸는데 외감법 위반으로 처벌되나요 - 로톡 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE5SNHVGNVhqcF9pRjBSSFEtUzNPWWtJQldRYVAyY1hXZW1xaFB3ZWdKd1JHcXhXQ2YwQWU4cVBnWXNPcHZwYlhmU3NMWk9fd2M?oc=5 |  |
| icfr | yna.co.kr | "주기적 감사인 지정제, 투자자 보호 효과 확인 안돼…개선 필요" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1Qb0dud1VSVjk2Qmo5bHFGQkZ2cEtiYjVuWHRtMmQ0dnJVWV9ZM2lRRDJ0UjBjX2hEazRUbWpwR3VobTd0OUtjcHFuNlpFbDRpUzFWNkdCaGtsTEHSAWBBVV95cUxPenQ4cUI4aXdpYzBkdEZWT1Bra3pua3pHaDJfdTQ4Y0dYQU5BNDhlRFZXSnB5emU1UlVRbmdzOF82SlFlTkRRanVWMTJNbjFNeWtucS1xeXJqZ2EzZGNqMFU?oc=5 |  |

## excluded:non_target_tax_subject (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | tfmedia.co.kr | [펜타곤의 택스노트] 증여세에서 공제된 보증금 채무, 취득세에서 인정... | https://www.tfmedia.co.kr/news/article.html?no=209643 |  |

## excluded:nonprofit (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | CPA뉴스 | 올해 공익법인 감리 주요 지적사례 안내 "재무제표 표시 오류도 점검대상" - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE43a2daYzdBQnc4dk9McmY1WkZhSUMzdThDRW90VGc3MERqREVPSE9LUHkySm1VUnlnSHQ5Z01xcEV1UHhNZ25oX1dHbGQ2MDluVl9JWGxwdGZyR1dFX0JxZFZTSHliZ291?oc=5 |  |

## excluded:org_staffing (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 | https://www.intn.co.kr/news/articleView.html?idxno=3000418 |  |
| kifrs | 한국경제 | 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... | https://www.hankyung.com/article/202611200435r |  |

## excluded:other_industry_tax (6건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | sideview.co.kr | 전기차 1대당 250만원 세액공제, 소위 통과…받는 쪽은 소비자가 아니라 제조사 - 사이드뷰 인터넷신문사 | https://news.google.com/rss/articles/CBMibEFVX3lxTE14cnZMMjNSbHBMYlZRYWVFU3BoT21SRG5TdUt4aUdCY3NTaXVKZjhGelpXamNXYzJsR2xTOXNaZklMUjNXT3hjQ2hrNWNSVi1ienRPUm9JUG12ZmdhRHNKQ214MXNCcHNUY3pRQw?oc=5 |  |
| tax | smedaily.co.kr | 전기차 취득세 감면 2029년까지 3년 연장 | http://www.smedaily.co.kr/news/articleView.html?idxno=368252 |  |
| tax | 조세일보 | 중소기업 게임 제작비 10% 세액공제⋯영상·웹툰 기업 지원도 확대 [2027... | http://www.joseilbo.com/news/news_read.php?uid=582809&class=7&grp= |  |
| tax | electimes.com | 전기차 취득세 감면 내년 90만원으로 축소…하이브리드 혜택 종료 | https://www.electimes.com/news/articleView.html?idxno=376710 |  |
| tax | ebn.co.kr | 전기차 취득세 감면 일몰…오늘 국회 본회의 분수령 | https://www.ebn.co.kr/news/articleView.html?idxno=1735327 |  |
| tax | sidae.com | 전기차 취득세, 내년 최대 50만원 늘어나 | https://www.sidae.com/article/2026122210341650770 |  |

## excluded:public (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | pressian.com | '2026년도 ESG 지속가능경영 평가' 발표…삼성전자 최우수기업 선정 | https://www.pressian.com/pages/articles/2026122909334938878?utm_source=naver&utm_medium=search |  |

## excluded:related_news_attached (3건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 일간NTN | K-IFRS 제1118호 시행 대비 실무 적용지원 자료와 주석공시 사례 안내 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTE5URTJQTFVnb3RjX2dDb2hCbTRVeFJMQVJhMVA1T2RndlJEbFRhenF1bmhDdGhoM2doNGtjRElkS1h3bnBwbTEtbjl0eHZJcVltcHRsR29UUmd5d2lnbnlLVHUtSENEY3lCc2c?oc=5 | → 관련 보도로 붙음: K-IFRS 제1118호 시행에 대비하여 실무 적용지원 자료와 주석공시 사례를 안내합니다. |
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - 이데일리 | https://news.google.com/rss/articles/CBMigAFBVV95cUxQNWxObDM0QWZ5cW5EbS1oVXFjTnVDaUF2SXljLVNvaGw3TDBzekI2X1VibEcydm8wdGZaYkU4aTVGMHhGOER6NEh6YWc2aTBnQ1I1eXVNSXNjYjN1U1FEU0RSSlBGMTRONzh6S01SZzFKRExBak5SLTIzT0xxeG0wcw?oc=5 | → 관련 보도로 붙음: 2026년도 K-IFRS 제,개정 내용 설명회 개최 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE9nRjdudGFRU2U4Ung3OGVXVWFnQ0xuLWFpZjhQVWxVbV9iZWwtNURvem1KX3EzbWttUnRRYVpXZC1sZW5iLXNWdGdwSGZZbjVwODUyRFpiQnZZbkQzRjFDcHNGUQ?oc=5 | → 관련 보도로 붙음: 2027년 K-IFRS 제1118호 시행, 준비상황을 점검하세요 |

## excluded:religious (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | goodnews1.com | "교회 기부금도 꼼꼼히"…올해 연말정산 챙겨야 할 것은? | https://www.goodnews1.com/news/articleView.html?idxno=468081 |  |

## excluded:similar_news_merged (144건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | cstimes.com | 렌터카업계, 장기렌터자동차세·취득세 인상 지방세법 개정안 반대 - 컨슈머타임스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5DRG1UMFp6NWtNUDJjdUhqLW9jSUtaNnJHNmhLbnkzc3ZScGFuQTM3SDhsZENVWll0ckJTZTkxanhFbnhfYm0tczdCMGpPWGdtS3k0S0xTS29zd2RscVNqUXNRMW5tTmk1dWc?oc=5 | → 대표: 충북렌터카조합 "취득세·자동차세 인상 반대…세법 개정안 철회" - 뉴스1 |
| tax | hanaronews.kr | 용인 JTX, 철도용역 부가세 영세율 적용 길 열려…세법개정안 상임위 통과 - 팔당유역신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1TU2N3bm9VNHBqLS01UVJETzJCQTR0S0ZpcGVtQUlyZnFvQ3JwMW9zcll4ZkJiaHpVVWFZazZtT0RBNDNkOXNKMkpWeUxGNFlhZTNQc2NVYjlGVm1NVkhsZ1BJVmFrUmVNNlZF?oc=5 | → 대표: 용인시 건의 철도건설용역에 따른 부가세 세법 개정안, 국회 상임위 통과 - 인천일보 |
| tax | dongbangilbo.co.kr | 용인시 JTX '부가세 영세율' 길 열렸다…세법개정안 국회 상임위 통과 - 동방일보 | https://news.google.com/rss/articles/CBMic0FVX3lxTE53X3JWMzVwa0U2XzZQMkVXLXRoS2hkdG1NemlMNzd4WUNILUp4LVI3a0loOThvM0FnRW95akZ6RDJYMHlOVXdKMUgwZ0hiZTNHYXllT29VSFRYdmU5UFM1VHdVbEh2bWhqYlVtYnZYYVFwSjA?oc=5 | → 대표: 용인시 건의 철도건설용역에 따른 부가세 세법 개정안, 국회 상임위 통과 - 인천일보 |
| tax | journal25.com | 용인 JTX, 부가세 영세율 적용 길 열려…세법개정안 국회 상임위 통과 - 저널25방송 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5tU0lkREc0RGlLWEVzS2U1T2VQd0FxeHdGaVlqVmhlUlhTbjkwb3MzaWY0MTVIMzhUWk9KUXBnNHhTNWtoTkZvRENpMUt0WVFNcnZQNHd2UlhGcGdDSFU1ck0xYkxKUW9TOHptMQ?oc=5 | → 대표: 용인시 건의 철도건설용역에 따른 부가세 세법 개정안, 국회 상임위 통과 - 인천일보 |
| tax | pointe.co.kr | 부산시, 지목변경 취득세 숨은 세원 찾아 400억 세수 효과 | https://www.pointe.co.kr/news/articleView.html?idxno=88951 | → 대표: 부산시, 취득세 과세기법 개발… 400억 원 숨은 세원 발굴 |
| kifrs | newsis.com | 바뀌는 영업손익 공시…금감원, K-IFRS 1118 실무 가이드 안내 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBOdlhDQ1hXMTlRNzJaT2t3c2NzYmlsRFdIQnJPR2J5VmJDZ0pJQzNKUGFOb1BnV0RjeFlBWnlHNnJDQ25OSVNUVm1NWm12TjFrektSa3NEVTJibE1kNFVVbdIBeEFVX3lxTE9ZZ3VscGsyckFId1ZKWk1FUWt3NFcyY09SUjN6SmRjOURhNG0yZzZyU0d4VXpNQk9HdmhpU3Q5elUyNnhTZkcySHlGZzlZZDN5dHpubmdnbm1IV1dPaUYxNGF1eV9EZ2FObVF3Y180ekR6Y1JpUXN1cQ?oc=5 | → 대표: K-IFRS 제1118호 시행 대비 실무 적용지원 자료와 주석공시 사례 안내 - intn.co.kr |
| kifrs | 한국경제 | 화우, 장석일 전 금감원 전문심의위원 영입…회계·감리 대응 강화 [로앤비즈 브리핑] - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBCVW1xY0w0Z3V6ZmNNdl95dVl0cXpURnV6SnlaVkpmMGdoM3VFbEk0VGZjN0NsMTBTdGxTYlRKNl9aZHg5Rmd4d0JQNkRtam51RTJabFE3dUc4Zw?oc=5 | → 대표: 화우, 장석일 전 금융감독원 전문심의위원 영입 - 한국세정신문 |
| kifrs | biz.chosun.com | 내년부터 시행되는 K-IFRS 1118호…금감원, 실무참고자료 마련 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxPTFJNVld3b0FENVlkNFk0dU5qMjE4Unl6bU9rSjdZQkFXZ2lDcDJCWEFvVEU4Vm5ZaUpiMzd5c2lMSHFQOW5xMFdoUVV0bTBYVjhydDNIVnRlOXA5R1Y0VTM3WmVjak5xS0NYUFl6WERRdmRmeUIwcHF5R1lhak9WcFUyOGxEd2k50gGcAUFVX3lxTE1MYkEzVmJ3VXBISkFiNGdxLWtRcWJKRnhMczh0V1h6U19aZGFQU3dHemY0RmtyU1F6T3U3aGhzbUdtU3FZT1BPN3UzVHk4WWptejhaamt2cklmZVgxUU1ub3Q5bmpUM2RiZVFVYV9Lc1V3VXh5NGMtZVVpRWRQX0ptb0o3NTRPRzFqOUttY2lyVjBuaHJmS0lhRzVabA?oc=5 | → 대표: 새 회계기준 K-IFRS 1118호 시행…1분기부터 영업손익 차이 공시 - 머니투데이 |
| kifrs | yna.co.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBBaTBXQXdxd01sd0pMeTgtWjJpTUJYUFdpdmhUVFpYNDl0bGhqd09BWjdoZElDRkZ5NUx0clVQb2xfcUVPRUdMd1Y5bVBOUjByMnUtaVRfYkdJSGvSAWBBVV95cUxNYlFEbU1DRjU5czg3V0Z4U0dwcXU3ZXhYTVR3eGVXajlkLTVPWnNFSWh3cEJjWW90Q1hLekNLS0F0Z0U2Y0VGUW5kOVdCdnJUQy1kTGNlRnc5QThUT2xKbzQ?oc=5 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - 이데일리 |
| kifrs | insnews.co.kr | 금감원, 내년 새 회계기준 시행… 기업 준비상황 점검 당부 - 한국보험신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5PTnlLYzlLQklteE1MaW50MjZwRV9RQkRtZDAyal9rdVpCc1pvNXk0M2tCS2hLOVpFa18tVDFmd0VQTDh6bmVBZGR3dkdIU1VFR0ZrWWFrOFpRRkZ1a0Z1eUxsNG9UOG5ncjZF0gFvQVVfeXFMT3dydTBxd2xRSzI3ekVzdF9GVEdtakV1TURuT0VTOEFSbkloTURQV0UzX0F2NWk2MVFqYVBFaDdZN0M2V2xTOGhwR3N1RTB6QnNWUlhNLU9RNkVEbUpmZk12cXlUb3NXUmJJc2dWcFFn?oc=5 | → 대표: 내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 매일경제 마켓 |
| kifrs | yna.co.kr | 횡령 숨기고 매출 부풀려…증선위, 회계기준 위반 5곳 제재 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1MVW1wcUljVnRESDlvUjI4eFRLWGJ3bFVrUmNpbVd0VVJZa0F5R3hGXzVrX21XYU45VlU3VTRnMl8xNmdxZ3JIdGdMN28yZ20tbWZuQUxUWHN2UkXSAWBBVV95cUxNZlMyTkFGOFF4OWlBcGVYVDRpQll6YnpodThMQ3piSHBDMGU4VHllVmFaallmNmFCdTN5TnotTmhjOFdUeGZQVnhSTXpkczlBRmtEYnl4RDNLdUFNcUNTcHc?oc=5 | → 대표: '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 | https://www.tfmedia.co.kr/news/article.html?no=208000 | → 대표: 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 |
| kifrs | viva100.com | 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 | https://www.viva100.com/article/20261202500859 | → 대표: 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 |
| kifrs | yna.co.kr | 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBtMWMxOHl0eVNxNlgtS3FWQlpfZDJlRTJ1M1FZR3Q3bmlOQlRqVW5ILTNtcWw4TWVwYnFsUEtfbGdQbTdRZDBGYkZmMnlRMktpbjRKLWV6eG9IOWvSAWBBVV95cUxNUUVMZ2g4Z0Q1RHJqX09zSGt6RTkwVUMxa1dPYndMdmp3RGpMc2xheUtDdTRoY2lBRzdYVkNQOWpJckxHLXNHSmdLNVhPUGxyQ1ZqUVBiX3laU25lYUljQUM?oc=5 | → 대표: 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 |
| kifrs | yna.co.kr | 금감원, '매출 부풀리기' 등 회계심사·감리 지적사례 11건 공개 | https://www.yna.co.kr/view/AKR20261202067000002?input=1195m | → 대표: 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 |
| kifrs | etoday.co.kr | 관리종목 지정 피하려 매출 부풀려…금감원, 회계감리 지적사례 11건 공... | https://www.etoday.co.kr/news/view/2655696 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | g-enews.com | “상장 유지하려 매출 뻥튀기”…금감원, 회계심사·감리 지적사례 11건... | https://www.g-enews.com/view.php?ud=20261202151400494923c501012_1 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | news1.kr | 관리종목 피하려 매출 뻥튀기…회계심사·감리 지적사례 공개 | https://www.news1.kr/finance/financial-policy/6373458 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | srtimes.kr | 금감원, 상반기 회계심사·감리 지적사례 11건 공개 | http://www.srtimes.kr/news/articleView.html?idxno=219278 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | dt.co.kr | 관리종목 피하려 매출 부풀리기…상반기 회계·감리 지적 사례 공개 | https://www.dt.co.kr/article/12098433?ref=naver | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | pointe.co.kr | "연결서 손상처리하고 별도선 누락"…금감원, 2026년 상반기 회계감리 ... | https://www.pointe.co.kr/news/articleView.html?idxno=88755 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | view.asiae.co.kr | "매출 부풀리고 재고 수량 조작" 금감원, 회계감리 위반 사례 11건 공개 | https://view.asiae.co.kr/article/2026120209124294393 | → 대표: 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 |
| kifrs | econovill.com | “내년 회계기준, 어떻게 달라지나”…금감원, 내달 K-IFRS 설명회 - ER 이코노믹리뷰 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5yYlRNMEZRampHZjFkSHBMd0dybVlsY0d6SFV6TlFSSmtTTFl2OV9kSWk1NVZsejFmT250RC1hOWNIY2N2dVdodDRVV01RRnlXZHdDNG50QVRwRDd5c0g4UFdDSWNIT2dFQ3J2Zg?oc=5 | → 대표: 금감원, 2027년 새 회계기준 시행 앞두고 설명회 - 전자신문 |
| kifrs | tfmedia.co.kr | 금융위, '회계처리 위반' 해태제과에 9억 과징금·감사인지정 3년 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE1nVW9jUjhaYTVIc1p6ZjFubzYwSEFsUDl4Zkw3dkpKN2hoeHJoUHFBVDFVa3kwZm5XSEpwM0lXcUd3ZjRiZkhVcThYYlNRa0dfOFZCdUFENUpLVGFWclp2UTNvcw?oc=5 | → 대표: 금융위, '회계처리 위반' 해태제과·관계자들에 13억 과징금 - 연합뉴스 |
| kifrs | dailymedi.com | 셀바스헬스케어, 회계기준 위반…외부감사인 2년 - 데일리메디 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE4xaVlFekdIcGhMSndrR09HejgtSUlJY2ZodnRYRFpUTjhZRi11Q0JSbVBnUTA4RHhFNF9BQThOQVh4b0R4VE5qUVliV3hFVmItRUJadHZnLXZfX1N1b01Xd0hfdjF3QWpI?oc=5 | → 대표: '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - 연합뉴스 |
| kifrs | newspim.com | 증선위, 셀바스헬스케어·대우산업개발 회계처리 위반 제재 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE5xVHFZUm5oMzU2dGxzZ1ltTnpaS0pOQl90cm9vRGh1Q0NGTzFRVVhpSVlhWkZMaGlxZ1NENzVSRkZ2Ykt5WEtzYUdmZVZ4TkFCS0Y3OHlXOG9EZWsy?oc=5 | → 대표: '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - 연합뉴스 |
| kifrs | safetimes.co.kr | 금감원 20년 걸리는 상장사 회계감리 주기 '단축' - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBha2RUM2lwVUQ5SnFaQTFFXzdRR3o4YmpPUDlmVVI4SmE1X1g5bHY3RFBFLVFtaUloX2hZak9BWlFmVEdaYXFpNlByLVl6cWNkRm1qQW1FYzJaNGw1Tm5nUUVQNmp0TXQxSWttQ0MtVdIBc0FVX3lxTFBQbDRmNi1JeE9xeGoxSEtpZEN6b1lHUTV2QXlLUldNSDQxYmh2Njc0eXZzb1IzNWZwNzVUdjdpZXFZS3Q1NndQYi1aOVl3d0pFQkhEX1ptQTkyNmpFS1I1VllGTGZaZUdNTHZpSHNPVDRkdjQ?oc=5 | → 대표: 상장사 회계감리 20년에 한 번꼴...이찬진 금감원장 "획기적으로 줄일 것" - 비즈워치 |
| esg | 임팩트온 | GRI, ISSB 병행 공시체계 제안…GRI 적용 기업 75% 재무적 중대성도 공시 | https://www.impacton.net/news/articleView.html?idxno=31020 | → 대표: GRI, ISSB 병행 공시체계 제안…GRI 적용 기업 75% 재무적 중대성도 공시 - 임팩트온 |
| esg | 임팩트온 | ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관... | https://www.impacton.net/news/articleView.html?idxno=31028 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | eroun.net | ESG 공시 의무화법 정무위 1소위 통과… 2028년 자산 10조원 이상부터 단계 적용 - 이로운넷 | https://news.google.com/rss/articles/CBMiZkFVX3lxTFBLUm5yOGk1YVFZVF9VaVFhd2ZIRDlQTTFTa1J3OVJQSk0zNjU2VGRZWjQtaS1UZjFEUDlSQWFOalJjMVJ4ZGt5Z0ZiVTRWSXN1UXNfQU8wTnBQN1lNUFo3RGFXcnpyQQ?oc=5 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | sdgnews.net | ESG 공시 의무화법 국회 첫 문턱 넘어…2028년 자산 10조 원 이상 상장사부터 적용 - SDG뉴스 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE1ldDZpeV96aVV1RGtwTVp1RTNUVnNpZnRrRS1UdTBKMkFVTkFHZUVhdmVURHBHelB5WUhCSkE4dERlSDVXUUJ5TXdRcGlPaXNUT3AtVU9rT1ZUSG0za0twZDNDaVZEdVnSAWtBVV95cUxQT1lpeFFtWVc1TGxvUnJ0Z19xYnFSRkduRDZkOFpvdXdac21DUmVYY2U4NFp4YTJkR2JXZThLWkM0WjRpaGN5RHNNWVI1VWZtVXJkZFNXdldJNVdvVHNnZThmUnJlV3hiMTBpRQ?oc=5 | → 대표: ESG 공시 의무화법 국회 첫 문턱 넘어…인증기관 등록제 도입 - 한경매거진 |
| esg | e-platform.net | 2028년 3월 ESG 공시 의무화, 기업 법적 리스크 대비 서둘러야 - 에너지플랫폼뉴스 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Ocm00YmhPMXp6TkNsbmFYa3R3M3RMdC1LTnRwV1o1N0Z2aDlTWTVJdDVsQ2pxVm40MmFVaXpnWTJNdEdzZHR0a0hxal8zS0Zvb21OS0pvRHFJTVRYcTVacEgtcFZ4bDFzbmEyZdIBcEFVX3lxTFBicjVtcmp6WGVrTDlBejhIeXE0VVdIMF9BSkxUZ1M4Q0pZN0pCZF9vRVdTUGN2X1Y1dFVnY3EzbndXN3pzNkRFcG1SN1lOVkljajZtWnRrSUpKel95WUdoYm1kbFN1SWNFdlZvc0hxV1M?oc=5 | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | hankookilbo.com | 2028년 ESG 공시 의무화… 기업들 탄소 관리·법적 리스크 대비해야 - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE0wLXdUWE9raFJpckwtOEVyTGpQenBUNXZDWW16UzdCTmJXeEZJemZZZmgtSF9mdkd0YWx4VVliNXRWeXg0NXEwYzFJSE5ZbFFlc05XaXl0X040ckdIVGdOSVJpU3d3eVdiX3dfem9B0gFzQVVfeXFMT2gwblVWcWk3dXVRN1lDY2w1Qy0wZFcxd0F6UUxFclhsYkJzTW11eDlxNjZ3TF9xWnNQSlZFeHZFWmptRlQ0bnFvcFhzMnNETG4taEtWVkFaZGVWSEVkMmxhVF81U19pV29uWFZYWExpM3BtZw?oc=5 | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | dailian.co.kr | ESG 공시 의무화 1년 앞…기업들 "탄소 데이터·법적 리스크 지금 대비해... | https://www.dailian.co.kr/news/view/1721438/?sc=Naver | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | g-enews.com | 1년 남은 ESG 공시 의무화…"데이터 체계·법적 리스크 점검 서둘러야" | https://www.g-enews.com/view.php?ud=20261130083639310427fa31d75c_1 | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | worktoday.co.kr | ESG 공시 의무화 1년 앞두고 기업 대응 본격화 … "탄소 데이터·법적 리... | http://www.worktoday.co.kr/news/articleView.html?idxno=92902 | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | newswatch.kr | 하나금융, ESG 공시 고도화…KSSB·TNFD 보고서 발간 - 뉴스워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBUT2szbmdEdE8ydXIxdW9zZFV3ZEtVZVhXMngwTEEyWHM5OU9IOWVmbW1sT0ZYUHhLMGMxb3I1NVlyMVUtT1pUVFpVdEFqTTNfbnYzbUZxSzgyY0FxdzljQWQ4b19ERjRuWFE?oc=5 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | news.bbsi.co.kr | 하나금융, KSSB·TNFD 보고서 발간…ESG 공시체계 고도화 - BBS불교방송 | https://news.google.com/rss/articles/CBMia0FVX3lxTFBvMUh4UWs5TGFsYkNFWUQ0WHM1ajBnRXFUVGxVOWl3WXJ0dGptZUdpS2xkOWdKRWhDZmROQVpTcGRQUGhtY3VNd1JVeHozVjFZbG1FbktlZVVZXzRGWkhYZnZsX2V5aDE0NEY4?oc=5 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | eroun.net | 하나금융, KSSB·TNFD 보고서 발간…ESG 공시체계 고도화 - 이로운넷 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE9RVkZEQTZaWEpocW9SNmpUWFJIR1plelQwV0ZQbk9qMS11RVpQc3MxeVNULVIxeGllRzZuanp6UmdMQkRGTFFwdnI1c0xqOVpvSktHZFN4dHhkTTZBT3BZZm9tU3IzQjQ?oc=5 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | polinews.co.kr | 하나금융, KSSB·TNFD 보고서 발간…AI 거버넌스·자연자본까지 ESG 공시 확대 - 폴리뉴스 Polinews | https://news.google.com/rss/articles/CBMibkFVX3lxTE5FVUZNQy1BNFl4S1dVZGNHbUtGRkpQejZ5N21SdjJCVXFwTlFBRk84YlBhWC1PdVlNUGRJRFVEMjdvbHlOQVN1anhFRVpQTXVzYnRucnVYYjlQQmI4ak1rSjAwY29WRUhlTFdCUnhn?oc=5 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | bizjoongang.co.kr | 하나금융, KSSB·TNFD 보고서 발간… “AI·자연자본까지 ESG 공시 확대” - 비즈중앙 | https://news.google.com/rss/articles/CBMicEFVX3lxTFA1RUNuTnY5WUc2Wm93R0JxNGpXTlBISjVwZ1JIWC03dk10YlRYTnAxSGpfZ0doTWxxMThwNGxiWnR1aHhuV0dWNHUzT0VkTGE0TFV6LVRaMzhPN1NoWURLWEVMOWFVSGwzQ1ZscHhzc2E?oc=5 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | 1conomynews.co.kr | 하나금융, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 - 1코노미뉴스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE9Ma3BkQkROMENxd0c2bkQ1Y1FwUi1rVXpaRTQwZHpEN0pHeUpQcXlzSlAwRDE0Qk10UC1kRFhlX08zUmttOExERDlNZ2VLMklxSUF0OVJqWW1ldUYzeGlzeDZua1l6MkR2QnFXVEVvUjQ?oc=5 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | job-post.co.kr | 하나금융, KSSB·TNFD 보고서 발간…ESG 공시체계 고도화 - 잡포스트 | https://news.google.com/rss/articles/CBMibkFVX3lxTFAxb3lMLTR3WEV0enZjNDFpNEdHSFhTYWctM0V4b29wWWtFTHFzamJFZFU2NzJMWVNXVEl3T3lsSjE5RElWWExnWkNlUWpYa00zQUNzZWdqbi1XN3c1V0R1SFplV1JqRTBDMlFfOFBn0gFyQVVfeXFMUGdfWVhPZnZMVUtDbkRZNUY5RlZlTHY3VVc0cGZOSk92MWRPbFgtX0dTWTFIbW5uQnZuOGhzUm81bWYxLW1XOEQxQVVnN3JsMExyNkF2bEtOSVhYb3RRbmdNaFh6X3RlVFQ4ai1LYU9QZW93?oc=5 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | job-post.co.kr | 하나금융, KSSB·TNFD 보고서 발간…ESG 공시체계 고도화 | https://www.job-post.co.kr/news/articleView.html?idxno=248638 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | polinews.co.kr | 하나금융, KSSB·TNFD 보고서 발간…AI 거버넌스·자연자본까지 ESG 공시... | https://www.polinews.co.kr/news/articleView.html?idxno=751963 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | thereport.co.kr | 하나금융, KSSB·TNFD 보고서 발간···ESG 공시 확대 | https://www.thereport.co.kr/news/articleView.html?idxno=94845 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | newswatch.kr | 하나금융, ESG 공시 고도화…KSSB·TNFD 보고서 발간 | http://www.newswatch.kr/news/articleView.html?idxno=82511 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | 1conomynews.co.kr | 하나금융, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 | https://www.1conomynews.co.kr/news/articleView.html?idxno=52430 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | news.ifm.kr | 하나금융, 'KSSB·TNFD 보고서' 동시 발간…ESG 공시 영역 확대 | https://news.ifm.kr/news/articleView.html?idxno=488702 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | handmk.com | 하나금융, KSSB·TNFD 보고서 발간…ESG 공시 범위 AI·생물다양성 확대 | https://www.handmk.com/news/articleView.html?idxno=46433 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | daily.hankooki.com | 하나금융, KSSB·TNFD 보고서 발간…AI·자연자본 ESG 공시 확대 | https://daily.hankooki.com/news/articleView.html?idxno=1440017 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | dailyenews.co.kr | [금융 레터] 하나금융, KSSB·TNFD 보고서 발간…지속가능성 공시 확대...外 - 데일리e뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9OTGF5a3lXZUpzajV3YVB6TFd6MTlYS0tYcExNVWxnR3lEa19jNXRQYzRDZm9Yc2Y5WDhMdWFWaXlNOVVDSEZxdzN4dDFRVmZiWWNVaExXRHQ5UElyRFlWaUpOcTRWR09CNm5ia2RiTQ?oc=5 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | newspost.kr | 하나금융, KSSB·TNFD 보고서 발간···자연 자본 공시 확대 - 뉴스포스트 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBTa3RxSjdteUd1NFlKQjVfRy0xMUY3bnBsSjJycE9lOFNkc1Q0b2NLN3BXTDRnNzVGcW11ejZHRnAwSXR3VFBvMEUwQkFUcXVQQUFGV0xjLVJJN05XZjhmYlZKMFd5b1Rv?oc=5 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | inthenews.co.kr | 하나금융, KSSB·TNFD 보고서 발간…지속가능성 공시 확대 - 인더뉴스 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBqTUNkNjBpVnpac0s1em0zRE1PYkRCZHJPdkpQZUtIZVYyYnlCZl9VVi00TVl4RkFndnR5Nm96NER0ZFJDWV8tMkxNT2dqRzFpSENmUDFuUFNJejhHOGt3V2U4YjQ?oc=5 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | hg-times.com | 하나금융, 2년 연속 KSSB 보고서 발간..AI·자연자본 공시 확대 | https://www.hg-times.com/news/articleView.html?idxno=308261 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | metroseoul.co.kr | 하나금융, KSSB·TNFD 보고서 발간…AI·생물다양성 공시 확대 | https://www.metroseoul.co.kr/article/20261230500175 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | seoultimes.news | 하나금융, KSSB·TNFD 보고서 발간…자연자본으로 공시 확대 | https://www.seoultimes.news/news/article.html?no=2000104176 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | inthenews.co.kr | 하나금융, KSSB·TNFD 보고서 발간…지속가능성 공시 확대 | https://www.inthenews.co.kr/news/article.html?no=96542 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | hansbiz.co.kr | 하나금융, 지속가능성 공시 확대…KSSB·TNFD 발간 | http://www.hansbiz.co.kr/news/articleView.html?idxno=899596 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | thetracker.co.kr | 하나금융, 지속가능성 공시 AI·자연자본까지 확대…첫 TNFD 보고서 발간 | https://thetracker.co.kr/View.aspx?No=4379536 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | gukjenews.com | 하나금융, KSSB·TNFD 보고서 발간...자연자본 공시 확대 | https://www.gukjenews.com/news/articleView.html?idxno=3796232 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | joongangenews.com | 하나금융,첫 TNFD 별도 보고서 공개...ESG 공시 외연 확대 | https://www.joongangenews.com/news/articleView.html?idxno=574194 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | choicenews.co.kr | 하나금융, KSSB·TNFD 보고서 발간...지속가능성 공시 확대 | http://www.choicenews.co.kr/news/articleView.html?idxno=174428 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | finomy.com | 하나금융, ESG 공시 확대 및 첫 TNFD 보고서 발간 | http://www.finomy.com/news/articleView.html?idxno=271419 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | businesskorea.co.kr | 하나금융, KSSB·TNFD 보고서 발간 | https://www.businesskorea.co.kr/news/articleView.html?idxno=284925 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | globalepic.co.kr | 하나금융, KSSB·TNFD 동시 발간…AI·자연자본까지 공시 확대 | https://www.globalepic.co.kr/view.php?ud=2026123008462283447cc35ccc5c_29 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | lawissue.co.kr | 하나금융, KSSB·TNFD 보고서 발간으로 지속가능성 공시 확대 | https://www.lawissue.co.kr/view.php?ud=2026123009582383669817d053b9_12 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | newspost.kr | 하나금융, KSSB·TNFD 보고서 발간···자연 자본 공시 확대 | https://www.newspost.kr/news/articleView.html?idxno=228947 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | newsprime.co.kr | [카드] 하나금융, KSSB·TNFD 보고서 발간…지속가능성 공시 확대 | http://www.newsprime.co.kr/news/article.html?no=761217 | → 대표: 하나금융, ‘KSSB·TNFD 보고서’ 동시 발간…ESG 공시 영역 확대 - 경인방송 뉴스 |
| esg | newstnt.com | 금융권 최초 KSSB 2년 연속, 첫 TNFD 별도 보고서…하나금융그룹 ESG 공시... | https://www.newstnt.com/news/articleView.html?idxno=736442 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | slist.kr | 원림, 첫 지속가능경영보고서→하나금융그룹, KSSB·TNFD 보고서 발간 | https://www.slist.kr/news/articleView.html?idxno=793627 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | newslock.co.kr | 하나금융그룹, 금융권 첫 KSSB·TNFD 보고서 공개...ESG 공시 확대 | http://www.newslock.co.kr/news/articleView.html?idxno=143699 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | newscammp.co.kr | 하나금융, KSSB 보고서 2년 연속 발간…ESG 공시체계 고도화 | https://www.newscammp.co.kr/news/articleView.html?idxno=7533 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | 100ssd.co.kr | 하나금융그룹, ‘KSSB·TNFD 보고서’ 발간…공시 의무화 대응-재무 연계성 강화 - 백세시대 | https://news.google.com/rss/articles/CBMia0FVX3lxTFA3NXdWN0JnOEpaOGhsTlo0VkxNUF84MHloOGd1M3ZEc1lsWjVXVmFqLXl5aVExOVRNZHRGcG5STUVIcVY5Uk45dzNRTG8xOVNWNzB0bnIwZ3FnT2VsR19Fa2trN2JzT08xdUVB?oc=5 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | 100ssd.co.kr | 하나금융그룹, 'KSSB·TNFD 보고서' 발간…공시 의무화 대응-재무 연계성... | https://www.100ssd.co.kr/news/articleView.html?idxno=215762 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | denews.co.kr | 하나금융그룹, ‘2025 지속가능성 관련 KSSB 보고서’와 ‘2025 TNFD 보고서’ 발간 - 디지털경제뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBTbll6OEZybS1Ld2xyWDlkWnNXcmQ3ekhrUW93Ry1kWGZzbmJYbEVOYXZoUjhDUzJnZDFYck84Zi1QbVotVXZ5Q18tNDgyNS0zanhzd1ljLU9DSkJjdDMwWFVnbXVKMkpuN1E?oc=5 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | news1.kr | 하나금융, KSSB 보고서 2년 연속 발간…AI 거버넌스 신규 공시 - 뉴스1 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE1OOG9jbE1oUTYwN3RGSDB1am9oZmp6RWt2cW12blR6Q0JmQlR5VURDdmw2Q0VlMzJaSWlGUTJrZ0JCT3lsSW5kMnczdEhvaFhfTGZaT0ZBT2VvM3pHVk5nVVdR?oc=5 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | thebigdata.co.kr | 하나금융그룹, KSSB·TNFD 보고서 발간...11월 '공시' 관심도 54.9% 상승 | https://www.thebigdata.co.kr/view.php?ud=202612301322522623d0a8833aad_23 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | siminilbo.co.kr | 하나금융그룹, KSSB·TNFD 보고서 발간 | https://siminilbo.co.kr/news/newsview.php?ncode=1160292466001563 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | cbci.co.kr | 하나금융그룹, KSSB·TNFD 보고서 발간…AI 거버넌스·자연자본까지 공시... | https://www.cbci.co.kr/news/articleView.html?idxno=640126 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | techholic.co.kr | 하나금융, KSSB 보고서 2년 연속 발간-AI 거버넌스 신규 공시 | http://www.techholic.co.kr/news/articleView.html?idxno=224246 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | cnbnews.com | 하나금융그룹, KSSB·TNFD 보고서 발간···지속가능성 공시 강화 | https://www.cnbnews.com/news/articleView.html?idxno=1030821 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | catchnews.kr | "ESG공시 AI·생물다양성으로 확대" 하나금융, 첫 TNFD 보고서 발간 | https://www.catchnews.kr/news/articleView.html?idxno=132231 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | nbntv.kr | 하나금융그룹, 2년 연속 KSSB 보고서·첫 TNFD 보고서 동시 발간…ESG 공... | https://www.nbntv.kr/news/articleView.html?idxno=341382 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | srtimes.kr | 하나금융, KSSB 보고서 2년 연속 발간…첫 TNFD 보고서 공개 | http://www.srtimes.kr/news/articleView.html?idxno=221633 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | delighti.co.kr | 하나금융그룹, KSSB·TNFD 보고서 발간... 지속가능성 공시 확대 | https://www.delighti.co.kr/news/articleView.html?idxno=127593 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | news1.kr | 하나금융, KSSB 보고서 2년 연속 발간…AI 거버넌스 신규 공시 | https://www.news1.kr/finance/general-finance/6402805 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | moneystorm.kr | 하나금융, KSSB 보고서 2년 연속 발간…TNFD 보고서 첫 공개 | https://www.moneystorm.kr/news/articleView.html?idxno=10198 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | newsworker.co.kr | [뉴스워커_하나금융그룹] KSSB·TNFD 보고서 발간…AI·자연자본 공시 확... | https://www.newsworker.co.kr/news/articleView.html?idxno=522413 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | gokorea.kr | 하나금융그룹, KSSB·TNFD 보고서 발간…지속가능성 공시 확대 | https://www.gokorea.kr/news/articleView.html?idxno=890928 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | newsbrite.net | 하나금융, KSSB 보고서 2년 연속 발간 | http://www.newsbrite.net/news/articleView.html?idxno=202382 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | it-b.co.kr | 하나금융, KSSB·TNFD 보고서 발간…지속가능 금융 강화 | https://www.it-b.co.kr/news/articleView.html?idxno=91321 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | newsroad.co.kr | "AI 거버넌스까지 공시"…하나금융, KSSB·TNFD 보고서로 ESG 선도 선언 | http://www.newsroad.co.kr/news/articleView.html?idxno=70473 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | newsmap.co.kr | 하나금융그룹, KSSB 보고서 2년 연속 발간…첫 TNFD 보고서도 내놔 | https://www.newsmap.co.kr/news/articleView.html?idxno=7488 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | thefairnews.co.kr | 기후 넘어 'AI 거버넌스·자연자본'까지 넓혔다…하나금융, KSSB·TNFD 보고... | https://www.thefairnews.co.kr/news/articleView.html?idxno=99301 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | public25.com | 하나금융, 금융권 최초 KSSB 보고서 2년 연속 발간…AI·자연자본 공시 ... | https://www.public25.com/news/articleView.html?idxno=61288 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | pointe.co.kr | 기후 넘어 생태계·AI로…하나금융, 첫 TNFD·2년째 KSSB 보고서 발간 | https://www.pointe.co.kr/news/articleView.html?idxno=89934 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | newsclaim.co.kr | 하나금융 KSSB·TNFD 보고서 발간… AI·자연자본 공시 확대 | https://www.newsclaim.co.kr/news/articleView.html?idxno=3089118 | → 대표: 하나금융그룹, KSSB·TNFD 보고서 발간…ESG 공시체계 강화 |
| esg | sports.hankooki.com | 하나금융, 지속가능성 공시 의무화 대비…보고서 2종 발간 | https://sports.hankooki.com/news/articleView.html?idxno=6946118 | → 대표: 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 |
| esg | ftoday.co.kr | 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위... | http://www.ftoday.co.kr/news/articleView.html?idxno=373147 | → 대표: 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 |
| esg | insnews.co.kr | 하나금융, 지속가능성 공시 확대… AI·자연자본 리스크 관리 강화 - 한국보험신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTFA0dXdXd1QxTVRwN1R2VFBfQ1dhMkhuYUQ0WXVOcG1NWktDVUg0SFhEN3huM2JHTDNnMC1ST3Y1TlBjVjVMVWpKbS01bjRIZFY5YWJkck9IOEpFbGk1aDlzWmtkNHgwTWRHVW5R0gFvQVVfeXFMTkpFby16Q1RLNkhJcGJscnU1RXplWDlBdHRrRGlOQ05kYVB0d2ZXVU5fUFIxM2JJcFBGV0N1VndHRmJKRHF3cFFRaVpuWEdhX0FpYzFCYjhRWjFZQnhGVzl1SUVyNmhFamtRRDBvMm13?oc=5 | → 대표: 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 |
| esg | koreareport.co.kr | 하나금융, 지속가능성 공시 확대…AI·자연자본 반영 | https://www.koreareport.co.kr/news/articleView.html?idxno=56576 | → 대표: 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 |
| esg | insnews.co.kr | 하나금융, 지속가능성 공시 확대… AI·자연자본 리스크 관리 강화 | https://www.insnews.co.kr/news/articleView.html?idxno=94758 | → 대표: 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 |
| esg | smarttimes.co.kr | 하나금융, 지속가능성 공시 확대…AI 거버넌스·자연자본 리스크 관리 ... | http://www.smarttimes.co.kr/news/articleView.html?idxno=51828 | → 대표: 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 |
| esg | thepowernews.co.kr | 하나금융, 지속가능성 공시 확대…AI 거버넌스·자연자본 위험까지 분석 | https://www.thepowernews.co.kr/view.php?ud=202612301000219694de3f0aa1be_7 | → 대표: 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 |
| esg | asiaa.co.kr | 하나금융, 지속가능성 공시 확대...AI·생물다양성까지 관리 | https://www.asiaa.co.kr/news/articleView.html?idxno=278205 | → 대표: 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 |
| esg | kdfnews.com | 하나금융, 지속가능성 공시 확대…AI 거버넌스∙자연자본 리스크 반영 | http://www.kdfnews.com/news/articleView.html?idxno=192911 | → 대표: 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 |
| esg | worktoday.co.kr | 하나금융, 지속가능성 공시 강화…AI·자연자본까지 ESG 관리 확대 | http://www.worktoday.co.kr/news/articleView.html?idxno=94604 | → 대표: 하나금융, 지속가능성 공시 의무화 대비…AI·자연자본으로 보고서 범위 확대 - 파이낸셜투데이 |
| esg | ekn.kr | 하나금융지주, ESG 공시에 ‘AI 거버넌스’ 담았다 | https://www.ekn.kr/web/view.php?key=20261230028119582 | → 대표: 하나금융지주, ESG 공시에 ‘AI 거버넌스’ 담았다 - 에너지경제신문 |
| esg | koreaittimes.com | 하나금융, ESG 공시 범위 넓힌다… 기후 넘어 AI·생물다양성까지 관리 - Korea IT Times | https://news.google.com/rss/articles/CBMicEFVX3lxTFByUHlHYW1tUllsTVhVRzNBN2E5WE1ScU1EZVNUUFR6d3dpZXlwdWk3ZzZiQ3hqRFZyRzNaZ2NLSHB4R3pidTR4dEZ4bDVHbnBGbl9jSk9HWlBtUWQ4TmdoblMyWVQ1N1dnblpQeXY1OEE?oc=5 | → 대표: 하나금융, ESG 공시 영역 넓힌다…AI 거버넌스·생물다양성까지 확대 |
| esg | ezyeconomy.com | 하나금융, AI 거버넌스부터 생물다양성까지…ESG 공시 영역 넓힌다 - 이지경제 | https://news.google.com/rss/articles/CBMibkFVX3lxTE40ODNpVk81SEtFUkpxQVlPTWhNanNFdVVRUG1PZGpjR1hOY1pWQUN3Qi1QZy1GNjltdWpqN2E1b0ROWndKWmdaVEI3N2o0YzA0Y2ZIdm1FUXVhWXdnVXc3RHpqZzJldEpIQXVoaERR?oc=5 | → 대표: 하나금융, ESG 공시 영역 넓힌다…AI 거버넌스·생물다양성까지 확대 |
| esg | ezyeconomy.com | 하나금융, AI 거버넌스부터 생물다양성까지…ESG 공시 영역 넓힌다 | https://www.ezyeconomy.com/news/articleView.html?idxno=243365 | → 대표: 하나금융, ESG 공시 영역 넓힌다…AI 거버넌스·생물다양성까지 확대 |
| esg | koreaittimes.com | 하나금융, ESG 공시 범위 넓힌다… 기후 넘어 AI·생물다양성까지 관리 | https://www.koreaittimes.com/news/articleView.html?idxno=160649 | → 대표: 하나금융, ESG 공시 영역 넓힌다…AI 거버넌스·생물다양성까지 확대 |
| esg | wsobi.com | 금융권, ESG 공시체계 고도화·초전햇빛소득마을 정책자금 지원·외국인... | https://www.wsobi.com/news/articleView.html?idxno=400989 | → 대표: 금융권, ESG 공시체계 고도화·초전햇빛소득마을 정책자금 지원·외국인 특화 플랫폼 ‘브라보코리아’ 성과 공개 - 여성소비자신문 |
| esg | womentimes.co.kr | 하나금융, ESG 공시 확대...AI 거버넌스·자연자본까지 | https://www.womentimes.co.kr/news/articleView.html?idxno=109245 | → 대표: 하나금융, 기후변화 넘어 AI·자연자본까지…ESG 공시 확대 - 뉴시스 |
| esg | newsis.com | 하나금융, 기후변화 넘어 AI·자연자본까지…ESG 공시 확대 | https://www.newsis.com/view/NISX20261230_0003929103 | → 대표: 하나금융, 기후변화 넘어 AI·자연자본까지…ESG 공시 확대 - 뉴시스 |
| esg | queen.co.kr | 하나금융, ESG 공시체계 고도화…기후변화 넘어 AI·생물다양성까지 확... | http://www.queen.co.kr/news/articleView.html?idxno=468739 | → 대표: 하나금융, 기후변화 넘어 AI·자연자본까지…ESG 공시 확대 - 뉴시스 |
| esg | ddaily.co.kr | 하나금융, ESG 공시 확대…AI 위험관리·생물다양성까지 공개 | https://www.ddaily.co.kr/page/view/2026123009075288908 | → 대표: 하나금융, 기후변화 넘어 AI·자연자본까지…ESG 공시 확대 - 뉴시스 |
| esg | kpenews.com | 하나금융, ESG 공시 영역 확대..AI·자연자본까지 관리 | https://kpenews.com/View.aspx?No=4379435 | → 대표: 하나금융, 기후변화 넘어 AI·자연자본까지…ESG 공시 확대 - 뉴시스 |
| esg | seoultopnews.kr | 공무원연금공단, 공공기관 ESG 가이드라인 반영 지속가능경영보고서 발간 - 톱뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE8wc1JRbGZFU2o3QldPQ0kzVWcwUWNGWFhJMGszbFdUbE5wY0FhbG9ORzFUZlRwaExXN09Pc3IzLUtFWENmWF8ySUNpUE9BZE1DRVhVUUdINDFXVUU2Q3h2VkNzWldueVJobEtSaDZ3cw?oc=5 | → 대표: 공무원연금공단, ‘공공기관 ESG 가이드라인’ 지속가능경영보고서 발간 - 주간한국 |
| esg | nbnnews.co.kr | 공무원연금공단, 공공기관 ESG 가이드라인 반영 지속가능경영보고서 발간 - 내외뉴스통신 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5teVVST3NMTmZ5ZzZoVC1RdldxYzNuRVNMY0VUTG1WYWI4ellsWk5jdzh1MG5fTHp5TVd0N3VQeDRtUThsVE5ja0xIUS0zNlpvYlQ3c0NvMjdLSXB4OW9JaUx1MWNYZnBERW1ERNIBcEFVX3lxTE1oUl92R192LWZnamxrdGJxRDBvTm1YaF8tMFE2ZDJ1N3FiQlRpX0JBdUFDSW0wUy1DQVQ5MUh6dDJHM1pzUTNITHBOSm5qdk5sVTJISnFlMFQ4TG4ybEdtMERrdFI2cnQxMWRycjNNeHU?oc=5 | → 대표: 공무원연금공단, ‘공공기관 ESG 가이드라인’ 지속가능경영보고서 발간 - 주간한국 |
| esg | 4th.kr | ESG 공시 의무화 임박…제약바이오, 데이터 검증체계 구축 경쟁 | http://www.4th.kr/news/articleView.html?idxno=2124220 | → 대표: ESG 공시 의무화 임박…제약바이오, 데이터 검증체계 구축 경쟁 - 포쓰저널 |
| esg | lawtimes.co.kr | ESG 공시 및 제3자 인증 의무화 법안: 국회 정무위원회 소위 통과와 기업의 대응 과제 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1lUVI1Z0w4VUItZllCVVhBVjd4bUdxOHZhRUZpX2hKdFRSZWpMS0djS1J5SGpzRUNNaUV6bTAzWUFMa1RuUi1lb2NXbjl1WEptX3I1QUJ6azg2WW5fUzVSd0pjNERsNEpCaGFuVkxB0gFyQVVfeXFMTVZqcV9fNU93NTgxQVNpckY1T0hwMUFsY19aR3NiQnA4MUFmT1l6V2xkbUcxQm1DUF9QQXhNZW1iNUpmbFhTLWx3eXlheWNXenpyOWpEY3czdW5rQ3pYOWVYQ3NZOWxWdFZuejFVZ0NFMy1B?oc=5 | → 대표: ESG 공시 의무화 국회 첫 관문 통과…과도한 기업 부담 낮춘다 - 전기신문 |
| esg | biz.newdaily.co.kr | 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 | https://news.google.com/rss/articles/CBMie0FVX3lxTE5PLS1zb3pHZ1JPaUpPNDNFSGxhQ0d4eEpGWTdRcGU5bXV0TmcwY3BPZERIVllZYlJacThwd3lwNTV0SVZkOVFyNFZfUjJTT1NRTDJ6NzRzVGcwSWpua2k5dzktSGNFSUd3LWowRTlGbmdsMkFnNFd3U3VuSdIBgAFBVV95cUxNYng5RFd4YjFudHZQNlVYYUVFZkRucGNXVzBhRDJOOW5ZbHR4ejR2SmI2M0ZtUzRocW9nZVpoeDIxM294OUJ6ZW9Sd3YybG1jR1c0dmx1M2Nkc0JjR2tzNmJOTDcyZE1xdGtrUFh1dTNOYVhodjNja3NlV1luRnJfaA?oc=5 | → 대표: ESG 공시 의무화 1년 앞으로…경제계 "면책 장치 보완해야" - 매일일보 |
| esg | energydaily.co.kr | [초점] 환경정보 공개가 '기업 경쟁력'…ESG 공시·EU 공급망 규제 대응... | https://www.energydaily.co.kr/news/articleView.html?idxno=205428 | → 대표: ESG 공시 의무화·탄소 규제 대응…대·중소기업 공급망 상생 해법 모색 - 매일일보 |
| esg | lexology.com | ESG 공시 의무의 확대와 기업의 법률 리스크 - Lexology | https://news.google.com/rss/articles/CBMiiwFBVV95cUxPRWpoejZjOU1RWEJCVlV4TTdwalBGWE56bDFFdnAtMEVpdWZYRHdBMUcwcWZfS00tQ2ladFY5MjY0SWhKNURNb3VpM2Y5Z2owZlAxMzYtWU12WDd5S1FZOF95dVY3M1NZSF94blpZQ05VRVlkWjVOSUx6NktkaW1YS3RyWG1CTlNFTHVR?oc=5 | → 대표: ESG 공시 의무의 확대와 기업의 법률 리스크 - 법률신문 |
| icfr | 파이낸셜뉴스 | 우리금융, AI로 내부통제 취약점 찾는다 - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE0yQ0NJNG5JeXRCeE03dTY1aU1taFVEV3BINzZJY29uOGpkcEVuR1NvUW5fcnVBSzl2R3VQRWtxaWYyUzRmdHNPOFEwSWgxMUpSWFdNaU5CdmFkUQ?oc=5 | → 대표: 우리금융, AI로 내부통제 취약점 찾는다…통합 플랫폼 가동 - 서울경제 |
| icfr | insnews.co.kr | 우리금융, AI로 내부통제 취약점 찾는다… 통합관리 플랫폼 가동 - 한국보험신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTFAyRG9EbW42RjBlcHVQRGZvVHRtMjZESzBheVprcEh0bENKbmlqa0RNTnlybmlPM3l1UjM2cmxSeU1JMHVkd2NtOFRNc3A0UWpmLUpKN1JfQmJmamE5MzZyZU0yYm5IQkNQSW5z0gFvQVVfeXFMTXFjenJKRC10ZmlLUHhsM1ZYU3ZtVkxyT1NERTBYQVcwOEI2VE5vcnA0b1gxdnhfcWY1cmFoRnkyaHB0WmhuQms4dlZXRDl5ZHVEb2tMdWRDZVRvdEFrc0FBSFpKVEQ4c1ZtbU91cFo0?oc=5 | → 대표: 우리금융, AI로 내부통제 취약점 찾는다…통합 플랫폼 가동 - 서울경제 |
| icfr | ftoday.co.kr | 우리금융, AI로 계열사 잠재 위험 취약점 찾는다…내부통제 플랫폼 가동 - 파이낸셜투데이 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5fQ3RUZ3M0UklONzNrTUt1RE9hV2otSDNoWUlCc3ZYdUJrbmRPZGw1MWRxSXpDRUF3ckFlc1ZZZzJ0R2VzWllkZE5HVTB0VkZ1Znd4ejNUakdEN3BwQmd2NkJWc2xzMWU5eXfSAW5BVV95cUxPamlFcWZRMlB1allEcjdmTGNBQ0YxVWxkZUhBXzJaWDQxUVlyRnlaWVJiRGZ2NjNubW1FZ1A5MG5LT1oyYmJCTXR3OTBDRUxnanlvQndoX3FlTHhyUlh2RlJTaXdaLXNjNmJBYkFrUQ?oc=5 | → 대표: 우리금융, AI로 내부통제 취약점 찾는다…통합 플랫폼 가동 - 서울경제 |
| icfr | businessplus.kr | 우리금융, 금융권 제재 사례 AI로 분석…계열사 내부통제 취약점 찾는다 - 비즈니스플러스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5waWVBcUJ5NXhsXzd2TUxoLXRwWlUzc1ZDdlV2LTBkejFaSDhCVGRHYU45Z1ItM1dmS0tjVmZReGU2VXFYeVQ1bXA2QVhOSEVPMExIMUxJTWg0cUxYSHJFXzdldFJBUGNJRkp4cVU3dw?oc=5 | → 대표: 우리금융, AI로 내부통제 취약점 찾는다…통합 플랫폼 가동 - 서울경제 |
| icfr | asiae.co.kr | 우리금융, AI로 금융권 제재 사례 분석…내부통제 취약점 찾는다 - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE9NcmF6QmhGb2JyM1VBU3dqTWdrdzlwVm5HV2tablFheDVfS0tMdEZQM19hUzdRRVhLWEMxZzZFNFMyR2ZiZFNFYWhIMGd4Ump1aE5ramV5UGhxejNNTThjTA?oc=5 | → 대표: 우리금융, AI로 내부통제 취약점 찾는다…통합 플랫폼 가동 - 서울경제 |
| icfr | contents.premium.naver.com | 엔비디아 10-Q 제출 연기, '중대한 내부통제 취약점' 공시… 저는 12월 9일 마감까지 새로 사지 않습니다 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMilAFBVV95cUxOME1laWQzZWc0QlRKMm1yTzItOEdNQWNtaFB1X3ExblEzUDh0eDlXWkNBM21sM2IyMnZMdElocjI0Y1FTcDg4VUJHOXBMTzFyX2haUDFGZVp3UGRadFFSNTR1LUFESTFuajhVa0FGQ254VDNBVklRbGFfTGVLWGNrUVVnc3QyWkVrOWFSREIzVWdJT0hq?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | ceoeconomy.com | 엔비디아, 젠슨 황 조사 속 10-Q 제출 연기…내부통제 취약점 공개 - CEO Economy | https://news.google.com/rss/articles/CBMitAFBVV95cUxPWDJzajE5bk5KSzRaR3V1aWZCNEdTWnFIME16ZTVJU1JHazRpTzRORXc3THRXU1U4eUJ4M1paNUpkZ0FVRy1uaEl6a2tHLThDNVFpbnd3YnlBTzA2dDdYVFF5WFNuMDYxVUhZV3R5eUNlanhieTQzNV9fXzVvaUJMR3EwaV9MNG1hdFBhc2Ruc2p5N082c2xkbE5DVXN6TlZyMVJ5N3VtYnZzNWNZNlQyR2RTeWI?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | newscenterkorea.com | 엔비디아, SEC에 "내부통제 중대한 취약점" 공시… 황 CEO 조사 속 분기보고서 제출 늦춘다 - https://www.newscenterkorea.com/ | https://news.google.com/rss/articles/CBMickFVX3lxTFBtQ05XbmxvWHZiYnliOHZQYlRrZzJPaHU3dmFsS2xfZnBGbjNzMWM4RVJPd2lFcDZXOXVZSGdVZVBXYmx0Z0pTRzVtbUpQUDVjLTRIRW9SZGNhRWZhcVgxN09NYVlubDFpSmhObjg0UzNKQQ?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | unite.ai | NVIDIA, 재무 보고 내부통제 취약점으로 10-Q 제출 연기 - Unite.AI | https://news.google.com/rss/articles/CBMikAFBVV95cUxQQWpRekRudzhuTUtxYjBOTHpQaXZrckxBX3V3RXVnMkN6QzVZVkVodkdhMmsxdGxOdnpuSWdHR1dYOGQtakFjZXJJWEtlYlUzcTNCaDN6T1ByOGJNX2l2S3ZxUjFPcXloT3pFdk9CNWJxM0poVmdzaHE0VEFOZm5ZNy1WaGhmTTNVWm9BQlNiQ1k?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | bqe.kr | 엔비디아 분기보고서 지연…내부통제 취약점 - bqe.kr | https://news.google.com/rss/articles/CBMiPEFVX3lxTE1mTGVaSkpOOW12YlpoMnJ2OGpFQjVMNlE4Y053X1VEWlpfWVdsWk9FS3JkNWNZNU8xWVZCXw?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | slist.kr | 엔비디아, 분기보고서 제출 지연…재무 내부통제 '중대 취약점' 발견 - 싱글리스트 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE52NXNERnF3WGVnT0h4SVJ6VUhzMEUydFpwb2VLN3ZQRjdyTjFKeWVQUHVEYkdxeXNuSGUzWlBWMU54cUt2RjVrX2toOEJUWG51M01TZF9MOFVxT3dYSTJzd1F2czVkUQ?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | tokenpost.kr | 엔비디아, 분기 보고서 지연…내부통제 취약점 공개 - 토큰포스트 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9RRUJTd052cTRrcExpZU1BMTRLeFpxYVdZQl9aTU85Y1VlOVo4bzJBbHpCTm4wT05kdkVnSEZLblJ4b1RJX2V6U3NaZUpJYmtfVTlfY19aNE_SAV5BVV95cUxQbWtva2t6cDJwQnlFbjR0WVdid3JjbFhESm95cWpXbDZoUWRZTkxpeXVfRWl3dEVNWVN6UFFEMDBzcXhzcWw0SnNZMjl6X3dfcmJRTEpSRERJSkhGWTBR?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | news.hada.io | Nvidia, 내부통제의 중대한 취약점으로 분기 보고서 제출 지연 - GeekNews | https://news.google.com/rss/articles/CBMiS0FVX3lxTE1veGF4VXdXNVBtUmVlRlRjTERxMmEzNW1xWlVLb0tHZGFVOTljOURpLW5ZMWg3bXQ5Y2ZoRVlFOFhNWjBEQ0E1MmtHaw?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | mydailybyte.com | 엔비디아, 내부통제 취약점 공시와 핵심 인재 상실 위험에 3.5% 하락 - 데일리바이트 | https://news.google.com/rss/articles/CBMihgFBVV95cUxOcnZncldfai05S0RsOS00eEV0Zzg0NWVPSGVYQnppWThwLUdUai1vUmNZMmVnMkVJNmx6U2tmNEtwLU5wTXJFMXE0eVZybjhpUE9zTlVjM1Qtd092djRkM1kxWk5aMDBiQlpCQ0JjeGUzR25TTTVHRUxiRXhXd1hsalViNWJsZw?oc=5 | → 대표: 엔비디아, 내부통제 취약점 공시 후 3.5% 하락…128달러대 - 블루밍비트 |
| icfr | blockmedia.co.kr | “젠슨 황 논란에 흔들리는 엔비디아”…美 당국 조사에 내부통제 취약점까지 - 블록미디어 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5tQWZ6YUpYYWlOVzRfUG04Z0xMRkRXdXpjOHVRZHhsZmVqbHdlRU1ISnQ0VkpZaENKTkFfTXd6TkNCM0NqdFJBajM4WWpzQmUwcTZkT3hRRFU?oc=5 | → 대표: 엔비디아, 재작성 absence로 우려 완화…내부통제 취약점은 공시 - 데일리바이트 |
| icfr | tokenpost.kr | 엔비디아, 내부통제 취약점 공시…10-Q 제출 연기 - 토큰포스트 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE02cFJ2QjMtV3dCZWJfVXF0S2NoNGhKZm1BUXZmLWNjem5jOUlNWk16eEV0ZDdCY09ZYk9TRjFZQVU4QWs5NW9nZzJfaTNMR0NXUm9uRE130gFbQVVfeXFMTTZKeVZoV1JLcDlhSklFY3ptVVV6bzJ4ZjUxWmNYcHdqaXlvT01NS3p3ZFNvc0puN0VRWFNfZEFCRGZhdGxzX0Ywa2lfX2ZWRWZxeFpuQkt4V19SZw?oc=5 | → 대표: 엔비디아, 재작성 absence로 우려 완화…내부통제 취약점은 공시 - 데일리바이트 |
| icfr | news.einfomax.co.kr | 엔비디아, 지연된 분기 보고서 제출…내부통제 미비 인정(상보) - 연합인포맥스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1RQU1FUTh3ZDEtZERyZzFOWGJseERVTk43VEZibUZaV3pPTnVZTUlBOFFhY2tLaEthNURkZWp2M25PaWFrTmhRUHI2UHUyaWdCN05feXM0UkZMdjdrUXFxREtQLVhwLVJhSkViVzZLdmE?oc=5 | → 대표: 엔비디아, 재작성 absence로 우려 완화…내부통제 취약점은 공시 - 데일리바이트 |
| icfr | mstoday.co.kr | 엔비디아 내부통제 논란…황 CEO 연봉 1달러? - 엠에스투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTE8yNmJCNXN0REZVMzdVdjNVanVvcnlaVzRJWmRyVUdCSXpxSy1JWlBqRU13cGVyNnQtcTFJWkxIdGJLVGhlaTI3ZGxlVTJWMUZ0WTA0UDBYNndLZ2lHTEotYzNkN1YwSVdpS2I4WdIBcEFVX3lxTFB1cVN1OU9SSVhacWlXRUkwb2N4MDlVM01POXhRdUpaSjZrazhBNkpnZVhyU3loclJfclNqa0VlbTk4ZWZwb0c3bkh0OXF3Q2dEVmRUOV9BeVdPc2hET0VBWmNSNVpwZ1JCbGxEamVEZ1Q?oc=5 | → 대표: 엔비디아, 재작성 absence로 우려 완화…내부통제 취약점은 공시 - 데일리바이트 |

## excluded:smb_only (3건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 일간NTN | 오세희 의원, 소상공인 부가세 부담 낮춘다… | https://www.intn.co.kr/news/articleView.html?idxno=3001278 |  |
| tax | asiatime.co.kr | 소상공인 부가세 간이과세 기준 '2억원' 상향 추진 | https://www.asiatime.co.kr/article/20261228500423 |  |
| tax | imaeil.com | 부동산 중개수수료 요율표는 상한…부가세 10%, 간이과세 중개업소는 4... | https://www.imaeil.com/page/view/2026101018554473359 |  |

## excluded:standard_setter_governance (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 한국회계기준원 | 2026년 제9회 지속가능성기준위원회(IFRS 재단 정관 개정 공개초안에 대한 검토의견) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1133 |  |

## collect:event_announcement (28건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 2026년 제12회 회계기준위원회(2026년 제11회 회계기준위원회 회의록 등) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1135 |  |
|  | 금융감독원 | 제6차 「생산적 금융 협의체」 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250611&menuNo=200218 |  |
|  | 금융감독원 | 2026년도 제32회 보험중개사 시험 최종 합격자 발표 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250550&menuNo=200218 |  |
|  | 금융감독원 | 금감원, 2026년 하반기 은행권 내부통제 워크숍 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250542&menuNo=200218 |  |
|  | 금융감독원 | 제4차 외환건전성협의회 겸 MSCI 선진국 지수 편입추진 TF 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250532&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원 조직개편 및 부서장 인사 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250527&menuNo=200218 |  |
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
|  | 금융위원회 | 금융 분야 AI 에이전트의 안전한 도입을 위해 단계적으로 실증하겠습니다. - 「민관합동 금융권 AX 추진단」 제1차 회의 개최. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88495?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 정책브리핑(금융위원회) | 금융 분야 AI 에이전트의 안전한 도입을 위해 단계적으로 실증하겠습니다. - 「민관합동 금융권 AX 추진단」 제1차 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795956 |  |
| esg | newslock.co.kr | 한샘, 지속가능성보고서상 2년 연속 수상…ESG 공시 기준 반영 - 뉴스락 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5QMGN6cXJabW9Fa2xNdUdSRzFZdHhGbkhwdDFsclRXOXRvYjkxWXFtUjNzTm9mdFlJLVFod1RVYW5xUDhpdDN3MU5aVDJXY0hfQ0R2d0ZiREl4RFRhQzZCMW5MTlhTalhQYlV1Nw?oc=5 |  |
| esg | thepublic.kr | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 강화 | https://www.thepublic.kr/news/articleView.html?idxno=328481 |  |
| esg | news1.kr | "ESG 공시 정교화"…KCC, 지속가능성보고서 12년 연속 수상 | https://www.news1.kr/industry/sb-founded/6366089 |  |
| esg | smartbizn.com | 한샘, ESG 공시 기준 선제 반영···지속가능성보고서상 2년 연속 수상 | https://www.smartbizn.com/news/articleView.html?idxno=160624 |  |
| esg | thefirstmedia.net | 한샘, 지속가능성보고서상 2년 연속 수상…글로벌 ESG 공시 기준 반영 | http://www.thefirstmedia.net/news/articleView.html?idxno=214622 |  |
| esg | thefirstmedia.net | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 고도화 | http://www.thefirstmedia.net/news/articleView.html?idxno=214593 |  |

## collect:incident (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | datatooza.com | 알라우누스 테라퓨틱스, 피인수사 벨라리스 감사 재무제표 제출…감사인 '계속기업 존속 의문' - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5RQlVPeTM0dzV1Qmo5RHd3MzVZVXJkQjV1ZlhMOE5Dd3RUdHNRbm9NclFtVFAySVZ1Q0pfYlhHQUhTUEU2aGJQQUxyN1puYXNBTC1UTTlxNi1nVkZtWndvMDNHMzk5Nl9tX3VzSWsyT2hSSk0?oc=5 |  |
| kifrs | 일간NTN | 증선위, 5개사 회계기준 위반 적발…감사인지정·수사기관 통보 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE8tbERqeFNDSFNMVy1BN3h2MlRfYjBHR0ZHWE9TSVFERy0ySkR2Z2gzQnFzNFM4ODc3T1dXSUdRRDQtV01WbDJfcTNUMzR4d2kxdWhxZ1FlSENyWU9IV0RMSXBSc2pRMVlnQWc?oc=5 |  |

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
|  | 금융감독원 | 보험계약을 장기간 유지할 유인이 강화되도록 ’27.1.1일부터 판매수수료 분급제가 시행됩니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250723&menuNo=200218 |  |
|  | 금융감독원 | 2026년 상반기 대부업 실태조사 결과 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250722&menuNo=200218 |  |
|  | 금융감독원 | 금융권과 함께 아름다운 나눔 성금 전달식 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250720&menuNo=200218 |  |
|  | 금융감독원 | 금융 분야 AI 에이전트의 안전한 도입을 위해 단계적으로 실증하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250719&menuNo=200218 |  |
|  | 금융감독원 | 장병내일준비적금, 목돈 마련을 넘어 신용을 쌓는 자산으로 활용됩니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250716&menuNo=200218 |  |
|  | 금융감독원 | 보험회사 의료자문의 공정성, 투명성을 높여 소비자 권익을 보호하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250695&menuNo=200218 |  |
|  | 금융감독원 | 금융권에서 다양한 혁신금융서비스 개발에 블록체인 활용이 가능해집니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250697&menuNo=200218 |  |
|  | 금융감독원 | 일, 가정 양립 및 임원 보수-성과 공시 관련 비교가능성 제고와 주주총회 정보 접근성 개선을 위해 기업공시서식을 개정합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250694&menuNo=200218 |  |
|  | 금융감독원 | 부동산 프로젝트 금융(PF) 상황 점검회의 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250696&menuNo=200218 |  |
|  | 금융감독원 | 금융보안 통합관제시스템(FIRST) 고도화를 통해 금융권 침해위협 공동 대응을 강화하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250693&menuNo=200218 |  |
|  | 금융감독원 | 26.11월중 기업의 직접금융 조달실적 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250689&menuNo=200218 |  |
|  | 금융감독원 | 다가오는 양자시대, 질서 있는 양자내성암호(PQC) 전환을 통해 새로운 보안체계를 수립하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250680&menuNo=200218 |  |
|  | 금융감독원 | IFRS17의 내실화를 통해보험산업의 지속가능한 성장을 뒷받침해 나가겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250657&menuNo=200218 |  |
|  | 금융감독원 | 대형GA 내부통제 실태 평가결과 및 소비자 유의사항 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250654&menuNo=200218 |  |
|  | 금융감독원 | 최근 민원사례로 알아보는 생명보험 가입유지시 유의사항 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250649&menuNo=200218 |  |
|  | 금융감독원 | 새도약기금 대부업권 참여를 확대하여 지원의 사각지대를 해소하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250642&menuNo=200218 |  |
|  | 금융감독원 | 세계적 수준의 자금세탁방지 체계를 구축하고, 민생침해범죄에 대한 대응 역량을 강화해 나가겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250632&menuNo=200218 |  |
|  | 금융감독원 | 투자자의 합리적인 투자 판단과 공정한 시장질서 유지를 위해 허위,과장광고를 근절해 나가겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250630&menuNo=200218 |  |
|  | 금융감독원 | 소비자 의견을 반영하여 금융상품 비교공시시스템을 개선하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250628&menuNo=200218 |  |
|  | 금융감독원 | 2026년 D-테스트베드 시상식 및 현장 간담회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250619&menuNo=200218 |  |
|  | 금융감독원 | 계리감리 상시감시 운영체계를 본격 가동하여 보험사 가정관리의 적정성을 촘촘히 감독하겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250614&menuNo=200218 |  |
|  | 금융감독원 | 높은 보험료가 부담되는 실손보험 가입자께서는 다양한 보험료 절감제도를 적극 활용하세요! | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250615&menuNo=200218 |  |
|  | 금융감독원 | 금투산업 모험자본 공급 활성화를 위해 모험자본 의무규제를 합리적으로 개선합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250612&menuNo=200218 |  |
|  | 금융감독원 | 공정위, 금융위, 국세청, 금감원, 민생침해 불법행위 공동대응을 위한 MOU 체결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250608&menuNo=200218 |  |
|  | 금융감독원 | 상호금융권의 구조적 문제 해결과 미래 대응을 위해 관계기관과 민간 전문가가 힘을 모으겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250590&menuNo=200218 |  |
|  | 금융감독원 | 27년부터 저축은행, 카드, 캐피탈社도 복지 위기 가구 발굴 함께 나선다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250567&menuNo=200218 |  |
|  | 금융감독원 | 복잡한 고민은 한 곳에, 든든한 지원은 한 번에 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250566&menuNo=200218 |  |
|  | 금융감독원 | 투자자 편익 증진 및 투자자 피해 예방을 위해, 증권사 디지털 플랫폼 가이드라인을 마련하였습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250562&menuNo=200218 |  |
|  | 금융감독원 | ’26년 4분기 혁신금융서비스 지정 정기신청 개시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250563&menuNo=200218 |  |
|  | 금융감독원 | 고인의 계좌에 등록된 자동납부 내역 금융회사 한 곳에서 한 번에 조회한다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250561&menuNo=200218 |  |
|  | 금융감독원 | 2026년도 포용금융 시상식 및 발표회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250555&menuNo=200218 |  |
|  | 금융감독원 | ’26년도 금융정보보호협의회 정기총회 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250554&menuNo=200218 |  |
|  | 금융감독원 | 2026년 11월 외국인 증권투자 동향 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250548&menuNo=200218 |  |
|  | 금융감독원 | 26.10월말 국내은행의 원화대출 연체율 현황(잠정) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250539&menuNo=200218 |  |
|  | 금융감독원 | 사업보고서 등에 대한 조사, 감리결과 조치 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250535&menuNo=200218 |  |
|  | 금융감독원 | 증권사 유동성 관리 강화를 위한 금융투자업규정 개정안 의결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250533&menuNo=200218 |  |
|  | 금융감독원 | 가상자산?AI...불법 유사수신업체는 당신의 은퇴자금을 지켜주지 않습니다! | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250523&menuNo=200218 |  |
|  | 금융감독원 | 2026년 정기 신용위험평가 결과 및 향후 계획 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250521&menuNo=200218 |  |
|  | 금융감독원 | 상호저축은행법 시행령, 감독규정 개정안 입법규정변경예고 실시(26.12.16.~27.1.25.) | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250518&menuNo=200218 |  |
|  | 금융감독원 | 2026년 3분기 파생결합증권사채 발행운용 현황 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250517&menuNo=200218 |  |
|  | 금융감독원 | '27년에는 "자금세탁방지 위험기반감독(RBS) 체계"를 더욱 강화합니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250512&menuNo=200218 |  |
|  | 금융감독원 | 보험사기 「특별 신고 포상 기간」 운영 성과 및 향후 계획 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250506&menuNo=200218 |  |
|  | 금융감독원 | 이용자 눈높이에 맞게 확 바뀐 통합연금포털을 통해 내 연금을 CARE하세요 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250505&menuNo=200218 |  |
|  | 금융감독원 | '26년 금융소비자보호 실태평가 결과 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250507&menuNo=200218 |  |
|  | 금융감독원 | 2026년도 금융감독원 적극행정 우수사례 선정 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250504&menuNo=200218 |  |
|  | 금융감독원 | PG업 정산자금 보호 및 경영건전성 확보를 위한 「전자금융거래법 시행령」 개정안 국무회의 의결 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250503&menuNo=200218 |  |
|  | 금융감독원 | 보험 상품설명서, 중요한 정보부터 알기 쉽게 안내합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250493&menuNo=200218 |  |
|  | 금융감독원 | 가상자산사업자 변경신고 심사결과 및 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250480&menuNo=200218 |  |
|  | 금융감독원 | 택배, 교통범칙금 사칭 스미싱 증가 소비자경보 발령 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250479&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원, 금융권 합동 사랑의 온기나눔 활동 실시 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250464&menuNo=200218 |  |
|  | 금융감독원 | 전금업, 온투업 등 중소 금융사가 최근 심화되는 침해위협에 효과적으로 대응토록 보안규율과 지원제도를 획기적으로 개선하겠습니다. | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250455&menuNo=200218 |  |
|  | 금융감독원 | 2026년 11월 가계대출 동향(잠정) 및 「가계부채 점검회의」 개최 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250454&menuNo=200218 |  |
|  | 금융감독원 | 금융감독원장, 불법사금융 피해자와 함께 ‘사람 살리는 금융’ 릴레이 캠페인 동참 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250453&menuNo=200218 |  |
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
|  | 재정경제부 | 소상공인 등에 대한 국유재산·공유재산 임대료 부담 완화 기간 1년 연장 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080423&menuNo=4010100 |  |
|  | 재정경제부 | [보도참고] 금번 소득세 과세표준 구간 상향과 2년 주기 조정은 근로자·자영업자 등을 위한 소득세 체계의 합리적 개편입니다. | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080424&menuNo=4010100 |  |
|  | 재정경제부 | 2027년 원/위안 직거래시장 시장조성자 선정 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080410&menuNo=4010100 |  |
|  | 재정경제부 | '26.11월 산업활동동향 및 평가 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080406&menuNo=4010100 |  |
|  | 재정경제부 | '26년 하반기 공급망안정화 선도사업자 선정 결과 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080398&menuNo=4010100 |  |
|  | 재정경제부 | 2027년 국고채 발행계획 및 국채시장 정책방향 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080393&menuNo=4010100 |  |
|  | 재정경제부 | 국민에게 더 가까이, 일상은 더 편리하게 대국민 체감형 서비스 선정 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080380&menuNo=4010100 |  |
|  | 재정경제부 | 靑, 「월급방위대」 1호 과제로 「물가를 반영한 소득세 과표구간 합리적 개편 및 식대 비과세 상향」 발표 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080394&menuNo=4010100 |  |
|  | 재정경제부 | 현장과 정부를 잇는 민생대전환위원회 설치 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080389&menuNo=4010100 |  |
|  | 재정경제부 | "민생침해에는 단호하게, 국민의 불편에는 한발 먼저!"...도전과 선제적 대응으로 빛난 적극행정 주역들 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080362&menuNo=4010100 |  |
|  | 금융위원회 | 보험계약을 장기간 유지할 유인이 강화되도록 ’27.1.1일부터 판매수수료 분급제가 시행됩니다.. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88497?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 장병내일준비적금, 목돈 마련을 넘어  신용을 쌓는 자산으로 활용됩니다. - 성실납입정보를 활용한 신용가점 부여 추진. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88494?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 이억원 금융위원장, ‘서민금융’ 민생대책을 알리고, 현장에서 듣는다. | https://www.fsc.go.kr/no010101/88489?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 상호저축은행 구조조정 특별계정 1년 연장으로 예금보험기금의 건전성을 높이겠습니다. ｢예금자보호법｣ 개정안 국회 본회의 통과 | https://www.fsc.go.kr/no010101/88488?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 국민성장펀드가 우주항공산업과 양자산업까지 지원을 확대합니다. - 「한국산업은행법 시행령」개정안 국무회의 의결 | https://www.fsc.go.kr/no010101/88485?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 금융권에서 다양한 혁신금융서비스 개발에 블록체인 활용이 가능해집니다. | https://www.fsc.go.kr/no010101/88484?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 부동산 프로젝트 금융(PF) 상황 점검회의 개최 | https://www.fsc.go.kr/no010101/88482?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 자금세탁방지 주요 제재 사례 100選을 정리한 「제재사례집」을 발간·배포합니다. - FIU,「자금세탁방지 제재사례집」발간·배포 | https://www.fsc.go.kr/no010101/88480?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 2026년, 국민성장펀드는 총 34.7조원의 자금을 첨단전략산업에 공급하였습니다. | https://www.fsc.go.kr/no010101/88479?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | ｢보험업감독규정｣ 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4203 |  |
|  | 금융위원회 | 「온라인투자연계금융업 감독규정」일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4202 |  |
|  | 금융위원회 | 「금융투자업규정」일부개정고시안 | https://www.fsc.go.kr/po040301/view?noticeId=4201 |  |
|  | 금융위원회 | 「금융위원회와 그 소속기관 직제 시행규칙」 일부개정령(안) 재입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4200 |  |
|  | 금융위원회 | 「상호저축은행업감독규정」 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4199 |  |
|  | 금융위원회 | 「상호저축은행법 시행령」 일부개정령안 입법예고 | https://www.fsc.go.kr/po040301/view?noticeId=4198 |  |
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
|  | 정책브리핑(금융위원회) | 보험계약을 장기간 유지할 유인이 강화되도록 '27.1.1일부터 판매수수료 분급제가 시행됩니다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796030 |  |
|  | 정책브리핑(금융위원회) | 장병내일준비적금, 목돈 마련을 넘어  신용을 쌓는 자산으로 활용됩니다. - 성실납입정보를 활용한 신용가점 부여 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795926 |  |

## collect:noise_keyword (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | brunch.co.kr | 10화 주가가 떨어진 뒤에야 재무제표를 여는 사람들 - 브런치 | https://news.google.com/rss/articles/CBMiSEFVX3lxTE9zTWNCZW0xMXRMZURESk1XUXdjTkY2ZkViZE4yb09LMU9jVnIwOE4zV3F2aURnQWU1WWtiX24wR1hUb3VMT1BxYg?oc=5 |  |
| tax | 머니투데이 | [기고]'주가 누르기 방지법' 시장은 2만원·세법은 4만8천원… '누른 주... | https://www.mt.co.kr/society/2026/12/22/2026122008092737951 |  |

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

## collect:out_of_scope (204건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 한국회계기준원 | [공지사항] EFRAG, 「2027~2029년 지속가능성 보고 안건협의」 의견조회 안내 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] 본인 인증 서비스 일시 점검 안내(2026. 12. 19.(토) 21:00 ~ 2026. 12. 20.(일) 04:00 ) | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] 한국회계기준원 홈페이지 유지보수 입찰공고 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] '26년 12월 KARI Accounting and Sustainability Research Seminar 안내 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] K-IFRS 제1118호 정착지원 TF 논의 내용(6차) | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] 홈페이지 게시_본인 인증 서비스 일시 점검 안내(2026. 11. 14.(토) 22:00 ~ 2026. 11. 15.(일) 04:00 ) | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [세미나] IASB 위원(Nick Anderson) 초청 투자자 세미나: K-IFRS 제1118호 ‘재무제표 표시와 공시’ | https://www.kasb.or.kr/front/board/calViewA.do?seq=1129 |  |
|  | 정책브리핑(해양수산부) | 해양수산부, 모든 어항에서 낚시가 가능하도록 「어촌어항법」 개정한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796144 |  |
|  | 정책브리핑(재정경제부) | 소상공인 등에 대한 국유재산·공유재산 임대료 부담 완화 기간 1년 연장 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796142 |  |
|  | 정책브리핑(외교부) | 한-UAE 외교장관 통화(12.30.) 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796126 |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리 연말 군부대 방문 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796108 |  |
|  | 정책브리핑(외교부) | 한-이집트 외교장관 통화(12.30.) 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796107 |  |
|  | 정책브리핑(국토교통부) | [장관동정] 홍지선 장관, 취임 100일 현장 행보…  "2027년은 국민이 변화를 체감하는 해로" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796106 |  |
|  | 정책브리핑(방송미디어통신위원회) | '연계정보 안전조치 의무 위반' ㈜티빙에 과태료 부과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796104 |  |
|  | 정책브리핑(방송미디어통신위원회) | 2026년 제62차 위원회 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796102 |  |
|  | 정책브리핑(법무부) | 법무부, 출입국·이민행정 홈페이지 재구축 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796101 |  |
|  | 정책브리핑(고용노동부) | '27년 고용허가제 외국인력 7.5만명 도입 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796100 |  |
|  | 정책브리핑(보건복지부) | 종합병원·의원 심층진료, 중환자실 재활치료 등 환자에게 필요한 의료서비스 강화 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796098 |  |
|  | 정책브리핑(행정안전부) | 여름철 재난과 추석 연휴에도국민 곁을 지킨 유공자 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796096 |  |
|  | 정책브리핑(중소벤처기업부) | 4.4조원 범부처 中企 R&D, '돈이 되는 R&D'로  사업화 지원강화 위해 전면 개편 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796130 |  |
|  | 정책브리핑(중소벤처기업부) | 중기부, 2027년도 전통시장 및 상점가 활성화 지원사업 2차 모집 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796129 |  |
|  | 정책브리핑(국무조정실) | [보도자료] 국무조정실장 주재 외국인력통합정책협의회 및 외국인력정책위원회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796094 |  |
|  | 정책브리핑(중소벤처기업부) | 지역을 대표하는 상권 키운다... 중기부, 「2027년 지역상권육성 사업」 모집공고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796128 |  |
|  | 정책브리핑(중소벤처기업부) | 어려운 내수 여건에도  「코리아 그랜드 페스티벌」로 소비 활성화 온기 확산 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796127 |  |
|  | 정책브리핑(농림축산식품부) | 농식품부 장관, 무주군 농어촌 기본소득 및  신활력플러스 사업 추진상황 현장점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796090 |  |
|  | 정책브리핑(국토교통부) | [차관동정] 정의경 제2차관, 태화강~북울산 광역철도  개통식 행사 참석 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796091 |  |
|  | 정책브리핑(법무부) | 비자정책 혁신으로 관광산업 키우고 지역경제 활력 불어넣는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796093 |  |
|  | 정책브리핑(방위사업청) | 국방조달 제값 받는 환경 조성... 군수품 품질 경쟁력 높인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796087 |  |
|  | 정책브리핑(산업통상부) | 전 산업단지의 M.AX 확산을 위해정부·기관·대학이 함께 뛴다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796092 |  |
|  | 정책브리핑(방위사업청) | 제안서평가, 기술력 중심으로 개편... 우수 기술 보유기업 선정 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796086 |  |
|  | 정책브리핑(방위사업청) | 해병대 최초 도입 함정  고속전투주정 '청새치' 선도함 인도 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796085 |  |
|  | 정책브리핑(방위사업청) | 최신예 3,600톤급 호위함 '전남함' 해군 인도 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796084 |  |
|  | 정책브리핑(지식재산처) | 국내 온라인 위조상품 판매게시물 36만 7천건 차단...역대 최대 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796083 |  |
|  | 정책브리핑(지식재산처) | 인공지능 시대 전기 덜 쓰는 '구리 산화물 반도체' 한국이 주도 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796082 |  |
|  | 정책브리핑(과학기술정보통신부) | 딥테크 사업화를 선도하는 우수 기업부설연구소 30개 지정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796079 |  |
|  | 정책브리핑(과학기술정보통신부) | (보도참고) 대한민국 프론티어AI 기술 선도 도전 본격화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796078 |  |
|  | 정책브리핑(과학기술정보통신부) | (보도참고) 27년 정부가 확보한 GPU 3.3만장, 산학연, 정부AI사업에 지원개시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796077 |  |
|  | 정책브리핑(과학기술정보통신부) | 글로벌 최상위 AI 개발부터 R&D 성과 창출까지, '대체불가 대한민국' 실현에 속도 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796076 |  |
|  | 정책브리핑(해양수산부) | 70년 만에 달라지는 공영 항로 운영 체계,  공공기관 위탁 운영 시행 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796080 |  |
|  | 정책브리핑(산림청) | '산림청 목조건축 표준품셈' 제정…목조건축 진입장벽을 낮춘다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796071 |  |
|  | 정책브리핑(새만금개발청) | 새만금청, 안전한 일터 조성을 위한 직원 소통 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796074 |  |
|  | 정책브리핑(새만금개발청) | (보도설명자료) 새만금 수상태양광 발전사업의 기자재 등이 친환경·안전 기준에 맞춰 제작·투입되도록 관리할 계획입니다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796072 |  |
|  | 정책브리핑(방위사업청) | 방위사업청-광운대학교,  방위사업 전문인력 양성 위해 손잡는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796069 |  |
|  | 정책브리핑(방위사업청) | 무인수색차량 Block-I 체계개발 완료, 미래 전장 감시·정찰의 새로운 가능성을 열다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796068 |  |
|  | 정책브리핑(법무부) | 유학부터 지역 취업･정착까지, 비자정책과 이민행정 현장을 한눈에 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796061 |  |
|  | 정책브리핑(산림청) | 정읍국유림관리소, 전북특별자치도지사 기관 표창 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796060 |  |
|  | 정책브리핑(고용노동부) | 고용노동부와 기후에너지환경부, 석탄발전 노동자 고용안정을 위해 힘 모은다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796058 |  |
|  | 정책브리핑(경찰청) | 2027년 경찰의  새로운 도전과 미래 치안을 전망하다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796057 |  |
|  | 정책브리핑(행정안전부) | 유조선 충돌로 유출된 기름 제거를 위한 긴급 재정 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796056 |  |
|  | 정책브리핑(기상청) | 「기후변화감시 종합분석 보고서 2021_2025」 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796054 |  |
|  | 정책브리핑(기후에너지환경부) | 기후에너지환경부와 고용노동부, 석탄발전 노동자 고용안정 위해 힘 모은다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796053 |  |
|  | 정책브리핑(방송미디어통신위원회) | '2026 방송매체 이용행태 조사' 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796050 |  |
|  | 정책브리핑(보건복지부) | "저마다 꿈을 키워가도록" 정은경 장관, 연말 맞아 아이들과 따뜻한 한 끼 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796049 |  |
|  | 정책브리핑(보건복지부) | 복지부, 총 562억 원 규모 보건의료 연구개발사업 116개 과제 수행기관 모집 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796048 |  |
|  | 정책브리핑(문화체육관광부) | 인문으로 '인간다움' 되찾고, 서로 연결되는 공동체 만든다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796047 |  |
|  | 정책브리핑(문화체육관광부) | 강유정 장관, 청년 영화인 만나 '한국 영화의 내일' 묻다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796043 |  |
|  | 정책브리핑(농림축산식품부) | 우리술의 역사와 문화를 한 권에 담은 '한국의 술' 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796042 |  |
|  | 정책브리핑(국토교통부) | [참고] 커넥티드자동차 확산에 대응하여  해킹 및 백도어 등 대응체계 강화한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796045 |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리 주재 제6차 범부처 주택 신속공급 점검회의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796041 |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, 국가 안보·국민 안전·혁신 서비스 촉진 등을 위한 '27년도 공공용 주파수 34건 공급 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796038 |  |
|  | 정책브리핑(산업통상부) | 석유 가격 안정에 헌신한 주역들, 착하디착한 주유소 대표에게 감사 전해 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796039 |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, '26년 하반기 생활제품·환경 전자파 측정결과 공개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796037 |  |
|  | 정책브리핑(과학기술정보통신부) | 공공분야 AI에이전트 전화상담 「긴급 가이드라인」 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796036 |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, 기업의 자율적인 인공지능 신뢰성 확보를 위한 「고영향 인공지능 신뢰성 검·인증 활용안내서」 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796035 |  |
|  | 정책브리핑(과학기술정보통신부) | 연구실에서 온 양자칩, '양자세대' 기획전에서 만난다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796034 |  |
|  | 정책브리핑(중소벤처기업부) | 공공분야 AI에이전트 전화상담  「긴급 가이드라인」 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796081 |  |
|  | 정책브리핑(해양수산부) | (동정) 남재헌 해수부 차관 제주 해안 기름유출사고 방제 현장 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796044 |  |
|  | 정책브리핑(교육부) | 제3차 인문학 및 인문정신문화 진흥 기본계획 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796028 |  |
|  | 정책브리핑(교육부) | EBS 특집 다큐멘터리 2부작 「선생님, 부모님」 방영 예정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796012 |  |
|  | 정책브리핑(보건복지부) | 2027년부터 치아 없는 어르신에게도 임플란트 2개 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796006 |  |
|  | 정책브리핑(보건복지부) | 2025년 고독사 사망자 4,011명, 전년 대비 87명 증가, 증가세는 7.2%→2.2% 둔화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796005 |  |
|  | 정책브리핑(보건복지부) | 시설 옮겨도 자립지원을 받을 수 있도록 아동·청소년 보호기간 합산한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796004 |  |
|  | 정책브리핑(개인정보보호위원회) | 공공분야 AI에이전트 전화상담 「긴급 가이드라인」 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796008 |  |
|  | 정책브리핑(인사혁신처) | "공무원 징계처분 결과 공개한다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796007 |  |
|  | 정책브리핑(행정안전부) | 2026년 지역안전지수·보행안전지수 공표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796024 |  |
|  | 정책브리핑(행정안전부) | 공공분야 AI에이전트 전화상담  「긴급 가이드라인」 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796022 |  |
|  | 정책브리핑(행정안전부) | 간토 대지진 조선인 희생사건의  역사적 진상규명, 국가가 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796020 |  |
|  | 정책브리핑(행정안전부) | 부실하게 운영되는 정부위원회에 대한 정비·관리 한층 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796018 |  |
|  | 정책브리핑(행정안전부) | 지방정부 행정 대전환,  '차세대 지방행정공통시스템' 구축 본격 시동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796016 |  |
|  | 정책브리핑(행정안전부) | 현실과 동떨어진 행정제도 116건 바꾼다 '2026년 행정제도 개선 우수 제안' 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796014 |  |
|  | 정책브리핑(국가데이터처) | 2026년 3/4분기 실질 지역내총생산(GRDP) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796011 |  |
|  | 정책브리핑(기후에너지환경부) | 내년(2027년) 취·양수장 시설 개선에 788억 원 투입… 사업 추진에 박차 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796009 |  |
|  | 정책브리핑(기후에너지환경부) | 타이어 소음도 신고 및 등급표시제, 중·대형 승합·화물차까지 확대 적용 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796010 |  |
|  | 정책브리핑(농림축산식품부) | 어려운 내수 여건에도  '코리아 그랜드 페스티벌'로 소비 활성화 온기 확산 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796003 |  |
|  | 정책브리핑(질병관리청) | 중증외상 환자 2019년 이후 최다 발생, 일상생활 속 손상예방 중요(12.30.수) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796002 |  |
|  | 정책브리핑(질병관리청) | [12.31.목.조간] 중증외상 환자 2019년 이후 최다 발생  일상생활 속 손상예방 중요 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796046 |  |
|  | 정책브리핑(공정거래위원회) | 공정위, 네이버파이낸셜-두나무 기업결합 불허 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795998 |  |
|  | 정책브리핑(공정거래위원회) | (주)달바글로벌 등 6개 뷰티 분야 사업자의 표시 광고법 위반행위 제재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795997 |  |
|  | 정책브리핑(공정거래위원회) | 포털·간편결제 이용자 권익을 침해하는 불공정약관 시정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795996 |  |
|  | 정책브리핑(공정거래위원회) | 유아용 침대 7종 품질 비교정보 제공 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795995 |  |
|  | 정책브리핑(감사원) | 형산강 마리나 계류장 조성사업 관련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796089 |  |
|  | 정책브리핑(법무부) | 소년의 사회복귀와 피해자 권리보호까지… 법무부,「소년사법제도 개선을 위한 정책토론회」개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795994 |  |
|  | 정책브리핑(국방부) | 2026년 하반기 국방부-경기도 상생발전협의회 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796033 |  |
|  | 정책브리핑(국토교통부) | 태릉CC부터 쪽방촌 사업까지 속도 낸다…도심 사업 곳곳 본궤도 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795992 |  |
|  | 정책브리핑(국토교통부) | '26년 하반기 특화주택 공모사업 선정결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795991 |  |
|  | 정책브리핑(국토교통부) | 국민 주거안정을 위한  공적임대주택 공급에 속도를 낸다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795990 |  |
|  | 정책브리핑(고용노동부) | 동료의 안전을 모국어로 지킨다! 2027년 외국인 안전리더 모집 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796026 |  |
|  | 정책브리핑(고용노동부) | 반복되는 임금체불 엄단, 상습체불 사업주 명단공개·신용제재 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796025 |  |
|  | 정책브리핑(고용노동부) | 퇴직연금사업자 평가 전면 개편 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796000 |  |
|  | 정책브리핑(고용노동부) | 2026년 하반기 직종별사업체노동력조사 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795982 |  |
|  | 정책브리핑(방위사업청) | [국기연] 우리나라 국방과학기술 수준, 선진권 이상 기술 58%로 향상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795989 |  |
|  | 정책브리핑(방위사업청) | 육군합성전장훈련체계(Build-I) 체계개발 성공 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795988 |  |
|  | 정책브리핑(방위사업청) | 120밀리자주박격포 새로운 눈을 얻다! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795987 |  |
|  | 정책브리핑(고용노동부) | 2026년 11월 사업체노동력조사 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795999 |  |
|  | 정책브리핑(방위사업청) | [방사청·해군 공동] 신형 고속정(PKMR) Batch-Ⅱ 「참수리-236·237·238·239호정」 진수 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795986 |  |
|  | 정책브리핑(방위사업청) | 해병대용 K2전차 양산 계약 체결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795985 |  |
|  | 정책브리핑(산업통상부) | K-소비재 중남미 산·관·학 포럼 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795993 |  |
|  | 정책브리핑(산업통상부) | 화학산업 생태계 강화를 위한 밑그림 나온다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795984 |  |
|  | 정책브리핑(산업통상부) | '26년 11월 주요 유통업체 매출 동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795983 |  |
|  | 정책브리핑(법제처) | 판례 속 법조문,  이제 적용 당시 법령으로 바로 본다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795979 |  |
|  | 정책브리핑(국토교통부) | '27년 적용 건설공사  표준품셈·표준시장단가 공고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795978 |  |
|  | 정책브리핑(국토교통부) | 현장 실무역량을 갖춘 건축전문가 육성 「건축사법」 하위법령 개정안 입법예고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795977 |  |
|  | 정책브리핑(국토교통부) | 공항에선 로봇이 주차하고,  재난현장엔 병원이 찾아간다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795976 |  |
|  | 정책브리핑(농림축산식품부) | 100년 만의 쌀 검사 혁신, AI로 낱알 판독 5~10초 만에 끝낸다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795975 |  |
|  | 정책브리핑(농림축산식품부) | 반려동물 양육 가구 30% 시대, 그린바이오에서 질병 예방·치료의 해법 찾는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795974 |  |
|  | 정책브리핑(농림축산식품부) | 제3회 반려동물행동지도사 167명 최종 합격 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795973 |  |
|  | 정책브리핑(농림축산식품부) | 식물 유래 원료를 활용한 수면 음료·젤리로 국내외 시장 확장 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795972 |  |
|  | 정책브리핑(농림축산식품부) | 가축분뇨로 전기를 생산한다... 한국남동발전 여수발전본부 고체연료 상업발전 개시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795971 |  |
|  | 정책브리핑(농림축산식품부) | '27년에도 든든하게, 농식품부가 농업용 면세유 구입비 431억 원을 지원합니다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795970 |  |
|  | 정책브리핑(기상청) | 기상청, 산하 공공기관 기상·기후 전문 연구 역량 결집 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795980 |  |
|  | 정책브리핑(고용노동부) | 「사람을 잇고, 내일을 열다」 「2026 고용 AWARDS」 개최… 국민 곁을 지킨 고용서비스 주역 시상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795967 |  |
|  | 정책브리핑(통일부) | 장관, 접경지역 주민들과 세밑인사 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795966 |  |
|  | 정책브리핑(산림청) | 북부지방산림청, 산림복지시설 소나무재선충병 방제 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795965 |  |
|  | 정책브리핑(병무청) | 병무청, 2027년 산업지원인력 6,300명 배정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795958 |  |
|  | 정책브리핑(통일부) | 장관, 대한불교 조계종 진우 총무원장 예방 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795963 |  |
|  | 정책브리핑(보건복지부) | 자살유족에게 필요한 지원 함께 모색 자살유족 정책자문단 출범 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795962 |  |
|  | 정책브리핑(보건복지부) | 도수치료 관리급여 기준 개선 새로운 수술·골절 시 연간 횟수 재산정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795961 |  |
|  | 정책브리핑(보건복지부) | 관절·안과·산부인과 등 18개 분야 전문병원 96개소 지정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795960 |  |
|  | 정책브리핑(보건복지부) | 2027년부터 달라지는 국민연금 제도, 청년의 첫 노후 준비부터 든든하게 보장합니다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795959 |  |
|  | 정책브리핑(보건복지부) | 믿고 이용하는 사회서비스, 2026년 사회서비스 품질 평균 82.37점으로 3년새 2.84점 증가 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795952 |  |
|  | 정책브리핑(문화체육관광부) | 강유정 장관, 이스포츠 선수 만나 권익 보호 방안 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795951 |  |
|  | 정책브리핑(기획예산처) | 제2차 특별성과 포상 등 연말 합동 포상 수여식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795955 |  |
|  | 정책브리핑(개인정보보호위원회) | 재난 상황에서 사망자, 유족·제3자 정보의 안전한 처리기준 제시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795954 |  |
|  | 정책브리핑(개인정보보호위원회) | 개인정보위, '26년 상반기 시정조치 98% 이행 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795953 |  |
|  | 정책브리핑(국가보훈부) | 독립운동의 성지 효창공원, 국립효창독립공원으로 재조성 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795950 |  |
|  | 정책브리핑(공정거래위원회) | 2026년도 23개 업종 표준하도급계약서 제·개정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795949 |  |
|  | 정책브리핑(공정거래위원회) | 대형 유통업체 판매수수료율 등 실태조사 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795948 |  |
|  | 정책브리핑(고용노동부) | 공공분야 AI에이전트 전화상담  「긴급 가이드라인」 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795944 |  |
|  | 정책브리핑(경찰청) | 경찰청, 국민이 함께 뽑은 ?2026년 특별성과 포상금 TOP3? 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795941 |  |
|  | 정책브리핑(법무부) | 법무부, 디지털 교육환경 조성으로 동포와 외국인 주민에게 전하는 따뜻한 연말 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795945 |  |
|  | 정책브리핑(고용노동부) | 한국장애인고용공단, 주거지원으로  발달장애인 직업훈련 기회 넓힌다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795943 |  |
|  | 정책브리핑(고용노동부) | 노동 존중 일터를 위한 노동분야 인공지능 윤리원칙 수립 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795942 |  |
|  | 정책브리핑(기후에너지환경부) | 한국형 녹색 대전환(K-GX) 첫 현장 시동… 광명에서 녹색배달 시작한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795940 |  |
|  | 정책브리핑(조달청) | 조달청, 관급자재 선정과정의 공정성·투명성 높인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795936 |  |
|  | 정책브리핑(조달청) | 조달청 27년 1월 대형사업 평가 총 21건 진행 예정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795935 |  |
|  | 정책브리핑(고용노동부) | 전국 17개 시·도 일·가정 양립제도 여건 개선 일·생활 균형 지수 전남 2년 연속 1위 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795933 |  |
|  | 정책브리핑(법무부) | 국내에서 양성한 외국인 과학기술인재, 대한민국에 뿌리내려 미래 성장에 힘을 더하다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795939 |  |
|  | 정책브리핑(조달청) | 조달청, 건축 설계공모… 공정성은 높이고 참여 부담 줄인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795934 |  |
|  | 정책브리핑(국가유산청) | 석가모니 일생을 담은 「포항 보경사 영산회상도 및 팔상도」 보물 지정 예고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795937 |  |
|  | 정책브리핑(문화체육관광부) | 방한 관광객 역대 최다 2,260만 명 달성 등 문체부 주역 58명에게 특별성과 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795924 |  |
|  | 정책브리핑(산업통상부) | K-스틸 도약을 위한 첫 청사진 나온다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795929 |  |
|  | 정책브리핑(산업통상부) | 로봇·반도체 등 28개 기업 사업재편 승인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795928 |  |
|  | 정책브리핑(과학기술정보통신부) | 공공 안전·산업 발전을 위한 기술사제도 대전환 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795922 |  |
|  | 정책브리핑(산업통상부) | 직류전력 활용 건물, 지속가능항공유 원재료 수입요건 간소화 등 규제샌드박스 승인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795925 |  |
|  | 정책브리핑(국민권익위원회) | 국민권익위, 로비스트 등록 및 활동 보고·공개방안 첫 공개 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795919 |  |
|  | 정책브리핑(국민권익위원회) | 국민신문고, 연간 방문 수 사상 최초 1억 명 돌파 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795918 |  |
|  | 정책브리핑(국민권익위원회) | 국민권익위, '과학기술·우주항공 분야' 정부출연연구기관의 징계 사각지대 없앤다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795917 |  |
|  | 정책브리핑(질병관리청) | 우리나라 여성의 건강변화를 한눈에, 「수치로 보는 여성건강 2026」 발간(12.30.수) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795923 |  |
|  | 정책브리핑(고용노동부) | 성평등가족부·고용노동부, 「2026년 여성경제활동 백서」 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795920 |  |
|  | 정책브리핑(문화체육관광부) | 모두의 일상을 이롭게 이끄는 공공디자인을 조성한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795915 |  |
|  | 정책브리핑(문화체육관광부) | 불법사이트 긴급·접속차단 제도 시행 이후 불법사이트 이용 경험 응답자 74.4%가 이용 중단 또는 감소 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795914 |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 합성 펩타이드·마이크로니들 등 의약품 품질자료 작성 방법 안내 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795913 |  |
|  | 정책브리핑(식품의약품안전처) | [보도자료] 식약처, 복합제네릭 신속 개발 돕는 동등성 가이드라인 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795912 |  |
|  | 정책브리핑(국가데이터처) | 2026년 11월 산업활동동향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795911 |  |
|  | 정책브리핑(국가데이터처) | 최근 경기순환기의 기준순환일 설정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795910 |  |
|  | 정책브리핑(식품의약품안전처) | 축산물 현장 부담은 낮추고, 안전기준은 높인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795909 |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 인체적용제품 위해성평가의 이해를 위한 통합 용어집 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795908 |  |
|  | 정책브리핑(소방청) | 소방 안전 관리부터 시설 점검 보고까지 소방서 방문없이, 이제 정부24에서 해결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795907 |  |
|  | 정책브리핑(보건복지부) | 2027년 노인 의료급여 수급권자 건강검진 확대로 건강보험 가입자와 동일 혜택 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795906 |  |
|  | 정책브리핑(국토교통부) | 받아 쓰던 지구 자전 정보, 이제 직접 만든다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795905 |  |
|  | 정책브리핑(성평등가족부) | 소송 중 가정폭력 등 피해자 주소 노출 방지, 개인정보 보호조치 안내 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796066 |  |
|  | 정책브리핑(성평등가족부) | 시설 옮겨도 자립지원을 받을 수 있도록 아동·청소년 보호기간 합산한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796064 |  |
|  | 정책브리핑(성평등가족부) | 2027년 아이돌봄서비스, 초등학생 돌봄 지원 더 두텁게, 서비스는 더 촘촘하게 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796062 |  |
|  | 정책브리핑(성평등가족부) | 성평등가족부·고용노동부, 「2026년 여성경제활동 백서」 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795931 |  |
|  | 정책브리핑(재정경제부) | [보도참고] 금번 소득세 과세표준 구간 상향과 2년 주기 조정은 근로자·자영업자 등을 위한 소득세 체계의 합리적 개편입니다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796143 |  |
|  | 정책브리핑(재정경제부) | '26.11월 산업활동동향 및 평가 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795916 |  |
|  | 정책브리핑(재정경제부) | 2027년 원/위안 직거래시장 시장조성자 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796027 |  |
|  | 정책브리핑(기획예산처) | 국민의 아이디어를 담는 전략, 「2026 중장기 국가발전전략 공모전」시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795921 |  |
|  | 정책브리핑(인사혁신처) | 인공지능 전문가 등 민간경력자 206명 합격 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795873 |  |
|  | 정책브리핑(새만금개발청) | 새만금 제2산단  인허가 절차 본격화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795871 |  |
|  | 정책브리핑(농림축산식품부) | 농촌창업 네트워크 성과공유회 개최 네트워크 출범 후 9개월 동안의 결실! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795870 |  |
|  | 정책브리핑(산림청) | 산림청, 서천 지진 발생지역 926개소 전수점검 완료···"이상 없음" 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795869 |  |
|  | 정책브리핑(국무조정실) | [보도참고자료] 12·29 여객기참사 중간보고서 공개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795867 |  |
|  | 정책브리핑(농림축산식품부) | 선제적 수급 정책으로 쌀 가격 안정 달성 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795864 |  |
|  | 정책브리핑(국가교육위원회) | [보도참고자료] 2026 국가교육위원회 대국민 보고회 자료집 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795862 |  |
|  | 정책브리핑(국토교통부) | [차관동정] 김이탁 제1차관, "제주도민이 체감할 수 있는 발전 방안, 관계부처와 조속히 마련" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795865 |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리 주재 세종특별자치시지원위원회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795863 |  |
|  | 정책브리핑(해양수산부) | 해상풍력 정부 주도 계획입지 시대 연다… 첫 예비지구 2.5GW 지정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795857 |  |
|  | 정책브리핑(방송미디어통신위원회) | 보편적 시청권 보장 위해 각계 전문가 머리 맞댄다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795855 |  |
|  | 정책브리핑(고용노동부) | 인공지능(AI) 시대, 정부와 기업이 함께  청년 일자리 길을 열다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795850 |  |
|  | 정책브리핑(고용노동부) | (참고) 「청년고용촉진 특별법」 일부개정법률안 국회 본회의 통과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795849 |  |
|  | 정책브리핑(방송미디어통신위원회) | 인공지능서비스 이용자 선택권 보장 제도 민관이 함께 마련한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795853 |  |
|  | 정책브리핑(국방부) | "국민과 장병 안전이 최우선" 이두희 국방부차관, 육군 차단벽구조 사격훈련장 신축현장 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796032 |  |
|  | 정책브리핑(행정안전부) | 중앙행정기관·공공기관 세종이전 앞두고 이주자 정착 지원대책 마련, 세종시 정주기반 개선 방안도 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795861 |  |
|  | 정책브리핑(행정안전부) | 국민에게 신뢰받는 공직사회,  공무원노동조합과 함께 만든다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795848 |  |
|  | 정책브리핑(행정안전부) | 지방행정 경쟁력 강화에 앞장선  우수 지방정부 시상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795846 |  |
|  | 정책브리핑(식품의약품안전처) | 청소년·청년의 참신한 시선으로 '마약제로 대한민국' 우수사례 확산 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795844 |  |
|  | 정책브리핑(산림청) | "6톤 물 싣고 산불현장 누빈다···국산 대형진화차, 조기 실증 착수" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795842 |  |
|  | 정책브리핑(경찰청) | "경찰의 존재 이유를 다시 묻고, 지향점을 국민으로 바꾸다" 「경찰개혁 100일, 국민께 드리는 보고」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795843 |  |
|  | 정책브리핑(산림청) | 산림청, 이상기후로 인한 곶감 피해 임가 지원 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795840 |  |
|  | 정책브리핑(보건복지부) | '대화와 숙의로 갈등 해소한다', 보건의료 직역 간 업무 범위 논의기구 공식 출범 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795838 |  |
|  | 정책브리핑(기획예산처) | 국민이 뽑은 '26년 기획예산처 정책 MVP | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795835 |  |
|  | 정책브리핑(중소벤처기업부) | 금융 문턱은 낮추고, 성장 기회는 넓힌다 중기부, '27년 소상공인 정책금융 16.7조원 신규 공급 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795876 |  |
|  | 정책브리핑(재정경제부) | '26년 하반기 공급망안정화 선도사업자 선정 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795832 |  |

## collect:out_of_window (172건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융위원회 | ｢은행업감독규정｣ 일부개정고시안 규정변경예고 (게시 2026-09-30) | https://www.fsc.go.kr/po040301/view?noticeId=4177 |  |
|  | 금융위원회 | ｢금융소비자 보호에 관한 감독규정｣ 일부개정고시안 규정변경예고 (게시 2026-09-28) | https://www.fsc.go.kr/po040301/view?noticeId=4176 |  |
|  | 금융위원회 | 「자본시장과 금융투자업에 관한 법률 시행규칙」일부개정령안 입법예고 (게시 2026-09-21) | https://www.fsc.go.kr/po040301/view?noticeId=4175 |  |
|  | 금융위원회 | 「외부감사 및 회계 등에 관한 규정」일부개정고시안 규정변경예고 (게시 2026-09-18) | https://www.fsc.go.kr/po040301/view?noticeId=4174 |  |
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
| kifrs | lawtimes.co.kr | 지평, ‘AI회계감리대응센터’ 확대 개편 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE05MDRqekxIcGRMRFZhMmdwVnM0OWZ3R2lMRGhka0NDWU1EblRBMFplYXc2bldHUDJvMnJtaG0tSnFaX2U3ckt1WXY1U2FxNk1zVm1yb0lUb09Mb2o5elV4S3ZNWVRfSUJPdmxvRHhR0gFyQVVfeXFMUFhvWmtXbVVXc2lzOTFnYnp6bGFkWnc3T2kzcC03bFVzam5Sb25NNWZsSmt6Q29WVmUyZ0EtYVY4SC1IVlB5QmtXTVIxR005WDVzdDYwcDhramd6dXRGOGh5eHdZRnVrTTBoYV9FNzBFbnVn?oc=5 |  |
| kifrs | PwC | GAAP 2026.06 - PwC | https://news.google.com/rss/articles/CBMiYkFVX3lxTE10WnRURVJhbE95UUxFdUVuVnlWakhCaEhMaXVxczhhdjlnbzJXQ251by1aUEd5NlpHTG9mbkZyMlBGREppZk9xYXNpVDRBc25ZdkhOVFgxQlBidTVIR3J4UzdR?oc=5 |  |
| kifrs | lawtimes.co.kr | 「2026년 재무제표에 대한 중점심사 회계이슈 사전예고」 발표 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBfbVVSbWFCOXVUa0JiekQyWVFwNmx3UWtJa1ViUGRteU1GQWZVM05ld2FKaUg5VkpKZEhMRk5lQ2JHTThUcnhEV0haQVYtMTMxd2tHeWlJYjlNa1Q5dHcyTzIzYzZFVzlIcE40aUtB0gFyQVVfeXFMUHlsUnhFOFZVRUlnSzJaeDVXWWhqaldGNlVTZ2xud25WdEdWVUM0Q3Y1WkZ6MHVZZTVUXzhleE82UU1UbENkam4xQzE4WUZWbmEwU3RrTzRaaHZFbk9mVjRveU1kcFFrb2lXZXBrWnRld1FB?oc=5 |  |
| kifrs | crowe.com | 2026년 재무제표에 대한 중점심사 회계이슈 사전예고 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5lYjFWby1TbVI5SWdPLTdTQXdhX3lfdi1GektuUG5LQ0FLMDlDbWVsYm11S3o0ZDlXeEIwTlVxZzlmYVdDajVSUWJDY3FVSGZxSG1Ublg2M2E?oc=5 |  |
| kifrs | yna.co.kr | 감사 전 재무제표 제출 위반 76건…전년보다 24건↑ - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9lODhfd3R3TUpXOFZneW5tMjJ0OEVEeXBMWExHS1F1MzNOdExVUlNsdTFwYVpFZTRxLXNTZzZoZzRmQnhhYW5ZZlhtUjJJM1M4YXA0ZWNCbU5ubzjSAWBBVV95cUxNUWMwYlBCMlpvS2R1a2dOaVdCYkRqcE04YXNwb0JCSC0xb3NSc05OM194Z2dCcVhiSFU1elMzQklVZHNCc2dtRG1wMk5kSTJmMW1rVWZWdDFQcjZrZFVRTno?oc=5 |  |
| kifrs | EY한영 | EY한영 설문조사, K-IFRS 제1118호 준비 완료 기업 16%에 불과 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE93b0lTOVNRRHk3am03YUdVT0hoVWQ4WHZfWTI4NFRZVmVidDV3Y2hJNEtneTBIMnFOb2w5WEItT0ZtT1BjMW14U2psY0xqcWd2d19feUs1cUNncnl5Ukg3N180U05ad1FlWGo2TXo4UzcyVVdub2pZSzlxNUdBdzg?oc=5 |  |
| kifrs | crowe.com | K-IFRS 제1118호 영향 관련 사전 주석공시 모범사례 마련 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE13d18yem9ReWp0R1hMQXhJaVctcGpyTzgxRm9XSXBNOXZxcnNZaDhfZVgzajBhR0gwNm9EQnBmZElrWWhsQ01mbE05dzc5NmVWbksxVVE5STk?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑥] 두 개의 영업이익 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5FRUxaZW9oYmNpYTBhR3h5d0VOQ0NtQmxKU0NHTTFsc3ltYkhTQURmNmV6TGMwNnBtOE85QjFvT1l5Sk9zRHpUX1lwZUYycTVsY1NYRW9seGpuN0QxaDZqdVZLeGczMk1i?oc=5 |  |
| kifrs | 매일경제 | 한국회계기준원 “지속가능성 공시 이행지원 강화”…2028년 법정공시 논의 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTFAwLTNLemxMVlBZa2kwOTN2RHc3WmR4TTEwM0JHbmN1eXVJdkxJZGFjcl9xQTlEalI4YkVXVHh2QmpuTDZxWXNTZHBiTWJhTTJSdFE?oc=5 |  |
| kifrs | ESG경제 | “ESG 공시, 재무제표 수준 감독 필요…이사회·감사위 역할 확대” - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5WeEUzcDc3WVVlMFJxRm0xN0tlTzl4cmJ6emdiMUdVY29iRHhIQl9weENBMEN0cXpCQmttRFU1WGdDNVQ0VEI2OGR0clZpUHNBTlVhdGRoRHhrZkE5Tl9ZblRMemhuakh3TGFaRA?oc=5 |  |
| kifrs | yna.co.kr | 증선위, '회계기준 위반' 금양에 감사인지정·과징금 조치(종합2보) - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE84VG44Qzl6Wm1UcmV6LUVNNWFhXzNSdXlDLXE0bmhrLXBLSWpCQldRYy1uTkxMY1V1WWVmRFdLcmxnZUZGdHRXU3hVTzY1akhNbGFGUXVhM0Z5dWvSAWBBVV95cUxQT0RISWQycmFQX2pXQXZtN3g2Wk9xYm12OURoVXduNk1zUmNmUllsRGV0cG14bFJxU1c4bGFIQy1QNGZzZjJMQ180b1BoSHBJT2d6NGliMUJvS1N4dnRpRHc?oc=5 |  |
| kifrs | CPA뉴스 | 한국공인회계사회, 『공익법인회계기준 실무사례와 해설』 발간 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFB1T0FfdnRKR0ExSkF3WmpfeE04WFlIc0Y2bFNSOGRxS3g1Um1uUjJycWgwUHk4a3hsd01DZnM1SzI1NGlmd3dQQk5TT3ktQklMWFg4aEd5OEZZbzdIVExsdUdsWTFfaFVl?oc=5 |  |
| kifrs | news.koreanbar.or.kr | [로펌소식] 지평, ‘AI회계감리대응센터’ 확대 개편… 회계 관련 규제 대응 강화 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE12bVNaT28xenRLNXZMRTZFN2JWRTNDdjY5d3RmTG9iQlBsN3l6RWZxQUdnZzVjSmlBdzMyWXprTHJlOUNMT2tSeXZRLUwxSENTTXpEYUVUQW51bU8wemZTQ1FZTjVtNDRPbHdSNjhsaw?oc=5 |  |
| kifrs | joongang.co.kr | 법무법인 지평, ‘AI회계감리대응센터’ 확대 개편 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE9vMHpYaEZibllYVUpNMThST2MxRi1ZelNUd3BBWG5qbVM4M2lSNEttSDRzRG5Vd3NrWGxyTFp0VHpBajV3Qll6ZmJIU3dtT2x3OGlpdU5n?oc=5 |  |
| kifrs | tfmedia.co.kr | [KAI 세미나] 곽병진 회계기준원장 “지속가능성 관련 한국 상황…국제기준 제정에 반영할 것” - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE1xU1JTZFZuVkdrNDc0RTZIOGdEYnh2VDdEWXVqelEwenJPUVFKWkVJamhWYktNWnRnYWgtbm9lblhibXRLYzVrUHZJT29sZno4VVlzVW4xblN1NTRpWkNjaENKYw?oc=5 |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈- ②] 손익계산서, 이렇게 달라진다 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5IdHFEOXBDenRyV1dVZ1loZ3FhZWMzSG5WOU1VZTZMNm9mYmRETU50U2I4NS1NME50eW9MYkJ6UUhkQk5HbDQ4Ym9IZk1fVHJZWTFvRTcxSEJJbDhZUXVxVVFjZDZpalE2?oc=5 |  |
| kifrs | etnews.com | 금융위, 영풍 회계 기준 위반에 역대 최대 과징금 204억 부과 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE5vREM2cVZSaUxLbUJIdC1qbWVaLUE1Zk5rT0pwRzJyWFVaYUFLY2wxMnd4SGwyUGN4OXBiSzY1Si1oLU1qMGhobnR6dV9xZw?oc=5 |  |
| kifrs | tfmedia.co.kr | 회계기준원 포럼, 9일 이자율 관리 등 위험경감회계 초안 논의 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE1hXzFDdzNhVXpNTjdmaXVqRHdPMElJTjZxQ3lsVnZicTNUTjJCZVRwMm03X2JsZnp1X0ZSdk1SZWpYVTBqbXhwS3dnNEhmbG11R1RzM1VJMVdEdmNEMlhQT2VOYw?oc=5 |  |
| icfr | 한국경제 | 외감법은 경찰, 자본법은 중수청…분식회계 수사 차질 불가피 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8wOF91b3FKNTlVV3FUM3J2amdHek9VS29CTHZ1N3d3NFJiOWtOakNkRVRPSzhFd3ZKMHM3RkRmcW9QeE9hRFV4NHNhbmQ5Q0RSNUpIbEYyOG9zUQ?oc=5 |  |
| icfr | mediapen.com | 신외감법 후 외부감사 기업 증가…지난해 4만 2891사 - 미디어펜 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1scWRLWExwNnFZVlItbzk2QnhHMGo4VkdGc0Y5Y2dseDMtOGFxNDB0LWhTalFDV3J2ODNudEFnTllWZS1odGEweG52dU0zVGlLRFpNVdIBWEFVX3lxTE9KMnZUVy1CTWIybHRmSFFvZ1lqWkJibTIyNzN5eWg2V3lVeVRlLWhYaXJ2VnRKSmVOMXR4b1FxQVpnTnFya3kzV2tLbEh3OUJ4X2hSUVhiTEI?oc=5 |  |
| icfr | news.koreanbar.or.kr | ‘통과 목전’ 비밀유지권부터 외감법까지… 변협 추진 입법, 어디까지 왔나 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9rRC1majFwY1RhWm1sblJhbnFmcXppU2owcjhmRmZOcmxNb3drX3MwWTNPR0Q5VjFUTGNLWXRaOC1ZZmJNWVhTT2VlV3UySWh0UmVXQTRmMTg1bXRxVlo2S0g5VWZ4Y0xJdC1oY201VQ?oc=5 |  |
| icfr | 매일경제 | 내부회계관리제도 모범규준 규정화된다 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE5jbEMtcmhHcFdSd2lSYU9xbWtFY21HVnI2bTNwcXcxUnVSUmZJaktVSzZzelZEM2xYOUgxZVNkbkZkNU9yU0t6emU3NnJvdDhr?oc=5 |  |
| icfr | news.koreanbar.or.kr | “기업 외부 감사인에 변호사 반드시 포함”… 이정문 의원, 외감법 발의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5ET254R1JIeWVNLWFKNlBVTUNJdkdzdHJqSTVKTURkeVZMYkxpc2RxZzlSU0p2a3pXbWxCNFQ0U0tRbVpaWk9zajZEYWZwSW5UQmY1ZFlnSmxpUFdqT2YxWFI3Wkp2R2RsUFljS2FDYw?oc=5 |  |
| icfr | tfmedia.co.kr | 기업 재무담당자 70% 이상, 신외감법 ‘긍정적’…회계투명성 대폭 개선 - 조세금융신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5BeFRkTl9qUGNmOTNkX1R6UlcwYXZzYTFIc3NHdklsRGZ1N2NUd00yRjVmYUI5TDdNSVRwZlhxY0gxMHhqWjlnbk9NUWJqeG1UZU1uYThRSlM5R014YlJBRjB6N0lXUQ?oc=5 |  |
| icfr | news.koreanbar.or.kr | 서울변회 “외감법 개정안 발의 환영… 국회 조속한 통과 필요” - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5MdnZCcEdDV09IaWw1VTFJcGVzMlUwMjl5X0V1cm5FMUF6V1VTSnhVZkRZS0NOS2NnUmRlOWtmNTN2Ql9pX3g5RUJRMjhFVlRlcURfbGRNbTF1NlRZdGRaSDV6M2d2MVJlMjl6TXY0MA?oc=5 |  |
| icfr | EY한영 | EY한영 설문조사, 국내 기업들 신외감법 도입 효과 확연… 83% 회계투명성 개선 체감 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE1SVm4xNGFDcVUzcDBKZWVPb09fd05NcFB5RmpuOW9jeVVrVXMtTjhOQU80MHZEWHJCUVh5VE9pMGJBeU1QYk1UWU1DZVBnUjQ4ZGNvTDhvb1V5ZkRiTDZ5ZnBVT2FtWFdGOEc3dE5VN09mLWZVbmQ4aXZLdVE1ZDQ?oc=5 |  |
| icfr | dealsite.co.kr | 여전업권, 금융사고 사라지나…'내부통제 모범규준' 시행 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE01R0VBYjlSdExiWjN3MUE3NFFaUU5zSEJFck1fTUFfZG16WVk1WmZYYXNGRkxSOVlpdWNxV21YSDU0aE80R0RvNVRfbjhTclE?oc=5 |  |
| icfr | safetimes.co.kr | '한국판 삭스법' 완화될까 … '신외감법' 5년만 누더기 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1TSjE4VU1MTkcybmtWUFhvYTM4U0tJS19EZlhWMy12Y2FhLTZJRnRHcy1uQkVaNUZqMDJkLWRnVm4yWEYwWGpvSkhYN1FkOTdQTGRkU3JoYUhDd3JmVFhHREpqWFZWaDFlTm8xejNIZ9IBc0FVX3lxTE9YYUxEcFBCLW1xZ19RcTEwX1hzamVlY0QySi1yQ2RrOHNWVGNjbUdJYTg2eEtkd0N0Y2RDT1lUVEI1ckZ2Q0tvM2FBTVBMYV93NnVQSWNVcXNXejg3VWdtNWR5SFE0aFlDbGJSVnFBVmQ4LTQ?oc=5 |  |
| icfr | 한국경제 | 新외감법 4년 만에…회계사 몸값, 상장사보다 더 뛰어 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8tT01TR29FZkUtcHpOSmVST2VFZEV5RUh4d2tFT3hQcTktMUFfRnFwbUF4dnpLQTNKODRXUEI3QTVGbW5OMWVXRkliR3huY09CTEVneHZId3VaZw?oc=5 |  |
| icfr | dealsite.co.kr | 더코디, 회계조작 정황에 외감법 위반 의혹까지 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE1lVFFZeTZTYjczY0ZEWURUMHlDT1U3UjE5Mk1UVUExaDg1bDFJektIZDdwY25iRGxVWEliRWo1NEphSzRNYmdNdWdCQUpjQlU?oc=5 |  |
| icfr | news.bizwatch.co.kr | '신외감법 아버지' 최운열, 한공회 회장 당선 - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1ETWIzSm5ORHhWOFBHZ3BCYmt2N1laVVVIQXRPaDJVWmEyYXNYc1B5RmJYSUhZaWdwdDFnV2dmekY1bG9aQjZzazQ0Q1NEY1BNM0h1dlVoMnVEVkdhVzhXTUtyaDJsNDNtNkE?oc=5 |  |
| icfr | 한국세정신문 | 회계사회장 후보 3人 "신외감법 유지, 강한 회계사회, 선발인원 축소" - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9QRlJacHRzOGxrbld4TDlxWTN4RW1xMFYwV1ZHaHd2c1VVWGtIZmVhSjM0ZzZsdnFXd3VZdXptWDRhcnVxV01TYnFCQ1hMUTJsMmJobUMtVEthcFlqbnl2RE90X0s?oc=5 |  |
| icfr | skkuw.com | 신외감법, 얼룩진 회계부정 지울 수 있을까 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBQUkRSQWdfMzd6aHpxOG84TDhqYXFyeVNJUzJnYjQ5eF8wc2pPdU9Pa0hFVC1sbTIzWnZhd3NiWGl5T1hzbGhlUmtaLTEwX29rLUZRaXV6eDhfbjhRS3Y1SUo2ckTSAWhBVV95cUxQc2tHUFNoSWM1U2c4ZzF0WkZuTU5JVlZPbEJHaGxqQ1BvNDhZMk9qU1o1SjFnT0M3YTRPbEJiZS0wcHlRNTNZU1p4a0tKZ3FoOWNWd0I1czNiRHZqVm80aklhZjdYbEg3aw?oc=5 |  |
| icfr | 한국세정신문 | 이상휘 의원, 외감법 개정안 발의…배수벌금형·벌금상한액 함께 규정 - 한국세정신문 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFBQclpBaFVVeXJwZERmelZaMFBxcGZNcjI3czc4RlhHbVJxRzJtdzdRblo0dndIU1JZQ1hfY0lKR1cyTE52cERsUXZLOXU1aU9YaWFWSms5VmY5NmdQSE9B?oc=5 |  |
| icfr | joongang.co.kr | "5년 간 감사비용만 2배" '신외감법', 정부는 "일부만 보완" 왜 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1CWGlXei1TcmFmakl1RUhIbmh0R3pJS2xIWmY4cFh4V3ppT2tvOHUtcjdLaTl0VDBuUTBhWENyX3dFcVhtTE92VDU0RmVWT3NBWE9IakVR?oc=5 |  |
| icfr | 이데일리 | 국내 기업들 83% "회계투명성 개선 체감"...신외감법 도입 효과적 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE01cF9QZC1aZEw0WDJzWTNlNmJ5eXFwZU13dW9ndmFOMHRtWTR0NFlrbzJFTTRacVhEZUM3Nms0NmtsdFl5MlFQN3BnU2lTSlZMWF9YeW96RENNLXAwbU1mRUVhWDRoNll0XzZ0SHo5RDdwUUU?oc=5 |  |
| icfr | 조세일보 | 김현정 "尹 정부, 3년간 신외감법 무력화" - 조세일보 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE5JdDQ0dDRwdlpDdGhzcnpHZ3hhZ3V3OXFqbXplRXJ5SlFFeU5VWXhlZHg1clRpNHVfQ3B6YXB2RDZBR21GSWlzVnJ4RnY3NDRpaURGVVBBTW5UWWtzQnd3?oc=5 |  |
| icfr | skkuw.com | 양날의 검 신외감법, 좋게 쓰려면 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9pb05fYnpsS1lVRWNJcEdocHRMdDF2LVc3ODVrOFp5YWttRHVEdDYyV1FwSERlZzcxUEFLQnF0emhvNnFpYW11U1hROWlEM0VwMGR1Um1pa0xRajlxSVktM0VEQ2rSAWhBVV95cUxNOTN1dzB0OG02SEJDY2J2WHVaVGF1eHdyVnBEYS1jN3JORE1kbUhSbW8zbTUzT09xWm5zVDRXdU1UZ0V0T0YxcVRXZXV3Nm04elpZRE9obzVLM3BmZkxtUFNzd3NYSDN0Vw?oc=5 |  |
| icfr | seoulfn.com | 신외감법, 기업 회계투명성 강화 효과 체감···부정·지배구조는 '과제' - 서울파이낸스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5YMGxIN0haZUlMVzZveTl0RzRvYlh3OHNMYXhkY19lb1lfcXd4ZWhPY3VZU3ZaRFBKVmswcklsZ3VlRkNPRFByY3AxQml2dVZzVUFsdGZGYzlKbjFWNDJ6STVOdGdCTmV0clE?oc=5 |  |
| icfr | businesspost.co.kr | 카드사 준법감시조직 확대, '여전업권 내부통제 모범규준' 시행 앞두고 긴장 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9XcUxKY1p0b2VRblVXa2txOXp6OHpwcmRtVXQwMXpqNzI3a25KMFVaeVRqNFhiRWFBd3ZsX19rV0tJQmJDN3l6cHUtN3h4OGhhZVc2N3VKZDQwRjI1MU5fN1NMTjdXaUp0d1ZNdTVOY25IQTA?oc=5 |  |
| icfr | biz.chosun.com | 신외감법 효과 끝났나… 회계법인, 성장세 주춤 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxQUm1NS2l2eUNoQmVvMGxQTmIzdDRMRmhWcnBDRkhSMDl3MFdkVGZTNUI2cXRUVENWVkdtRGw0anhYWU1rZk5BRE9vYXhkMG8ycklqbmY1WlBRVk4wcVpPRUw2cVJWeXotSGVvZTltUHk0RFdMcHhVRzNhY3hXNF9zQ1VqZkprMVpF0gGcAUFVX3lxTFBvOXhIVjJnMVdEd2F2bVNnZnRZdkY5ZFJRZU5ESVN0cnlvMk9aYmd5cjlKbTZWTDV2TEF6dG1nTGk5a1daQi0xOE91bno4RUltazMtZUFocEk2d0NkM1h2XzBxYTZ6eHgyMTFQOFNBYW42VUpVZUF4Vlo3cUcyVTZHbWEwLUVLb0J6MDk5OW5uc0tjTVhhZzc0RmlRZg?oc=5 |  |
| icfr | ESG경제 | 공인회계사회 새 회장에 최운열 전 의원 당선..."신외감법 유지해야" - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5wczU3VWVubFMtUTdpOUI4Sm5XQUozYW9mVjRwQVY5TlEtRE5heC1nSnZrWV8waWZjNktsX2MxZk14TC1sRTdCdUxhbDdtZldlQkhsRElIVFBya25mLW5PLUFMd2xpR3c0X3VV?oc=5 |  |
| icfr | m.ekn.kr | 금융당국, 여전사 내부통제 모범규준 시행...동일부서 5년 초과근무 금지 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzUkZ2RFlzUjE5OUZ4b3ZxOURwN3ZORVo1UWFXTDBrckdQREVSMmVpbUFkU0VqQzlHNkVVVjBvLWRPUURzenpUNkVjZXBrTlpMblpmMDdmWXFjcnc?oc=5 |  |
| icfr | crowe.com | 신외감법 시행 이후 과징금 부과현황 및 시사점입니다. - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ONmp6d3VTVEVzdFBQUUprMEFZaXh3SzJ1Wml1dHdHWV9DR2NBQVpsZHJhMU5PSUtWOEwwN1RDbEthcnBYTGcxTHo1Q3hnOXFKeHZIclhiTEE?oc=5 |  |
| icfr | 한국경제 | 新외감법 5년간 감사보수 급증…"중소기업 회계비용 부담 심각" - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5ieTJMTTF5dmsteU5Vbk9DTWR0LXI2REVHb1lTZTF0aDVPMVIydTN5bGV4RU9hRDFOeE5jejVaNkF6NlRaVXpuY0s4eWZmN25lY2pyeUpxZmIwZw?oc=5 |  |
| icfr | 매일경제 | "신외감법 시행 3년…외국인 투자자도 기업 투명성 개선 인정" - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE4wVlVodXJlT256M0hxZEJESVQtX1J0S0I2aUk5b3VNUlFscHZ4NEhzcU1XQnhxcmlIczFkeVRyalo3X1h0MGNlRV9YS3B4b0k?oc=5 |  |
| icfr | etoday.co.kr | [관심法] 新외감법 비웃는 외국계기업…유한책임회사 전환 꼼수 막는다 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE8wdmN3Unhyc0xVckNseGhEN19nczZCaHMyWHFFZUwwNm9iYzNsSWFjZ3l4YWcyRUt4enFQbHpvMU1ra09yelphYWxWRElMLWtNcThFNw?oc=5 |  |
| icfr | investchosun.com | 두산에너빌리티, 회계 논란…신 외감법 이후 강화한 제재에 치열한 공방전 예고 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPd3hmMGM1TkJ4dFQwVkt5a3hmYmdZbmctQy1GYnpoR2JyUGN1MURsVWFyUWhtVENCaF9wUk1wZW5sYWhXSmp2OTBLeHFQN0pPRk5ESnZHTndNXzJzbmFjc1E4aTlzcXJOLUNKV3I0UVhhNXdFVS1wbUMtYmR3TElGVTRCMA?oc=5 |  |
| icfr | 매일경제 | 윤훈수 삼일회계 “외감법 3년 기업 회계 투명성 제고 기여” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTFA4VjhHOTRoUnJKU1JHaE1pY2ZsY2IxRFJ3b2hqVmJwUU1pV3JTTXNLeFJ5dmwzVnRTQWw4ZWxvZVBqc0pScUpicnp2TW9xRGc?oc=5 |  |
| icfr | etoday.co.kr | 여전사도 준법감시 인원 의무화된다…내부통제 모범규준 시행 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE5FQjRaZWtNTGJlSnBSUm5rRU9GczQ5cnVuVEtkeDRKaU4tVVduUUNmVFhxRENMV2FJMkRaZkZOVVJ5aGtYY194TGI5NzNKSXR3T2Zzdg?oc=5 |  |
| icfr | ibtomato.com | 신외감법 시대…발등에 불 떨어진 코스닥 - IB토마토 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1wTnhJTjNyNlBDcXBLejBQRm16NmxYYjlGa2htY1poZkVTTVVMcGFkNW15M2xwMUFYRDZlLUN1SEE2M3JpT1oxZ3MtYlFIai1nWHdKTTlkVDB5VFlUTVR6MnAxVFJWendn?oc=5 |  |
| icfr | lec.co.kr | 서울변호사회 “주식회사의 투명한 통제 위한 외감법 개정안 환영” - 법률저널 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE93X2E3MGZnZXpIZHBVRVVaT2d0MGxkU0pBbVJGd3k1c3RPazliZ1NnMGJYLWNZTXQ1Z3JJR3FTN2pRSFYzNDFFMlYxZG5KNjB5VG5BLWhxYmd5aWIwT0xOVkM3bktxdw?oc=5 |  |
| icfr | 매일경제 | 공인회계사회 회장 당선된 최운열 전 의원 “신외감법 수성에 전력” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTFBEUTkyUDVnX000dXpRd3ZPS2d4YXJkRVVIdWpubGdkUlR1TXM5TTA1RnBxMkEzNGk4Y05PZjZpbHA5MXJDUlVteC1VRGNwNEVZ?oc=5 |  |
| icfr | asiae.co.kr | [단독]기업 부담만 키운 신외감법.."4년간 감사보수 84.1% 올랐지만 품질은 '미미" - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5RMHZERGlUd2hxZmhqQjV6X3VTcjBBb1c5RG9UU3E3MldUd3VKTUxtTFBMdUt0YXFoYVFmSkJUZU1PdGpUemtDQktTWlpLUnktaEgtM1VPa3lvdUVkejJNbQ?oc=5 |  |
| icfr | tfmedia.co.kr | 新외감법 국무회의 통과…자산 또는 매출액 500억원 이상 법인, 외부감사 대상 - 조세금융신문 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE9vTG94WUNKczB1eWVZX0tpbmFISWhGU2NOS0VCOE9oMG9FMjBpTFVyWHFsNjdXbVAyNkJPUVBwcC1OdlR0NTBIaEl0WGtXWUhlZUtiNVFuWkd1RW9OQ3hhSzZB?oc=5 |  |
| icfr | newspim.com | '신외감법 도입' 회계사 인력난 가속도...시간제 고용도 나와 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9jN0V1bGFpbDFpcGJOcTRFR0JOR0lCT0ZKUy0yS21MQ1NQYVUwbHY0RWFKRUs4M0cwUVJsZEhuR2tGUjlLUlBDeU4zRjlWRFhpUjg5Ukc0VGY5UzNX?oc=5 |  |
| icfr | lawleader.co.kr | 서울변호사회, 공정·투명한 기업내부통제 ‘외감법 개정안’ 환영 - 로리더 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5GQ3FKc2taY0MzOHA0Wkh0eWRMdVEtT2JxWDB4TERqV2xHVmFQUTlUclhId3lNdkg2dmxYQVg5Z29veko5Y1p4OTlDU2pjWFQ1UVhLMzY2eGVia29veG1aUUZ4WDZCU3ljRXctVER30gFyQVVfeXFMTUM5OS1lWURseGwtS1JlT0hRNWt3N1JXT0NwSkUtT3NESGNBQk5jWUVqbk1pZ0F3QWdxZzBQWUsxcXgzM1FGS2czTGVxbzVBaFBTWHp5N21yRDczYzhOUnA3Z0R0RVIxWFp5MjZSSFJVbXdn?oc=5 |  |
| icfr | crowe.com | 내부회계관리제도 위반에 대한 점검결과 및 유의사항 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ER3ZUdU1Wb1FkYjhrSWhCSUtWOWZ5dHllWU5tMHpPQ3NXSlRRNi1PM3BnNDliZjY0TXEtNkZNdHlyRFM4SVB6M3RMRFpvendjN241alBNc2M?oc=5 |  |
| icfr | hitnews.co.kr | 新외감법, 연말 ‘밀어내기’ 잘못하면 포렌식 당한다 - 히트뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1SdW1ibmVsdHg0UGZIX2NnQmlWM0hEWUlBZHRMQXdPQzlDQzdnOXA0eHhKOVFsTFVZWGlLTnBlZmZsV3E5TlNrYWZBZS1MTW1OVi1MWjNFYVU2X3FmVEUyZ25mZzZtY3JDMHc?oc=5 |  |
| icfr | newscj.com | 금감원, 여전업 내부통제 모범규준 4종 제·개정 - 천지일보 | https://news.google.com/rss/articles/CBMiakFVX3lxTFB0QTlNOVN0VHVIT0FTSjljVGVFaGkxV1BCYzRZZnFWNFpCZWMweHFnN000WExSTXhlN1FYTlhZRlZHa0xDcElIa3l2cWF5LXdITktTYjNZQVNYOWNFT3ZPbEEyaXM2MWp5R2c?oc=5 |  |
| icfr | newsis.com | 초유의 오스템임플란트 횡령, '신 외감법 무용론' 번지나 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SR1lOd2VmanJnVW9FQXRwSVJYUlIzSkNnRndGNEcyRmlxUGxiUUE4VHkyZUwxbFZOMk1wMWZ0dXh3QUlkOXlUWHNvYlh2Qm80QlhOMGlydTJvTXNyQVF3N9IBeEFVX3lxTE1CUVJtSHR0MHpJa2JOZ1dtODNsZUp4ZlEtZ0g0ZEFpNDVzNHM5RlZndGdpS2xoc3hDcUVuOUsybGxVQUotSzJmdlRadEdPX1lhMlVMTzN2RzJaakNuWmJrZko3ajBfbmVNVXZ6eWpOemh4ZVNrOWEzcQ?oc=5 |  |
| icfr | 매일경제 | “외부감사 대상인지도 모르는데”…감사인 선임부터 하라는 외감법 - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBfb3RIa3ZJZXVfMGlqNXVPSzh1bXhyMDdxRXY5Zm9tM2xselczNFhncmwwWGk3VE1McW5RZ1cwY0tydHBEdW5oRWpfUm9JMEVINFdhUg?oc=5 |  |
| icfr | biztribune.co.kr | 금감원-여신금융협회, 금융사고 예방 '여전업권 내부통제 모범규준' 시행 - 비즈트리뷴 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1lVGxvUjhBejhNT0I0M1R1QkY2czc3VUxBWWFoZjAyeEJycXJtNGxIMFdHaFppOVlSX3RrU3lqOUdtYkE0cGZmRlNJaVBIZW10ZVB3VnJQTFRYOU5WYkZ0WDlSN1pPRDBmVEJoVEZDdVQ?oc=5 |  |
| icfr | khan.co.kr | 은행권, 내부통제 모범규준 마련...고위험 비예금상품 판매시 손실위험 정확히 설명해야 - 경향신문 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBUQ0l5TDdIX0ZNeVBKcWROYW9vZ0liZWJ1bzNGaVZhdHlDdUdYWm1xSWMtWkhQSUJ2LVMyOWQ3NU4xRWhCQ3R3VVBsMWJhMklxYUpJTEhaZ2d0dw?oc=5 |  |
| icfr | ddaily.co.kr | 외감법 개정 `특수`, 상장기업 IT거버넌스 고도화 사업 본격화 - 디지털데일리 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBVNmlvMV85bmo4a2otSjFkTTFFcFIxZVR6WDF2Vm91c1JiRjJ3OFF0RDBmMG92ZDVWcXFxRlBHcTRrem40NTF3QmZzMWEwRy1xYnUyUi1nMllVMDRLZndyY3BlSUk?oc=5 |  |
| icfr | core.asiae.co.kr | [Why&Next]‘회계사의 꽃’ 파트너 승진, 신외감법 도입 후 최저수준 전락 - 아시아경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE1GQ0paYVh4cms0bTZZVFotNGI5OUI2cnpILU9TVi1qZmZ1MHFlbnRrZnhRNUJ6Y280OGl4TFV0QkpTOGtOV0UtM2Y2Q1JvdmVJTmxLLUxobk9jLV9CM3locm1B?oc=5 |  |
| icfr | 한국세정신문 | 금감원, 상장사 내부회계관리제도 평가·보고기준 마련 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBvVVdNMHBLV3hMUzBpZTRsejB5VEp5d0w0UkhLbkxObXJGVk5mN3lDYW8tNUYzdlQ1UDd0cmZQZWsyczRXSWkyMXRINXc1VUQ1djJhODBHaGtoeC01eVE5eVFQS2g?oc=5 |  |
| icfr | g-enews.com | 여전업권 ‘내부통제 모범규준’ 발표…금융사고 예방 - 글로벌이코노믹 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPdnN1VDh3OWtkWUZQSlUwaGZqdFVtYWpZcC14YXhnMlBKTDlkczNkRl9DQ1drMGRrdE04dzJvaktvYmR0V2JDakp2YkpqUVhZbVdwdC1nY1lNS3NGLVBDU0o0TmxEaV9ocWJxWjhmTzh5S0M3bXRIb1kyaGtTamlKZWtsWQ?oc=5 |  |
| icfr | biz.chosun.com | 대우조선해양 회계 조작으로 도입된 ‘신외감법’, 기업 부담에 소폭 후퇴 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxNQmQ5eVo0TEJUNlRkN19FSjNSZUtkM3dRVnNJZ1Fyd2o4cFBJUlVFU0xMRTNhSFpSRjhkWlVvV1VUMjJXYjhuSnFzc1gwdW1WWlhUd1RfTHRuNExyc2tka29wOXN2RHBEMDNnNmxqUV9lZ0JJbGRzMkgwczJuLXJ2NGdWeEJoMU9E0gGcAUFVX3lxTE9sZVczell6ZTBVdnVVLVdkam9ZZFJXd2UzNm5oTG4xMlVhMWkwWjFUT21SZHJOVHZuV2ZrU2hhdkpBR0NwZGlzV0ZqNEl0bm5sZkJKXzA5Szc4X2h3WGppQi02YXhVNy05Um9EUzFCbUpsVGdFOXRlZ2JXdElVeGJZTnhkdnQ1cTdhMUdsWXZUMEJDaC13RTJoLVN5cQ?oc=5 |  |
| icfr | kbanker.co.kr | 신외감법 적용으로 엄격해진 회계감사, 감사의견이 ‘적정’ 아닌 경우 증가할 수 있어 작성에 주의해야 - DFT 대한금융신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1wLVB3U1FjWmQtSmEzRy04SENLSUxhbEZwYkZpZ0tMVDUzR3NfcW9waXo3dFVveC1Lb2ljMmlSSjJKWnVham5zLWphVDBibHF5SE1HNTNFUndHWUFyQ2FfTG5Pd0FTeEN5WElj0gFvQVVfeXFMTzJ3cmRERUp4d1BEU1otcUxRNWZkd0wzNFlWRzdpYjhkZGY4Q2Z2WjdoTUd5dXBMVE44SGVoRWNvREhOVUJTOVhpU3VGTWp6anhvcWVyaUVhZjFmZ1V0Z1FUdUtaeGpINEFRMmxSbWhZ?oc=5 |  |
| icfr | news.kbs.co.kr | [자막뉴스] MBN 회계부정, 증선위 “외감법 위반·검찰 고발” 결정 - KBS 뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9MLXBSSGdScURicHhvZXNONHh4Z2NlSmI2S1hmR2o2NTk4RVpEcm1DWVVLTnMxRkdzcnFmZnJVVXc4VENWWVVYNXQxNEFDZk1vNDdCSzBtaTg1WHM?oc=5 |  |
| icfr | ajunews.com | [경계불문 DX] 신외감법 시행에 ERP 회사 더존비즈온 바빠졌다 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5DUVhuQ0cyWmN2YmtERDB3aWRYTmVGMGlfek8yQ3lQTVpkTFdMLTZKVkpqZDN6RnhpQUhLcTVUa19CdlROS25TdUdkcU9rc0IyNkRYMUhKM2tIQQ?oc=5 |  |
| icfr | news2day.co.kr | “新 외감법, 부담 가중” 경제인 앓는 소리 진짜였다… 감사 보수액, 4년새 2배 '훌쩍' - 뉴스투데이 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5Jd2hPSnlTb2h1bmhZbXFvSmI4d1JrZEQwTzV3eFZfX0V5c201YWF6Nlk3YmdhQjlnejN1UjB5TDQ4V1Nfc0R0aUdUTjludGN0QzF5MW9OTl96ZUhtWGc?oc=5 |  |
| icfr | 머니투데이 | 신외감법 주도했던 회계전문가…'회계기본법' 제정까지 힘 싣는다 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9zZ2tGSkR1eU54TFk4RnYyTUlzcFhjbWNDdlpuTHkxNUppQnVQdHhQcjRtY1RsT2JkT0xudVpxdlVHSG9MSW9nWDhNa3FvRS1pUl9qTFlRcUtQMkRUY3hqSHphMTNRN0Yz0gFuQVVfeXFMTTlSZmpjcWZ5eDdQZTVwRjZPQzBmSXFScEN0bFlyanVlLUlTdGN2Mi10alpTZTd5ckVxei0zTGxWLUNPQTVISTNhb05PeUpXaFFwcXRHTzdUYm1xRG5zSDRLcUxsUXlVcy14LUhqQUE?oc=5 |  |
| icfr | sejungilbo.com | ‘신외감법 4년’ 회계법인은 ‘무리한 자료요구 오인’ 억울…회사, ‘감사보수 증가’ 호소 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE4tOXBCeEJheVB3am9nMTdkUnktZnJfZ0QyRE9xdi11OW9HRHR1bTFEdnVFRnZTUlpDb0FJNUNzMVJlSlNXV1Q0M3E3MDVGcllVWGxXUnNpZFA1TVU1b0FHUEdwbjNORGp4M19jdQ?oc=5 |  |
| icfr | paxetv.com | [1분 영상] 최운열 신임 공인회계사회장 "회계투명성 높이려면 신외감법 유지해야...감사 비용은 투자" - 팍스경제TV | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9tWWdmYkxZY2dXTDVBV2xJeFUtLXU0S213RklleTJDZUlCd0ZSQTFyc0FPdjVhYXBGZjBQTXNaUHNsYXpGMzZlMWNMNGMyVlZSNWc2WEd6c0NtX0VibnVjVXphVmdpbldj?oc=5 |  |
| icfr | ceoscoredaily.com | 금감원, ‘여전업권 내부통제 모범규준’ 마련 - CEO스코어데일리 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5uT1g3UWpVTlBNRkRaZ0lXdFpDT1RuekF3QmIwVlE2NFJaTTJYRmZSaU5fRERFUWdoaldUc3BYZ05pU3h6RldDSFA3cUxpME1nMzRtMG1QWmdrNU1jcUgzRDM2WmdnZw?oc=5 |  |
| icfr | outsourcing.co.kr | 신외감법에 기업 긴장감 고조..연말정산처럼 준비해야할 때 - 아웃소싱타임스 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBJell4UFFaM2s3SHhlekY3cVM4RlF5a1hoM05oSzNWVkwwN3RUVENnRHBJRUR2ZTR4SnM3ZmVVQlpTT2E5LXlPN1dyT0tuNHpkNjNVQkwtaEY5UmMxanlTLW5SWldacVhVUjVBdW91eUY?oc=5 |  |
| icfr | donga.com | 카드사 고위험업무 5년 초과 근무 못한다…여전업권 ‘내부통제 모범규준’ 시행 - 동아일보 | https://news.google.com/rss/articles/CBMidkFVX3lxTFB0NUVYMHh1RFBxTUpQTG9IbGVXRkRKRGQzcFdBanRCWUZsbkFlU0c2ZTVhYTdCWDZwRURKYkIyN1hIY1JtYjJyVnVBaW5VMWdteFNvZldWQkhlTHdrdVgyQlgzb1IzcW9uZlRtSGZXaXBkcnd4MFHSAWZBVV95cUxNMVltbFQybjRZSU5tN2w1X2ZOeWFnZ3gyVVFrTkJZTUNiU2NIZjQzc0JOYm40VlNibDVjYXZhTVNZRlgtMU1kWG05WUMzWVR2VXdoRk51QS1nc1JNR19MX3BEV0V5cGc?oc=5 |  |
| icfr | 서울경제 | 카드·캐피탈사 순환근무 강화…금감원 내부통제 모범규준 정비 - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5yMmlfZHJmeGF0N3BFaW0tS1NmZUZXM2dEQXBCUmM5NHV5aEJwcXNCN0Z4bG5ZWlhsaGpuU3FGUDgwQlZ3NTRWM3R4QVRVUUcyVHfSAVNBVV95cUxPZ2JSaTVKelZ2S2NNQTQtNzRyaHQzODQ2THVqOWFOVHhVaEltN3NpdmRfR3VIaG9WZzRXanRaOWdndkJHYUFMWDRXUWh4NS1HWVFoTQ?oc=5 |  |
| icfr | 한국경제 | 회계기준 위반 내부감사에 과징금…외감법 개정 후 첫사례 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5lQlUwNGVxRFhSVUUzSlRnemExbzQ2M0Zka3ZMS0pna0RFOFZVODRiLWJwN1Z1dF8ydS1JaEdFdXhHeVlUM3c3UHpXZ05oamt6a0NBY000a1NEdw?oc=5 |  |
| icfr | 매일경제 | 신외감법 적용으로 2020년 달라지는 규정. - 매일경제 | https://news.google.com/rss/articles/CBMiU0FVX3lxTFBXT3J2cVgzODYtbnFFZkVxcHVsNHYtd0R5LU54SmRyWXFBTy1UWnU1dHJQYUpoSW5tUlRUTGM2SHc3b0dtN3JPSnBxQUNTSUVwcXhR?oc=5 |  |
| icfr | zdnet.co.kr | "중견·중소기업도 '신외부감사법' 곧 적용...미리 준비해야" - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE94ODR2UVJKYTdMMjEwVWZRRW9vUlFQdkc0enB5RFBiVTgxRjBKUENtLTFUeXpneU5nZ1k5THlfa05PZWdZZTAyZFFVZFBmaEt6MFlJY2h3?oc=5 |  |
| icfr | 매일경제 | 삼일PwC 윤훈수 대표 연임 신외감법 회계품질 강화 성과 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE83a3Z3OEV1NUlXYkduTHJ6SkRldDk1V0JyaVBXdTNqdlFJUnNhVkZybkdRekhNTHFUOVFNWGVvNTVyZzRwOVh6b1dxZU9jM0xQ?oc=5 |  |
| esg | PwC | 지속가능성(ESG) 공시 제도화 확정 - PwC | https://news.google.com/rss/articles/CBMiqgFBVV95cUxQZFhyeXl2dTMtUEhMSDJRNHlmWGhZVFNuVGt2SzBTYnRzNTJhQ21NVlAzRHk3Ym9ESl9MbWZibnh4aG15V1lnLUdId0ZBY2RqR2VZd25QbjNhSlB5M19wQk5JcXdGVEdpRkFSYjZvRDFRSzRlNVNjSWtQQkV5UUlfSWJoVGFlVTh0MUsxYVZoQmp4MWhDTWxuX0c0V1EyV3B5SHBjX0dZRGNWZw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 미뤄졌던 ESG 공시 의무화, 2028년부터 단계적 시행 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1BdXB6anZGSm9NNDRObEsyRjJJbGJlOUxnWk8yOFVUVXRsLTAxU0FMUDMwMXo1TXZzakNuanlEeHBaWnpFLXRWR3lXZ0ZJemhIcEo1MDVDX3JONFNvN20w?oc=5 |  |
| esg | lawtimes.co.kr | 금융위, 지속가능성(ESG) 공시 로드맵을 통한 제도화 방안 확정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9HODdkYURIX08xRXZZWV80VG1LOExsYUlhYnhpbUlFWlJ6enFCM3ExRUdkekhEY180Sk9OS3lqenJhQmZ0WHRuVENaVWEyWTZQQ1lUTTkyUFgyT2pxdC01ek1JRXpOWm1hZXhPNTBn0gFyQVVfeXFMUFdFT2FsVlNLc1UyZHRRQUdzOGgzN2FXSWs4dnpXdncxVlMwbUlvRThTNi1OZldobktzSkVvS01PUk1IRHNHWVFXdXh2WXVHZHBMaUlRb1RkeGFBbjJnOVFhZk5pNmloSXp4OFBIdlZpTFV3?oc=5 |  |
| esg | ESG경제 | 정부·여당 ESG 공시 입법안 나왔다…제3자 인증 의무화 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE44WUtnTkREZjU4RzdtSFZIcG1PcUo2czNDX0RKdWFITEVsZXppZDk1QU5aS0JMdHRfTVFXOGR3WjVNc3R4eVNKZU9GeXVuNVplZkFIdjhwRmhTcGVxazZxeTNDSzRZbjQ4MUZmOQ?oc=5 |  |
| esg | lawtimes.co.kr | ESG 공시 의무화를 위한 자본시장법 개정안 발의 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBQbDYtUmVJRTdtZEdKYjJiSWxZN3lwUUM0Y1lXWE9DUkVQV2dMOXltRFpaZXBHUnRFZDNXXy1TTnRFd1pFSDRUd2YzR0ozc0VMc1dVVDl0UUJTcVp4MWlPS29BQWMwcVRGemNpd3B30gFyQVVfeXFMTl9nQ2ticnplUnA0Nm95UkVTUlBQaUJPX3NtclgwU3k0LWJWYXFSdkZOSDVBZjBfN29XZnlYcWJHUWxqR0FnUVEwU2plQnQ2WmN1NTRlT1B1b0JDWk83dlZ6VHJvbEhOdVNNZTctOUd3TWN3?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 또 연기…국회 일정에 당정 협의 보류 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE10b2lHcFJxSk1ZN0ZNMUZFLUxzajM4XzktSUZzU1NaQ1B2WDNGX194UF9EUnVOZTJPcjBjTC1FbDI2R0xGSWFQTUc5d01xZ2NVRWZQVEwzcXlQQXM0aFFUYTJmS09iSGZjX2c?oc=5 |  |
| esg | 임팩트온 | 한정애 의원, ESG 공시 의무화 법안 발의…사업보고서 공시·제3자 인증 의무화 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBvTG5aUFpieFNTQTRBMzNjcWk3X0tjQWlmYWdtT3A3SkhwcUhNZzdqLU5LLXBTeVllZk1IMkNEMGNyanRQNFh6cDlRZmNBZG9GX3RTUk0xZWprZG9icUk2MjBzOWZTMDhQcnc?oc=5 |  |
| esg | joongang.co.kr | 2028년부터 자산 10조 상장사 ESG공시 의무화…재계선 “기업 부담 가중" - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE00a0pwNnpEYU9UbzdhYUVGWThwVlY3OUlmRzVLaFM0azBDVkpHMGtDMVpPODZuZGJIbTJ4ZEI0XzRiMnV3aXpLbmk0T0QtcU95UXUyVWln?oc=5 |  |
| esg | lawtimes.co.kr | 지속가능성(ESG) 공시 제도화 방안 확정에 따른 기업의 대응 전략 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFB2aGRwZ0x1V05meG5NY3I0ZFUtSmQ5bkZQSFN2c19wbzAxNjVZVzRNRElMSDdhWjJPeXdPRUd5Q2RBcWhwVWtQbkxka3FjQW1NOE9IR1dFeGtta3N3YVdOSDZzcTB3NFZjbVd3NHdn0gFyQVVfeXFMT1hzSVFtUURPX2hWY1VYeXYxS1I5OHUxQzE4enl0eFhLOGlFek5tdGxIUWRMNkpyYUdISm5mbmRXQ0V4WXJmT2xmR1J5eno3YW9pamo4MnpoVlkwZmVtLXh6WFRGRjJkd29iRVdJNzAyckRR?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 확정, 사업보고서 공시로 시작...2029년 3171개사 영향권 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9iV29YRzlVTjJNb1JmalR6LTZLOXJlajZQeDdUN016eU1SSGNFZm9pWWVLYVhZcEk4OC1WejFaODdFZzFxVlF4aXpwd3pONHVncXp1UlBBQnlZanV6S3NJR19VQk5RQjZkbHc?oc=5 |  |
| esg | 임팩트온 | KSSB ‘2030년 병목’ 우려…“인증 앞당기고 스코프3 유예 분산해야” - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9hN1YtS0x6aXE5Y0xKZDRWM3AwTmpISnhXQWExOG5nTGdDbXhjT3pIRnduUTB0cl9wd1gxNzhmWFF6cDJ1VzNyWm9oLW52NG9Gbk12SjQ1Wnd2LVlRcE1ncEY1RTAwZFpuaFE?oc=5 |  |
| esg | etnews.com | ESG 공시 2028년 시행…10조 이상 코스피 상장사부터 의무화 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE1zeXdoTFhtdk1rRDQtalZveEFnakZ4WGZ1TkdmaGVjYUpFSTdrZXZFV2k4VTk3ZkVnYVpLdVkyTnlVdjhkbzh5MGNnRjBldw?oc=5 |  |
| esg | 임팩트온 | 【데일리 ESG정책 브리핑】ESG 공시 로드맵 확정, 무인 자율주행차 안전기준 마련 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBUNkxVMHJJQmdhQ1JkVTlRbGxqcl9NclhBeHMzWnVIbWlTWVRXLUVsbm9uektFRm5IUDNTaUUzMGpFdE85em80V3p4X2pQMmdQVWsySmZabTZTeVFMVkpRcGwxNjJJVGVSMmc?oc=5 |  |
| esg | 한국경제 | ESG 공시 의무화 시대, '데이터'가 수익률 가른다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1ETFBnRTJ0eEttX3pfeU9UeE9CSHl0UnQzX3lhenlxVWllRGVQUnV4RDZLZ3BZTzg2WlNTLXNUSHJoWTl1eUl1NjBYd2pPVnc3SzhuTXlNaGZUdw?oc=5 |  |
| esg | ccej.or.kr | [공동기자회견] 금융위원회는 반쪽짜리 ESG 공시 로드맵을 즉각 폐기하고 국제 기준에 부합하는 법정 공시 체계로 전환하라 - 경제정의실천시민연합 | https://news.google.com/rss/articles/CBMiR0FVX3lxTE1LQk5PUE9HQUtOM3pKNFFYRlY2OHdpSWt3LUpCajlNdl9xY2ZWdDVBUENEaEdOSmV2eV9FS1BWbFNlVUp4T2xr?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 2028년부터 본격화되는 지속가능성 공시제도, 지금 무엇을 준비할 것인가 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFBjZ0hCNjdsZ18ySnhycVRpbW5jZk1CVkZrZzVVMnQwdUtNRW1PTjZEMjZDSGZCbXJEQTh6cWhfUmkyNWI5cHFNejczel9GVFpaMkhQWm5sN2l1RnRhemdR?oc=5 |  |
| esg | etnews.com | [人사이트] 박광빈 엔츠 대표 “상장 기업 ESG 공시 의무화…지금이 준비 적기” - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE5FbVZkS0xHcTZYNFNRYzJqZUFoeTJiUDRuX0dCR1gzN0pVV0g4eFlVaDlyRmxoSXRDcmZPMGNwY21wVmVTdmpiQU9iWWlCUQ?oc=5 |  |
| esg | ESG경제 | 배출권거래제 지침으로 배출량 공시 기업, 보완할 점은? - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9VNEpBRU90eXB6NHRGamZZc3V6Qlhlcl9KMFp4Ynh4NEtick13c2h5Q3BJbkNnY3BhTkVZaEdtVWFQUGpYUnp4dmxqQWlqT243SmR2U3lQcm5GSEtCdDNKREhQejR6dE1ZMVZyNw?oc=5 |  |
| esg | 한국경제 | 자산 10조 넘으면 ESG 공시 의무화…상장사 부담 더 커졌다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBwMjd4R2ZGNDZMejN3dFVaVy0td3k4LVRyMVBjZGw4RV9Bd1pGNWprbk1XVERmUnlYc2toaEZtUVNVRXg2T1BuQVFqZFpGdXRNWWgzQmJ4QnFEQQ?oc=5 |  |
| esg | m.ekn.kr | ESG 공시 의무화 충돌…“글로벌 기준에 맞춰” vs “기업 부담 적게” - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9EWXdPc0xMbjZHaDlIS3JCaHlveDRwUXV4d0Qzenpud0gzdjRabWQzQW5zMmxyTVJzZmVqUTZYazRfb3h1dlcyaDJTNHJydGpNYnZsY3ZBQnhtVkk?oc=5 |  |
| esg | energydaily.co.kr | ESG 공시 '법정 의무화' 추진… 지속가능보고서 제출·검증 의무 강화 - 에너지데일리 | https://news.google.com/rss/articles/CBMickFVX3lxTE41X1hTNERSeFU0a3VfQ3duWjBQVTROSGxxcVFYem9MbVVnaTRfb3JtNGpNSmR2dk1RTmdOd0FPZGJkX2lPaWRnS203R2lYVUw4ZmFPc3JRVEtJUXk1RHVSNGI2YTRnZ3dNc0F3QUoyaW5NQQ?oc=5 |  |
| esg | CPA뉴스 | 2028년 시작되는 지속가능성(ESG) 공시 제도화 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9YWWlTdzE5aE13VmhNQk4yZUJtZ0c1OVFDSzEzTFdlTDM3WnlMTHUxVzVPMVdtTTd0RHNNUko4alpKZXJFcmVlM2x6elFHTmp0TDIzVjVERjdScWk4U3Uza2htRTJuNXBz?oc=5 |  |
| esg | edata.ekn.kr | 2028년 ESG 공시 의무화…10조 이상 기업부터 적용 - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9JT2doTTBTd2habVdUZVAwSWx6bWZnS0txQnF3SzF2U0ViU3d6TFMzOHBWa2FzMVBoUDY2cF9BRk1RQnZPekpZN2ZDMjdMYnNxcFg0ZjhFVElIY1FtbGc?oc=5 |  |
| esg | hydrogennews.co.kr | ESG 공시 의무화 앞두고 '양극화'…중소 제조기업 지원 관건 - 수소신문 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5kdXpRWlJQTVRseXpxamJseDlTZ0NHOFNmRm0tYjFnMVhVcVc5RXR4SFRMUHVZZ3dLajYyX0pQMHBCWFlkS1FITkFHWmlxZlZ1eEljVWQza2Z0QjU0V2s2NXIxSF85RWtOSEdOMW9SU3XSAXRBVV95cUxPQi1BNnFqNThPQXhiQnp1SVlNTWJuYkhDMnBjTlJGYXJVX195V2hkbkpQSFpsQ1hLQlBsUTlRZHVJeE5jNElZY3NUTzhNT0pLeXl5d0F5R09rcG1INE56dE8xbnk0aXZqZFRnYkRBLXlSdjhmSQ?oc=5 |  |
| esg | joongang.co.kr | [사설] ESG 공시 의무화…기업에 부담 떠안겨선 안 된다 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1hOUU4ajk1NHRSRnpIR2FqQ3FvWjNqOEJFc2kzZW40bjljbzVTdGg5d29zNkpQcTQtSWRMVkhsXzc0V1RWc1VsRWllN000NmtwS0NHT1Vn?oc=5 |  |
| esg | socialimpactnews.net | 경제·환경 단체, ESG 공시 로드맵 '실효성 논란’ 제기…"국제 표준 준수해야” - 소셜임팩트뉴스 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5MWWUxdDB2Zm1PSWJWYUJ5aWZnc1pYWE1iVUJ5ekppZ1NrNUJBT3p2bzFFYUF1X0RCMl9hQ3JXSE5sT0V0alA3TnhTa1F2MVRFWldOckNVbzcyRWZYY1phcmthR3ZKeEN2ZmJraGI3eUU5bk0?oc=5 |  |
| esg | busan.com | 코스피 10조 이상 상장사, 내후년부터 ESG 공시 의무화 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1SUzNES21YX3JvS0hjM2RrSDRLMWY3T0VWOVBVV2k0UGZiM1NhalJ5MVltcHBPYmNqYlhPZzBuTDBPdDhBVmZOalo2cm5VVWV4SG5za3pieXg0c0J5OTRyMWp6NS1vOW0tS3V5NWM2ckNBeDhu?oc=5 |  |
| esg | news.einfomax.co.kr | "ESG 공시, 홍보가 아니라 책임"…2028년 의무화에 재계 '긴장' - 연합인포맥스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5SSmtLcFNmdDRLOGhCZTJUX1JpektFVjRFcGN4dWlHVk1BMGVBQmQ4N1RfN2lrOHJrd2RRdXBjLTh3SXduMmRoRnptMkJFNFlPdF85aVFYSFRnNnc3MEFXWXZaQU1CX0dmQXFJUV81Ymk?oc=5 |  |
| esg | ESG경제 | ESG 공시 로드맵, 첫술에 배부를 순 없다 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBPX2hhTW1EMXNjREQ0VUNMX1JwMmNuWERxcm5QQ25RMkNvM0VaTXR6aGwwVmtvcXF1YnY3aWYtUGtsNW1ibFJ3QUtETlVEZ3AxU3lwU0tIam1XaHdvd3pTcXVBQ1BOYUktaWs4VA?oc=5 |  |
| esg | bizhankook.com | “맹탕은 아니다” ESG 공시 로드맵 최종안, 각계 반응은? - 비즈한국 | https://news.google.com/rss/articles/CBMiVkFVX3lxTFBiZXVzVUpGMlFLMWY2RHJMMlB1Mk9VZ2VNYXZoQ0RrMzhySmV2WUhBeG5LUC1OTmFyMU8wNFdiR3hMVnZRc0Q4Qm5pcm1NOUVxcWdRMDJB?oc=5 |  |
| esg | electimes.com | ESG 공시 로드맵 확정…10조 이상 코스피 상장사부터 의무화 - 전기신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5XUnhUekpXVlVFZEFuR0ZtdldTYlhvX1A4Yk84UVZqc0xCLTVYQVlTT2wwLWZRUkNGb0FpWTZaeEJzUFNXWVpwYlFJQUhvTmR3aEtOS0FKeFVvQzBiVGJObkF4X3phc1VScmJMQdIBcEFVX3lxTE5HcHpjSzJTMnQyakNLT190LUVLX3ZGNXM0LWJKVzA1cXlHcjhVc1dWY1V4OGFrcG42REdfMWJRVmlXVUcwZ2JYTXE5ZE1BamduRllrbGZReTBqbjRUeWVQZUl2cEdfZ09CRVFRemlvS3Q?oc=5 |  |
| esg | 이데일리 | ESG 공시 의무화, 10조 이상 상장사로 확대…제도 안착 시험대 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9fZ280ZEZXcEFOWWxXV3Z5X2JXcGczQTRPcUNvTXVDdW5hQmlhZEVLTVhJZ0VRYnpJTHQ3cHdlMjg5QmlYZnBWN1BDU2hWZDlRMW5ub1lpMmk4QVFoODZpcndnVE1PcHU5Qmhsbmw1eU5iWHM?oc=5 |  |
| esg | ESG경제 | [ESG 신간] 'KSSB 법정공시 전환 2026' 실전 가이드북 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBrUzRGU3pWdmpXamtLdlFab3psaXNSNWQ4UzVhTm12SDlsNkt1U2xxVFY0VFVGY2JScGxPX1o3cGRaY2JqSlJWT2QxRURKSGItTWVyLW4zY2h6bTNRYy1EOS1YUE9wUWJxamd5ZA?oc=5 |  |
| esg | lawtimes.co.kr | 금융위원회, 지속가능성 공시 로드맵 발표: ESG 공시 제도화의 본격 개막과 시사점 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVEVSX2pWYkx2QUFiakxBejZKeEE4R2NSUTdZTklmaDdSSzBldDd2ampaUnBadjlfWEgtU3FPcHBKNGc1SEM3b2tROFU4NWNZUzVpXzRvNEY1V1oyaHNfZnNIQy1IZjVoZHpHc3l30gFyQVVfeXFMTS1NcDE3Sm5xZVFlbjJ2ajJqVGNpWmRUVFM2X0tjM0tIdE9NSHp2NmtyNEcwc1JPU1o4MXdEVXJVWnJfdmJLN090T1JRU3JEai1aejhxMVhxQXpGdVJvY0xGSTA1NlJIcElPTUoyVlZnUFpR?oc=5 |  |
| esg | 임팩트온 | ISSB, 자연공시 의무화 대신 '권고' 택했다...10월 초안 공개 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE94NlVxeGhCUm9GM21Gc1Jibm1HWlN0dHVMb2ROYlJHSS1KbHFzNEtmT2JYc1lxS0ZGV3hFblc3cUFZUTBwZG5mMGRNY3YwYTJjMXVYa3ltbkxnSzR2XzNuMkJGcjJ6cUVVNkE?oc=5 |  |
| esg | yna.co.kr | 이억원 "연결자산 10조 이상 코스피 상장사부터 ESG 공시의무화" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBoQnh0am0tSlNDaGp3WlZvdHV6LUYyOWZYOXVkcEN4clo0S2dCYUJ4bmxROWJCZU1Sc2NQa2Jtd0hic0txM1NRaHo0dXlOSmxvWU9hWF9pR2VTZWPSAWBBVV95cUxQeGtfQmVIWGQ3ZVlhV2VRM19SbVRMWlUyWHBYMnFVLWlfbTdlaEE0VHpCQlR4dFI4VkxPV3BCNkNWWHlkeWgyTjdDQmtjclBfMWRDbmJETHQ0Q25YbkRJWks?oc=5 |  |
| esg | ESG경제 | ESG공시 로드맵 확정 막판 진통...발표 5월 초로 연기 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Sd0U3WnpadDd3RUJXbGhrb001NW03SWZPYXI5SUlrX3VtVjBucGJDN1lYUU4taEpNSFZEVjVLaDJwRzNOcUwzSTBsV3JzVWoyZ01BeUp4ajhGbmxJVE9kOVB0NmpIa3RkZE1SQw?oc=5 |  |
| esg | 임팩트온 | 이웅희 위원, "ESG 공시 로드맵, 당정청 조율 단계"...상반기 발표 목표 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1FSV9UekJiTzFXSUd6SWYxOWpyY3RIMkFSajZFVC1GYWJhRjYtd3JCTTBkbEpQMWJkcWNpRjN3LV9HSDBCWnFlUE1BbTJpQTdGZDBfV2pwZV85SWN2YXJNN3Q1WmhaODlYYUE?oc=5 |  |
| esg | ESG경제 | [해외브리핑] 싱가포르, ESG 공시기준 초안 공개...스코프1·2 먼저 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFB2d2RieWdDdXRHVU1aY2VlSkVIX1hQS2gtencwUkFZWVJwY094Yk0tcFlTZjliWVZ5YUhodU1McW5veTBNN0JRNTgtcDVqMG0tdjI2d0FzdGtUa1ZHTFNJeGt4eVhkaWdRQUV3cA?oc=5 |  |
| esg | hellot.net | ESG 공시 3년 유예에 안심? “지금이 공급망 데이터 준비 골든타임” - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE5iaGx6SGNQX1VPUDZ1cEJqcmg2T3FjM2JoRnV0d2hHWVRuYm8xaEhDd0FnVTItSHphSzVsWmpxd3djTVN5dWtGS0RtajZhTU9IT0ZySFFSbDh2R3pPLVFv?oc=5 |  |
| esg | news.mtn.co.kr | ESG 공시 의무화 본궤도…기후·거버넌스 대응 주목 - MTN 머니투데이방송 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1ZYjdkVUM3UXFLc1I4MndSOGxjVlBTLVdzQUUtcEdaaU9JSUU3ZVNIY1RuSHRlX0JCMGZYa2NLQUNISG02UmlCWEYxRnBZblB2ZnJVZHhpcHJZejlDcl9TM2Z1QW0?oc=5 |  |
| kifrs | 한국경제 | 회계기준원, 지속가능성기준 자문위원 10명 위촉…공시 이행지원 강화 | https://magazine.hankyung.com/business/article/202608126865b |  |
| kifrs | tfmedia.co.kr | 회계기준원, 지속가능성기준 자문위 신임 위원 10명 위촉 | https://www.tfmedia.co.kr/news/article.html?no=206420 |  |
| kifrs | 임팩트온 | 기후위험, 재무제표 주석까지 들어온다…회계기준원, 공시 사례 공개 | http://www.impacton.net/news/articleView.html?idxno=19406 |  |
| kifrs | ESG경제 | 재무공시와 기후공시 연계 강화...회계기준원, 기후위험 공시 사례 제시 | https://www.esgeconomy.com/news/articleView.html?idxno=15878 |  |
| kifrs | tfmedia.co.kr | 회계기준원 IFRS 20 간담회에 에너지 기업 ‘쫑긋’…IASB 부위원장도 참... | https://www.tfmedia.co.kr/news/article.html?no=204787 |  |
| kifrs | 일간NTN | 회계기준원 지속가능성기준위원회, 지속가능성 공시기준 첫번째 세트 의... | http://www.intn.co.kr/news/articleView.html?idxno=2049269 |  |
| kifrs | tfmedia.co.kr | 회계기준원 KSSB, 지속가능성 공시기준 첫 번째 세트 의결 | https://www.tfmedia.co.kr/news/article.html?no=201983 |  |
| kifrs | 매일경제 | 국제회계기준 해석委, 일탈회계 관련 기준개정 필요없다 의견 | https://www.mk.co.kr/article/11489251 |  |
| kifrs | 이데일리 | 한국회계기준원 "국제회계기준 해석위, 일탈회계 극히 예외적…기준개... | http://www.edaily.co.kr/news/newspath.asp?newsid=04060646642397208 |  |
| tax | 일간NTN | [국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는? "사실판단 해... | http://www.intn.co.kr/news/articleView.html?idxno=2053355 |  |
| tax | 조세일보 | 채권최고액, 순자산가액 부채로 볼 수 있을까 [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575604&class=7&grp= |  |
| tax | 조세일보 | 부가세 '0원'이면 세금계산서 발급 안 해도 될까 [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575492&class=7&grp= |  |
| tax | sejungilbo.com | [절세톡톡] 매매계약에 따라 상가로 용도변경후 양도한 경우 부가가치세... | https://www.sejungilbo.com/news/articleView.html?idxno=59962 |  |
| tax | 조세일보 | 父 먼저 살던 임대주택에 자녀 전입…특례 기간은? [국세 유권해석] | http://www.joseilbo.com/news/news_read.php?uid=575258&class=7&grp= |  |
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

## collect:tax_subject (74건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | yna.co.kr | 野의원모임 "부동산 세법개정안 수정해야…총선 연계 안돼" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzdXhCa01adXlFOGFCRVBMUkJIZW9EU2I3M0JjXzRsZ19Ka0tyQzlhdXhSS0NVSWR2akJlbEFkdUR3V1d6bXhqSlUtN28yTmZ0ZEJpZFRXTzdueDDSAWBBVV95cUxOT3hOTTBjTDFveG83VGYtWFdUZHRXU2Yzbk5FT0tlbUxranYxQXZnOG9nWXQ4cFMxY2Q5Vmk3Sm93aV9HVnFUY0VHWUg2cEU0V0FYd2tsajhxNEFIc3VsaEY?oc=5 |  |
| tax | news.kbs.co.kr | 1주택 종부세 공제 ‘거주 14억·비거주 12억’ 개정안, 국회 통과 - KBS 뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1jOWtRRlUtRng2QnVSak5jaTdkT1YxeVFmNnlGSE9iX0M1Mkp2VHdaMG5qTlV0TXpacWtlUUsxVExZTkpNeTVqRjZtRHB2ZDBxZFFlNFFaUUkyNGM?oc=5 |  |
| tax | news.koreanbar.or.kr | [국회단상] 세법개정안과 ‘거주’의 정의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBYUmhtbTZ0UFVnckgyalZVakZIbTR6b0RoY0ZkckN0N2RvYzZYVDU4cUVpOGtKT1loUXB1aXhaSUFXMnZmeGw0YjQzbTJpR1NZUXRKVmlsQUl3N1dyemVwckk0eDdMQmV5ZmR6dDdTaw?oc=5 |  |
| tax | daenews.co.kr | 정부 세법개정안, 세수 얼마나 바뀌나…국회서 여야·전문가 토론:동아경제신문 & daenews.co.kr - 동아경제 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE9FcWU2RXNFenNRUnYyVUVzdFVjZHdvWGJhbEw2c2VWc0NmaWh2RHV5T29iRUlyVGtseHMyRHkxRlN3RG84QlHSAWJBVV95cUxNc2phRE9Fem1ZUUdTTndwOTlpNlBXNGpwVW1MTEhDeFhiR1hpNWVFU3pkVzFaUEh2UTNSLVJxSjhXdHBHTXNGRGF4TkZTVnVSc2pGSVBSeG9ZeERnNnd5QlBSUQ?oc=5 |  |
| tax | 한국세정신문 | 한국세법학회, 16일 창립 40주년 학술대회…'판례 발자취와 새 과세 환경' 주제 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5VYVZIbGVvazFxRkNyRjcxMnk2MFY0SHYzQmNNYUJGb0E1SjVXSWtWNmRpZmc5Z1hZVmNBRlJUQ0Vwcmp4MjZUYjFZSDlqU000QWx3ZTBkRjRkSUFPTjROUy1lQnc?oc=5 |  |
| tax | donga.com | 국힘-개혁신당 “세법개정안 철회해야…다음 총선은 부동산 심판선거” - 동아일보 | https://news.google.com/rss/articles/CBMid0FVX3lxTE9NUjFGS2pzLXpPNHBCRjBsUWUtcXdSZ0RVajdvSDgwQ0FXNHI1Z0RtR3oxVXVMZDh0bTV3cU1rUnZ0dzczbVV2cnFmNFhjVVQ5bUsxZ2R3THdVcHdfakxNLURnWHhFbXVreGZranlfVEg1Y25NNlNN0gFmQVVfeXFMUHQzdkRLQ0YyOWs2VzNpNWtTSUxKRDBpVnNpdlVZR0NGQmpyZ2I0amtzNTBpZmZrVTI4T2FKZnJRTkVfeWJMUlgwTGJzOHJvYm9qZjd0MElTaHRRdGFVaGFCVnB3VkdB?oc=5 |  |
| tax | opengo.center | 2027 새해 이렇게 달라집니다 — 제도·세법개정 총정리 - 열린정책뉴스 | https://news.google.com/rss/articles/CBMia0FVX3lxTFBzSVB4MWpKVjQyLVRfbElFOVVPaVNiRjBvSVZXTnZ3XzdKRWxxZkZQUUowRnZWNENMN1d3dm5lN1J0TVhnbW5nWFBZdHNYVUpLQ2xKNVRLblBkdFZ5bmUteXptUk5ta1VtbWlN?oc=5 |  |
| tax | sejungilbo.com | 국회예산정책처, 오는 9일 `26 세법개정안 토론회 개최 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5RRXJZOHc1RzlVakJaMnltS2VRVExTb3l2UHFpeGctSGR2SFJXdFBrWHY1dzAtVW1ob0doeDFBRmo1QWFTRDFwajU4YU1PcVctb1V6YzZNVV9wY2pBYi1VOXROWFRna1UxMllfTQ?oc=5 |  |
| tax | edata.ekn.kr | 실거주 1주택 종부세 공제 14억원으로…오세훈 “1주택자 노후 사다리 걷어차” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5xUndqSndoajhCaHhQS0YtNXFndFBfZmtqTjg4WElmdFNlTGFwR3BCMmlTcmdnUjVDdFFfYU00VkJOTUpwNXk4anIzMnptcGdhVHlQMGR4YWotWkRQbWc?oc=5 |  |
| tax | lawtimes.co.kr | (사)한국세법학회, 학회창립 40주년 기념행사 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVy1RLVBsSlYyTTVYYVFHc3Azb0xMYzQ3T3FmQ2wwU2IxcnlnYks0Nzd0UktwRjB5azVtbmNPYlR4Z1JHV0t5T3BiTkNDSVNubjNpRzFib2huVmdfeDE2YU9kcURXTFlaZzVKOU1R0gFyQVVfeXFMTTRtSVVZbW1zM0NlamJIMmJ6UlNyREZsWlctVW15SmdIaHpyakItMXV2el93cFRJc21CYUZ3VnRkU0pwQUlENFE3ZkZ1YXBlU1VuLUdyT3M2VWktUGphVGNrLUNIRXJTTlRGZndkRHNxY0lB?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 수정 요구안 전달 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE5sMlFqLXdHZUlEUFdPeGFQWHlMdDYtZzR6QUNwUUZNb3dWSi16YXlZZ1pTNlpRb01zUTdlQWFZT291azFpdnZjOTI4dXk4cXZtR1BQc2dRckIwcmfSAWBBVV95cUxNTTQ3dmFxMy1LemJvQjhyVFhINVJfTGJzYXBRZUdlSG1yV1VDeGdJbHl1eTVBMUtnX3hCaE5aUnBZVTdqc1V5MnN0LXlOU1ZzTC02VF9DU1NKcmM3ekNRczk?oc=5 |  |
| tax | 한국세정신문 | 세무사회, '2026 핵심 개정세법' 자료 국민과 기업에 무료 제공 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5CVTRMSGx5SUZxZmxOeWtPN2g3X0VSYnZ1U3BXazEwR3Z4bWtQZnNfbjlvc3kya19YbzNuQnBIYVpqNTYzdUVTLXh2d2JJSEJSblFQWkplTnQ0b1RLWHh4NHp1bTE?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 수정 요구안 전달 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFAwUWVzQmFieGFSZUNxTEkteDhXSHdaMXEwN2tjX0o1TWFqaGt0VnlTQmNIX1YwRnNVbk1DVEk5UTZUZUtNSkFvVDBDdUZWVHZoN0V5cTVxc2FMS0XSAWBBVV95cUxPVF9HUnBTR25hQm1GdXFCMHk3Y3RydVgyZW9PRjAwakRfLWRYTlV5LUhWMDlOU2MwektHV0U4S1BxYUs3MUdyZm1WazdJNFVNR2xsTFNsYUdUMzVkWlpybEQ?oc=5 |  |
| tax | hankookilbo.com | 13조 증세라더니 중앙정부 쓸 세수는 '마이너스'… 재정안정성 위협 [2027 나라 살림 대해부] - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9TdWplb0NzVmZMT2lGZU9nZVg2aVVPaEtsVTJHcmdIMU10M3hWR3pYWE0wa01NdllJM2xGYXlKM2dtNlVRd2xwc3BoYmphVkZCSlRCMGFlYURwODJQb3VET1RKYkstMmJKbEFsVkxn0gFzQVVfeXFMUHIzT3RoT1cyd3ZBcTZyX3JSdkFCRkhJRGk2TDVEQ3lPSHBUNy1VU1dsbEFYNVk2VlFlRlBaTGtqQUNVbkJ5WlU2UGY1NFFHazN4Q2MwQUJOdU8wbnRVeHRVZ2otSFRaVTNhQVlHc3llNnBFbw?oc=5 |  |
| tax | v.daum.net | 미래기금 이어 세제개편...제주 세입 낙수효과 혼돈 - Daum | https://news.google.com/rss/articles/CBMifEFVX3lxTE5peXJRZ0hvRGc4WUxsM3p0UjBpVElKWXd3ZEVKckdYTVpJbHgtZ1ltRzhEdkZhRy1BNHZGQUJidjhGTkNhTFBiWFB2Sm5abWJWajBzT2FWakxxUnNFOGZDak03b3RTTzB6MkxvVVZzdE45NmlpMGl1MmhoZWI?oc=5 |  |
| tax | karnews.or.kr | 실거주 1주택자 종부세 14억까지 면제…종부세법 개정안 국회 통과 - 한국부동산뉴스 | https://news.google.com/rss/articles/CBMia0FVX3lxTFA0Z204U01RV2E2RVFPQVVwRDVuclVkbkYyTEt4aGlLMkpvZ01fOXN0d1NweUJUMVF0VTg3SXdINkZ4YmF3UkhnV0xHZUFtY1dKQjBZQzh4bk5LUERZUm44OHQwUGJPdUpqb3J3?oc=5 |  |
| tax | paxetv.com | 용인시 건의 반영된 세법개정안… 국회 상임위 통과 - 팍스경제TV | https://news.google.com/rss/articles/CBMiY0FVX3lxTE43VVVfcGVXcW8tVjNwOWxvM3FQSUYxYTJIRUhwUzdMNzRocVJsOElDSnd0MGw2ekxhS0pvT0EwSDlMVUlPT2tHNkozNmg0ZmVzOHFmZjV1ejFadl9jQTFyY2ZzVQ?oc=5 |  |
| tax | everynews.co.kr | 국힘·개혁신당 '수도권 주거 혁신포럼' 의원들 "부동산 세법개정안 전면 수정하라" - 에브리뉴스 EveryNews | https://news.google.com/rss/articles/CBMibkFVX3lxTFBFN2ZhWEk2ZTZqcnNhTWdaY0g3WDl5V09BWkkzZ0EzOWFWdVJPWDlPd1ZNUDZoUGhVSHpnSE41b3c5eWhfVUdESFlzNGhZdzh1QVJLUlk0aVF3cmZJSHNVV3c5Z3hsTnBSbWV6YmxB?oc=5 |  |
| tax | sejungilbo.com | 국민의힘·개혁신당 수도권 의원 모임 “정부 세법 개정안, 국민 이사 발목 잡아…4대 원칙·8대 수정 요구” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1GWWZObzhTMTA5b2lQbjdNQkFZNTQ1cmlDeVVWbEZHWVk3Y3JjNmk2Nl9MbTFyOG5UcTdNYm9pd3V2TWQ5TklVRVhRTzBhaVZ0b2J4RTl5TGczWVJJcUwxQWEtSFRvcVNCaXBVUg?oc=5 |  |
| tax | bukbuissue.com | 지방소비세율 25.3%→40.3% 인상 등 지방세제 구조개편 입법절차 돌입 - 경기북부이슈 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE5aN1FqVDg1Q0dJeE1XRUlSYjEzV0YxeWhPcVlOZl92VGxnN0lRSzAwZmRaelVUYzdEUXpxZkFhVTFKYVktWlE?oc=5 |  |
| tax | contents.premium.naver.com | [2026 세제개편] 지금 안 팔면 세금만 4.5억 더 냅니다. 등록임대 아파트 매도 골든타임 총정리 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMiigFBVV95cUxQWDlDRG51cXFJa0EzNEE4QzMwY1RIQ0IyanVjZ1V2ZG14Qzd5a2x1Z3lZRnU1b1Y2N3Mtakx0eUFHTVhnODNXNWlJYzVrVml3aFJmUzhiMmJSLTNJRjZCblBkRmZhekwyTjBtM1NOTkplVU01QkZ6NnBucnBZTnNrXzZ4Z3E3TktILUE?oc=5 |  |
| tax | newsnjoy.or.kr | "법 지키고 싶은데 방법 모르겠다"…개정 세법 앞 해외 선교 현장 고민들 - 뉴스앤조이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9hU3p2LTdMRW9YcTVfbkxPV1BnUlJORUt6V0ZySFFtT1dJUXBZbGFwbkNCVGJIbGNMc2NvX2h1b3VTYzlCcWFMamo5Rk9iNFRGQ2VvSThsS05MSFktV05ma0U1LU5LOVFRSWVMUlp3?oc=5 |  |
| tax | news33.net | 국회예산정책처, 9일 2026년 세법개정안 토론회 개최…세수효과·세부담 쟁점 논의 - 창업일보 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9idnJUV05GRGV0LXQtZU1sM3lDTUdGeWJnek1HRFE1M2RVV2ktdUZaVWRZSFpoa1hBR0NINmg4ZFVkbTZmYXpic01PSEtIZlNxTVdBVU5oN244SWVTZ2JMVzhqb0Nqb0Zn?oc=5 |  |
| tax | wikileaks-kr.org | 국회 예산정책처, 9일 ‘2026년 세법개정안 토론회’ 개최 - 위키리크스한국 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBHVm1IeTZrc0NYZTluU2tjakR2d2Z4WEFrRzRtVzg1bnVkNlNKRTZobnhlV1BCY1VDc1ZSMDkwU0JXRWJUUGpYRFNUN01zYWM2dC1VVGdFbTB5Mk4zQjlHMklBRDYyNFU3MGNZZlE3Qzc?oc=5 |  |
| tax | m.ignnews.kr | 고동진 의원, 부동산 세제개편안에 강남구민 의견 반영 촉구 - 강남포스트 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE5xU0FuX2xzZWJrSHU3a3dQampWd0ZkeVpCSG83eGVodnJSbmdlb0dJSFdQcVU3T1VydGEzTllRMWg4Rk1FcDNEYjEyY21BclR0MGoxNWZrbW5WUHZLVzFhcjhjTQ?oc=5 |  |
| tax | sisajournal.com | [시론] 얇아지는 국민 지갑…세제 개편이 시급하다 - 시사저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBBejFENjJkRUJuM2NISVB4ODhOXzZuQ2dpSzFKSWlCcWJzTkRZdmJSSFZNOEVSOC1OOEgzdElialZDSk5ZNEw3LTNMekxaeGlPdDB3TndFLXVzMHJkNDlndnhrdTlOOGlCMlFPRl9kTdIBc0FVX3lxTE5WeXpkNmRHRFV3bUlKZTU0VXQxSVdUZWZnYVNnbjVVSlVLb0VCclg2UXlUYldLc0VIMlRmTWc3MGZEWXVNTElGTVlLdVJBbFJHaXhkekhSaFFIeGpjUnhEUlViMTVoOXZuVTBMTHc2cG1CV1U?oc=5 |  |
| tax | m-i.kr | 주철현 의원, 임업인 세 부담 완화 위한 세법 3건 발의 - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBCWFBscDZNY2R3VHprNVVDcXhrS09xTHowQVJsb3ZTRm9aSURjYW5xTFcxVW5KbTdPejk2Q2FSQ3pzd2NrcWVBTDRJbTdWc0pfNEQ2OU5FRDFVbHFXc0c4OHdUWXU?oc=5 |  |
| tax | jodaleconomy.com | 중견기업 돼도 감면 이어준다더니…수도권 제조 중기업은 처음부터 빠져 - 조달경제신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBUNDkzS3JTN013WXdfcVV0S3JkQ3Itcng1UDF5UWFCMTQ3cWp4ZlBqUVZIXzZvUGZuRVJlbmxSajVrZGx6WGVKSzV0Rk1YMFZQeW1uOFFQYUo1NHN4cjg0VkJTWmxVVUpNNmZ6SGpB?oc=5 |  |
| tax | 조세일보 | 여야, 부동산 세제개편 우려…'실거주 기준' 의문 [토론회] - 조세일보 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFB4c0QyWWRWeUh4NXhqWVdaWHlVdG1UTVN2V3FfNFFiUFN4dnIwcWU0RGRLV1JkV3lRRTlNYVNVQWhXd0IxMEM2bWR1NDd2aWhUS2tSYUZaR3gycVJjcEtZ?oc=5 |  |
| tax | christiandaily.co.kr | 샬롬나비, 세법 시행령 개정에 “해외 선교비 과세 우려” - 기독일보 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE5rYk12WWY2QzY2SktqY0s4UDYwTnc4azhpcXBpRDhienBKS1E3Zkprc2VwUklIal9pRGRKcW1CdmRSLU5BTUE2UmdFUjYwYjlHbVo0VWhBWdIBXEFVX3lxTE1QNE5tWFA0cWJLaEdOa19PbzVFNDQ0ejhuTzdXLUdWVTlaSm9YejZtV0hJb0E5ZkdBeEY5TC1QN2ozOE1YRFhWdjJUMUxGMll2WVpLV0cwcWNFSWZi?oc=5 |  |
| tax | pressna.com | 종부세·장특공제 손질한 세제개편안, 국회 재경위 통과 - 프레스뉴스 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBRUEVXeHNLU1J5YS1HcU0tSU1YbUpvbUJNdTh0NFl6blFTVXhTY05WRWdPSWw0Y1owZG5WOXFVckxXZ1VwQzBrejJRZmxJdEVMaWNCN09mQVBvbnZ3SHp6R3lBb2IxUldpY3BXVdIBUkFVX3lxTE9BbzdhbzNMUjV1NVQ4SDFlMmtKUUNVMVhyVm9ERmNVT25ub3JqZ3I4YlBIcHRmRmdoV1M2dndWd2MxYlNCX0VaS085aHp1dmUxa0E?oc=5 |  |
| tax | 머니투데이 | "이미 수정안 냈는데"…'부동산 세제' 국회에서 어디까지 바뀌나 - 머니투데이 | https://news.google.com/rss/articles/CBMia0FVX3lxTE16ZmppRHE0RjRpSmgwYjRDNmhRbW1RcWFpMVp0ZmxWZFFwd3JNTENEZXBoOXRjYmdvSC04czl2X1JvWGtCam9EOU1KcDJNcG9WV04yanBBRzJVV21ScERrNk5lYV9BVzgxc3M40gFwQVVfeXFMT29XbThHTUUydjVZaTJpdjJOVHA5TUhfaUNyLXhKMEpTQXRmcGxsZ3pBMmNNQklja2VpcDFIVDBvQS1rN25GbDE2TFVmRUtIYnZ6MWhCajNWLUk3a0xHNm8tLWJvUzhvdC14Z211b1hTcg?oc=5 |  |
| tax | go.seoul.co.kr | 2021년 세법개정안 발표 - 서울Pn | https://news.google.com/rss/articles/CBMihAFBVV95cUxOeUFuYjJpWmhoODd2R09VeHJFNVBqM09kM1MwX2k2OU9OUUxfc2RZV2VfcE4yY1EyemlVN29pcXRrUHI5WHh2U19FalplQWFqMmxiWXY1QU9QQThCRVlFRklOSEpWb2N4UVc4ejlFdEhpcGpTSnY4MTkxMkU4ZU5XTjhSaU0?oc=5 |  |
| tax | newsis.com | 세법개정안 관련 입장 밝히는 박수민 의원 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1zU1RabUZhMDVpYzNPUG8wXzk0UEtlSXp0d1FCR3hxSk5SQ080OG50SG14VElTWGlPQ3QxZWVSb21EWkNxdjd0dHNIaWFwNFNraDl5V1dRTkYweGFDb292cQ?oc=5 |  |
| tax | ulsanpress.net | 윤영석 대표발의 민생 세법 개정안 5건 국회 통과 - 울산신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9Fd2NYaWdRaGg2X0M4OVo0ckNsdUxJbU8wWXBqUWNYNllBbkpqMWJXeUc0VWJ0WUE4ZDVPZzAtQm9mYnZxQ3h6S2s5eGxIRlRpU0s5dUFjSEc5b1BmekNuN2J1WGVZYzdkanA5WW9n0gFyQVVfeXFMTkctalZ0MG9DZ1BIanlmNXBtZnJteV9BbnBXdzlxVmdWNE9PVG9DbG80MTVTZlE3ZkhsRVlKSF9mWEVKWXNvU3MtVzJoUDFPa3RGWm5KZTJJcWpEQlc2VmlZemJnNUZSRnpQbjhVS1RBekNB?oc=5 |  |
| tax | ignnews.co.kr | 고동진 국회의원, 세제개편안 보완 촉구 - 강남내일신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE54XzItSHlHS3phcWJ5cDVhaGxZNWVBdVhVNzRyRHRnYTZXZEtTMkFTeXUtV1lraC16bUJqaURfMUhycjhNM3daWjNNUkVpd3dUV0VweUZTeWZieUxyMXlqNkQtMUtlWnVCX0p3?oc=5 |  |
| tax | news1.kr | 與 의원에게 정부 세법개정안 수정요구서 전달하는 수도권 주거혁신포럼 - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTE8yMmtWY0ljQ1VvalBiZ3dkbzMyZVRnSE05QnlVZ0hab1dvZXBVNHRSOW9iVUtYWWwwMjFFZTBTTXFSSUpqaDV6SVN1QQ?oc=5 |  |
| tax | news.sbs.co.kr | '실거주 1주택 종부세 공제 14억' 국회 통과 - SBS 뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1Uc2NmejQ0bUNwcWs5dWlyT2J2RE1lNjZESTZFRG9BTUpmNkw3dlEyYzF3ekVsajNWZmRLbU94T2F5eFJRdlRLSTNPY2kxTTM2bUxFT3QtaUo2UERadE12bnNFNkh0SmZXcWfSAWZBVV95cUxQc2tadHFtTkszNzlqVUFOTHZzSzNHSlhJUURWVXRBWlpNZml5LXFYemtLSktHVGE1SjAyM1ZhVmd1ekllZWdkdG9HUy1IQ0I0VEU2Ti1YSFFsLTR2UnRvMEhwa2t2M1E?oc=5 |  |
| tax | ppnews.kr | 세법 개정안 통과, 자동차 출고 시점이 가르는 법인차 비용처리 - 검경일보 | https://news.google.com/rss/articles/CBMiZkFVX3lxTFA4QUs1R2sxWktKQldrSkloNVNOQ1E2RkJadjlRQUdpN3ZjYUwxUWhIdnFMcF9XVWdJX2JSWXlySk53cWNESU9PaFZubG9vaFZPUXdubTRZT1pLZ1RJS2RLNGIxaktPdw?oc=5 |  |
| tax | newsis.com | 수도권 주거혁신포럼 재경부 차관에 이재명정부 세법개정안 입장문 전달 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE8za0JJZW5DemVTbVFVNDFicG5uN3FwUl9mTVlkWkJGNTRkOG14TlZzZ1B5RkQtMzV5Yml6SkY2bGp5bTcxSUxWUDh6SjdPZ0lILVdnRThkWXItalJXeFpkMg?oc=5 |  |
| tax | mstoday.co.kr | 보유보다 거주…종부세·양도세 판이 바뀐다 - 엠에스투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9fejAwYy1DZlg3V0hIdld1ajd2YTJ5dW5TbWhDTUhXdC1odzJnY1lJbHFFbF8tR0JkTWxaZUJHNWVBQllxOHY5aEpDcXpLejNjOGx0dV9mS2Z1Z1BNeVZ2dFBJNGRidGVGQi1DZNIBcEFVX3lxTE5LOU94dllhVDJUanJGaVdrZFNOa2JKeTQxRGxvdEV0OVp0QlVTQVNNNlR6S25OMUpwRDZtcXhrMDd5aVduWFlUT2NEOWZvdVFwa1M5aVhjdFB0Y0hOSUFjYmIwekcwMjZEbWZWc0lHTWI?oc=5 |  |
| tax | newsis.com | 수도권주거혁신포럼, 이재명 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFAyWjFiZlRDZjVhTXV6Zjlmc0tjMGI0N0VnV01MUTZ6ajlEc0hLaE03dVZJclU3ZnBZcVRFRlZTRFg4N0EwVTlBb2M1ZzZXN3YtV0QybWUwd0FROTdaaUFYRw?oc=5 |  |
| tax | m.ysnewspark.com | 윤영석 의원, 서민보호 '5개 민생법안' 국회 통과 - 양산뉴스파크 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBMcERheEx0RkRHaldhejlXeFNfZ3BBcDV5YndodmVOZFRZbGpuZTBRVnNSM1B3SU5tdTdPWDlTMFZxSEg2M1pNWm5LYzJrbEZwenoxSmd2MGsteEpIN2s4Y0tIb2thWVRI?oc=5 |  |
| tax | sisaissue.com | 이개호 국회의원, 임업인 조세 부담 완화 위한 세법 개정안 발의 - 시사의창 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE44RFFsYXFzQjdnZF84OFRTZnh1ekFHdHJrVkV5UGludnVqODY1bTJKSk1QLXlUaFJnVnFldW9ncWlsQllLdGdqdG1heG9ycTZWYThrMA?oc=5 |  |
| tax | newspim.com | 野 수도권 의원들 "주거 자유 제한하는 李정부 부동산 세제 개편 수용 불가" - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFA3STdKZWkyUHFCU2ktcDMtX1JuVWdjSjhsbFNNZ2RWbDZKNVBsR1owWC1TSUgyRWxneFlLa0JuMEQzOE5LcW5QZDNzS1BuQ1M3Q29FQnpPeWlDdTJL?oc=5 |  |
| tax | homedubu.com | 2026 세제개편안 재경위 통과…월세·청약통장·종부세 달라지는 8가지 - 홈두부 | https://news.google.com/rss/articles/CBMiQEFVX3lxTE9fTlZxY1FLSEM0VWFlMHlDMWhVRUdrZzBOLWt3UW5JdUJlV2prQTVYeTNzOUMyWFNZdTlJSmR5SWc?oc=5 |  |
| tax | asiatoday.co.kr | 해명에도 커지는 지자체 반발…‘교부세 개편’ 난관 맞은 미래대응기금 - 아시아투데이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5OZkE4TXprRm5SZ0NJc3lOTk9tU0pwYmhRbDByZzRfZUxnVzZ4Qm1JcGstWDlWaGJGUTRHUld2Q2g1R2Z3Tkg4eFdoTVA2dVV1NTJRdGoxNXdNalZtLTdwaTZSUDlwUm03SkVsOE5n?oc=5 |  |
| tax | news1.kr | 수도권 주거혁신포럼, 세법개정안 관련 기자회견 - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTE1XUUJraHhFODhSZXJ3ZkxnTGVoc3hKODhJamRKVmo1N2dSUWVjaHhfOFBSZHdzdDIzMmVZaFVvUTVROHNRSjk5c2tIMA?oc=5 |  |
| tax | onseoul.net | 고동진 의원, 이재명 정부의 부동산 세제개편안 관련 강남구민 의견 국회에 전달 - 서울자치신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1BWW9URzFQSURrQ3RaRGVXWE1XeUM3LXhqTXZVNDB3WHRkaUxNMURkNnNHczh5ei1yU0VNU2FHYjNwQWRjN2pEQnV1Q3dDWll4Vjh4czlhLU1ZZndIdXpfQTNaTkU1ZXdH?oc=5 |  |
| tax | hani.co.kr | 부동산 세제개편 확정…내년 서울 아파트 ‘급매’ 쏟아질까요? - 한겨레 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5nVE51TlhpcGh0d2pxUUtpZUU1WGtlcXZETS1BMGhjSWlucXdDQXpGSXpfQVJ5VXNkdFhnTVR0VVp0dTZzMGZ4d3FyT0pvZE1Ja0JQVkF5REEzRlBJSkdXeUZya3NYbGhh?oc=5 |  |
| tax | suwon.com | 추미애 지사 제안한 지방세제 구조 개편안 국회 입법 절차 돌입 - 수원신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE0wNzAwdTRPSEJuYmlseURxMU1ZcTdCNHBWNURCTmF6NHJwVlhHNnBaT0RTMlREZkNRZ0V1VHh0XzFDa1BrMDRtanRnbU42TmI5QWpqRnBDNzFyNXR1dUtEUjRfSFNCdw?oc=5 |  |
| tax | yna.co.kr | "국세청 세법 개정 건의에 재경부 80% 퇴짜…재탕 174건"(종합) - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFB6UUFHY0dqdE41eEpQMml4TE1fRDI3aVcwMG5IMTlmZGxyWTJrQUdPVURyLWFkRHo2WXQzUjFaZzZYYnFLS0I4UHZRS1VwVDQyeXUxUmRlYk1sQzDSAWBBVV95cUxOeDlrTWJMLVFFUHdRdGFKSnZYenV2UWl2UnZxTUtyamE4YUNfSjVfSzNHY2U4eEQ1X096RGc2aE9BN3dMUGlnaE56N1I2c2c0bkZkVTR0a1lJR1pUQWxUSGk?oc=5 |  |
| tax | sportsseoul.com | 국회예산정책처, ‘2026년 세법개정안 토론회’ 성료 - 스포츠서울 | https://news.google.com/rss/articles/CBMiWEFVX3lxTFAxY2luMmRVY3NUUEZNdkVZQzVPUURuSXZYRW1uU3EtLTFRcXRDUGp6WTgxX0o2NzNaamducGdHbENLYlY4bU1iOUZHNThXUnNaMGMtNHU1S2U?oc=5 |  |
| tax | 머니투데이 | 비거주·초고가, 종부세 부담 커지나…세제개편안 '줄다리기' - 머니투데이 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5UVmVKX1pEcFBFWjJZOUJjVXp2Q0h3VGEtX0ctaFhTVy16YUY3X0s1R25NS1ZTNVZwa1BBMUZsWl9DVDlYcVAwRGk0ZUJjLXVtN2o4SVdXVE5PQWZCVFFkOHFvU2ZoQnZ6c0Zj0gFwQVVfeXFMTkZzMlNObW9JdlB1QUZqQXZOSDJzS29iV0dkaUMzWnFaLURGdjRQek9uYV9GYVVVcHBldXJrLTQ3VEJmZFFod0Y0TXpGTHE3ZXFrYkZPZ3NQWjRsclhFSGFnNEdMYk90YUdSRjM4NjUwTA?oc=5 |  |
| tax | newsis.com | 조 의장, 미래대응기금법 등 예산부수법안 49건 지정 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBJbEhPcURCbV8zcFVpNEs0TFp1Um5CYmpzcEpuU19NNEVtSDdqRC03TmNpMUp5TFI2ZWFEeXN6bmNqYUpoVkhUMF9UNmt2UW1WUkNfRzh6ZEE3ZEZCeC1nb9IBeEFVX3lxTE96aENPcU1CY29DODd3WWYxWFhFNlZyNFdTU2lnSlI5Z0xOelFfMEM3VlBocmZNUFFEUy00eDFmRnVkSVhWcUZUSnNPTV9kUkpYSWRzQkpyZ1NRQWcyM1A2WXlaTlN4NUZ3Wm43ZllmNnVvY1BjYVRTNw?oc=5 |  |
| tax | kairnews.com | [운부쌤]2026 부동산 세제개편안 국회 통과… 장기보유에서 실거주 중심으로 과세체계 전환 - 한국AI부동산신문 | https://news.google.com/rss/articles/CBMiTEFVX3lxTE9yLTJ6eUhhNnpaNmZONXp1V0QyNVNxb1E4cXAyZTFwYUk1SVpRdzVpSjUxX3VxSElwU3Y0SnRHVEM2alBBNVRJQTZoaFU?oc=5 |  |
| tax | hani.co.kr | 조정식 의장, 미래대응기금법 등 세입예산안 부수법안 49건 지정 - 한겨레 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1GaDNiYVFWVnZRNnc4bnRlQ3EtZDVob1pia0JGc184V1k0c3RRLXRsWE9fSURGT09vX3FBNEI5Mjc0UkVDc2oxdmUwOHVwdFdGdE5wdmpFQjFrdnpWZHhjUTFZUFNWU3k3VzlONmJ3dHVyRnNs?oc=5 |  |
| tax | suhyupnews.co.kr | 수협중앙회 "수산부문 세법 개정안 국회 통과… 5,427억 원 세제 절감 효... | https://www.suhyupnews.co.kr/news/articleView.html?idxno=41062 |  |
| tax | kyeongin.com | 지방세제 개편 팔걷은 경기도·국회, 내년 상반기 성과 관심 | https://www.kyeongin.com/article/1777811 |  |
| tax | christiantoday.co.kr | [특별기고] 해외선교비 관련 세법개정(4) 선교단체 과세와 회계관리 | https://www.christiantoday.co.kr/news/379580 |  |
| tax | 한국세정신문 | '국세청 세무플랫폼 행정지도' 국세기본법 등 11개 세법 공포 | https://www.taxtimes.co.kr/news/article.html?no=278367 |  |
| tax | sejungilbo.com | 세법 고치는 속도 10년 새 1년 단축…"납세자 패소 땐 더 민감" | https://www.sejungilbo.com/news/articleView.html?idxno=61657 |  |
| tax | biz.heraldcorp.com | 세법 개정에 세수 11.7조 늘어…종부세만 12.6조 | https://biz.heraldcorp.com/article/10975801?ref=naver |  |
| tax | thevaluenews.co.kr | 국회예산정책처 "개정세법으로 5년간 세수 11조7427억원 증가" | http://www.thevaluenews.co.kr/news/view.php?idx=204587 |  |
| tax | sisajournal.com | [시론] 얇아지는 국민 지갑…세제 개편이 시급하다 | https://www.sisajournal.com/news/articleView.html?idxno=397855 |  |
| tax | ftoday.co.kr | 국회예산정책처, 개정세법 세수효과 재추계…5년간 세수 11.7조 증가 | http://www.ftoday.co.kr/news/articleView.html?idxno=372393 |  |
| tax | 매일경제 | 세제 개편·재초환·월세 뉴노멀…이런 부동산 시장 세계에 또 있나 [부... | https://www.mk.co.kr/article/12245370 |  |
| tax | newsis.com | "정부 믿고 8년 임대했는데"…임대사업자들, 세제 개편 헌법소원 | https://www.newsis.com/view/NISX20261229_0003928162 |  |
| tax | metroseoul.co.kr | ‘스텔스 증세 해소’ 세제개편 아젠다로?…與 정책위의장 “소득세 물... | https://www.metroseoul.co.kr/article/20261229500465 |  |
| tax | news1.kr | 세제 개편에 서울 아파트 월세 매물 증가 | https://www.news1.kr/photos/8283886 |  |
| tax | segyebiz.com | 보유세 부담에 월세 전환 급증... 세제개편안 발표 후 서울 아파트 월세... | http://www.segyebiz.com/newsView/20261228504523?OutUrl=naver |  |
| tax | news.sbs.co.kr | 서울 아파트 월세 물건 20% 급증…세제개편에 집주인 '월세 전환' | https://news.sbs.co.kr/news/endPage.do?news_id=N1008912079&plink=ORI&cooper=NAVER |  |
| tax | fntoday.co.kr | 8·3 세제개편안 이후 서울 아파트 월세 물건 20.1% 증가…전세 증가폭의... | https://www.fntoday.co.kr/news/articleView.html?idxno=411827 |  |
| tax | bigtanews.co.kr | [세무, 아! 그렇군] 육아휴직자, 세법상 '상시근로자'일까 | https://www.bigtanews.co.kr/article/view/big202612170004 |  |

