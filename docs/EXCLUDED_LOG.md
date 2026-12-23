# 필터 제외 목록 (EXCLUDED_LOG)

생성 시각: 2026-12-23 16:47:47 +0900

이번 수집 실행에서 필터에 걸려 빠진 항목 전부다(2026-10-29부터 — 규칙과 사유 코드는
`docs/FILTER_RULES.md`). `excluded:…`는 정제 파이프라인(`main.build_data_json`),
`collect:…`는 수집 단계(각 어댑터)에서 빠진 것이다. 여기 없는데 안 보이면 필터가
아니라 메일·화면 표시 조건이거나, 그 소스가 실패해 전일 캐시를 쓴 경우다.
**과다 필터링 점검용**: 실제로는 우리에게 적용되는 항목이 있으면(오제외)
`sources/_config.py`의 해당 키워드를 빼거나 예외 조건을 추가할 것.

- 금감원 심사·감리지적사례 중 FSS/24xx 이전·공개번호 없는 행: 178건 (제목은 남기지 않음)
- 네이버 검색 결과 중 카테고리 미분류: 1603건 (제목은 남기지 않음)

| 사유 | 건수 |
|---|---|
| excluded:blog_community | 1 |
| excluded:category_cap | 17 |
| excluded:category_cap_tier4 | 2 |
| excluded:company_event | 2 |
| excluded:company_self_activity | 5 |
| excluded:corporate_pr | 1 |
| excluded:doc_variant_merged | 1 |
| excluded:duplicate_exact | 4 |
| excluded:financial | 5 |
| excluded:foreign_news | 4 |
| excluded:foreign_tax | 18 |
| excluded:industry_specific | 7 |
| excluded:local_gov_petition | 1 |
| excluded:manual_id | 1 |
| excluded:no_regulatory_signal | 91 |
| excluded:non_target_tax_subject | 1 |
| excluded:nonprofit | 1 |
| excluded:opinion_piece | 1 |
| excluded:org_staffing | 2 |
| excluded:other_industry_tax | 4 |
| excluded:reader_content | 1 |
| excluded:related_news_attached | 2 |
| excluded:similar_news_merged | 112 |
| excluded:smb_only | 2 |
| excluded:standard_setter_governance | 1 |
| collect:event_announcement | 34 |
| collect:incident | 1 |
| collect:law_name_mismatch | 7 |
| collect:no_category | 294 |
| collect:noise_keyword | 3 |
| collect:non_kifrs | 33 |
| collect:old_year | 8 |
| collect:out_of_scope | 203 |
| collect:out_of_window | 183 |
| collect:tax_subject | 65 |

## excluded:blog_community (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | blog.naver.com | [新회계제도 시대 개막] 삼성·SK, 주주환원 재원 9조 '증발'…FCF 셈법 바뀌나 : 네이버 블로그 - Naver Blog | https://news.google.com/rss/articles/CBMijwFBVV95cUxNR0k4RDBVUm81cDgwcnc2WkpSTkNaOUJrQ2h5dVNTdHMzQUtJU3poeTlWTW1OYWhYVzZObFd4cEViN1kxSEVYUnRjeTVxVXRmUEREWGlYVWlFY0xWTFVMZ1lJQWdUejgxeFQtQ0ZadFJOTzY2b2xsX0piSDhXOVRkcjh3QnI1STNydVFkOVBOaw?oc=5 |  |

## excluded:category_cap (17건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | tfmedia.co.kr | 회계기준위, ‘IFRS 19 자회사 공시’ 국내 도입 않기로 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE1uY3NwYVpRRFByS1AxeGNkTmpsb2tGLVVlSUJxSEZrRTBoOGVuU2NFSzBaZ2U0VEhiRGNtMHVZUlVYd3FJcVB5NXlIYXQ4RFFidEp3c1BQdDlGdHNYZDdhRGthOA?oc=5 | 뉴스 카테고리당 15건 상한 |
| kifrs | crowe.com | 2027 K-IFRS 제 1118호 시행, 준비상황을 점검하세요 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTFBpVlhvZndKRlNqZE9hZzFIUDFBVDV5MTVWaVlQWjVBV0kxWk9nNXVSN09QNlV2ejNubXFPX2w4TGZvckM0MWg1bnN2dXdiekt1TUFGa0FXckI?oc=5 | 뉴스 카테고리당 15건 상한 |
| kifrs | crowe.com | 2024 회계연도 감사前 재무제표 점검결과 및 유의사항 안내 - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9PMGFBdkdxUDFfUlpCVEw2YUZmQkNpSjN1Q0FuMnltZDBWbVFpMHlteTNiSzBrSjIxRWxDWUZSVWYtSHc2UEVnVW83WHVKN3Z5TjVSOWhUcW4?oc=5 | 뉴스 카테고리당 15건 상한 |
| kifrs | biz.chosun.com | 내년부터 K-IFRS 1118호 도입…금감원, 기업에 사전준비 주문 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxPem92cmstLVM2NjhYa25fWHlES3J3TUVqeVhTY3NLQll6UzlHZEdXQmpEaExhNjNyVnN6b1ZBX3h4cVpxZGdoXzdjTzZpUGRITTg0SUE2YzZzX1EwX0MwYkkybTNXM3N2dHVXZE4zaklpTTRpQlVSdUxMbmtVZE5HVlJPTmVlQ0Jv0gGcAUFVX3lxTE9DSDQzaEs3Uy1kRTEtZ0QwdWRwMzVPdXpWMTdlT1JpaGVrejNyMlIwZXg3cFdGTGlqb0lZVmhMZkl3djNuNy1BbE5FTVRxRmYwdGdveHY1X3hRSVFLSFdDVmVJaEE2TE5YX3lpZ2lPTFdpZWN2YTIyT1JIUWwzOVpVRU54RDRFa0Q2OWYtZWZlQ0VzMC1saXZlRUNUTA?oc=5 | 뉴스 카테고리당 15건 상한 |
| kifrs | biz.chosun.com | [단독] 10대 그룹 CFO 내달 회동…국제회계기준 발언권 확대 논의 - Chosunbiz | https://news.google.com/rss/articles/CBMihAFBVV95cUxPbm9pdFYyUTV6YUU2ZkpEdVFVNmwyOXcyeF9TV3dMazRZdTRsMEJvYVNrSlJpSG5oODZkb2lJQ0tsRGNjbktXXzZkdlJTalNiYWJBVDhrUmktM3FUT2k0eWJ4SHJBdHNCdDVnNmUtUklSWnVsOU01X1NLcjVqQmhiRHFZNk7SAZgBQVVfeXFMTlVZMGMxWGMwdXg3SktMZ0JMSmZacFR1Z0g2WlFBZXZscVBvck9qYmdDa01qMFlJUEVCNjhaX1VIMkVKdkV0OERYYkRpWTdkQU96SDEzX0NXbFppN0hUMG9waHlEbHdwd05YQXM5UUZXV3J3cno2TzZpNjBhcG9zaUwtQ21zU05rWWdYVExsZFJlOERuQzNSSzI?oc=5 | 뉴스 카테고리당 15건 상한 |
| kifrs | insnews.co.kr | 금감원, 내년 새 회계기준 시행… 기업 준비상황 점검 당부 - 한국보험신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5PTnlLYzlLQklteE1MaW50MjZwRV9RQkRtZDAyal9rdVpCc1pvNXk0M2tCS2hLOVpFa18tVDFmd0VQTDh6bmVBZGR3dkdIU1VFR0ZrWWFrOFpRRkZ1a0Z1eUxsNG9UOG5ncjZF0gFvQVVfeXFMT3dydTBxd2xRSzI3ekVzdF9GVEdtakV1TURuT0VTOEFSbkloTURQV0UzX0F2NWk2MVFqYVBFaDdZN0M2V2xTOGhwR3N1RTB6QnNWUlhNLU9RNkVEbUpmZk12cXlUb3NXUmJJc2dWcFFn?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | edata.ekn.kr | ESG 공시 의무화법 여야 접점 찾아…연내 처리 가능성↑[김연지의 ESG 오답노트] - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9OQmhVTlVGWlpiU1NzRHhoS0J3aTNvejBiSXFHc2J1aDVPSURBWVFqaTVXZXFoVThVLU8yd05mcWJHMmo5bXBnQ3pXWlduQ21EbVhIbFlOR1VNS0M3bkE?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | m.ekn.kr | ESG 공시 의무화 코앞으로…기업별 데이터 관리 ‘제각각’ - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9Gay1aWXhnS3ZmaXhNRlRvTkR6NkhYeDFnTVJhM1RLSjlzb2NWVHhzWkJEZ0VBbVpteGJONXdkMHYtcVRfd2hMYUZTc2lyLVIwVkJjV3cxX2dDc28?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | lawtimes.co.kr | ESG 공시 의무화를 위한 자본시장법 개정안 발의 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBQbDYtUmVJRTdtZEdKYjJiSWxZN3lwUUM0Y1lXWE9DUkVQV2dMOXltRFpaZXBHUnRFZDNXXy1TTnRFd1pFSDRUd2YzR0ozc0VMc1dVVDl0UUJTcVp4MWlPS29BQWMwcVRGemNpd3B30gFyQVVfeXFMTl9nQ2ticnplUnA0Nm95UkVTUlBQaUJPX3NtclgwU3k0LWJWYXFSdkZOSDVBZjBfN29XZnlYcWJHUWxqR0FnUVEwU2plQnQ2WmN1NTRlT1B1b0JDWk83dlZ6VHJvbEhOdVNNZTctOUd3TWN3?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | biz.newdaily.co.kr | 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 | https://news.google.com/rss/articles/CBMie0FVX3lxTE5PLS1zb3pHZ1JPaUpPNDNFSGxhQ0d4eEpGWTdRcGU5bXV0TmcwY3BPZERIVllZYlJacThwd3lwNTV0SVZkOVFyNFZfUjJTT1NRTDJ6NzRzVGcwSWpua2k5dzktSGNFSUd3LWowRTlGbmdsMkFnNFd3U3VuSdIBgAFBVV95cUxNYng5RFd4YjFudHZQNlVYYUVFZkRucGNXVzBhRDJOOW5ZbHR4ejR2SmI2M0ZtUzRocW9nZVpoeDIxM294OUJ6ZW9Sd3YybG1jR1c0dmx1M2Nkc0JjR2tzNmJOTDcyZE1xdGtrUFh1dTNOYVhodjNja3NlV1luRnJfaA?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | womaneconomy.co.kr | ESG 공시 의무화 앞두고 기업 실무 점검···상장협, 대응 교육 강화 - 여성경제신문 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5EQ01FU3hUMFIzMFljSktfbnJRVHEzaTJoQ3MyTV8yYTBDeW9IN1BnN1dzWjJUaHlKMU1ETHNId1Ixc1VSSnRIU2RmWEQ5NXRhWWhwZnpjOXhTRHNvOHhyc2RyZk5aSGdGZ0FYWml0QXBKZWfSAXdBVV95cUxORHJkdFQzVVNjXzJjR1VKX2NlRTJpOF9Ea05CeDZqRHNhUVFqMWQtdVlUYTczUVF4VDJBM1JDSkxBOVpaVTl6ZHhWSDRlUlpDaF9Mc1B4dllzS29mYm5fM0JhRndxalVBSnZJcE53RXVheDJpSml6OA?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | netzeronews.kr | 'ISSB 공시기준' 50개국 확산…한국 2027년 적용 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE02T0tUOC1hUWJtM0M5bTEyTzAwS0U4ekZmNTFuT2JsV3FFNkNtb1NUNDlRdlRkNkdkbFotZGE3MEZncGowY2ZrM1lvS1d2Z3djZHJfOGxUMWJLTFgzcXlweHFhSUM0OXJRbXfSAW5BVV95cUxQOV9tSkFGY2w0VGQ4b0dRUUZ6anhvM3R5S3lpZVpzc3NMRmZSeUZzTEFIRGNQbW5PS3FnSkEwcHdFcWxfeHBvdklsYkpmQnAtV2E2a1htX2p5eERydlU2QTYwdVF4blFtVWxwR2x0Zw?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | m-i.kr | ESG 공시 의무화·탄소 규제 대응…대·중소기업 공급망 상생 해법 모색 - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5MZUlrWUhhZjZmenNFXy16Nko2cFJmc0J6WW9fOWlNM2t5V0xfWUM2NmZ6ZG9NOF9sWTFyY2Q0VEhLSVR2eWpRcWNzY3dVX2Q4dTNqMlYtSlgxeHg4aFIzV3hPTXY?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | ilyoweekly.co.kr | ESG 공시 의무화 앞당긴다…2028년부터 자산 10조 원 이상 코스피 상장사 대상 - 일요주간 | https://news.google.com/rss/articles/CBMieEFVX3lxTE9tM2VPcjk5RndzVUdSS1RNWTVMay1mdXI0dWJKQzBwNjBFNzJDblZGSDd2eUJkSjlHaExWNFR5QnlET1FhNHViZWpXd3dyTXM4RHMyMWNpM3A1N2huRFdxajRIRk1hbWRCdmk0bk1UWUlzTVJna0ZfYtIBckFVX3lxTFAxaVRNRERPRkp3cWYyUDJEcEtlcUdUUndiM1dTeW9waGpTNHBvdlVDTjBkQjRmYy1DX2I4S3pMbC1ZS3JGdFdic2lJV2xYUlk4enhlZFoyS2RHby1CUnJvVVBRbVhKeUxGalM3TzlQUVdnZw?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | businesspost.co.kr | 당정 'ESG 공시 의무화' 연내 입법 추진, 국회 심사 재개에 적용 범위·기업 부담 절충 주목 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9qdF9KZ2NwdUVkVlJwdWZ4T29JelkwdFdjNE9pd0VKMzgzaEFtZlJMSlZMRTdWSjNvZFhmUmM0cmRNOTE4M1p0X1RZXzJqRWIzWER4VkpJVnhtSjZ5V003MzBxdDNwUl80dHdYN1pNTUdScG8?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | lawtimes.co.kr | ESG 공시 의무의 확대와 기업의 법률 리스크 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9oQlZhZUV3cmlOLWZfdUtsY3hoRno5aWVNVnl2ekdaVkJoVGFoM1VzbThCZl9GdzQyNlNNRFkxYWpjY1Faa2gxTjI3Z18wQVlvaDVfOFZERzlmSUl3ODFpS1gtZlZ4M0lvVXc3WTVn0gFyQVVfeXFMTmItVW9pTWJ3blJ3RlNBLXNGa3ZzOVc0RUtYV0F5dFYyNGNhWDRjQlo5Q3R0ZWFRNzJsLU05RmNSWnBFZUpheG1oV2x0Zjk1ekRlWE1XTElhUGVjc1pPLWl4Z3JwNG1wd0hGdnU5cW90MFlB?oc=5 | 뉴스 카테고리당 15건 상한 |
| esg | dailyan.com | [ESG특집] TNFD의 ‘의무화 요구’와 한국의 선택지 자연 리스크 공시가 산업·수출·금융에 던지는 과제 - 데일리연합 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBJUUd0bVhKY2tXakhfRnJpZEg2Ny1walpXcUxwTXpZdkx5OHFud1ZYUWlJY2c3cUlPVDVRdFFLRGNvcG9rS1Q5N29WSTlIT3MtaU12ejBVajFWOVk?oc=5 | 뉴스 카테고리당 15건 상한 |

## excluded:category_cap_tier4 (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - 이데일리 | https://news.google.com/rss/articles/CBMigAFBVV95cUxQNWxObDM0QWZ5cW5EbS1oVXFjTnVDaUF2SXljLVNvaGw3TDBzekI2X1VibEcydm8wdGZaYkU4aTVGMHhGOER6NEh6YWc2aTBnQ1I1eXVNSXNjYjN1U1FEU0RSSlBGMTRONzh6S01SZzFKRExBak5SLTIzT0xxeG0wcw?oc=5 | 종합 경제지 카테고리당 5건 상한 |
| kifrs | 한국경제 | 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 | https://www.hankyung.com/article/202611308097r | 종합 경제지 카테고리당 5건 상한 |

## excluded:company_event (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| icfr | thedailymoney.com | 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 | https://news.google.com/rss/articles/CBMickFVX3lxTE5KN1hXclZRei1LY3E2eFpla1V5R202cFFWb2xOVTF5VlNqZUhzZ0dqZG5qM2ROYVFCbll5TFpHOUZvSWMtOVJELWpzQkIwaThYalVWZjhrUDRSTkplY3VYTEhRY1JCX25RcW5CX0xRaTR6Zw?oc=5 |  |
| esg | 임팩트온 | GRI, 금융업 공시표준 3종 확정…대출·투자·보험인수 영향까지 공시 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBpcXlqWEtjdEg1SjU2LThva1BfVjIxNFY1dWhaWVpEODJxY1ZWOU9ZYTNvRnNYS09PMF8xenhvOXZ5am85alI4clBuWHJmVUZ5TDhvendLYlpNWHdmb3FPVkk0ci1JaEsyWEE?oc=5 |  |

## excluded:company_self_activity (5건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국경제 | 화우, 장석일 전 금감원 전문심의위원 영입…회계·감리 대응 강화 [로앤비즈 브리핑] - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBCVW1xY0w0Z3V6ZmNNdl95dVl0cXpURnV6SnlaVkpmMGdoM3VFbEk0VGZjN0NsMTBTdGxTYlRKNl9aZHg5Rmd4d0JQNkRtam51RTJabFE3dUc4Zw?oc=5 |  |
| kifrs | stvnews.kr | 상장기업, 2027년부터 회계기준 'IFRS18' 도입…손익계산서 이렇게 바뀐다 - 서울STV뉴스 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTFBQXzFWLWtIYkxTNUZTYTRrUGRqMFRQOUZPOFhUeVl4cXJsUElqMjNDeTY4RnZjT3B0bFJLNXpGeXY3VWE5V2NNU2pkTEFmX0xvczhBX0JsLTMzTEl2Mm04WkNqQTB0U1U?oc=5 |  |
| icfr | mydailybyte.com | 엔비디아, 재작성 absence로 우려 완화…내부통제 취약점은 공시 - 데일리바이트 | https://news.google.com/rss/articles/CBMikwFBVV95cUxQNnJZSmVZLVZXZW0ybzlUb191bHB2T2E4azI3NnBTLUpFTFJ5NUt5WlhVd0gtMEpLYTJwb2F4ckVTdmhLMnpsVl9RSTZQNzgxeGowaGtmb3ZkMkVpcEhTaEw0WklYbG5fRGlORlM0YlI0ck0wMTJ5c0I1T19mM2M4NGEzbGY2NXJiSnp2UHEzZ1pWTlk?oc=5 |  |
| esg | ESG경제 | TNFD, ISSB에 자연 관련 공시 기준서 도입 촉구 | https://www.esgeconomy.com/news/articleView.html?idxno=17565 |  |
| tax | 한국세정신문 | 장상록 한국지방세연구학회장, '재개발·재건축 취득세 실무' 발간 | https://www.taxtimes.co.kr/news/article.html?no=277994 |  |

## excluded:corporate_pr (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | seoultopnews.kr | 공무원연금공단, 공공기관 ESG 가이드라인 반영 지속가능경영보고서 발간 - 톱뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE8wc1JRbGZFU2o3QldPQ0kzVWcwUWNGWFhJMGszbFdUbE5wY0FhbG9ORzFUZlRwaExXN09Pc3IzLUtFWENmWF8ySUNpUE9BZE1DRVhVUUdINDFXVUU2Q3h2VkNzWldueVJobEtSaDZ3cw?oc=5 |  |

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
| tax | yna.co.kr | 지방세 개편안 與주도 행안위 의결…생애최초 취득세 감면 확대 | https://www.yna.co.kr/view/AKR20261221073300001?input=1195m |  |

## excluded:financial (5건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | creditnews.kr | 증권사 PRS 대출 재분류 확정…영향 익스포져 2.2조원 수준 - 한국신용신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1ZUXRuWnFJNGVfQU9iQVZhekRjOTk5MFMtS1QyX1BfRDFUbjMzcFVreHpuYmJtX3JJbzRycHpVaHlFeEw3NnFFcFRkb2VxS01PX256OGFWSDJzcmlZMWlVaVR0VThzM2ZlOGhB?oc=5 |  |
| kifrs | newspim.com | 금감원, PRS 회계처리 기준 명확화…증권사 채권 인식 기준 제시 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFBrUVZBR3FrcFpHbWlfaDhZZmZNQ2ZjeTN1dXlaOVdKWDF2SGRCQ2tHVmRad3FRdEtMNlpDbFdObnAzeE0yaC1PRm00eUZFd2ZIRWpWcTljTy11UGd4?oc=5 |  |
| kifrs | kbthink.com | 금감원 "증권사 PRS, 주식·파생상품 아닌 대출채권" - KB Think | https://news.google.com/rss/articles/CBMickFVX3lxTFB3SVpiaGFIZVFwSGVEQVpFSDhKZi1IWktiUWtjaEFLYTE4S3dvcDc2LWpvczdpZ2ptMUs0NkVvRXVsVllFX1JRM0JZTDV2al9xRlNEakx5TmwwV2txcVBtX1FfUUNtN0NqamxUcDVMUjYxQQ?oc=5 |  |
| kifrs | g-enews.com | 금감원·회계기준원, “증권사 PRS, 대출채권으로 분류해야” - 글로벌이코노믹 | https://news.google.com/rss/articles/CBMiiAFBVV95cUxQVXJMaUVwdFd0aExSY0xzNU16VlhVY1hiMEQyMEpyQktzSHBVVUEySFE1RHFIRER3Sm8zQjZ4VzZKVlNEejhLSnd0WURnemllLTFKU1R6ZFlmRHY4NnlvdHJ4RWRiRi04REVHeWhGbzNwbzBJWVhkUUlSbWlzTTRPWXhWbFVKak8w?oc=5 |  |
| icfr | newsworks.co.kr | 금감원, 증권사 발행어음·IMA 내부통제 '고삐'…모범규준·TF 가동 - 뉴스웍스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1vbk55YWxXWG1IdVdWeUQ4N3hRTENQNTJ2MU5vRHVoSUd3aEFWbzMtMEdSalNOQ0V0c295d3FFbENLQ1oyQWZLZEhwU2xianFXd2hkLUlQcmNIUHYtODg3LWhEblNvV0RVTHpubE1ya9IBc0FVX3lxTFBVWkwtM3MzbHl6RzhDaTRSd3BBVnRINjFTQWVhTms3UGQ1YjJpbU95NmFMd2JacXZnOFlSaHdRQzAyeVI3V05hVzB5amM0UE5qZXdxVVRhX2FpSHBmUzh1aU1mQVR4d3BYVmgyNnZTRDBuNDg?oc=5 |  |

## excluded:foreign_news (4건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | news2day.co.kr | [ESG 인사이드 (100)] EU ESG 공시 완화의 역설과 국내 기업의 선택 | https://www.news2day.co.kr/article/20261201500172 |  |
| tax | digitaltoday.co.kr | 러시아, USDT 거래 부가세 22% 면제 추진…9월부터 소급 적용 | https://www.digitaltoday.co.kr/news/articleView.html?idxno=724064 |  |
| tax | jemin.com | 스위스 의회, 37조원 규모 '국방기금' 신설…재원 마련 부가가치세 인상... | https://www.jemin.com/news/articleView.html?idxno=853353 |  |
| tax | wikitree.co.kr | 러시아 하원, USDT 부가세 22% 면제법 통과…거래 첫날 체결 0건 시장 숨... | https://www.wikitree.co.kr/articles/1184543 |  |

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

## excluded:local_gov_petition (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | suwonnews.co.kr | 용인특례시, 중부권광역급행철도(JTX) 사업 ‘청신호’…부가세 영세율 적용 받도록 세법개정 - 수원뉴스 | https://news.google.com/rss/articles/CBMibkFVX3lxTFBfUzYwcUhVLUF4dk5vQzItc1dGQ3hkQkZNT29HMFEzaUZ1TkhEaTBUdmZIZEU2dWt1WWgzcmRGRVlLTGVhTWVodEo5Z1RNYUtxVTY0aTNnNkdfdTc2VEIxYnlBclNQM0k3RU4xZkRB?oc=5 |  |

## excluded:manual_id (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 한국회계기준원 | 공정한 표시와 IFRS 회계기준서의 준수 IAS 1 ‘재무제표 표시’[IAS 8 ‘재무제표의 작성 기준’] | https://www.kasb.or.kr/front/board/View016002.do?siteCd=002000000000000&seq=40688&ctgCd=016002&replySummary=Y | 결론이 '별도 기준 제정 없이 현행 규정으로 충분' — 바뀌는 게 없음 (KASB 질의회신 '공정한 표시와 IFRS 회계기준서의 준수', 10/30) |

## excluded:no_regulatory_signal (91건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 일간NTN | 금융위, 회계처리기준 위반 기업·관계자·회계법인에 과징금 부과 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE96RnFjY3VHVXk1R0xLM1gwUzJHQk1Hc0VaZ0JWWW5uNG81U0ljQm0tSHBrQXlTZ0VMWmZpaWZ1UURuaFZtbS1ZRFdMMFdsQ0pwZkFjSlhGSUc5V3A2MEhlQnBVVVBKS1IyT1E?oc=5 |  |
| kifrs | 일간NTN | 한국회계기준원, 제9대 회계기준위원회 상임위원 선임 - intn.co.kr | https://news.google.com/rss/articles/CBMiakFVX3lxTFBxNGhCdE9jdjB1WWp4WGdJd3BHNmxpVVRkMHBoaWdlc1NSbHlydTJIR0JyR0pLanJlVEtlcndHTmFkSjEyWnhiM2pnOHVLeUxPam04T1pNNUgycW9vREx1VklyREJ0WmdDT0E?oc=5 |  |
| kifrs | 조세일보 | 한경협, 글로벌 회계기준 변화 대응…주요 그룹 CFO 한자리에 - 조세일보 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9JeEtaZUtKMnBubzBQVDFkTzc2UTBaVkZqbnBHVEtTZWFHVmFweXptWkFmUVNYNjJCTnVSMVZLWGxTbjROZWd3RXlKdTNJMXF1ZW4ta21xSlpydXVobkRJ?oc=5 |  |
| kifrs | CPA뉴스 | [재무제표 수다떨기] 중소기업 결산 부담 덜어주는 '회계처리 특례' 핵심 정리 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBKelZUejQ5TnZobWNMcmZGbWZ3YU1Yd2toSHI1VDUtanM1aW9pWjY5YU1QZFo3amNMZzk3Sk1PTlNDYWx4MWo5cWJwbFgzYjFmS05mNGZtM2pJVTJzdXVNRThfbzR0c1Jh?oc=5 |  |
| kifrs | 조세일보 | 금감원, 회계법인·감사반 회계현안 설명회…감리 지적사례·감독방향 ... | http://www.joseilbo.com/news/news_read.php?uid=580980&class=18&grp= |  |
| kifrs | CPA뉴스 | [K-IFRS 제1118호 시리즈 ⑨] 손익 분류 개편, 현금흐름표는? - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5kYi13cTFSSkpCS0VXWXdpMHBNdkJsMkEzR3ZuSjBvWG9iUkpnRXJxNnJnNllROGhOZWlVTXJ6QXRZU3ZRZ2U0d3h1UGZNYjIwbXdobGpsVUxhcDFjbkZPT1NNbHdCM2xD?oc=5 |  |
| kifrs | 이데일리 | 같은 실적 내도 이익 반토막…지주사 회계기준 변경 쇼크 온다 - 이데일리 | https://news.google.com/rss/articles/CBMigAFBVV95cUxQM2UwNzdwSVkxMm9HV3pJSS05Y3l5UVpvbjFMRnBycmJUSUJKVGdVQzBfZVlDdm1kZ2hsTm9iUk85Ykw2ZzRFY3BGNUphV0tHY1ZFRFFoOGJCdmdnNFVTZUlJWHBZR0RlbUo5cGI2QWR4blh6YnMzN0ZFT3JHb200Qg?oc=5 |  |
| kifrs | 머니투데이 | 회장 횡령 숨기고 회계처리…대우산업개발 과징금 13억 부과 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE90X3Y3MXRQd0xhcW5BbWIzb1MxUFZsZG04cGlvaWlQel82cjdwWWljQUo1TnUxRFlQNVEtTC1oaWV5U1dMOERIQU9aQklXeXNFMnZnS0Zsc2pmYnEtMU9DMU5QVHZmbzkx0gFuQVVfeXFMTWJkN0Zmcl95cU9Jaktibk1mQkdycFYyZEpsSDY0RGFPS2xxRnh6RmdfVVNCOHNGajB5N0piMmZ2YWlQM2lySnZ3RllkdlZSa1hTNXpqM1MxalFkLS1mVENjZTNHNEpsVTQ2ci1nM2c?oc=5 |  |
| kifrs | 한국경제 | 한국회계학회 동계학술대회 개최…AI 시대 재무보고의 미래 모색 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE9HS0xfYXVPNkxDWU4wZlJMUFAwSmR6SjFIQi1JQUplME5SdUlyeDdaVWpwWl9YSVVPSEEwYW9NWGRTLXIzbVdXeDdOc2Q1RUVRVmhkQlFSemdSUQ?oc=5 |  |
| kifrs | 머니투데이 | "PRS는 대출" 금융당국, 회계처리 기준 손본다...기업은 자금조달 '비상' - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBUSmhWQWNlYi05cTZQSW1maE5WaXVMcW1FaEJheGxWYW9YMkN5dVRnWmQ5Y0RwLUdlZDZ5QzRJSHZCVGRTQWhidzE5VnpLT1VoUHZmdXNUWUlycTJ6Q1JtY3B2R0RhQjg50gFuQVVfeXFMTkg2anExMnltRDNqdDJuZnNveGxzM0FTUW5UYkdNZG53YVV4ZFdaSGtMcHQwUzE4M25fQXBTTjFJYVRfYnNpODM0NThBS3RrampVUWVQS2RfZHR2YWhZN0pyT2RTRlpOX2JQTFg5Y0E?oc=5 |  |
| kifrs | 머니투데이 | '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5UQk5sUEthSzR2NWZGT2RYVENpZG1XVE1YVF9ldV8wUWdvdUtVN1NuR25rSFpXYWFDMDZMNGNubzhWc0RYdkE3TXg1OHVET2djZHU5QTJGc0JnRVFJQnZiWGdPYnk3bUVi0gFuQVVfeXFMTW1PT2FNYjBhdjZQNjZYMWNxbTZJOGpkdGVaZ2RUUnFFU0R4cmt2WnZ0MDQxODQzaWUyNHREdm1XU1VkMlZmSDlQRzNSOW8xTWI4R21nSzhqQ1haQkFoNG5TNDBfd3NHQjVVWldjT3c?oc=5 |  |
| kifrs | 매일경제 | “글로벌 투자자들, 재무제표급 ESG공시 원해” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5wb2Z4TVdNX0NsQndNU08tQldGZ2JGOFhpTmVTM2x2b0FtY2xYOEVPWGFRaFdhTWw3Rk1jQWNnRHJ3WldSa3RyV1RldHRhLXZsaVE?oc=5 |  |
| kifrs | mdtoday.co.kr | 셀바스헬스케어, 회계처리기준 위반…회사·임원에 과징금 2억원 - 메디컬투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTFAtMDAwQ1FZOFhFLV8zbU5nckRxSjB1NkxrOGNvRHY4QnVuZnhLZTRxTG5KM29aekJZUzViQjBIY0dIX3RvNEZObVhMT0V5RTdQa0ZJclFVeDdmV2tsSTd2a19XV2IxbjNudHV5eQ?oc=5 |  |
| kifrs | sportsseoul.com | [공식] 판타지오, 차은우 24억 손상처리에 “경영적 판단 아닌 회계처리” - 스포츠서울 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5VXzJQRFk1dUhkeFRsX09DZExncWw2eVByZTJrQmZQRnhWS3pTVmJTMm9BcnlnNWRpbDF3U3ZEOWpVWGVvVnY4cXRlWG9yaUZDMHd3TVNpNmc?oc=5 |  |
| kifrs | fntoday.co.kr | 방림, 연결감사보고서서 연결재무제표 적정 표시… 실버프리 매각 반영 - 파이낸스투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1PNHU0dGRZQ3QtVVRkSE1lVTItUVQ3WEdjX3pudUlTWTh0WXhtV05rSkhYb1F6bWY2N1hvMmdhTXcxMVVwWDdUS21YZG1uUDFrVmRVN0wwNG5JN1E5ZXIzOG91bmltYkhtMlV2Zg?oc=5 |  |
| kifrs | datatooza.com | 올레녹스 인더스트리즈, 3분기 재무제표 정정본 제출…매출 147만 달러 줄고 순손실 66만 달러 늘어 - 데이터투자 | https://news.google.com/rss/articles/CBMic0FVX3lxTE1ad21YSjVTVm5ab1loMG1YOGc3dTdTdFBfOUxBX2o3UkdtUWdodW5McXZuS2ZXUGZ3aEVJOWxWYXlsa2dfUG1ENWlsSjlqSm5BM1FkcFVGblpSLVp2Mk5nbDRhZlZ4YVZqd1hYM0VyTVR5bDQ?oc=5 |  |
| kifrs | aptn.co.kr | 회계처리기준에 따른 재무제표 작성 등 검토 - 아파트관리신문 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE1ubXJyNzR2aG9nS3NBaF9SOVlmWnh4d1Rpb09QNUgxUWdGRW5hLXlKb2tjWFJIRjM5N21yaHFSeGZlQ3JfaF81WmtkZzNwUzRvOTFSRnU3NTQwdDF1aEtjeWF0cl9xQWPSAWtBVV95cUxOUkdvSE5VazJNNzRmWEptZUNvZGFKUVNENlF1azhyNGxGN0w2X1IyTnpDXzZUczg0MExsWVZ5OHdqUUIzM2NMZ1FxOWRhMFV6OWRGTGpHRnZ3YkxRRklSbi1Jcjc1SmZKMDBkNA?oc=5 |  |
| kifrs | lifein.news | 회계법인더함, '조건부 기부금의 회계처리와 세무' 정기 비영리포럼 성료 - 라이프인 | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBVNnkxak1COC1YZXpiV3JaS2hxcU9JMU8tYUFPTzJ6VjlHSm90NHpFUDkxWEdLeXh3Ym1icDNQeVU3QXRZajBtWVBJZ3lkbHlHb25pX0JkUkZqS0hYc1F4S1lMNVMwd3pX?oc=5 |  |
| kifrs | m-i.kr | 한경협, 삼성·SK·현대차 등 11개사와 국제회계기준 현안 논의 - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9oSkVUUWxXbXcyRlhlMHNVZzFITFhWdVlsOG9nMG4zTjdPYVVTa25TMkQ1WHd5NzNFdHV1bjFxZmZCUEpycWVfY2draEd6RGpUVmVJMjdTdDZsak5rY1pPV2ZTT2k?oc=5 |  |
| kifrs | yna.co.kr | 경제인협회, 국제회계기준위원장 초청 주요그룹 CFO 간담회 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBPM3ZlNlJVNlF1SVFYUTF0UFdhbm5OMmdfUXR0S2tVVVltdUJkeTBzT2RNM2kwU1pMUXhHblk2QmFfaVRyMG5aMVlRN2FQNjFNOXZJVEtmSmFEQjTSAWBBVV95cUxQQjJVOTVWTHZWQXZkQWNYWDkxaHYyOTV5Tm9kMUtPM2dWVHI5bkhoUGZxcmcxRl9NVGJHTE9JNlRqMThrdlFlNG4yTGVVdUF5dHJPLUNrRkRISEtNeEhIeXQ?oc=5 |  |
| kifrs | news.bizwatch.co.kr | 23년 만에 회계감리 조직 늘린 금감원...'20년 점검주기' 확 줄인다 - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5Eb1lmMlJsOWpBMUtCQTVVbl9aZmRuQ3ZRSmh0MWdobGpiZnZ5TkI1RkpfQ0lBOWVsSzJPZXlaeW9ZZS1nc2VLVjUyY0lvSjZ3MmZsU0s2M0VxbVBLbTM3Q3dhd1FmaGd3c1E?oc=5 |  |
| kifrs | etoday.co.kr | 내년 결산 앞두고 회계감사 주의보…금감원 “자금부정 통제 공시해야” - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1xcHhZWFJtci1HQV8tRkNFMlBQRHRwZW53Y1FlNld1OTNIY1JGU2QzVlNsOUdjRkdQWXV4NG5pVGJMcURqX0ZCYkpjd19qdGE2VVEwOQ?oc=5 |  |
| kifrs | financialpost.co.kr | 내년 보험사 영업이익, 숫자만 믿기 어렵다… 신·구 기준 동시 공시 - 파이낸셜포스트 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1lX3d5TXk0azM3Qnhhc1dnNXdNcEZGcFRPWUJ2M0d1b2RVY2tGQ19MM3FYQjBpUmp3aWtHTmRTemNFM1B5QmxTenp4LTlGYVJoTko0OEpUTkNnenhRdE1Jd2hkeU9xT1JWUkRqNHJpemRJM0RB?oc=5 |  |
| kifrs | m.viva100.com | 금감원, 회계감리 지적사례 11건 공개…매출 부풀리고 손실 은폐 - 브릿지경제 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE95WVBmTDJPY1B5OVV0bmV4dGFRamVfeFN3RE1OY2k5X1ctbko5bmxoaWlDcktrM1FyNG9VU1g2TTVWRV9PcmRrUlctUTJCOEdWeGJ0M1NPRQ?oc=5 |  |
| kifrs | mediapen.com | 관리종목 피하려 매출 부풀리기…금감원, 회계감리 지적사례 공개 | https://www.mediapen.com/news/view/1141837 |  |
| kifrs | dailypharm.com | 번 돈은 그대로인데 영업이익 반토막…달라진 제약사 실적표 - 데일리팜 | https://news.google.com/rss/articles/CBMiVkFVX3lxTFBDRUpYUl9ocE8yckZsMURwa2RHVFB6UjBESTdQTXQ2bzJPbDdMQ0U3QzBpTjNjdzZWT2w1WHZvMEg1VmtTeFVhNlEyekxudDNlQ1pLdk1n?oc=5 |  |
| kifrs | newspim.com | 내년부터 기업 영업이익 계산법 바뀐다 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9hQWE5Z1FEWUNfcXhRZ3JBdWg3S2x1NFJpZHY2X2h4YThBR2wyS0RrRzY3SDNxMGVnNGFqdGk5THpCYVZzRE5zSHVQaE43em0zZXNNNUJPZEIySVQ5?oc=5 |  |
| kifrs | newspim.com | 엔비디아 덮친 회계 리스크…메가스피드 거래에 재무제표 재작성 가능성까지 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE82VFhoQmhoWTFQY0tOMVp5X2s3dEN4N3JXQjVCc3Y5azA1ekJwWXloMVJlNmhRd3lJX2Q0RWxLWFkyMElXQ1VDallWNkpHMUEwVDJVU0M1WDFmcEVi?oc=5 |  |
| kifrs | tfmedia.co.kr | 제9대 회계기준위 상임위원에 김재호 회계기준실장 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTFBWdFhiU0RQekZiVE9zb1VzYWNYODdpZzVSbmE0U2pkNlc4aHlGS21FUVdpang4bHJ0TXo3d1J1ZU5BNWRqVm1xZXpETlhLLU5GYmNJV3FwaFoxbkJrTXFyZlRYTQ?oc=5 |  |
| kifrs | yna.co.kr | 올해 두나무 흑자·빗썸 적자…"배경엔 회계기준 차이" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1rOWZja2JQMExkMFlCd0diYU4temNSR2JZTllYSlZTLVYyUTdBOERMQmFXeDNEdnA5SnRWQmw1YmlfXzRsdF9ndlpSOVJPbDlrNE5MczY3ejdpZmPSAWBBVV95cUxPb3ZnTksxNlMyY1FVYzE1a3h0c3ZFRFFQUzZxek16V3RubV95TmRyN1ZrYi1GejlteFphOExpeGdHVFU5TUdmRFA3Q24yR3k0b1FJSmN3cWQzT2FTOG1uUFo?oc=5 |  |
| kifrs | yna.co.kr | 금융위, '회계처리 위반' 해태제과·관계자들에 13억 과징금 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBJYkpxaXBTcjhUQkZPcHVfay1mQnptQXRhMklhUVNBQ3VSZy1WYWpzeVp4eGdkMmF2bHhDclR6ZHMtMnNJQlNWYVFmb2tsWWxYYndaTEFrcVVHZUnSAWBBVV95cUxPelVLaldNY3hnelFDQzFqaVY0UDBDX3EwY2xkU0QzS3JBc0JBUm5STlFaVlhxRnlpN0FmbXNSQjdEd28zTXFCQWctb2JYN3JLWGZQcUZFdEM3MzJtOFhTTlk?oc=5 |  |
| kifrs | yna.co.kr | '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBlWi1sVUpRM1UyVkI4d0pnT1VOb2JFQ3V4NlE3SnExYU9DelBONXhGcHMtdUNSaklsTGs2d3Fhb3k5VmIxSlNZVFpjbUJYclJGRlhmcVREcHFlMFnSAWBBVV95cUxNNW9pWS1jTjF5WWIxYXFySEh2NlFuaFVfdVE0S2RBVWhFU0gya0RGRE55dlR3WnNXUTJCQThVMlF0UzJtR2Q0QUJPd2o5c2FHQzUwLTFsdFBMMnJuOV85QkI?oc=5 |  |
| kifrs | kbthink.com | 영풍·고려아연 회계감리 직전 자리 뜬 증선위원…배경은 - KB Think | https://news.google.com/rss/articles/CBMickFVX3lxTFBvZk5jYWlwZDU5VWM5MFQxbTFSVFpzbVdBZDRCTUpvWnVLVzF3elhLd2ltZGswRG5DTEtKRHNqcTN2X2NtTUdyRWNoejM2R0Jwd09Za24zdmJuQmpQeWdna0Vxb29vdElIWEx1S3Nsc0ZWQQ?oc=5 |  |
| kifrs | eiec.kdi.re.kr | 2025회계연도 결산 국가재무제표 분석 - KDI 경제교육정보센터 | https://news.google.com/rss/articles/CBMia0FVX3lxTE12NzMzNXZqVld1QmE1U3oyeTdqYTZELWwwdU9WQjJ5VGh4d2FrdU5acUxYRXduMS1KWTlHd1Y1MDJ3VmozTjE0aWpwYzBibGJlNkZqVTBudVhqZF8ycFNPcDExd3RKeTNyX3Bv?oc=5 |  |
| icfr | 이데일리 | 엔비디아, 분기보고서 기한 내 제출 못해…"내부통제에 중대한 취약점" - edaily.co.kr | https://news.google.com/rss/articles/CBMigAFBVV95cUxNbkVMM1NobzNTejFmaEVZZ3pzd1pkWG5UME5MeUptV1lUQXRFRzNaWDhJWWx3YXBrd0hlVWpzdTJ2SXh6WWM4YUYzMnZsN1lXSERwN1B5OWN6UWVyZkNfTlpELWxoc0RWc3RmdUJTYk1kTjFjNGcyRFQxZ2ZRLWhtVA?oc=5 |  |
| icfr | 한국경제 | 엔비디아, 분기보고서 지연 일단락…美 정부, 내부통제 조사 본격화 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBLTWgyOVZTNjZGZmlQTVRVVExZdFlpc3ZSd2N2S08welBmcDFiMzZKdVJwd1pUX2VUVTBvSVVfWFdCSnFBUC1BdHQ1V1BzNTFhalFEbGFhNnQtdw?oc=5 |  |
| icfr | etoday.co.kr | S&P, 엔비디아 신용등급 AA-로 강등⋯“내부통제 중대한 취약점” [마켓핫] - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE53dk8tNVVYdnkzcXlJVkVfQV9fU0EyeWE3dzQ0ekZLUE81QUpYV25JZTh5QmVuSmx3cGwzT1ZPY0lfZDRPN05haTNiczRCN3UzLXdnRQ?oc=5 |  |
| icfr | bloomingbit.io | 엔비디아, 내부통제 취약점 공시 후 3.5% 하락…128달러대 - 블루밍비트 | https://news.google.com/rss/articles/CBMiUEFVX3lxTFBwVmxLd044cDdUSnhwYWtTMWpTMVE4MUhmN3d5MGUxSjV3SUlIekZ1aHBzNW5VektCdVlFZDU5dXdyZTk3VHBCVlZtb0RhN3ln?oc=5 |  |
| icfr | blockmedia.co.kr | “젠슨 황 논란에 흔들리는 엔비디아”…美 당국 조사에 내부통제 취약점까지 - 블록미디어 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE5tQWZ6YUpYYWlOVzRfUG04Z0xMRkRXdXpjOHVRZHhsZmVqbHdlRU1ISnQ0VkpZaENKTkFfTXd6TkNCM0NqdFJBajM4WWpzQmUwcTZkT3hRRFU?oc=5 |  |
| icfr | insjournal.co.kr | GA 검사 대응, 정도영업이 답이다...③"서류만 갖춰선 부족", 상시 내부통제로 '취약점'부터 잡아야 - 보험저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1wNE1tMXlPTk1hQXNhbzcxdm1CbkFKbHBnNzk3VGRKc3FwX1c0cU1seVVWNmlKMVA0Uzl2dGR0cllJSHZpa2w4a3hpT0Z0TzhKby0yUm9OaUtieC03aGlnU2M1WXp1NmdVdGJzNnNfTQ?oc=5 |  |
| icfr | enewstoday.co.kr | 신외감법, ‘감사 품질·투자자 보호’ 개선 효과 미비 - 이뉴스투데이 | https://news.google.com/rss/articles/CBMicEFVX3lxTFBETExmZXlycGxuSndvSW5tRENIdmdVeFVya1RSOHZZdmlUb2lsUXVvMFVCWHpoTDJWQXEtNWF1X2htRG1fWHRuRDB3VGFxUjUyaG5La3FhMW1uYTkxZjN1YTAweFVZOHdiZ19FejdxelrSAXRBVV95cUxPOEFoSERVakpVNHBWMFc3d0VycnRMSkxoanFtSFhmUS1BTndKclpYaFlQTzhqQlZTWkkzOHcwUlNKQWhjWXJfWkJJQWxvMnh3ZmxxcTQ0dFpqQjZsc2Z4TmNyeWVXYjdsWi1lbTdhRUNPeDVOUw?oc=5 |  |
| icfr | news1.kr | 최운열 한공회장, 세계에 신외감법 성과 알려…"韓 회계투명성 껑충" - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9ITUEzOUMwcWJBVFF4cWRyT2NmZ2xKeHh1V2o0RVhVVmF6T3RkYUxzMGlCRFVtZ0pqNkdMV1hpUTdRaWpCOXVIc0lQY0Q2NUZCcHRoR3pCdnZNTkVyZFpR?oc=5 |  |
| icfr | lawtalk.co.kr | 회사 재무제표를 부풀렸는데 외감법 위반으로 처벌되나요 - 로톡 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE5SNHVGNVhqcF9pRjBSSFEtUzNPWWtJQldRYVAyY1hXZW1xaFB3ZWdKd1JHcXhXQ2YwQWU4cVBnWXNPcHZwYlhmU3NMWk9fd2M?oc=5 |  |
| icfr | tfmedia.co.kr | etaxkorea - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBuWEU3UmFjZ0VRRVdWRi1DQURQVTFHaEJmVFczbXN0Y2JRZzVxd0VqZU5QWEFtd2FiLTZMT3JDOXdEQXV6S2hQMV9tX05pRnI5T05YbE5hZy1zZUxBWEdjdg?oc=5 |  |
| icfr | yna.co.kr | "주기적 감사인 지정제, 투자자 보호 효과 확인 안돼…개선 필요" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1Qb0dud1VSVjk2Qmo5bHFGQkZ2cEtiYjVuWHRtMmQ0dnJVWV9ZM2lRRDJ0UjBjX2hEazRUbWpwR3VobTd0OUtjcHFuNlpFbDRpUzFWNkdCaGtsTEHSAWBBVV95cUxPenQ4cUI4aXdpYzBkdEZWT1Bra3pua3pHaDJfdTQ4Y0dYQU5BNDhlRFZXSnB5emU1UlVRbmdzOF82SlFlTkRRanVWMTJNbjFNeWtucS1xeXJqZ2EzZGNqMFU?oc=5 |  |
| esg | 임팩트온 | KSSB “EU, ISSB 공시 인정하고 필요한 정보만 추가해야”…해외 공시매체 인터뷰서 밝혀 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1QTEJtQU9nQkpqX1BCR24zM1RuQlNhNGJqQXlTUmpCNWJtNVh0VkM0TS1TbFJmYW5GbHpGNWVzbTdSMUVJSElhOFk2LURqX1B2OWNhby1aTHRqWE5oS0FwazFqNWxRb1pVSGc?oc=5 |  |
| esg | 임팩트온 | 더씨에스알·동성회계법인, KSSB 기후공시 대응 포럼 개최…재무제표 연... | https://www.impacton.net/news/articleView.html?idxno=31092 |  |
| esg | ESG경제 | 지속가능성 공시, '과잉의 함정'에서 벗어날까? | https://www.esgeconomy.com/news/articleView.html?idxno=17715 |  |
| esg | 임팩트온 | ISSB, 22일 자연공시 초안 공개…사업장 위치·가치사슬까지 평가 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5ibFRYdXJrMWtJRnhPUW1NTUR6bEZ1OWZ1ZUp4UmZIZ3hYNFUwZW5DUk4yZEhUSk5MVTZNdnQzaC1zajl0TzA5Tm9OTjI2SEdKaVE4WnN5NWFrVzRDYlp6MmtzbW5sU0dCX1E?oc=5 |  |
| esg | 임팩트온 | ISSB, 자연위험 노출 자산 금액·비율 공시 제안…공급망 위치도 반영 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5CaDVvOUluQ2JzNGRGNUxQaWctYVY0eEdyS0ZWTXQ3S3d6RmlZaG1CaWdJTkh6NFVuQktFYWZ5UUdVWnl2eWw1VGJDNjFELU9LTy1Ua2ptRFFabVR3aXNpLWhxQ3lsRFFla3c?oc=5 |  |
| esg | 한국경제 | “우리 기업의 공시 법제화 대응은?”…‘제1기 ESG 공시 클래스’ 성료 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1YLWl5aDBYcXFEd3V5cnc1enhiaWlSVXF6Rlk3TnhlaUVZMEFBWHNGRmthSVhackFNUkpVNElVRVQtMF9SZUw4c3p5ZUxXRnRHOHVLRTY5OXY1dw?oc=5 |  |
| esg | 한국경제 | ESG 공시 표류와 RE100 위기…한국 경제 골든타임은 지금[기고] | https://magazine.hankyung.com/business/article/202611172333b |  |
| esg | gndomin.com | 대·중소 상생으로 도약하는 경남형 지속가능경영(ESG) 생태계 구축 | http://www.gndomin.com/news/articleView.html?idxno=501879 |  |
| esg | dailyan.com | [ESG특집] GRI “자연 공시 기준 맞춰야”…한국 수출기업, 공급망 데이터가 관건 - 데일리연합 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE5xQ3dtR0MzWUlaMEZXTlRLTnYzeVFPeTJwYU8tY0ZVdEV0MWZBUWJNUVBxQkpIUDZIMG9HVWdabVpsY01yc0pjdUd3dU9jOUw2Q0J4RjBQSFNkTVk?oc=5 |  |
| esg | ajunews.com | [로펌라운지] 바른 "ESG 공시, 이제 '추적 가능한 데이터'가 경쟁력" | https://www.ajunews.com/view/20261217092323154 |  |
| esg | e-platform.net | 녹색분류체계 활용 기업 지속가능성 공시 대응 지원 | http://www.e-platform.net/news/articleView.html?idxno=107905 |  |
| esg | kihoilbo.co.kr | [ESG와 녹색경영] ESG 경영의 지속가능성 공시는 녹색경영의 출발 | https://www.kihoilbo.co.kr/news/articleView.html?idxno=3044191 |  |
| esg | hellot.net | [ESG 칼럼] 2026년 지속가능경영보고서로 읽는 ESG 공시 흐름 다섯 가지 | https://www.hellot.net/news/article.html?no=116966 |  |
| esg | etnews.com | [ESG칼럼] AI 전환과 맞물리는 ESG 공시, 어떻게 대응할 것인가 | https://www.etnews.com/20261211000241 |  |
| esg | biz.chosun.com | 인증기준도 안 정했는데 지정제부터…ESG 공시법 남은 과제는 | https://biz.chosun.com/stock/stock_general/2026/12/12/Y5YIROXEJ5CABKNT7EKHKHRV7A/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| esg | biz.chosun.com | 법무법인 바른, ESG 공시 라운드테이블 마쳐… 데이터 검증·내부통제 논... | https://biz.chosun.com/topics/law_firm/2026/12/11/5OEZBXMPGNFNHDNOB4BG6BNZCI/?utm_source=naver&utm_medium=original&utm_campaign=biz |  |
| esg | seoulfn.com | 회계기준원, KSSB 공시기준 전문가 TF 가동···실무 쟁점 52건 논의 - 서울파이낸스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBycHhoWWZqWWRDeFVnV3k5UHZWYktkOFRyaUdodjBSV21ZRmhPSzZNaXk0b3JrVW5UbmFzaklYNmtTWFlza0ticG9fS2JRNnl0VFNYQndsLTVxZXY2VDZyRWtzeVdtWXdyTGc?oc=5 |  |
| esg | inthenews.co.kr | 삼성화재, 기후변화 대응평가 최고등급…지속가능경영 리더십 입증 | https://www.inthenews.co.kr/news/article.html?no=95716 |  |
| esg | newsmap.co.kr | 삼성화재, ESG 우수기업 2년 연속 선정…글로벌 수준 지속가능경영 리더... | https://www.newsmap.co.kr/news/articleView.html?idxno=6411 |  |
| esg | netzeronews.kr | 글로벌 금융기관 15곳, ISSB에 '자연공시' 독립기준 촉구 - 넷제로뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBWSU1hS3pCWXdscVV2YWZpVnlUNDNxRElVemdIeC1ZWWhWMnc4cGJEaDFYUkpyZHM5MGlGM2dGTEFvREYzUV9XbHFyZ0sxNUJXbFVpZ0xPSmdCUk5ONU9rODB0MXF5RTVrbkHSAW5BVV95cUxQQ2F5ZmhEaVFoZkNzSWpPUGtMM3NoYjdMTGYzQXE5LUFPRkFqa2t5ZU5EZTRCVXNwdzRXeXl5SmQtVFBEbzJfeUxmSURiSEdwZ3dFbkViMFBrdV9xbFJZYVV1MEhkNU5PYmFpNmJOdw?oc=5 |  |
| tax | 일간NTN | [판례평석] 분식회계로 과다 납부한 법인세, 경정청구 이후에 금융당국... | https://www.intn.co.kr/news/articleView.html?idxno=3001052 |  |
| tax | 조세일보 | 국립소방병원 기부금도 특례기부금 인정…기업 기부 활성화 > 법인세 - 조세일보 | https://news.google.com/rss/articles/CBMi3gFBVV95cUxPNnB2UFdmN0pnYVdDQWRYNHEzMFJKNHFfYXBEdzhiQUhzOFU5bTlCelNFdmlscm1LNmo1a2taeGVFOHdoZHA3Q3lLdV9ZMllMcTNMalNVdHdIZVlCRldWd0k3UXFyUDBGcXZ3VzlZVlNwaTNQbWUtWDhsSlNfR1p6WTY3eXV1QjVFTFlLbVFOYUF5Rm5zdExRWUtSYjJuV2tRYzdKZGxFNEJPQkQ4RWhlVHFHcmVtblp5S2pGYXVCQW1uUXY3QV9pZmFYVFM5NVBEaHN6NFNJRTJQNkpRLUE?oc=5 |  |
| tax | 일간NTN | 세무법인HKL '稅相 읽기'(64) 토지의 무상사용과 재산세 비과세의 실질 | http://www.intn.co.kr/news/articleView.html?idxno=2054488 |  |
| tax | 한국세정신문 | 111일 만에 전입신고…실거주 확인 땐 취득세 감면 | https://www.taxtimes.co.kr/news/article.html?no=277876 |  |
| tax | 이데일리 | 흑자 내야 받는 세액공제…상의, 적자 中企 환급 제안 | https://www.edaily.co.kr/News/Read?newsId=03703126645681144&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 이데일리 | 법인세 폭탄에…ICO 빗장 풀려도 국내 발행 주저하는 코인 재단들 | https://www.edaily.co.kr/News/Read?newsId=04428006645678848&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 이데일리 | 전입신고 깜빡한 사위…장인·장모에 '재산세 폭탄'[세금, 그 후] | https://www.edaily.co.kr/News/Read?newsId=01079126645675568&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | 이데일리 | “형 집이 왜 내 집이야?”…잠깐 얹혀살았을 뿐인데 '재산세 2배'[세금... | https://www.edaily.co.kr/News/Read?newsId=01079126645650312&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article |  |
| tax | taxwatch.co.kr | 국세청은 왜 법인세·부가세 패소에 민감할까 | https://www.taxwatch.co.kr/article/tax/2026/12/22/0002/naver |  |
| tax | gukjenews.com | 첫 월급 받은 사회초년생, 연말정산 때 놓치면 손해 보는 세금 혜택 | https://www.gukjenews.com/news/articleView.html?idxno=3791188 |  |
| tax | newstomato.com | 수수료 분급제에 원천징수세율 유지…보험설계사 이중고 | http://www.newstomato.com/ReadNews.aspx?no=1325025&inflow=N |  |
| tax | sejungilbo.com | 김선교, 운송사업용 자동차 부가세 환급 특례 `30년까지 연장 추진 | https://www.sejungilbo.com/news/articleView.html?idxno=61648 |  |
| tax | fieldnews.kr | [단독] 통일교 '천원궁' 취득세 환급 심판청구 기각…신고 땐 '박물관',... | http://www.fieldnews.kr/news/articleView.html?idxno=34074 |  |
| tax | newstown.co.kr | [김병철 시선·지방재정의 경고③] 경기도, 반도체 법인세는 어디로…4... | http://www.newstown.co.kr/news/articleView.html?idxno=726183 |  |
| tax | cbci.co.kr | 부가가치세 환급, 기계·설비 구입했다면…1월 신고 전 챙겨야 할 서류... | https://www.cbci.co.kr/news/articleView.html?idxno=636907 |  |
| tax | kgnews.co.kr | 경기도 철도 사업비 8~9% 증액 불가피…부가세 일몰에 재정 부담 ‘이중... | https://www.kgnews.co.kr/news/article.html?no=924144 |  |
| tax | shinailbo.co.kr | 소공연 송치영, 카드 세액공제율 1.3% 지켰다…2027년 '고용규제 개선' ... | https://www.shinailbo.co.kr/news/articleView.html?idxno=5095051 |  |
| tax | jeonmae.co.kr | 부산시, 취득세 과세기법 개발… 400억 원 숨은 세원 발굴 | https://www.jeonmae.co.kr/news/articleView.html?idxno=1319945 |  |
| tax | kukinews.com | 지목변경 취득세 ‘계산식 빈틈’ 찾은 부산시…400억 세수효과, 전국 ... | https://www.kukinews.com/article/view/kuk202612070147 |  |
| tax | thedailyeconomy.kr | 자사주 매각 시점이 가른 법인세…올해 판 기업만 세금 부담하나 - https://www.thedailyeconomy.kr/ | https://news.google.com/rss/articles/CBMicEFVX3lxTE5OZkZQdDdfWENValBPcHBjRkxjeHpXWWNZTTRBZGZQUXdPU1E2SkV5c0FxLVZOYmhlUzFFODA1Szc4OUg3NFZZRThCZ09GSG9OUzZ3Q1dJRVVXRHlSM2RnN2E5WnVIRV8xWV9Dd1l4TXM?oc=5 |  |
| tax | taxwatch.co.kr | 작년엔 안 됐는데 올해는 된다?…연말정산 체크포인트 | https://www.taxwatch.co.kr/article/tax/2026/11/27/0001/naver |  |
| tax | sejungilbo.com | [절세톡톡] 일시적2주택 취득세, 용도변경도 종전주택처분일까요? | https://www.sejungilbo.com/news/articleView.html?idxno=61088 |  |
| tax | news.tf.co.kr | 다가오는 LG家 윤관 '법인세 불복' 2심…'세금 회피 검머외' 꼬리표 뗄까 | https://news.tf.co.kr/read/economy/2395881.htm |  |
| tax | koscaj.com | "하도급받은 공사액보다 더 큰 세금계산서는 가공거래" | https://www.koscaj.com/news/articleView.html?idxno=327682 |  |
| tax | sejungilbo.com | 사무장에게 상호 빌려주고 세금계산서 발급한 회계법인…심판원 "가산세... | https://www.sejungilbo.com/news/articleView.html?idxno=61223 |  |
| tax | fieldnews.kr | [단독] 국세청 조사대로 법인세 낸 인천공항공사, 4년치 환급 거부 뒤집... | http://www.fieldnews.kr/news/articleView.html?idxno=33316 |  |

## excluded:non_target_tax_subject (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | tfmedia.co.kr | [펜타곤의 택스노트] 증여세에서 공제된 보증금 채무, 취득세에서 인정... | https://www.tfmedia.co.kr/news/article.html?no=209643 |  |

## excluded:nonprofit (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | CPA뉴스 | 올해 공익법인 감리 주요 지적사례 안내 "재무제표 표시 오류도 점검대상" - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE43a2daYzdBQnc4dk9McmY1WkZhSUMzdThDRW90VGc3MERqREVPSE9LUHkySm1VUnlnSHQ5Z01xcEV1UHhNZ25oX1dHbGQ2MDluVl9JWGxwdGZyR1dFX0JxZFZTSHliZ291?oc=5 |  |

## excluded:opinion_piece (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | mediapen.com | [ESG특별기고]자율에서 의무로의 전환, 표준화된 ESG 공시와 기업 고유의... | https://www.mediapen.com/news/view/1143706 |  |

## excluded:org_staffing (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 일간NTN | 한국회계기준원, 투자자 전문위원회 확대 | https://www.intn.co.kr/news/articleView.html?idxno=3000418 |  |
| kifrs | 한국경제 | 회계기준원, 투자자 전문위원회 12인으로 확대…위원장에 이현승 LHS운용... | https://www.hankyung.com/article/202611200435r |  |

## excluded:other_industry_tax (4건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | polinews.co.kr | 게임 제작비 10% 세액공제···중소 개발사, 자금 공백이 관건 | https://www.polinews.co.kr/news/articleView.html?idxno=751385 |  |
| tax | game.dailyesports.com | [기고] 게임 제작비 세액공제, 늦게 연 문 이제 넓혀야 한다 | http://game.dailyesports.com/view.php?ud=202612211306061387da2c546b3a_26 |  |
| tax | sidae.com | 전기차 취득세, 내년 최대 50만원 늘어나 | https://www.sidae.com/article/2026122210341650770 |  |
| tax | inews24.com | '전기차 취득세' 감면 축소…'생애 첫 집' 혜택은 확대 | http://www.inews24.com/view/9990461 |  |

## excluded:reader_content (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | 조세일보 | 세무사고시회, 2027 법인세 핵심실무 교육 성료 | http://www.joseilbo.com/news/news_read.php?uid=582181&class=10&grp= | edu |

## excluded:related_news_attached (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 일간NTN | K-IFRS 제1118호 시행 대비 실무 적용지원 자료와 주석공시 사례 안내 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE5URTJQTFVnb3RjX2dDb2hCbTRVeFJMQVJhMVA1T2RndlJEbFRhenF1bmhDdGhoM2doNGtjRElkS1h3bnBwbTEtbjl0eHZJcVltcHRsR29UUmd5d2lnbnlLVHUtSENEY3lCc2c?oc=5 | → 관련 보도로 붙음: K-IFRS 제1118호 시행에 대비하여 실무 적용지원 자료와 주석공시 사례를 안내합니다. |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE9nRjdudGFRU2U4Ung3OGVXVWFnQ0xuLWFpZjhQVWxVbV9iZWwtNURvem1KX3EzbWttUnRRYVpXZC1sZW5iLXNWdGdwSGZZbjVwODUyRFpiQnZZbkQzRjFDcHNGUQ?oc=5 | → 관련 보도로 붙음: 2027년 K-IFRS 제1118호 시행, 준비상황을 점검하세요 |

## excluded:similar_news_merged (112건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | 파이낸셜뉴스 | 내년부터 'K-IFRS 제1118호' 시행…영업손익 산정 방식 바뀐다 - 파이낸셜뉴스 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE9CTzd6U2p2LXZrWWhlWlZkSkg3VjFuV1lxQjduX2NSdWFmNWd2dWp1VUUyMkllSkFOYVpTYlZHUndpclNiOWNoR3R6SWgtY25rU3NfSDhGenlKUQ?oc=5 | → 대표: K-IFRS 제1118호 시행 대비 실무 적용지원 자료와 주석공시 사례 안내 - Daily NTN |
| kifrs | newsis.com | 바뀌는 영업손익 공시…금감원, K-IFRS 1118 실무 가이드 안내 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBOdlhDQ1hXMTlRNzJaT2t3c2NzYmlsRFdIQnJPR2J5VmJDZ0pJQzNKUGFOb1BnV0RjeFlBWnlHNnJDQ25OSVNUVm1NWm12TjFrektSa3NEVTJibE1kNFVVbdIBeEFVX3lxTE9ZZ3VscGsyckFId1ZKWk1FUWt3NFcyY09SUjN6SmRjOURhNG0yZzZyU0d4VXpNQk9HdmhpU3Q5elUyNnhTZkcySHlGZzlZZDN5dHpubmdnbm1IV1dPaUYxNGF1eV9EZ2FObVF3Y180ekR6Y1JpUXN1cQ?oc=5 | → 대표: K-IFRS 제1118호 시행 대비 실무 적용지원 자료와 주석공시 사례 안내 - Daily NTN |
| kifrs | mediapen.com | 금감원, K-IFRS 제1118호 시행 대비 실무자료 공개 - 미디어펜 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE9qYmpIanBXM0hUeldfR3lrcGk3RG9UT3d6MXhwcnlvRDJhQ0ZIbTdwZTZ3b2luV1RJbnY5ODF6Vm1Ydkxvc3poVkFXTmdhM3ItNHkwQtIBWEFVX3lxTE8yaDFqQUpQMHN5ZVRtd3lnUy1HVmxvbE04N2Y4WC1lTm5wNmY2TmNsaFV6UjdubEdKVWJ5ODA5SzRIRlM3cUhNZlRSSEFXYWJPRGZTZXhZblI?oc=5 | → 대표: K-IFRS 제1118호 시행 대비 실무 적용지원 자료와 주석공시 사례 안내 - Daily NTN |
| kifrs | dailian.co.kr | 금감원, K-IFRS 제1118호 관련 실무 참고자료 공개 - 데일리안 | https://news.google.com/rss/articles/CBMiwwFBVV95cUxPMFlfSUtYeXJLMlpqcjFPSWhKZlZoRVlYMGM5akEzdXBHZHJOX1BiLWRVSTA1R0NIcXU1UEQwUzVUX1NyUjFWdndSRzRzaU9EbGg4SUx2REtBa0t5bF8ySzUwZjZHTzZqSF82UkZLaUJpb0JVN3FucTB6d1czT3g5OFdmeHBnbHBua0IwMVJEV0U4VzFsa05CYUZ0S3NYdm1HZlZJTkdiVWNSV1BEOXMzbUNtaE51Ui15UHhWVUU3dUdwNUk?oc=5 | → 대표: K-IFRS 제1118호 시행 대비 실무 적용지원 자료와 주석공시 사례 안내 - Daily NTN |
| kifrs | etoday.co.kr | 한경협, IASB 위원장과 주요 그룹 CFO 회동…회계기준 개선 논의 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE4zNzhRTy03b0lGLVlteDdGSS01WXVSTllKLS0wQ2xEVmZNRnB5QTZ2UGF2VnFHMTFpWGZuaGQ1TjhobGRSV09maFo1SGpscVEwYWwtUg?oc=5 | → 대표: 한경협, 글로벌 회계기준 변화 대응…주요 그룹 CFO 한자리에 - 조세일보 |
| kifrs | 이데일리 | 횡령 방지 내부통제 공시 전면 시행…금감원, 결산 유의사항 안내 - 이데일리 | https://news.google.com/rss/articles/CBMigAFBVV95cUxNcE5WXzJpeUdDQmJaSkd0TUoxWmlvMHE4bUlXSmNfb19KNnJwZ1pLWDZEaWZWQnZFMno0ak1ESExUMC1XMnZTenByMW9qN1N0cmRRMm1mV1R3ZGRSWTdPdlZwdUptYTV5Tl8wR1B6TkMtT2hEa21WNU1xNlp1TkhVVw?oc=5 | → 대표: 횡령 방지책 공시 의무화…기업 결산, 내부통제 부실 따진다 - 조세일보 |
| kifrs | newsis.com | 금감원, 올해 결산부터 기업 횡령 방지책 공시 전면 확대 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBLaUVkQnlIQ1VzQnJrNHh3VmZidGdrS1k0dHF2dFJYaFp2TDdMVk40dDFkT0xfV3pfcjBUbDRwLThnbFBUazQ2YXpmNkhBVl9DaHpRRzRlR1NrTktuMFpwc9IBeEFVX3lxTE5nTXhxdWR3TlJTSmstTlNqYl9lcGhJOFc3bDdIdlRLMFhoc0hNdi1rRE9jR0FzRUVHMmE5QlR0eTF6b2xxcUtYM3BQX2djbFd6MlhJOVp5azVGbHJvd1JBUzB0QUxnNXJnRGM0ellRWS1xV292WDFCbw?oc=5 | → 대표: 횡령 방지책 공시 의무화…기업 결산, 내부통제 부실 따진다 - 조세일보 |
| kifrs | biz.chosun.com | 내년부터 시행되는 K-IFRS 1118호…금감원, 실무참고자료 마련 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxPTFJNVld3b0FENVlkNFk0dU5qMjE4Unl6bU9rSjdZQkFXZ2lDcDJCWEFvVEU4Vm5ZaUpiMzd5c2lMSHFQOW5xMFdoUVV0bTBYVjhydDNIVnRlOXA5R1Y0VTM3WmVjak5xS0NYUFl6WERRdmRmeUIwcHF5R1lhak9WcFUyOGxEd2k50gGcAUFVX3lxTE1MYkEzVmJ3VXBISkFiNGdxLWtRcWJKRnhMczh0V1h6U19aZGFQU3dHemY0RmtyU1F6T3U3aGhzbUdtU3FZT1BPN3UzVHk4WWptejhaamt2cklmZVgxUU1ub3Q5bmpUM2RiZVFVYV9Lc1V3VXh5NGMtZVVpRWRQX0ptb0o3NTRPRzFqOUttY2lyVjBuaHJmS0lhRzVabA?oc=5 | → 대표: 새 회계기준 K-IFRS 1118호 시행…1분기부터 영업손익 차이 공시 - 머니투데이 |
| kifrs | ezyeconomy.com | 새 회계기준에 영업손익 표시도 바뀐다…내년 1분기부터 차이 공시 - 이지경제 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1oOFY4QV9WU3hzblJiek9WRVg5MFFQMXJlMjFEZThLSVlFVklQWmtNNVhlVkFsaG5Sd1RDcl9ZbThCSHpZLTN2NWZsQkxKV0hTa0I1dU95dzhkaU5LelZnc2RKQ0swRktZclNLQ01n?oc=5 | → 대표: 새 회계기준 K-IFRS 1118호 시행…1분기부터 영업손익 차이 공시 - 머니투데이 |
| kifrs | news1.kr | 투자·재무·영업 구분 '새 회계기준'…1분기부터 신·구 차이 공시 - 뉴스1 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE9sclZheEE4cWhxbi14ak1ZeGdHX3dtSHhmX1pXajV4X1pETjVxQVUzTEFHZV8wQVZ4T1A2ZV8wRGNpck9xMEgtZEVER3lncE5kTXR2bUU3S1REOVh4YWNqaXN0TQ?oc=5 | → 대표: 새 회계기준 K-IFRS 1118호 시행…1분기부터 영업손익 차이 공시 - 머니투데이 |
| kifrs | yna.co.kr | 내년 IFRS18 시행…1분기부터 신·구 기준 영업손익 차이 공시 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBZS0ZTNjRUZWVWOEs3VVhHM25pNzdTNk1zam9oaldDYUNaOFlxS3RBSnphRGNoSTJOMXh6aVpOOWFOdTA1aVhmbldXX1EtekRNOTF4OEt0NHFWM2fSAWBBVV95cUxOVFFSbi00MzgwMVQ0UkZCRklyNS1XbHA4WUxYcjB1NEt2cFR0RG9sQ0NmOXlrWEFuYy1LemxoZkdWZXpWMEFrcm9vcVltdktFS1psVHpfRHBkY2lRcnN4Z1c?oc=5 | → 대표: 새 회계기준 K-IFRS 1118호 시행…1분기부터 영업손익 차이 공시 - 머니투데이 |
| kifrs | seoulfn.com | 내년 1분기부터 영업손익 차이 공시···금감원, 모범사례 공개 - 서울파이낸스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9YRWI4b0xrazlPY1BCYjhKNzBVMUZaQTI2Zk41cFJBWTlyQXdOMktaXzRxOTRVVmFMbUFMSGNObkRBRG85UnRIR041bGdZRGhjbjhHUjhQVHc3UWpVeFlnRlU2VE9jVmFMR3c?oc=5 | → 대표: 새 회계기준 K-IFRS 1118호 시행…1분기부터 영업손익 차이 공시 - 머니투데이 |
| kifrs | joongangenews.com | 내년 IFRS18 시행 앞두고 혼선 차단..."1분기부터 신·구 영업손익 차이 공시해야" - 중앙이코노미뉴스 | https://news.google.com/rss/articles/CBMickFVX3lxTE1td3Nvb3JGQy1iX2xXVkk0TkVrcjdpMjY2TWRiYXJ6WnJ6VHZ0b1psMU5CZ2tkTjRpM1QtbC04Ujk0bEJJTU9lUVhNcDZ1LXRTcmFTWkRjUEY2RmRFZTZyWEZVZ2RMdE9Yd2NMN0MtRDZFQQ?oc=5 | → 대표: 새 회계기준 K-IFRS 1118호 시행…1분기부터 영업손익 차이 공시 - 머니투데이 |
| kifrs | insjournal.co.kr | 자금부정통제 공시 전면 시행·금융사 감사전 재무제표 필수… 금감원, 2026년 결산 유의사항 안내 - 보험저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1OdXVFVldsWkJ6eUc2RjVKSkFDNUw3ZlA3VHd0Q2J3YXhWQTFUZ25qc1F3ZElQWjcwY1M1UXhXelR1UTJqWnRWTi1oa3FwQXhsd3MyYjR4QW5pcDRVamZIc3R4X0JXc2M3NVVBc3p6dw?oc=5 | → 대표: 횡령 예방 활동 공시 전면 확대…“감사 전 재무제표 기한 지켜야” - 서울경제 |
| kifrs | m-i.kr | 금감원 “올해 결산부터 자금부정통제 의무공시 전면 확대” - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1QTHVqR2hvZzFSeGxfdVFHWGlCUzZ6WkdmNFhkekdfeVctMzA4Znp4eFJkWk1ickJMR0pHSzRvR2ZxdTVadmxkaTl1MmJ3X2EtekM4MTBWOU9hVFhhU0ZZaHBRaHg?oc=5 | → 대표: 금감원 "올해 결산부터 자금부정통제 의무공시 확대" - 매일경제 마켓 |
| kifrs | seoulfn.com | 금감원, 연말 결산 유의사항 안내···자금부정통제 공시 확대 - 서울파이낸스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9uM2lfcGVCVFB5dGM5YWs5UFp2T3dsNGM3VlEwczY1dXJQR1UzZjdTdWtiZGZzbnZkcWs0MnVIMDBsbGVsNHRYaklyeHgyQjZCclFfODdoVUFQanBYOGNENGhQVHYwWHNOSkE?oc=5 | → 대표: 금감원 "올해 결산부터 자금부정통제 의무공시 확대" - 매일경제 마켓 |
| kifrs | newswhoplus.com | 금감원, 올해 결산부터 ‘자금부정통제’ 의무공시 확대 - 뉴스후플러스 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9wNGZsNDBKOXU5eDJsQ1ZSOUlsUFVpSkFfOXA3djhOV2FzNTJueWptT0FPbW01UXNFbjQzbE9xNTJTTF9iLVE5R0RwTUpFb2RZZGxmUGg0RUEtclRRNTc0cVZMc291Yl9xU0VyZmZR?oc=5 | → 대표: 금감원 "올해 결산부터 자금부정통제 의무공시 확대" - 매일경제 마켓 |
| kifrs | newsis.com | '회계처리 위반' 대우산업개발 등 금융위 제재…과징금 24억원 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE9zakdENm5YYzFDYnBDS093WWtkZ2pxeklGMW9WUmNBOGgyU09TNkQ1ZWFuZ3BWQ1ZSSlV3ZnpwRW5LVklYWHF3aTdhSFdHRzF3YzduVnVZRWQtT042MklOX9IBeEFVX3lxTE1SaEdDTHFTVlkzeXY2UU94ZUxnVmJDOERyX2gwZlVrdjlFeFo1Ylk1TTFDa3JuaENIc0doYXNibmE4Q1FkTGNoUmZ6UzVtNUgxM0oyRlM5U1RsaDdBRE5wa0FDTE5BNEZuNnRTWmlnLWFLM0t4SnE5UQ?oc=5 | → 대표: 회장 횡령 숨기고 회계처리…대우산업개발 과징금 13억 부과 - 머니투데이 |
| kifrs | news1.kr | 금융위, '회계처리 위반' 한주에이알티 등 제재…과징금 24억원 - 뉴스1 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE5pa09kQTI1bkduZlp1VDJVV25UZnZPQVNtSU1aZkdoYlMwN2NQWmJXN0tXQjBKdE4zXzZ1dnhsd2dfOFpDdFpuZTVYZEFHalQwWThxMC1OWVIxODJtZDQ4?oc=5 | → 대표: 회장 횡령 숨기고 회계처리…대우산업개발 과징금 13억 부과 - 머니투데이 |
| kifrs | yna.co.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBBaTBXQXdxd01sd0pMeTgtWjJpTUJYUFdpdmhUVFpYNDl0bGhqd09BWjdoZElDRkZ5NUx0clVQb2xfcUVPRUdMd1Y5bVBOUjByMnUtaVRfYkdJSGvSAWBBVV95cUxNYlFEbU1DRjU5czg3V0Z4U0dwcXU3ZXhYTVR3eGVXajlkLTVPWnNFSWh3cEJjWW90Q1hLekNLS0F0Z0U2Y0VGUW5kOVdCdnJUQy1kTGNlRnc5QThUT2xKbzQ?oc=5 | → 대표: [게시판] 금감원, 내달 회계기준 제·개정 설명회 - 매일경제 마켓 |
| kifrs | asiatime.co.kr | 금감원, 내달 회계기준 개정 설명회…실무 대응 지원 | https://www.asiatime.co.kr/article/20261127500383 | → 대표: [게시판] 금감원, 내달 회계기준 제·개정 설명회 - 매일경제 마켓 |
| kifrs | yna.co.kr | [게시판] 금감원, 내달 회계기준 제·개정 설명회 | https://www.yna.co.kr/view/AKR20261128054000002?input=1195m | → 대표: [게시판] 금감원, 내달 회계기준 제·개정 설명회 - 매일경제 마켓 |
| kifrs | view.asiae.co.kr | 금감원, 내달 K-IFRS 제·개정 설명회…선착순 각 350명 | https://view.asiae.co.kr/article/2026112716555610618 | → 대표: [게시판] 금감원, 내달 회계기준 제·개정 설명회 - 매일경제 마켓 |
| kifrs | 이데일리 | 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 | https://www.edaily.co.kr/News/Read?newsId=01207046645650968&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - 이데일리 |
| kifrs | ajunews.com | 금감원, 내년 새 회계기준 시행 앞두고 K-IFRS 설명회 개최 | https://www.ajunews.com/view/20261130073816481 | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - 이데일리 |
| kifrs | dailian.co.kr | 실무사례까지…금감원, K-IFRS 제·개정 내용 설명회 개최 | https://www.dailian.co.kr/news/view/1720784/?sc=Naver | → 대표: 금감원, ‘2026년도 K-IFRS 제·개정 내용 설명회’ 개최 - 이데일리 |
| kifrs | yna.co.kr | 횡령 숨기고 매출 부풀려…증선위, 회계기준 위반 5곳 제재 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1MVW1wcUljVnRESDlvUjI4eFRLWGJ3bFVrUmNpbVd0VVJZa0F5R3hGXzVrX21XYU45VlU3VTRnMl8xNmdxZ3JIdGdMN28yZ20tbWZuQUxUWHN2UkXSAWBBVV95cUxNZlMyTkFGOFF4OWlBcGVYVDRpQll6YnpodThMQ3piSHBDMGU4VHllVmFaallmNmFCdTN5TnotTmhjOFdUeGZQVnhSTXpkczlBRmtEYnl4RDNLdUFNcUNTcHc?oc=5 | → 대표: '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 |
| kifrs | newsis.com | 금융당국, '회계기준 위반' 휴민로보틱스 등 5곳 감사인 지정 조치 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE52cVIwcHZXSjVQSU82LUU1cTFGaUpqUW1wQTJFeVVhVGZZbkNHVnBmUE45MEp6UWc4eFBGLXR2Znp0c1duTWRtcGJ4aGRaSHNfV2VBRzZNWkt1bTVkNDhlMNIBeEFVX3lxTE9KTklaaHJzMHFkUUVkbldnZ3NoZkU4bUFNOEVDZHpKVWdnV0dWNlFaVjlZSE5XSURNcl9JM1JUUHRXY0NUbkkyVjJJU211RW5pRTIxcXlMcWpTZlpONklENnR3MkRTd3o5eTlxeE5aTjZRSkZTc0JMZw?oc=5 | → 대표: '회계기준 위반' 아진산업 등 코스닥 5개사에 과징금 - 머니투데이 |
| kifrs | econovill.com | “내년 회계기준, 어떻게 달라지나”…금감원, 내달 K-IFRS 설명회 - ER 이코노믹리뷰 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5yYlRNMEZRampHZjFkSHBMd0dybVlsY0d6SFV6TlFSSmtTTFl2OV9kSWk1NVZsejFmT250RC1hOWNIY2N2dVdodDRVV01RRnlXZHdDNG50QVRwRDd5c0g4UFdDSWNIT2dFQ3J2Zg?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1OV0dfRDczcDMwdGljSGJHd0JmRWp6d1U3SzZfMHhaTGM1c1IxV0phY0JES0J2THVlVGpoSUU0REotUW41RTBnS1phOEdOT0U5Z1pPbGxENHFuY1dncWtNYtIBeEFVX3lxTE9OZE1oLUU0R1RQcjEzdWxfNXFzQlh0SlU5czdEMHJqOFVWZUhIcWtvRXM4QjhETEVvbXVzNEZyT0VINXh6TkRDd29zWlhxUElCSEM2cUJRMF9lLXBmSGkwdWZ6TzBWcVd0LWpSSGxpeTByaW9sOUt1Tw?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | econovill.com | "내년 회계기준, 어떻게 달라지나"…금감원, 내달 K-IFRS 설명회 | https://www.econovill.com/news/articleView.html?idxno=758832 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | newsis.com | "내년 바뀌는 회계기준은?"…금감원, 내달 K-IFRS 설명회 | https://www.newsis.com/view/NISX20261128_0003887122 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | pointdaily.co.kr | 새 'K-IFRS' 도입 대비…금감원, 내달 제·개정 설명회 연다 | https://www.pointdaily.co.kr/news/articleView.html?idxno=327957 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | news1.kr | 금감원, 내달 K-IFRS 개정 설명회…기업 회계 실무자 등 대상 | https://www.news1.kr/finance/financial-policy/6369594 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | etnews.com | 금감원, 2027년 새 회계기준 시행 앞두고 설명회 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE9qQUZNQldEb2hZX2RCblF2QUxCSlRuRC12Z0JRNTV5V1JkMTRaaWdSQnVNcEctZkp0RktKcS1ZcHlqSXFZSG9LR2dfcXJZZw?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | etoday.co.kr | 금감원, 내년 새 국제회계기준 시행 앞두고 기업·감사인 설명회 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE0tenNoWWpQV1pCTkEzR09lU1MtdUlkcFR0Q21xVndvOW9lNV9mWklja3pBd0liVEFDNzc0Mkczc3VWQm5rMV9xeUw2WTBGVnpfV0lDSQ?oc=5 | → 대표: 2027년 K-IFRS 제1118호 시행 대비…금감원, 설명회 두 차례 연다 |
| kifrs | tfmedia.co.kr | 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 | https://www.tfmedia.co.kr/news/article.html?no=208000 | → 대표: 회계기준원, 내년 K-IFRS 제1118호 시행…투자자들에 주요이슈 설명 - 조세금융신문 |
| kifrs | fins.co.kr | 보험사 영업이익 셈법 바뀐다…IFRS18의 변수 - 보험매일 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE45VzNEekJiLXZWSnkyeHV5SVpPak5GREpmLXdQd3BtNGNDR3FQSXA0MjRraFc1VmpUUGtEX0tTYnh6bjc2eUJtMlNoVTYyVXFIcmZEenRzWTdrRF9DU25PbHZhRDNycXdt?oc=5 | → 대표: 내년 보험사 영업이익, 숫자만 믿기 어렵다… 신·구 기준 동시 공시 - 파이낸셜포스트 |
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
| kifrs | koreareport.co.kr | 내년부터 기업 영업이익 산정 기준 바뀐다 - 코리아리포트 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1salNxTklxeU1PdTVjb180akZoaWUzUVFDVFpTUVlLeHRPb1VQOGctQnhwUU1FTFpFZldqQjlCWUNaNm92MC1FMU9jRTZHZUVxMUZ1WWtxZjhXeUNYWGJ5dzNXcS1ZOTJiM0tJX2RuSng?oc=5 | → 대표: 내년부터 기업 영업이익 계산법 바뀐다 - 뉴스핌 |
| kifrs | tfmedia.co.kr | 금융위, '회계처리 위반' 해태제과에 9억 과징금·감사인지정 3년 - 조세금융신문 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE1nVW9jUjhaYTVIc1p6ZjFubzYwSEFsUDl4Zkw3dkpKN2hoeHJoUHFBVDFVa3kwZm5XSEpwM0lXcUd3ZjRiZkhVcThYYlNRa0dfOFZCdUFENUpLVGFWclp2UTNvcw?oc=5 | → 대표: 금융위, '회계처리 위반' 해태제과·관계자들에 13억 과징금 - 연합뉴스 |
| kifrs | dailymedi.com | 셀바스헬스케어, 회계기준 위반…외부감사인 2년 - 데일리메디 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE4xaVlFekdIcGhMSndrR09HejgtSUlJY2ZodnRYRFpUTjhZRi11Q0JSbVBnUTA4RHhFNF9BQThOQVh4b0R4VE5qUVliV3hFVmItRUJadHZnLXZfX1N1b01Xd0hfdjF3QWpI?oc=5 | → 대표: '회계처리 위반' 셀바스헬스케어·대우산업개발에 감사인지정 - 연합뉴스 |
| icfr | 이데일리 | 횡령 방지 내부통제 공시 전면 시행…금감원, 결산 유의사항 안내 | https://www.edaily.co.kr/News/Read?newsId=03683446645681472&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 대표: 횡령 방지책 공시 의무화…기업 결산, 내부통제 부실 따진다 |
| icfr | srtimes.kr | 금감원, 결산 앞두고 기업 회계·내부통제 관리 강화 당부 | http://www.srtimes.kr/news/articleView.html?idxno=221165 | → 대표: 횡령 방지책 공시 의무화…기업 결산, 내부통제 부실 따진다 |
| icfr | mydailybyte.com | 엔비디아, 내부통제 취약점 공시와 핵심 인재 상실 위험에 3.5% 하락 - 데일리바이트 | https://news.google.com/rss/articles/CBMikwFBVV95cUxNYldQSlFrNURGd3R2S0w3aFhYa2c4VFl0TjBxdzF2RmJSM1BhSDNiNkc1UWpIbkZjZENUQWN2WVF2elRjZU5jUFVNeXIwaFBoVDRwcVhiMUdzNDE1YjJTV2tFNkJDTTFjTjlmOGxFNWhyTmVhWWFPeDkyclVqck1Kc3ZVYVlvX0ZnYnpfQk9VWWxWQ00?oc=5 | → 대표: 엔비디아, 내부통제 취약점 공시 후 3.5% 하락…128달러대 - 블루밍비트 |
| icfr | tokenpost.kr | 엔비디아, 내부통제 취약점 공시…10-Q 제출 연기 - 토큰포스트 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE02cFJ2QjMtV3dCZWJfVXF0S2NoNGhKZm1BUXZmLWNjem5jOUlNWk16eEV0ZDdCY09ZYk9TRjFZQVU4QWs5NW9nZzJfaTNMR0NXUm9uRE130gFbQVVfeXFMTTZKeVZoV1JLcDlhSklFY3ptVVV6bzJ4ZjUxWmNYcHdqaXlvT01NS3p3ZFNvc0puN0VRWFNfZEFCRGZhdGxzX0Ywa2lfX2ZWRWZxeFpuQkt4V19SZw?oc=5 | → 대표: “젠슨 황 논란에 흔들리는 엔비디아”…美 당국 조사에 내부통제 취약점까지 - 블록미디어 |
| icfr | ceoeconomy.com | 엔비디아, 젠슨 황 조사 속 10-Q 제출 연기…내부통제 취약점 공개 - CEO Economy | https://news.google.com/rss/articles/CBMitAFBVV95cUxPWDJzajE5bk5KSzRaR3V1aWZCNEdTWnFIME16ZTVJU1JHazRpTzRORXc3THRXU1U4eUJ4M1paNUpkZ0FVRy1uaEl6a2tHLThDNVFpbnd3YnlBTzA2dDdYVFF5WFNuMDYxVUhZV3R5eUNlanhieTQzNV9fXzVvaUJMR3EwaV9MNG1hdFBhc2Ruc2p5N082c2xkbE5DVXN6TlZyMVJ5N3VtYnZzNWNZNlQyR2RTeWI?oc=5 | → 대표: “젠슨 황 논란에 흔들리는 엔비디아”…美 당국 조사에 내부통제 취약점까지 - 블록미디어 |
| icfr | news.einfomax.co.kr | 엔비디아, 지연된 분기 보고서 제출…내부통제 미비 인정(상보) - 연합인포맥스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE1RQU1FUTh3ZDEtZERyZzFOWGJseERVTk43VEZibUZaV3pPTnVZTUlBOFFhY2tLaEthNURkZWp2M25PaWFrTmhRUHI2UHUyaWdCN05feXM0UkZMdjdrUXFxREtQLVhwLVJhSkViVzZLdmE?oc=5 | → 대표: “젠슨 황 논란에 흔들리는 엔비디아”…美 당국 조사에 내부통제 취약점까지 - 블록미디어 |
| icfr | mstoday.co.kr | 엔비디아 내부통제 논란…황 CEO 연봉 1달러? - 엠에스투데이 | https://news.google.com/rss/articles/CBMibEFVX3lxTE8yNmJCNXN0REZVMzdVdjNVanVvcnlaVzRJWmRyVUdCSXpxSy1JWlBqRU13cGVyNnQtcTFJWkxIdGJLVGhlaTI3ZGxlVTJWMUZ0WTA0UDBYNndLZ2lHTEotYzNkN1YwSVdpS2I4WdIBcEFVX3lxTFB1cVN1OU9SSVhacWlXRUkwb2N4MDlVM01POXhRdUpaSjZrazhBNkpnZVhyU3loclJfclNqa0VlbTk4ZWZwb0c3bkh0OXF3Q2dEVmRUOV9BeVdPc2hET0VBWmNSNVpwZ1JCbGxEamVEZ1Q?oc=5 | → 대표: “젠슨 황 논란에 흔들리는 엔비디아”…美 당국 조사에 내부통제 취약점까지 - 블록미디어 |
| icfr | newscenterkorea.com | 엔비디아, SEC에 "내부통제 중대한 취약점" 공시… 황 CEO 조사 속 분기보고서 제출 늦춘다 - https://www.newscenterkorea.com/ | https://news.google.com/rss/articles/CBMickFVX3lxTFBtQ05XbmxvWHZiYnliOHZQYlRrZzJPaHU3dmFsS2xfZnBGbjNzMWM4RVJPd2lFcDZXOXVZSGdVZVBXYmx0Z0pTRzVtbUpQUDVjLTRIRW9SZGNhRWZhcVgxN09NYVlubDFpSmhObjg0UzNKQQ?oc=5 | → 대표: “젠슨 황 논란에 흔들리는 엔비디아”…美 당국 조사에 내부통제 취약점까지 - 블록미디어 |
| icfr | contents.premium.naver.com | 엔비디아 10-Q 제출 연기, '중대한 내부통제 취약점' 공시… 저는 12월 9일 마감까지 새로 사지 않습니다 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMilAFBVV95cUxOME1laWQzZWc0QlRKMm1yTzItOEdNQWNtaFB1X3ExblEzUDh0eDlXWkNBM21sM2IyMnZMdElocjI0Y1FTcDg4VUJHOXBMTzFyX2haUDFGZVp3UGRadFFSNTR1LUFESTFuajhVa0FGQ254VDNBVklRbGFfTGVLWGNrUVVnc3QyWkVrOWFSREIzVWdJT0hq?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | unite.ai | NVIDIA, 재무 보고 내부통제 취약점으로 10-Q 제출 연기 - Unite.AI | https://news.google.com/rss/articles/CBMikAFBVV95cUxQQWpRekRudzhuTUtxYjBOTHpQaXZrckxBX3V3RXVnMkN6QzVZVkVodkdhMmsxdGxOdnpuSWdHR1dYOGQtakFjZXJJWEtlYlUzcTNCaDN6T1ByOGJNX2l2S3ZxUjFPcXloT3pFdk9CNWJxM0poVmdzaHE0VEFOZm5ZNy1WaGhmTTNVWm9BQlNiQ1k?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | bqe.kr | 엔비디아 분기보고서 지연…내부통제 취약점 - bqe.kr | https://news.google.com/rss/articles/CBMiPEFVX3lxTE1mTGVaSkpOOW12YlpoMnJ2OGpFQjVMNlE4Y053X1VEWlpfWVdsWk9FS3JkNWNZNU8xWVZCXw?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | slist.kr | 엔비디아, 분기보고서 제출 지연…재무 내부통제 '중대 취약점' 발견 - 싱글리스트 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE52NXNERnF3WGVnT0h4SVJ6VUhzMEUydFpwb2VLN3ZQRjdyTjFKeWVQUHVEYkdxeXNuSGUzWlBWMU54cUt2RjVrX2toOEJUWG51M01TZF9MOFVxT3dYSTJzd1F2czVkUQ?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | tokenpost.kr | 엔비디아, 분기 보고서 지연…내부통제 취약점 공개 - 토큰포스트 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9RRUJTd052cTRrcExpZU1BMTRLeFpxYVdZQl9aTU85Y1VlOVo4bzJBbHpCTm4wT05kdkVnSEZLblJ4b1RJX2V6U3NaZUpJYmtfVTlfY19aNE_SAV5BVV95cUxQbWtva2t6cDJwQnlFbjR0WVdid3JjbFhESm95cWpXbDZoUWRZTkxpeXVfRWl3dEVNWVN6UFFEMDBzcXhzcWw0SnNZMjl6X3dfcmJRTEpSRERJSkhGWTBR?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| icfr | news.hada.io | Nvidia, 내부통제의 중대한 취약점으로 분기 보고서 제출 지연 - GeekNews | https://news.google.com/rss/articles/CBMiS0FVX3lxTE1veGF4VXdXNVBtUmVlRlRjTERxMmEzNW1xWlVLb0tHZGFVOTljOURpLW5ZMWg3bXQ5Y2ZoRVlFOFhNWjBEQ0E1MmtHaw?oc=5 | → 대표: 엔비디아 2차 붕괴 신호탄인가 - 10-Q 지연과 오픈AI 겹악재 > 또 8~9% 급락한 엔비디아 = 회계 내부통제 취약점과 공포 확산 - 데일리머니 |
| esg | 임팩트온 | GRI, ISSB 병행 공시체계 제안…GRI 적용 기업 75% 재무적 중대성도 공시 | https://www.impacton.net/news/articleView.html?idxno=31020 | → 대표: GRI, ISSB 병행 공시체계 제안…GRI 적용 기업 75% 재무적 중대성도 공시 - 임팩트온 |
| esg | 임팩트온 | ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관... | https://www.impacton.net/news/articleView.html?idxno=31028 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | ESG경제 | 자본시장법 개정안, 지속가능성 공시 담당이사 서명 명문화…제도적 면... | https://www.esgeconomy.com/news/articleView.html?idxno=17726 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | 이데일리 | [단독] ESG 공시 의무화법 소위 통과…6년 연속 인증기관 이용 땐 금융위 지정 - 이데일리TV | https://news.google.com/rss/articles/CBMieEFVX3lxTE5jdjJUYjZHR3ptTzdQcGZXQ2EzWTB1MTRLYUVSLXFoQXhUdE15X3NmTWdfelhsakx2eGdlUW9VejdsR2pJMlU4OUwya3Z4WGdka0Y0Y0VUazJjYmlZeXFzYThWaEVVMGpxcFctNFZ2MmVScHBGVG5Dag?oc=5 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | eroun.net | ESG 공시 의무화법 정무위 1소위 통과… 2028년 자산 10조원 이상부터 단계 적용 - 이로운넷 | https://news.google.com/rss/articles/CBMiZkFVX3lxTFBLUm5yOGk1YVFZVF9VaVFhd2ZIRDlQTTFTa1J3OVJQSk0zNjU2VGRZWjQtaS1UZjFEUDlSQWFOalJjMVJ4ZGt5Z0ZiVTRWSXN1UXNfQU8wTnBQN1lNUFo3RGFXcnpyQQ?oc=5 | → 대표: ESG 공시의무화법 정무위 소위 통과…ESG 담당이사 서명 의무, 인증기관 자기자본 10억원 이상 - 임팩트온 |
| esg | sdgnews.net | ESG 공시 의무화법 국회 첫 문턱 넘어…2028년 자산 10조 원 이상 상장사부터 적용 - SDG뉴스 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE1ldDZpeV96aVV1RGtwTVp1RTNUVnNpZnRrRS1UdTBKMkFVTkFHZUVhdmVURHBHelB5WUhCSkE4dERlSDVXUUJ5TXdRcGlPaXNUT3AtVU9rT1ZUSG0za0twZDNDaVZEdVnSAWtBVV95cUxQT1lpeFFtWVc1TGxvUnJ0Z19xYnFSRkduRDZkOFpvdXdac21DUmVYY2U4NFp4YTJkR2JXZThLWkM0WjRpaGN5RHNNWVI1VWZtVXJkZFNXdldJNVdvVHNnZThmUnJlV3hiMTBpRQ?oc=5 | → 대표: ESG 공시 의무화법 국회 첫 문턱 넘어…인증기관 등록제 도입 - 한경매거진 |
| esg | e-platform.net | 2028년 3월 ESG 공시 의무화, 기업 법적 리스크 대비 서둘러야 - 에너지플랫폼뉴스 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Ocm00YmhPMXp6TkNsbmFYa3R3M3RMdC1LTnRwV1o1N0Z2aDlTWTVJdDVsQ2pxVm40MmFVaXpnWTJNdEdzZHR0a0hxal8zS0Zvb21OS0pvRHFJTVRYcTVacEgtcFZ4bDFzbmEyZdIBcEFVX3lxTFBicjVtcmp6WGVrTDlBejhIeXE0VVdIMF9BSkxUZ1M4Q0pZN0pCZF9vRVdTUGN2X1Y1dFVnY3EzbndXN3pzNkRFcG1SN1lOVkljajZtWnRrSUpKel95WUdoYm1kbFN1SWNFdlZvc0hxV1M?oc=5 | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | hankookilbo.com | 2028년 ESG 공시 의무화… 기업들 탄소 관리·법적 리스크 대비해야 - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE0wLXdUWE9raFJpckwtOEVyTGpQenBUNXZDWW16UzdCTmJXeEZJemZZZmgtSF9mdkd0YWx4VVliNXRWeXg0NXEwYzFJSE5ZbFFlc05XaXl0X040ckdIVGdOSVJpU3d3eVdiX3dfem9B0gFzQVVfeXFMT2gwblVWcWk3dXVRN1lDY2w1Qy0wZFcxd0F6UUxFclhsYkJzTW11eDlxNjZ3TF9xWnNQSlZFeHZFWmptRlQ0bnFvcFhzMnNETG4taEtWVkFaZGVWSEVkMmxhVF81U19pV29uWFZYWExpM3BtZw?oc=5 | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | m.viva100.com | 1년 남은 ‘ESG 공시’ 의무화⋯ “법적 리스크 점검 서둘러야” - 브릿지경제 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE1jVEV4V0s5SUtFQVhFUUZsM0hnWXlFSnhDVmNkVjJjQlZReGJ5QV9ULWVYcTE3N0dpc0FfR3ViSzU0RXdiREMzZmlKdHpySEJ2Z3RpUzg5MA?oc=5 | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | dailian.co.kr | ESG 공시 의무화 1년 앞…기업들 "탄소 데이터·법적 리스크 지금 대비해... | https://www.dailian.co.kr/news/view/1721438/?sc=Naver | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | g-enews.com | 1년 남은 ESG 공시 의무화…"데이터 체계·법적 리스크 점검 서둘러야" | https://www.g-enews.com/view.php?ud=20261130083639310427fa31d75c_1 | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | worktoday.co.kr | ESG 공시 의무화 1년 앞두고 기업 대응 본격화 … "탄소 데이터·법적 리... | http://www.worktoday.co.kr/news/articleView.html?idxno=92902 | → 대표: ESG 의무공시 1년여 앞으로…“기업 법적 리스크 대비 서둘러야” - 마켓인 |
| esg | weekly.hankooki.com | 공무원연금공단, ‘공공기관 ESG 가이드라인’ 지속가능경영보고서 발간 - 주간한국 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5MTFlTTG9DQUpDei1pLV9pOU1PV3F5bWxWU1lLRkJEV21mX2xXNEg5X0RKaUdTREZjZ09MN0t4T2FFZDE4clFUeU9IS3padHg3UHpidXphSXQwVUJaWnljNDBXaGVxWVRjRUlWdllyWTTSAXRBVV95cUxPMDFSSEVwcDhEaE9HaWdxYTFoOTVzVzRndXd5eTNEWHVqYnRnVUpid3p2bFFWU0sxWWJvTEZrQzFwanN4SWFkTnU1aVY5aTlKbzNpdTZDdmdPZGEzVlpqalMzd1RIdW5rVDVrTE1jRnJDVGkyTg?oc=5 | → 대표: 공무원연금공단, 공공기관 ESG 가이드라인 반영 지속가능경영보고서 발간 - 톱뉴스 |
| esg | cstimes.com | 공무원연금공단, 공공기관 ESG 가이드라인 반영 '지속가능경영보고서' 발간 - 컨슈머타임스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE54WnNPUXpqdUVTaWMzOFA5dzVyWFRSUUI4d3pXTUYtNmZuS0dPbzJlR0kxTTZIMVBwNlJ5M3lGeTc0bldWZ3NpWlVWQXpWTVYzRDlGNDRaOVl3a1c1SzdXSnY2MU9SVzRRRmc?oc=5 | → 대표: 공무원연금공단, 공공기관 ESG 가이드라인 반영 지속가능경영보고서 발간 - 톱뉴스 |
| esg | nbnnews.co.kr | 공무원연금공단, 공공기관 ESG 가이드라인 반영 지속가능경영보고서 발간 - 내외뉴스통신 | https://news.google.com/rss/articles/CBMibkFVX3lxTE42c2wtdEgtcG5ucUxuWnRIT3B3NzRPZVN4enlJUDFjVVQtRHpLc3lJeXBBdzY1MW1ZTmFEWXg2ck0tNkUwd0NoZGV4b09BVUtUWHQyUkZ4eW5VVHp6WW5hUXJrUTVBZktrQkdpRURn0gFwQVVfeXFMTWhSX3ZHX3YtZmdqbGt0YnFEMG9ObVhoXy0wUTZkMnU3cWJCVGlfQkF1QUNJbTBTLUNBVDkxSHp0MkczWnNRM0hMcE5Kbmp2TmxVMkhKcWUwVDhMbjJsR20wRGt0UjZydDExZHJyM014dQ?oc=5 | → 대표: 공무원연금공단, 공공기관 ESG 가이드라인 반영 지속가능경영보고서 발간 - 톱뉴스 |
| esg | ddmnews.co.kr | 공무원연금공단, 공공기관 ESG 가이드라인을 반영한 지속가능경영보고서 발간 - 자치행정신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE9HZThSWFNfTU05cmxwOVFPQUNyTFRDVVpiZUYweUFnVnZPaDZpWndRalpJUENjdVB4REo0THJDSnVKbnNrYS0wcmZkelgxUQ?oc=5 | → 대표: 공무원연금공단, 공공기관 ESG 가이드라인 반영 지속가능경영보고서 발간 - 톱뉴스 |
| esg | ekn.kr | [기자의 눈] 보수정당은 왜 ESG 공시 의무화에 동의했나 | https://www.ekn.kr/web/view.php?key=20261219025505344 | → 대표: [기자의 눈] 보수정당은 왜 ESG 공시 의무화에 동의했나 - 기후에너지데이터뱅크 |
| esg | 4th.kr | ESG 공시 의무화 임박…제약바이오, 데이터 검증체계 구축 경쟁 | http://www.4th.kr/news/articleView.html?idxno=2124220 | → 대표: ESG 공시 의무화 임박…제약바이오, 데이터 검증체계 구축 경쟁 - 포쓰저널 |
| esg | joseplus.com | 회계기준원, KSSB 공시기준 파일럿 테스트…전문가 TF 논의 착수 - 조세플러스 | https://news.google.com/rss/articles/CBMiWEFVX3lxTE1RaUpIeDFhcmlxZnNlRzdmaGpSQlVFSmNZVW5SZEE1a3JEQVEtQzc0MGJBWlg4dVRiSF80ZmREakM4NGVqbTJYcFhQNURTVV9DZ0J5T3JBd2TSAVNBVV95cUxQVXlNZWU5R19CVWs4MUZ3S3lnTEhGRGxmTlZCcXcwM1I2RkpwMWhDN2x0TkNkTlhyaGdKZ0FoZmU1T1BxRElhZ1N3M09ZaTJqTDAzYw?oc=5 | → 대표: 회계기준원, KSSB 공시기준 전문가 TF 가동···실무 쟁점 52건 논의 - 서울파이낸스 |
| esg | econonews.co.kr | 대한상의, 2028년 ESG 공시 의무화 앞두고 기업 대응방안 모색 - 이코노뉴스 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1oa0dFSXdCZmRFSE1ndjY2S0tNR3FqUFdPakZ6QUM5QnV2SmtWWXFfR2t3RXl1ZEtyRUJELWFuMXZvVDJfV0RueXNrVVl6OFFEZUxwVllFT09hMnpyekFEWThkeHVOd3dNc1Z2SHVtaw?oc=5 | → 대표: 2028년 ESG 공시 의무화 … 재계, 정부에 면책 보완 촉구 - 뉴데일리 경제 |
| esg | paxetv.com | 상장협, ESG 공시 실무교육 실시…2028년 의무화 대비 지원 - 팍스경제TV | https://news.google.com/rss/articles/CBMiaEFVX3lxTFBWVlJBV0tobXZxeWRCVEctRkpCeVptamdtX3czV2F1UldncUNvMzQwRmg1QnlhbVhXcTdRbjVJVEVhWWVoSzdKbmt5clJCSHIycHVUUHVYRmFuaFMtV3UzMzRDLVMtbUph?oc=5 | → 대표: ESG 공시 의무화 앞두고 기업 실무 점검···상장협, 대응 교육 강화 - 여성경제신문 |
| esg | energydaily.co.kr | [초점] 환경정보 공개가 '기업 경쟁력'…ESG 공시·EU 공급망 규제 대응... | https://www.energydaily.co.kr/news/articleView.html?idxno=205428 | → 대표: ESG 공시 의무화·탄소 규제 대응…대·중소기업 공급망 상생 해법 모색 - 매일일보 |
| esg | hansbiz.co.kr | 삼성화재, 글로벌 수준 지속가능경영 리더십 입증 | http://www.hansbiz.co.kr/news/articleView.html?idxno=891661 | → 대표: 삼성화재, 기후변화 대응평가 최고등급…지속가능경영 리더십 입증 |
| tax | 한국세정신문 | "취득세에도 성실신고확인제 도입" 세무사 지방세 업역 열린다 | https://www.taxtimes.co.kr/news/article.html?no=278333 | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | 파이낸셜뉴스 | 생애 첫 주택 취득세 감면 확대…지방세 개편안 행안위 통과 | https://www.fnnews.com/news/202612211331426391 | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | naeil.com | 취득세, 성실신고확인제 도입 추진 | https://www.naeil.com/news/read/613141?ref=naver | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | kbsm.net | 지방세 개편안 與주도 행안위 의결…생애최초 취득세 감면 확대 | https://www.kbsm.net/news/view.php?idx=546909 | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | gokorea.kr | 여당 주도 행안위, 지방세 개편안 의결…생애최초 취득세 감면 확대 | https://www.gokorea.kr/news/articleView.html?idxno=889991 | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | nocutnews.co.kr | 첫 집 산 청년, 오피스텔도 취득세 감면…지방세 개편안 행안위 통과 | https://www.nocutnews.co.kr/news/6624941?utm_source=naver&utm_medium=article&utm_campaign=20261221145939 | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | yonhapnewstv.co.kr | 생애최초 취득세 감면 확대…행안위, '지방세 개편안' 與 주도 의결 | http://www.yonhapnewstv.co.kr/news/AKR20261221145101wH1 | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | news.sbs.co.kr | 국회 행안위, 민주당 주도로 '지방세 개편안' 의결…생애최초 취득세 감... | https://news.sbs.co.kr/news/endPage.do?news_id=N1008902855&plink=ORI&cooper=NAVER | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | imnews.imbc.com | '생애최초 주택' 취득세 혜택 확대‥지방세 개편안 상임위 통과 | https://imnews.imbc.com/news/2026/politics/article/10002060_36911.html | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | viva100.com | ‘생애최초 취득세 감면 확대’ 지방세 개편안 민주당 주도 행안위 의결 | https://www.viva100.com/article/20261221500697 | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | etnews.com | 지방세 개편안 與주도 행안위 의결…생애 첫 주택 취득세 감면 확대 | https://www.etnews.com/20261221000240 | → 대표: 취득세 성실신고확인제 도입 '눈앞'…세무사 지방세 검증 업무 확대 |
| tax | sejungilbo.com | 세무사고시회, '2027년 법인세 핵심실무 교육' 성황…900명 참석 | https://www.sejungilbo.com/news/articleView.html?idxno=61653 | → 대표: 세무사고시회, 2027 법인세 핵심실무 교육 성료 |
| tax | sejungilbo.com | 26 본회의 통과-법인세법] 비사업용 토지 추가과세 20% 상향…자사주 처분이익은 비과세 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBfRTJCem5RdVlYMVE3ZXc0bnQtR051N1ZSMjAyNkpUamMtRWhzWGVkNEtGZzJWQ2VhVkVWNERsaVVjY3M5TTJSUHVKRHlCcDA1THV3YlQ5V0h1MTNpdmZRNmpIRzlPb0ZxSHpsSA?oc=5 | → 대표: 법인 비사업용 토지 양도 추가과세 10%→20%…2028년부터 적용 > 법인세 - 조세일보 |
| tax | dailian.co.kr | 대한상의 "적자 중소기업도 R&D 세액공제 혜택을…현금화 필요" | https://www.dailian.co.kr/news/view/1730272/?sc=Naver | → 대표: 흑자 내야 받는 세액공제…상의, 적자 中企 환급 제안 |
| tax | seoul.co.kr | 담뱃세 7500억, 소방 자원시설세로… 생애 첫 주택 취득세 감면 ‘오피... | https://www.seoul.co.kr/news/politics/2026/12/21/20261221500283?wlog_tag3=naver | → 대표: 생애 최초 취득세 감면 확대… 與주도 행안위 의결 |
| tax | mbnmoney.mbn.co.kr | 생애최초 주택 취득세 감면 확대…국회 행안위 의결 | http://mbnmoney.mbn.co.kr/news/view?news_no=MM1005988605 | → 대표: 생애 최초 취득세 감면 확대… 與주도 행안위 의결 |
| tax | 이데일리 | 조세硏 "스테이블코인 발행·유통수익에 법인세, 개인 대여엔 이자소득... | https://www.edaily.co.kr/News/Read?newsId=03247206645678848&mediaCodeNo=257&utm_source=naver&utm_medium=referral&utm_campaign=news_syndication&utm_content=original_article | → 대표: 법인세 폭탄에…ICO 빗장 풀려도 국내 발행 주저하는 코인 재단들 |
| tax | topstarnews.net | 연말정산 혜택, 국민연금 활용법 | https://www.topstarnews.net/news/articleView.html?idxno=16306165 | → 대표: 첫 월급 받은 사회초년생, 연말정산 때 놓치면 손해 보는 세금 혜택 |
| tax | ichannela.com | 렌터카 업계 “지방세법 개정안 철회하라”…세금 인상 규탄 집회 - 채널A | https://news.google.com/rss/articles/CBMiXkFVX3lxTFBsaE8tUTZ3RUNlSWZzd3NmWmRqMzZ3cUI4Tkp0enpnOEg5Y1JNRHBSNmlReURFRDY3YTV4VVRMYkxoLWxFcVdaRjE3RGRwclUtM1VLdmR4aUxDYTBvSXfSAWNBVV95cUxOTVY4dWNQR28xYk41U290dzg5dmFhTU9ISzJtV2h3SHh6MFpSRjQ4ZEZ5V2hvUEJnbHoxZ3d2eHlyM28wZlNuaHZ5cHhtb1ZKTjVqV29YVktfck5KR2xOZDBrb0E?oc=5 | → 대표: 충북 렌터카업계 “장기렌터카 증세 반대…지방세법 개정안 철회하라” - 충청타임즈 |
| tax | m-i.kr | 용인시 중부권광역급행철도 영세율 확대 세법개정안 상임위 통과 - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5ITDF5WWJXWENpd0t6T3ljMVpNOHQ2WGwzT291Y1ZuS2cwY3hVQzViR0FDZUZqLVNoV2daRVBaREhTejNpcWx5YW5VMnFkWWphQ2tZLUN2ak5iWEJ1ODh3T2xVcnM?oc=5 | → 대표: 용인시 건의 철도건설용역에 따른 부가세 세법 개정안, 국회 상임위 통과 - 인천일보 |
| tax | dongbangilbo.co.kr | 용인시 JTX '부가세 영세율' 길 열렸다…세법개정안 국회 상임위 통과 - 동방일보 | https://news.google.com/rss/articles/CBMic0FVX3lxTE53X3JWMzVwa0U2XzZQMkVXLXRoS2hkdG1NemlMNzd4WUNILUp4LVI3a0loOThvM0FnRW95akZ6RDJYMHlOVXdKMUgwZ0hiZTNHYXllT29VSFRYdmU5UFM1VHdVbEh2bWhqYlVtYnZYYVFwSjA?oc=5 | → 대표: 용인시 건의 철도건설용역에 따른 부가세 세법 개정안, 국회 상임위 통과 - 인천일보 |
| tax | journal25.com | 용인 JTX, 부가세 영세율 적용 길 열려…세법개정안 국회 상임위 통과 - 저널25방송 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5tU0lkREc0RGlLWEVzS2U1T2VQd0FxeHdGaVlqVmhlUlhTbjkwb3MzaWY0MTVIMzhUWk9KUXBnNHhTNWtoTkZvRENpMUt0WVFNcnZQNHd2UlhGcGdDSFU1ck0xYkxKUW9TOHptMQ?oc=5 | → 대표: 용인시 건의 철도건설용역에 따른 부가세 세법 개정안, 국회 상임위 통과 - 인천일보 |
| tax | pointe.co.kr | 부산시, 지목변경 취득세 숨은 세원 찾아 400억 세수 효과 | https://www.pointe.co.kr/news/articleView.html?idxno=88951 | → 대표: 부산시, 취득세 과세기법 개발… 400억 원 숨은 세원 발굴 |
| tax | morningtoday.co.kr | 용인특례시, 중부권광역급행철도(JTX) 사업 ‘청신호’ 부가세 영세율 적용 받도록 세법개정 - 모닝투데이 | https://news.google.com/rss/articles/CBMiTEFVX3lxTE50ZE1rdFFtQURYaTJ3aXA3V01KaHlNYkswd0dvM2ZTaUM1TXA4T0RhUGJCd1ZTSjVKS1JISllfRy1pdVU5OTBFc2JyTzg?oc=5 | → 대표: 용인특례시, 중부권광역급행철도(JTX) 사업 ‘청신호’…부가세 영세율 적용 받도록 세법개정 - 수원뉴스 |

## excluded:smb_only (2건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | sisunnews.co.kr | [생활법률_칼럼] 개인사업자 부가세 신고를 위한 2027년 과세유형·매입... | http://www.sisunnews.co.kr/news/articleView.html?idxno=251758 |  |
| tax | imaeil.com | 부동산 중개수수료 요율표는 상한…부가세 10%, 간이과세 중개업소는 4... | https://www.imaeil.com/page/view/2026101018554473359 |  |

## excluded:standard_setter_governance (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| esg | 한국회계기준원 | 2026년 제9회 지속가능성기준위원회(IFRS 재단 정관 개정 공개초안에 대한 검토의견) | https://www.kasb.or.kr/front/board/calViewA.do?seq=1133 |  |

## collect:event_announcement (34건)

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
|  | 재정경제부 | 채권 발행기관 협의체 제5차 회의 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080328&menuNo=4010100 |  |
|  | 재정경제부 | 제1회 부총리배 유관기관 합동 AI 경연대회 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080300&menuNo=4010100 |  |
|  | 재정경제부 | '26년 제5차 조달정책심의위원회 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080308&menuNo=4010100 |  |
|  | 금융위원회 | 제6차 「생산적 금융 협의체」 개최 - 지주, 보험, 증권, 정책금융과 ’26년 추진 경과, ’27년 계획 등 논의 | https://www.fsc.go.kr/no010101/88450?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
| tax | sejungilbo.com | ‘한국 세법학 40년’ 돌아본다…한국세법학회, 16일 창립 40주년 기념식 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBvWmZPdElVbGJ2M01fMmdvZlJ6WU41bUQ3ZDdaa0hHR3NxR0VadXE4NE93RndXenhyTjJ3OEpXWllydDhMNFo1a2hmSDVsNTBVd0c3eDFiTzktWGJyVTZuZ2ZoTVEySXNVSkRycw?oc=5 |  |
| esg | newslock.co.kr | 한샘, 지속가능성보고서상 2년 연속 수상…ESG 공시 기준 반영 - 뉴스락 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5QMGN6cXJabW9Fa2xNdUdSRzFZdHhGbkhwdDFsclRXOXRvYjkxWXFtUjNzTm9mdFlJLVFod1RVYW5xUDhpdDN3MU5aVDJXY0hfQ0R2d0ZiREl4RFRhQzZCMW5MTlhTalhQYlV1Nw?oc=5 |  |
| esg | nbntv.co.kr | 한국준법진흥원, 2027 준법·지속가능경영 워크숍 개최 | https://www.nbntv.co.kr/news/articleView.html?idxno=4029620 |  |
| esg | todayenergy.kr | 더씨에스알-동성회계법인, 'KSSB 기후공시' 대응 웨비나 성료 | https://www.todayenergy.kr/news/articleView.html?idxno=306836 |  |
| esg | thepublic.kr | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 강화 | https://www.thepublic.kr/news/articleView.html?idxno=328481 |  |
| esg | news1.kr | "ESG 공시 정교화"…KCC, 지속가능성보고서 12년 연속 수상 | https://www.news1.kr/industry/sb-founded/6366089 |  |
| esg | smartbizn.com | 한샘, ESG 공시 기준 선제 반영···지속가능성보고서상 2년 연속 수상 | https://www.smartbizn.com/news/articleView.html?idxno=160624 |  |
| esg | thefirstmedia.net | KCC, 지속가능성보고서상 12년 연속 수상…ESG 공시 체계 고도화 | http://www.thefirstmedia.net/news/articleView.html?idxno=214593 |  |
| esg | thefirstmedia.net | 한샘, 지속가능성보고서상 2년 연속 수상…글로벌 ESG 공시 기준 반영 | http://www.thefirstmedia.net/news/articleView.html?idxno=214622 |  |
| esg | the-pr.co.kr | KCC, 지속가능경영 12년 내공…보고서상 연속 수상 | https://www.the-pr.co.kr/news/articleView.html?idxno=63488 |  |

## collect:incident (1건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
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

## collect:no_category (294건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융감독원 | 세계적 수준의 자금세탁방지 체계를 구축하고, 민생침해범죄에 대한 대응 역량을 강화해 나가겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250632&menuNo=200218 |  |
|  | 금융감독원 | 투자자의 합리적인 투자 판단과 공정한 시장질서 유지를 위해 허위,과장광고를 근절해 나가겠습니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250630&menuNo=200218 |  |
|  | 금융감독원 | 2026년 결산 및 외부감사 관련 유의사항 안내 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250629&menuNo=200218 |  |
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
|  | 금융감독원 | 반복되는 매출 부풀리기, 주의가 필요합니다 | https://www.fss.or.kr/fss/bbs/B0000188/view.do?nttId=250522&menuNo=200218 |  |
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
|  | 재정경제부 | 청년의 목소리로 더 나은 내일을 그리다 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080330&menuNo=4010100 |  |
|  | 재정경제부 | 공공기관운영위원회, 민간위원장 주재 첫 회의 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080344&menuNo=4010100 |  |
|  | 재정경제부 | 「2027년 경제정책방향」 발표 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080312&menuNo=4010100 |  |
|  | 재정경제부 | 「국민일자리 프로젝트」 발표 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080320&menuNo=4010100 |  |
|  | 재정경제부 | 공공기관 K-마루 3차 업무협약식 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080295&menuNo=4010100 |  |
|  | 재정경제부 | 지역상권 혁신 관계부처 TF 개최 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080310&menuNo=4010100 |  |
|  | 재정경제부 | 「3대 민생 프로젝트」 추진방안 발표 | https://mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080301&menuNo=4010100 |  |
|  | 금융위원회 | 부실징후기업의 신속하고 효율적인 정상화를 지원하는 워크아웃 제도가 공백기간 없이 운영됩니다.. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88459?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | “세계적 수준의 자금세탁방지 체계를 구축하고,  민생침해범죄에 대한 대응 역량을 강화해 나가겠습니다“. 금일 등록된 게시글 | https://www.fsc.go.kr/no010101/88458?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 2026년 D-테스트베드  시상식 및 현장 간담회 개최 | https://www.fsc.go.kr/no010101/88451?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 「3대 민생 프로젝트」 ➋ 금융 안심:서민에게 다가가는 금융 | https://www.fsc.go.kr/no010101/88447?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 공정위‧금융위‧국세청‧금감원,  민생침해 불법행위 공동대응을 위한 MOU 체결 | https://www.fsc.go.kr/no010101/88440?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 상호금융권의 구조적 문제 해결과 미래 대응을 위해 관계기관과 민간 전문가가 힘을 모으겠습니다. | https://www.fsc.go.kr/no010101/88433?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 국민성장펀드가 K-바이오 산업의  글로벌 도약을 뒷받침하겠습니다. - 이억원 금융위원장, 대전 바이오산업 현장을 찾아 업계의견 청취 | https://www.fsc.go.kr/no010101/88431?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 이억원 금융위원장, 포용금융을 확산하는 ‘사람 살리는 금융’ 릴레이 캠페인 동참 | https://www.fsc.go.kr/no010101/88429?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 복잡한 고민은 한 곳에, 든든한 지원은 한 번에  - 「대전 서민금융 복합지원센터」 개소 및 「’27년 복합지원 업무계획」 발표 | https://www.fsc.go.kr/no010101/88426?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt= |  |
|  | 금융위원회 | 「온라인투자연계금융업 감독규정」일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4201 |  |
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
|  | 금융위원회 | ｢은행업감독규정｣ 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4177 |  |
|  | 금융위원회 | ｢금융소비자 보호에 관한 감독규정｣ 일부개정고시안 규정변경예고 | https://www.fsc.go.kr/po040301/view?noticeId=4176 |  |
|  | 정책브리핑(국세청) | 청년의 지갑을 지켜주는 알짜 세금 혜택, 놓치지 마세요! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795149&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국세청) | 국세청 체납관리단 실태확인원 1만 명, 올해 활동 마무리 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795103&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | 부실징후기업의 신속하고 효율적인 정상화를 지원하는 워크아웃 제도가 공백기간 없이 운영됩니다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795211&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(금융위원회) | "세계적 수준의 자금세탁방지 체계를 구축하고,  민생침해범죄에 대한 대응 역량을 강화해 나가겠습니다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795192&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |

## collect:noise_keyword (3건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| kifrs | brunch.co.kr | 10화 주가가 떨어진 뒤에야 재무제표를 여는 사람들 - 브런치 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE1fbmc1cjQ0clJqVE5wZ2JoQzl0UU5LSnpHcW5EWlFxUjU2QjgyaWU1MnVBT01JdXI4d3RTOUg4Z2s3MG1jSHc?oc=5 |  |
| kifrs | 일간NTN | 금감원, 주가수익스왑(PRS) 회계처리 논의 진행경과 공개 - Daily NTN | https://news.google.com/rss/articles/CBMiakFVX3lxTE1rT0dOWG1PU3VRUWI4V3R3bWhvaEs3RXNOSkpQY2JneURpVkV5YmpQMWF5YmtMNDlrcTBKVklTckN1VHdVQ05QaVpuT1A4MnZCYnZFWnIwaVVBM05ISHlYejJNaFNFQ3k3NEE?oc=5 |  |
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

## collect:out_of_scope (203건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 한국회계기준원 | [공지사항] 본인 인증 서비스 일시 점검 안내(2026. 12. 19.(토) 21:00 ~ 2026. 12. 20.(일) 04:00 ) | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] 한국회계기준원 홈페이지 유지보수 입찰공고 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] '26년 12월 KARI Accounting and Sustainability Research Seminar 안내 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] K-IFRS 제1118호 정착지원 TF 논의 내용(6차) | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] 홈페이지 게시_본인 인증 서비스 일시 점검 안내(2026. 11. 14.(토) 22:00 ~ 2026. 11. 15.(일) 04:00 ) | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [공지사항] '26년 11월 KARI 실무 세미나 안내 | https://www.kasb.or.kr/front/board/comm010List.do |  |
|  | 한국회계기준원 | [세미나] IASB 위원(Nick Anderson) 초청 투자자 세미나: K-IFRS 제1118호 ‘재무제표 표시와 공시’ | https://www.kasb.or.kr/front/board/calViewA.do?seq=1129 |  |
|  | 정책브리핑(국방부) | 핵추진잠수함 범정부협의체(TF) 제3차 전체회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795219&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 2026년 하반기 국무조정실 및 국무총리비서실 청년인턴 정책참여활동 발표회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795220&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(법제처) | "내가 바로 골든벨의 주인공!" 법제처, 어린이법제관 '법령퀴즈 골든벨 대회' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795213&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 새만금개발청, 현대차그룹 AI 데이터센터(165MW) 건축허가 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795214&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 숨은재원 찾아내고 예산낭비 줄인 모범사례 한 자리에, 지방재정대상 시상식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795218&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(관세청) | 관세청, 부총리배 인공지능(AI) 경연대회 대상·최우수상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795216&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 고용노동부 양성평등위원회, 성인지 관점의 인공지능(AI), 노동안전 정책 제언 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795210&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | "기업이 오고 사람이 머무는 도시, 함께 만든다." | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795207&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 문성요 청장, 지역간연결도로사업 '스마트 건설기술 시연회'참석 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795205&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 취업 걸림돌, 이제 12개 기관이 한자리에서 함께 풉니다! 천안고용복지+센터 통합 고용서비스 출범식 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795203&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(통일부) | 북한 평산 우라늄공장 폐수 우려 관련, '26년 4분기 정기모니터링 결과 '이상 없음' 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795209&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | [차관동정] 정의경 제2차관, "안전한 자율주행 실증으로 상용화 기반 다질 것" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795204&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 외교부, 영사안전콜센터 사이버공격 관련 보안점검 실시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795202&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 편의성은 높이고, 안전성은 더하고, 생산비는 낮추고! 제10차 농업기계화 기본계획('27~'31) 수립 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795201&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부 장관, 보성 차산업 현장 및  농어촌 기본소득 추진 상황 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795200&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부 장관, 전남광주통합특별시 맥류 파종현황 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795199&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 상생의 노사문화, 일터를 넘어 모두의 성장으로 「'26년 노사문화 유공 등 정부포상 시상식」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795198&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 12.5.~6. 호우·우박·강풍 피해 특별재난지역 선포 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795196&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 영아 학대의심사망사건 심층 분석해 제도적 사각지대 찾아낸다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795194&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 법무부, 새로운 형사사법체계의 성공적 안착에 역량 집중 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795188&pageIndex=1&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 국무조정실장 연말 장병 위문 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795191&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 지식재산처, 지식재산 수익화 생태계 이끌 '지식재산 투자 선도기관' 선정 및 지식재산 투자 공개 토론회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795190&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(지식재산처) | 경기예측부터 경영전략까지, 상표를 보면 경기 흐름이 보인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795186&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 「2026 한·중·일 3국 협력 초·중·고 포스터 공모전 시상식」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795185&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국민통합위원회) | 통합위, 「국민통합위원회 성과보고회」 개최…2026년 성과 공유 및 2027년 계획 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795187&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 국립과천과학관, 국가 연구성과 담은 'NST-출연(연) 로봇연구실' 개관 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795184&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 크리에이터미디어산업 육성 성과를 한자리에 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795181&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 민간 첨단기술을 미래국방의 핵심전력으로! 과기정통부, 국방부, 방사청이 힘을 모은다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795179&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 서천 지진 발생지역 산사태·땅밀림 우려지 긴급 점검 나서··· | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795177&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 외국인 밀집지역 불법 풍속업소  집중단속... 705명 검거 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795178&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 가을철 산불 피해는 줄이고, 국민 안전은 지켰다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795175&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 산림청, 현장과 함께 정책 추진방향 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795173&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기획예산처) | 현장으로 찾아가는 집행점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795171&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(원자력안전위원회) | (공동) 해양 SMR의 안전한 항해, 해수부-원안위가 함께 길을 찾다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795168&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(원자력안전위원회) | (공동) 북한 평산 우라늄공장 폐수 우려 관련, '26년 4분기 정기모니터링 결과 '이상 없음' 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795167&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | AI 기반으로 연구 전주기를 지원하는 과학 AI-Lab 첫 선 보인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795158&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 취약계층의 따뜻한 겨울나기, 현장에서 살핀다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795170&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 북한 평산 우라늄공장 폐수 우려 관련, '26년 4분기 정기모니터링 결과 '이상 없음' 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795160&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 해수부, 원안위와 '해양 소형모듈원자로(SMR) 시스템 규제 협력을 위한 업무협약' 체결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795159&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 국민의 눈으로 중대재해를 예방합니다 "안전일터 포상금" 세부 기준 담은 고시 제정안 행정예고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795157&pageIndex=2&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 수출기업의 해외 기술규제와 인증 부담,  범부처가 함께 푼다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795153&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 조달청, 따뜻한 겨울나기… 사랑의 연탄 배달 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795152&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 2027년 농작물 준보험 신규 도입 및 보험 확대 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795151&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(통일부) | 「장관-청년 평화경청ON」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795150&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 토마토갈색주름과실바이러스 확진 육묘장,  파종 전 종자 검사 추가…바이러스 재유입 차단 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795147&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 닭고기 신선도, 포장 안 뜯고도 '두 단계'로 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795145&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 틈새만 막아도 난방비 줄어, 시설원예 에너지 절감 요령 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795143&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농촌진흥청) | 국산 밀 빵, 수입 밀 제치고 소비자 입맛 잡았다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795141&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기획예산처) | 기획예산처 출범 1주년 평가토론회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795139&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 언어의 장벽을 넘어, 세계와 미래를 잇다 '제3차 특수외국어 교육 진흥 기본계획' 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795136&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 의료용 마약류 처방 및 직접 조제 전 의약품안전사용정보시스템 확인 '의무화' | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795128&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | "지팡이에서 희망으로, 다시 걷는 아버지와 아들" 의료급여 수급자 일상 복귀 우수사례 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795127&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, 2025 정보보호산업 실태조사 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795125&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | AI 신약부터 뇌-컴퓨터 인터페이스까지, 미래 바이오 기술 선점에 8,736억 원 투자 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795124&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 국산 AI 반도체와 피지컬 AI로 국민의 생명을 구한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795123&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 제13차 원자력진흥위원회, '제3차 고준위 방사성폐기물 관리 기본계획' 심의·의결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795122&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 행안부, 12월 24일(목) '공공기관 AI 활용 서비스' 전수조사 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795138&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 2026년 가을배추·무, 콩, 사과, 배 생산량조사 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795135&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 2026년 11월 국내인구이동통계 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795134&pageIndex=3&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국가데이터처) | 2026년 10월 인구동향(출생, 사망, 혼인, 이혼) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795133&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 제방 등 국가하천 시설 일제히 점검… 보수·보강 필요한 406건 단계별로 관리 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795131&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 제13차 원자력진흥위원회, '제3차 고준위 방사성폐기물 관리 기본계획' 심의,의결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795132&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 2024년 지역 온실가스 총배출량, 전년 대비 2.3% 감소한 6억 9,020만 톤 확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795130&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 2026년산 사과·배 총 생산량 전년 대비 9.8% 증가 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795126&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 2026년 공시대상기업집단 공시 이행 점검 결과 공개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795121&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 부당한 지원행위에 대한 건 심의절차 개시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795120&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 국립자연휴양림관리소 유지보수전담반, '26년 성과결산 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795118&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 강유정 장관, "국악계 이번에는 반드시 제대로 바꾸겠다고 약속" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795116&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 고용노동 데이터, 어디에 무엇이 있을까? 500,349개 항목 담은 '데이터 지도' 공개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795114&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | '26년 상반기 항공사 서비스평가 결과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795165&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 공실 공적임대주택, 입주기준 완화해 무주택자에게 신속히 공급 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795164&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | K-글로벌 물류강국으로의 도약 「제6차 국가물류기본계획」 확정·고시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795163&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 26년 하반기 민간 자동차검사소 합동점검 불법·부실 검사소 22곳 적발 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795162&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 달리는 길마다 여행이 된다 … 제2차 '관광도로' 전국 5곳 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795161&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 해수부, 어업인과 함께 열어갈 내일을 위해 수산업 경쟁력 강화 방안 마련한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795111&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 바닷길이 열리는 시간, 미리 알고 떠나요! '2027년 바다갈라짐' 서비스 시작 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795110&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 해수부, 국립 해양 문화 시설 4곳, 하나로 통합 추진한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795109&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | K-글로벌 물류 강국으로의 도약 '제6차 국가물류기본계획' 확정·고시 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795108&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(해양수산부) | 당신의 특별한 시선으로 해양수산부의 정책을 소개해 주세요! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795107&pageIndex=4&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 동아시아람사르지역센터, 김해시 화포천습지과학관에 새보금자리 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795113&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부, 폭염·호우 등 피해농가에 재해복구비 지원 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795106&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | '대한민국 공무원상'에 농식품부 공무원 2인 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795105&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 체류외국인 300만명 시대,  데이터에 기반한 사회 전반 영향 고려해 외국인  적정유입규모 및 비자발급 기준 마련에 나서다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795112&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 2차 공공기관 지방이전 계획 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795104&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 15년만의 퇴직급여법 전부개정 추진적립은 든든하게, 노동자의 선택은 더 넓게 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795102&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 다시 활력 찾는 사회적기업...  신규 인증 전년 대비 46% 증가 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795101&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, 금융권과 국산 인공지능 반도체 활용확산 논의...분야별 연속 간담회 첫발 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795100&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 인공지능 대전환기, 생존의 길 정부와 학계가 함께 모색 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795099&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 『2026 과학 영재 교육 축제』 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795098&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 교정시설, 점자와 수어로 장애의 벽을 넘다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795097&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 정은경 장관, 지역 정신건강 현장 찾아 공적 대응체계 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795096&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 지역이 주도하는 사회서비스 혁신, 국민의 일상 바꾸다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795095&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 건강하고 활기찬 노후 위한 지역사회, 어르신이 직접 만든다, 제1기 '고령친화도시' 모집 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795094&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 인공지능을 배우던 국민,  이제는 인공지능 서비스를 직접 만든다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795093&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국가보훈부) | 충남권 국립호국원 사업부지 부여군 확정  2032년까지 조성 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795092&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국가보훈부) | 보훈부 하나금융그룹  참전유공자 겨울나기 물품 전달식 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795091&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 공공기관 이전으로 지역산업을 키우고  좋은 일자리를 늘리겠습니다  「제2차 공공기관 지방이전 계획」 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795166&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(공정거래위원회) | 금융투자 분야 불공정 약관 시정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795090&pageIndex=5&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 조달청, 직접생산 기준 위반 등 6개사 부당이득금 환수 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795083&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 어디로 숨든, 몇 년이 지나든...  끝까지 추적해 잡아온다. | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795088&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 융합특례인증, 신기술-현행 기준 시차 해소하고 시장진출 길 열어 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795086&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 한-에콰도르 SECA, 12.28일 발효 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795085&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | 산업발전의 근간, 미래를 여는 광업人 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795084&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 일상에서 즐기는 과학, 체험으로 만나는 미래! 국립중앙과학관, 2027년 주요프로그램 공개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795081&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 조달청, 16개 전문기관과 손잡고 공공조달 품질관리 고도화에 나서다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795082&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(원자력안전위원회) | 충남 서천군 인근 규모 3.6 지진 관련, 원자로 시설 안전에는 영향 없는 것으로 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795080&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 중기부, '특별성과·적극행정 통합 경진대회' 개최… 우수사례 25건 선정으로 성과중심 조직운영 이어가 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795087&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 목재를 배우는 오늘, 지속가능한 내일 - 국립산림과학원, 목재교육의 새 기준 「전생애주기 연계 목재교육 표준지침」 발간 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795079&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(감사원) | 국민이 체감하는 감사제보 활성화를 위한 제도개선 및 포상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795140&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정중심복합도시건설청) | 행복도시 평생교육원,  2026 녹색건축대전 국토부장관상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795077&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | [12.23.보도참고자료] 인공지능 기반 질병관리 청사진 마련  제3차 질병관리 인공지능 전환(AX) 위원회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795075&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 정형용 이식용 뼈·치과용 골이식재 의료기기 심사 가이드라인 2종 마련 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795074&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | [보도참고] 식약처, 첨단 바이오 기술 발전에 발맞춰 규제 가이드라인 16종 공개 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795073&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | '나만의 케이'를 찾는 여정, '2027 코리아그랜드세일' 개막 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795071&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | 식약처, 2026 해외직구 화장품 구매검사 결과 발표 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795072&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 창작 현장이 꼽은 문화기술 핵심 방향성, 문체부 연구개발 정책에 반영한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795070&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 소방청, 초고층·지하연계 복합건축물 안전관리 실무교육 신설 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795069&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(소방청) | 중앙소방학교,「전국 소방드론 교수요원 공동 연수(워크숍)」 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795068&pageIndex=6&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 노후 산업단지 재생사업 신규 대상지 3곳 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795066&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 물 채움 없는 백제문화제, 금빛 모래톱 되찾아 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795067&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기상청) | 충남 서천에서 규모 3.6 지진 발생 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795065&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 충청남도 서천군, 규모 3.6(최대진도 Ⅴ) 지진 발생(2보) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795064&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 충청남도 서천군, 규모 3.6 (최대진도 Ⅴ) 지진 발생(1보) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795062&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(성평등가족부) | 성평등가족부, 2025년 특정성별영향평가 결과반영 주요 정책 개선안 권고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795154&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 공공기관운영위원회, 민간위원장 주재 첫 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795119&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 청년의 목소리로 더 나은 내일을 그리다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795183&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 북한 평산 우라늄공장 폐수 우려 관련, '26년 4분기 정기모니터링 결과 '이상 없음' 확인 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795189&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(인구전략위원회) | 지역과 함께하는 국가인구전략 추진,  "제1차 시·도 인구정책책임관 회의" 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795180&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 소(牛) 농장 예찰 검사에서 구제역이 확인되어 방역관리 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795089&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 외교부, 2026년도 하반기 여행경보 정기 조정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795060&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 국가생명윤리심의위, 환자가 의료진과 미리 생애 말 의료·돌봄 계획하는 사전돌봄계획 권고 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795029&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 난치질환 치료제 개발부터 AI기반 맞춤형 의료까지 국민 건강 증진 위한 '대표유망기술' 30개 선정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795028&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 전남광주통합특별시 고흥 육용오리 농장 고병원성 조류인플루엔자 확진에 따라 방역 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795027&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | 중대범죄수사청·경찰청·해양경찰청, 상호 협력으로 중대범죄 대응 역량 높인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795026&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(해양경찰청) | 해양경찰청-한국환경공단 해양 폐유･폐기물 불법 유통 근절 맞손 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795025&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 우리 전통식품의 맥을 잇는다! 농식품부, 대한민국식품명인 4명 신규 지정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795023&pageIndex=7&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 민생대전환의 첫 걸음  일자리-서민금융-주거의 「3대 민생 프로젝트」 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795022&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(재정경제부) | 채권 발행기관 협의체 제5차 회의 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795020&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(개인정보보호위원회) | 개인정보위, 가명정보 우수사례를 공유하고 공공데이터 활용의 실무 길잡이를 제시한다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795018&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기후에너지환경부) | 기후부, 2026년도 에너지 핵심 현안 매듭 에너지위원회에서 '커뮤니티형 분산특구' 의결 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795021&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농식품부 차관, 도매법인과 출하자 지원 등 공익적 역할 확대 방안 논의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795017&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 중대범죄수사청·경찰청·해양경찰청,  상호 협력으로  중대범죄 대응 역량 높인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795014&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(식품의약품안전처) | 식약처, 청년들과 식의약 정책 현장 경험하고 의견 나눈다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795012&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 외국인 계절근로자 관리체계를 한층 촘촘하게, 행정절차는 더 간편하게 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795013&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 여러 부처에 흩어진 직업훈련·일경험·일자리,고용24에서 맞춤 추천부터 경력관리까지 한 번에! | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795010&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(개인정보보호위원회) | 개인정보위, 공공·민간 CPO와 함께 개인정보 유출 대응체계 강화 나선다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795009&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 제26회 미래인재특별위원회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795006&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 제25차 부동산 불법행위 대응협의회 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795007&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | 공군전술C4I체계(AFCCS)  경미한 성능개량사업 착수 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795005&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | 전술교량-II Block-I 체계개발 성공, 우리 군 기동지원 능력 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795004&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국가보훈부) | '친일흠결' 등 독립유공자 24명 정부포상 취소 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795000&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(방위사업청) | [방사청·해군 공동] 국가와 국민을 지키는 바다의 방패 '다산정약용함' 해군 인도 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795003&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(조달청) | 기술선도·균형·공정 성장을 위한 공공조달 규제합리화 본격화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795002&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 한성숙 국무총리 주재 규제합리화위원회 제3차 전체회의 겸 민관합동 전략회의 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795001&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | [참고] 국토부, 일산대교 관계기관 협의체 본격 가동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794993&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | '26년 외국인 부동산 이상거래 기획조사 결과, 위법 의심 행위 543건 적발… 관계기관 통보 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794992&pageIndex=8&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 국토 균형발전을 이끄는 광역교통, 지방권 투자 대폭 늘린다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794991&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 내가 받을 수 있는 혜택, 정부24에서 AI국민비서가 알려드려요 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794999&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 사회연대경제기본법 시행 앞두고  범정부 정책 추진 상황 점검 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794997&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 공정한 평가로, 더 나은 산림정책을 여는 힘 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794982&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(법무부) | 정확한 통역, 공정한 심사, 존중받는 인권 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794983&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | "K-AI Partnership 1년의 협력 성과,  풀스택 AI 해외 진출로 잇는다" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795016&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(인사혁신처) | 위험직무순직 공무원 유족연금 최대 67%로 상향 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794984&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(방송미디어통신위원회) | 청소년 소셜미디어 과의존 대응, 우리 사회에 맞는 해법 찾는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794978&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산업통상부) | (참고자료)반도체 수출통제 파고, 정부와 기업이 함께 넘는다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794980&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 북부지방산림청, 소나무재선충병 확산 저지를 위한 총력 대응 TF 본격 가동 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794966&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 제3차 중기부-외교부 정책협의회 개최 재외공관 협업 중소기업 해외 진출 지원 강화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794990&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 2027년 중소기업 정책자금 5.25조원 공급 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794989&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 중기부, 벤처투자 계약문화 발전 포럼 개최… 계약은 공정하게, 분쟁은 신속하게 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794988&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국무조정실) | [보도자료] 국무총리비서실장 연말 장병 위문 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794964&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 기업지원 R&D, 정보는 한 곳에 혁신은 더 넓게 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794987&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(외교부) | 청년과 함께한 한 해, 공공외교의 내일을 그리다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794995&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정안전부) | 중대범죄수사청·경찰청·해양경찰청,  상호 협력으로  중대범죄 대응 역량 높인다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794963&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(교육부) | 「고등교육법 시행령」 일부개정령안 국무회의 통과 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794924&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(새만금개발청) | 새만금청, 수변도시 건설현장 "연말 특별 안전점검 실시" | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794960&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | (참고) 고용노동부, ㈜녹십자MS 육아휴직 불이익 의혹 직권조사 착수 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794958&pageIndex=9&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | '지역주도 과학기술혁신' 본격화…  「지역과학기술혁신법 시행령」 제정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794959&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(법제처) | 자격시험 응시 부담은 줄이고, 청년의 첫 출발 기회는 늘어난다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794957&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 『국방5G 특화망 개통기념식』 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794954&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국방부) | 국방부, 구(舊) 국군방첩사령부 기록물 관련 시민단체 간담회 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794953&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(농림축산식품부) | 농축산물 원산지 표시 관리 강화 및  원산지 허위·왜곡 정보 엄정 대응 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794949&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(문화체육관광부) | 옛 전남도청 운영조직 '국립5·18민주항쟁역사관' 신설 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794950&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 고령화·기후위기 등으로 달라지는 건강위험, 한발 앞서 읽고 대비 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794947&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(행정중심복합도시건설청) | 국민의 제안, 행복도시의 내일로 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794951&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, 인공지능 기반 시설 전문기업 출범 위한 SK브로드밴드 분할 조건부 인가 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795011&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 과기정통부, 연구개발특구진흥재단자회사 기능 전문관리기관으로 통폐합 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794944&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 지역 주도 연구 산업 성장 기반 확대, 초광역 산학협력 지구 신규 지정 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794943&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(과학기술정보통신부) | 인공지능 시대, 디지털포용의 길을 함께 묻다 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794942&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(질병관리청) | 질병관리청, 중국 신장위구르자치구 '메르스 중점검역관리지역' 지정(12.22.화) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794945&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(산림청) | 중부지방산림청, 산불감시카메라 확충으로 '빈틈없는 산불 예방 체계' 구축 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794934&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(중소벤처기업부) | 소공인의 기술과 장인정신을 한자리에... '2026 소공인 페스타' 개최 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794986&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(고용노동부) | 중소기업 노동자 22만 명의 노후를 함께 준비하는 '푸른씨앗 ' 적립금 2조원 돌파, 2027년 더 큰 도약 시작... | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794938&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(국토교통부) | 민생대전환의 첫 걸음  일자리-서민금융-주거의 「3대 민생 프로젝트」 추진 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794940&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(경찰청) | 1,200억 원대 사기조직 검거부터 화재 구조까지… 국민 안전 지킨 경찰관 8명,  대한민국 공무원상 수상 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794941&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(보건복지부) | 의약품·의료기기 연구 성과 사업화 촉진, 첨복단지 내 생산시설 규모 규제 대폭 완화 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794936&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |
|  | 정책브리핑(기획예산처) | 「제2차 재정사업 성과관리 기본계획('27~'31)」및「2027년 재정사업 성과관리 추진계획」확정 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794939&pageIndex=10&repCodeType=&repCode=&startDate=2025-12-23&endDate=2026-12-23&srchWord=&period= |  |

## collect:out_of_window (183건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
|  | 금융위원회 | 「자본시장과 금융투자업에 관한 법률 시행규칙」일부개정령안 입법예고 (게시 2026-09-21) | https://www.fsc.go.kr/po040301/view?noticeId=4175 |  |
|  | 금융위원회 | 「외부감사 및 회계 등에 관한 규정」일부개정고시안 규정변경예고 (게시 2026-09-18) | https://www.fsc.go.kr/po040301/view?noticeId=4174 |  |
|  | 금융위원회 | ｢증권의 발행 및 공시 등에 관한 규정｣ 규정변경예고 (게시 2026-09-16) | https://www.fsc.go.kr/po040301/view?noticeId=4173 |  |
|  | 금융위원회 | ｢자본시장과 금융투자업에 관한 법률 시행령 일부개정령안｣ 입법예고 (게시 2026-09-16) | https://www.fsc.go.kr/po040301/view?noticeId=4172 |  |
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
| kifrs | EY한영 | EY한영 설문조사, K-IFRS 제1118호 준비 완료 기업 16%에 불과 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE93b0lTOVNRRHk3am03YUdVT0hoVWQ4WHZfWTI4NFRZVmVidDV3Y2hJNEtneTBIMnFOb2w5WEItT0ZtT1BjMW14U2psY0xqcWd2d19feUs1cUNncnl5Ukg3N180U05ad1FlWGo2TXo4UzcyVVdub2pZSzlxNUdBdzg?oc=5 |  |
| kifrs | yna.co.kr | 감사 전 재무제표 제출 위반 76건…전년보다 24건↑ - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9lODhfd3R3TUpXOFZneW5tMjJ0OEVEeXBMWExHS1F1MzNOdExVUlNsdTFwYVpFZTRxLXNTZzZoZzRmQnhhYW5ZZlhtUjJJM1M4YXA0ZWNCbU5ubzjSAWBBVV95cUxNUWMwYlBCMlpvS2R1a2dOaVdCYkRqcE04YXNwb0JCSC0xb3NSc05OM194Z2dCcVhiSFU1elMzQklVZHNCc2dtRG1wMk5kSTJmMW1rVWZWdDFQcjZrZFVRTno?oc=5 |  |
| icfr | 한국경제 | 외감법은 경찰, 자본법은 중수청…분식회계 수사 차질 불가피 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8wOF91b3FKNTlVV3FUM3J2amdHek9VS29CTHZ1N3d3NFJiOWtOakNkRVRPSzhFd3ZKMHM3RkRmcW9QeE9hRFV4NHNhbmQ5Q0RSNUpIbEYyOG9zUQ?oc=5 |  |
| icfr | newsroad.co.kr | "내부통제 효과적" 자평한 빗썸 경영진…감사·회계법인은 "취약점 발견" - 뉴스로드 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5Cdzl4cjBaTmg1YmMwNTFrUm16YmVUcW9lTlBfcU1YWFBXR3kzeGkzWEtibERzajFnMG92Wk9oYWh6Y3FHRTdDNEJJVkNVZWxXLVdLYWpTUm5CWThiTGV0cURIcldhZDRMYU04?oc=5 |  |
| icfr | mediapen.com | 신외감법 후 외부감사 기업 증가…지난해 4만 2891사 - 미디어펜 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE1scWRLWExwNnFZVlItbzk2QnhHMGo4VkdGc0Y5Y2dseDMtOGFxNDB0LWhTalFDV3J2ODNudEFnTllWZS1odGEweG52dU0zVGlLRFpNVdIBWEFVX3lxTE9KMnZUVy1CTWIybHRmSFFvZ1lqWkJibTIyNzN5eWg2V3lVeVRlLWhYaXJ2VnRKSmVOMXR4b1FxQVpnTnFya3kzV2tLbEh3OUJ4X2hSUVhiTEI?oc=5 |  |
| icfr | news.koreanbar.or.kr | ‘통과 목전’ 비밀유지권부터 외감법까지… 변협 추진 입법, 어디까지 왔나 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9rRC1majFwY1RhWm1sblJhbnFmcXppU2owcjhmRmZOcmxNb3drX3MwWTNPR0Q5VjFUTGNLWXRaOC1ZZmJNWVhTT2VlV3UySWh0UmVXQTRmMTg1bXRxVlo2S0g5VWZ4Y0xJdC1oY201VQ?oc=5 |  |
| icfr | 매일경제 | 내부회계관리제도 모범규준 규정화된다 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE5jbEMtcmhHcFdSd2lSYU9xbWtFY21HVnI2bTNwcXcxUnVSUmZJaktVSzZzelZEM2xYOUgxZVNkbkZkNU9yU0t6emU3NnJvdDhr?oc=5 |  |
| icfr | tfmedia.co.kr | 기업 재무담당자 70% 이상, 신외감법 ‘긍정적’…회계투명성 대폭 개선 - 조세금융신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5BeFRkTl9qUGNmOTNkX1R6UlcwYXZzYTFIc3NHdklsRGZ1N2NUd00yRjVmYUI5TDdNSVRwZlhxY0gxMHhqWjlnbk9NUWJqeG1UZU1uYThRSlM5R014YlJBRjB6N0lXUQ?oc=5 |  |
| icfr | 한국세정신문 | 회계사회장 후보 3人 "신외감법 유지, 강한 회계사회, 선발인원 축소" - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9QRlJacHRzOGxrbld4TDlxWTN4RW1xMFYwV1ZHaHd2c1VVWGtIZmVhSjM0ZzZsdnFXd3VZdXptWDRhcnVxV01TYnFCQ1hMUTJsMmJobUMtVEthcFlqbnl2RE90X0s?oc=5 |  |
| icfr | tfmedia.co.kr | 불붙은 제47대 회계사회장 선거…‘외감법‧업역’ 돌파할 검투사는 누구? - 조세금융신문 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE9RVzhmVW9HTnE3S1lCeG0ySW9yenFtcG5jakltQm1XMDZfSW9Cd0RBRDk4bnVWZVhYVXJfeC1OX3pnbXJ0UkZKNm9mYVlSaTAxZWZtVTZxQ0MwZWt5NE9lYg?oc=5 |  |
| icfr | news.koreanbar.or.kr | “기업 외부 감사인에 변호사 반드시 포함”… 이정문 의원, 외감법 발의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5ET254R1JIeWVNLWFKNlBVTUNJdkdzdHJqSTVKTURkeVZMYkxpc2RxZzlSU0p2a3pXbWxCNFQ0U0tRbVpaWk9zajZEYWZwSW5UQmY1ZFlnSmxpUFdqT2YxWFI3Wkp2R2RsUFljS2FDYw?oc=5 |  |
| icfr | EY한영 | EY한영 설문조사, 국내 기업들 신외감법 도입 효과 확연… 83% 회계투명성 개선 체감 \| EY - Korea - EY | https://news.google.com/rss/articles/CBMif0FVX3lxTE1SVm4xNGFDcVUzcDBKZWVPb09fd05NcFB5RmpuOW9jeVVrVXMtTjhOQU80MHZEWHJCUVh5VE9pMGJBeU1QYk1UWU1DZVBnUjQ4ZGNvTDhvb1V5ZkRiTDZ5ZnBVT2FtWFdGOEc3dE5VN09mLWZVbmQ4aXZLdVE1ZDQ?oc=5 |  |
| icfr | lawtimes.co.kr | 주식회사 등의 외부감사에 관한 법률 시행 및 시행령/시행규칙 개정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5YczBOSVZJRVJMTGtyQkRxaXF0Vm01ZlR0Y01HZ25hakVXOWhoUWJRLXhfV3Ftc3ZNNWZsSldQaURSUUliZW56dmd6eDZ6aGdmelFqWkt1U0xMbHkwYUJzQzRvUGF1UlJpaTh4Z0Rn0gFyQVVfeXFMT3BKcmdfUEJVc3dmRjVzZFhPQzAyNEdUMEtMNW1MZmdTeUZaRkYtYVVneDJwbzViS3l5NEdvaW9mUVBoRFNCck9XZDM2aDhuWTB5RG1tOE9vQ010MXlqV2c4RGQ5UG9BODN1YkFzT3BYell3?oc=5 |  |
| icfr | 한국경제 | 新외감법 4년 만에…회계사 몸값, 상장사보다 더 뛰어 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE8tT01TR29FZkUtcHpOSmVST2VFZEV5RUh4d2tFT3hQcTktMUFfRnFwbUF4dnpLQTNKODRXUEI3QTVGbW5OMWVXRkliR3huY09CTEVneHZId3VaZw?oc=5 |  |
| icfr | safetimes.co.kr | '한국판 삭스법' 완화될까 … '신외감법' 5년만 누더기 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE1TSjE4VU1MTkcybmtWUFhvYTM4U0tJS19EZlhWMy12Y2FhLTZJRnRHcy1uQkVaNUZqMDJkLWRnVm4yWEYwWGpvSkhYN1FkOTdQTGRkU3JoYUhDd3JmVFhHREpqWFZWaDFlTm8xejNIZ9IBc0FVX3lxTE9YYUxEcFBCLW1xZ19RcTEwX1hzamVlY0QySi1yQ2RrOHNWVGNjbUdJYTg2eEtkd0N0Y2RDT1lUVEI1ckZ2Q0tvM2FBTVBMYV93NnVQSWNVcXNXejg3VWdtNWR5SFE0aFlDbGJSVnFBVmQ4LTQ?oc=5 |  |
| icfr | skkuw.com | 신외감법, 얼룩진 회계부정 지울 수 있을까 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBQUkRSQWdfMzd6aHpxOG84TDhqYXFyeVNJUzJnYjQ5eF8wc2pPdU9Pa0hFVC1sbTIzWnZhd3NiWGl5T1hzbGhlUmtaLTEwX29rLUZRaXV6eDhfbjhRS3Y1SUo2ckTSAWhBVV95cUxQc2tHUFNoSWM1U2c4ZzF0WkZuTU5JVlZPbEJHaGxqQ1BvNDhZMk9qU1o1SjFnT0M3YTRPbEJiZS0wcHlRNTNZU1p4a0tKZ3FoOWNWd0I1czNiRHZqVm80aklhZjdYbEg3aw?oc=5 |  |
| icfr | dealsite.co.kr | 더코디, 회계조작 정황에 외감법 위반 의혹까지 - 딜사이트 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE1lVFFZeTZTYjczY0ZEWURUMHlDT1U3UjE5Mk1UVUExaDg1bDFJektIZDdwY25iRGxVWEliRWo1NEphSzRNYmdNdWdCQUpjQlU?oc=5 |  |
| icfr | news.bizwatch.co.kr | '신외감법 아버지' 최운열, 한공회 회장 당선 - 비즈워치 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1ETWIzSm5ORHhWOFBHZ3BCYmt2N1laVVVIQXRPaDJVWmEyYXNYc1B5RmJYSUhZaWdwdDFnV2dmekY1bG9aQjZzazQ0Q1NEY1BNM0h1dlVoMnVEVkdhVzhXTUtyaDJsNDNtNkE?oc=5 |  |
| icfr | lawtimes.co.kr | 유한회사에 대한 외감법 적용 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1FLUo3c1YzSlVQbVNDSHZZUFdfUDVyZ1FqZm93dzl3MFpUbVhXZTY1YXdBYjB4WFF2cjlFU2pVbHNIdlcwdGtOYzJrYUVwcGxOSEM1OXVsUXBiTi02M0E0dFN5ZEVIUGx5cWx2YXVn0gFyQVVfeXFMTldaZG54anZ2MkVIQW81YloyNFZISUNPVUhvdUJCNXd6YnJ6aV9XdWRWOXA0Y1FMeGRPcFowb0dSWExpMG1wSTJMc1JKM1ZPMmFEUzh5MlZURV9EZVFrNExocTREQTcyMGh5TF9rVUVIc1ln?oc=5 |  |
| icfr | biz.chosun.com | 신외감법 효과 끝났나… 회계법인, 성장세 주춤 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxQUm1NS2l2eUNoQmVvMGxQTmIzdDRMRmhWcnBDRkhSMDl3MFdkVGZTNUI2cXRUVENWVkdtRGw0anhYWU1rZk5BRE9vYXhkMG8ycklqbmY1WlBRVk4wcVpPRUw2cVJWeXotSGVvZTltUHk0RFdMcHhVRzNhY3hXNF9zQ1VqZkprMVpF0gGcAUFVX3lxTFBvOXhIVjJnMVdEd2F2bVNnZnRZdkY5ZFJRZU5ESVN0cnlvMk9aYmd5cjlKbTZWTDV2TEF6dG1nTGk5a1daQi0xOE91bno4RUltazMtZUFocEk2d0NkM1h2XzBxYTZ6eHgyMTFQOFNBYW42VUpVZUF4Vlo3cUcyVTZHbWEwLUVLb0J6MDk5OW5uc0tjTVhhZzc0RmlRZg?oc=5 |  |
| icfr | hitnews.co.kr | 新외감법, 연말 ‘밀어내기’ 잘못하면 포렌식 당한다 - 히트뉴스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1SdW1ibmVsdHg0UGZIX2NnQmlWM0hEWUlBZHRMQXdPQzlDQzdnOXA0eHhKOVFsTFVZWGlLTnBlZmZsV3E5TlNrYWZBZS1MTW1OVi1MWjNFYVU2X3FmVEUyZ25mZzZtY3JDMHc?oc=5 |  |
| icfr | joongang.co.kr | "5년 간 감사비용만 2배" '신외감법', 정부는 "일부만 보완" 왜 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1CWGlXei1TcmFmakl1RUhIbmh0R3pJS2xIWmY4cFh4V3ppT2tvOHUtcjdLaTl0VDBuUTBhWENyX3dFcVhtTE92VDU0RmVWT3NBWE9IakVR?oc=5 |  |
| icfr | etoday.co.kr | 新외감법 피해 ‘유한책임회사’로…실적 공개 피하는 외국계 자본“[밸류업 결핍과 과잉](하)③ - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE56V0JDSGxxRXBKTlliQWl4VXl3bWtoWHVJcDZkY0xOVWk2d3R4X25iemVFTVNxbzdjSjBqYktYazlZWkwxbk9hOXRaXzBTS1hOTzFBSg?oc=5 |  |
| icfr | skkuw.com | 양날의 검 신외감법, 좋게 쓰려면 - 성대신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE9pb05fYnpsS1lVRWNJcEdocHRMdDF2LVc3ODVrOFp5YWttRHVEdDYyV1FwSERlZzcxUEFLQnF0emhvNnFpYW11U1hROWlEM0VwMGR1Um1pa0xRajlxSVktM0VEQ2rSAWhBVV95cUxNOTN1dzB0OG02SEJDY2J2WHVaVGF1eHdyVnBEYS1jN3JORE1kbUhSbW8zbTUzT09xWm5zVDRXdU1UZ0V0T0YxcVRXZXV3Nm04elpZRE9obzVLM3BmZkxtUFNzd3NYSDN0Vw?oc=5 |  |
| icfr | kbanker.co.kr | 회계부정조사단에 ‘10년↑ 전문가’ 포함…외감법 손질 - DFT 대한금융신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBtdGx4aHdKQzluYXROcmN0dUxiRHoxWUd5ck0wYTFPNEhUdXFiUjZYWFhhTjBCS09HNG1FYzNCRi1ySnZDcm1raFpidVh3N0tYaXRqRjZNMEo5bmw2SVV5S1FHWnJfRk9CYUk5Y9IBcEFVX3lxTE9ZN1h2NEU3Y3BCd0VES2QwMzhveXo2SDZPeGdpckdLVUxXcEwxdWJfTTk4WE9ydjBHblNNaTdVWnI0em9IVXloYy1SMlpnc3dUcHdCaC03d3UxQ3dhMkVlUE1KeHY1MXNJQXhqNVNlbTI?oc=5 |  |
| icfr | seoulfn.com | 신외감법, 기업 회계투명성 강화 효과 체감···부정·지배구조는 '과제' - 서울파이낸스 | https://news.google.com/rss/articles/CBMiakFVX3lxTE5YMGxIN0haZUlMVzZveTl0RzRvYlh3OHNMYXhkY19lb1lfcXd4ZWhPY3VZU3ZaRFBKVmswcklsZ3VlRkNPRFByY3AxQml2dVZzVUFsdGZGYzlKbjFWNDJ6STVOdGdCTmV0clE?oc=5 |  |
| icfr | 이데일리 | 국내 기업들 83% "회계투명성 개선 체감"...신외감법 도입 효과적 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE01cF9QZC1aZEw0WDJzWTNlNmJ5eXFwZU13dW9ndmFOMHRtWTR0NFlrbzJFTTRacVhEZUM3Nms0NmtsdFl5MlFQN3BnU2lTSlZMWF9YeW96RENNLXAwbU1mRUVhWDRoNll0XzZ0SHo5RDdwUUU?oc=5 |  |
| icfr | 한국세정신문 | 이상휘 의원, 외감법 개정안 발의…배수벌금형·벌금상한액 함께 규정 - 한국세정신문 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFBQclpBaFVVeXJwZERmelZaMFBxcGZNcjI3czc4RlhHbVJxRzJtdzdRblo0dndIU1JZQ1hfY0lKR1cyTE52cERsUXZLOXU1aU9YaWFWSms5VmY5NmdQSE9B?oc=5 |  |
| icfr | ESG경제 | 공인회계사회 새 회장에 최운열 전 의원 당선..."신외감법 유지해야" - ESG경제 | https://news.google.com/rss/articles/CBMia0FVX3lxTE5wczU3VWVubFMtUTdpOUI4Sm5XQUozYW9mVjRwQVY5TlEtRE5heC1nSnZrWV8waWZjNktsX2MxZk14TC1sRTdCdUxhbDdtZldlQkhsRElIVFBya25mLW5PLUFMd2xpR3c0X3VV?oc=5 |  |
| icfr | 머니투데이 | 신외감법 주도했던 회계전문가…'회계기본법' 제정까지 힘 싣는다 - 머니투데이 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9zZ2tGSkR1eU54TFk4RnYyTUlzcFhjbWNDdlpuTHkxNUppQnVQdHhQcjRtY1RsT2JkT0xudVpxdlVHSG9MSW9nWDhNa3FvRS1pUl9qTFlRcUtQMkRUY3hqSHphMTNRN0Yz0gFuQVVfeXFMTTlSZmpjcWZ5eDdQZTVwRjZPQzBmSXFScEN0bFlyanVlLUlTdGN2Mi10alpTZTd5ckVxei0zTGxWLUNPQTVISTNhb05PeUpXaFFwcXRHTzdUYm1xRG5zSDRLcUxsUXlVcy14LUhqQUE?oc=5 |  |
| icfr | 매일경제 | "신외감법 시행 3년…외국인 투자자도 기업 투명성 개선 인정" - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTE4wVlVodXJlT256M0hxZEJESVQtX1J0S0I2aUk5b3VNUlFscHZ4NEhzcU1XQnhxcmlIczFkeVRyalo3X1h0MGNlRV9YS3B4b0k?oc=5 |  |
| icfr | 한국경제 | 新외감법 5년간 감사보수 급증…"중소기업 회계비용 부담 심각" - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5ieTJMTTF5dmsteU5Vbk9DTWR0LXI2REVHb1lTZTF0aDVPMVIydTN5bGV4RU9hRDFOeE5jejVaNkF6NlRaVXpuY0s4eWZmN25lY2pyeUpxZmIwZw?oc=5 |  |
| icfr | crowe.com | 신외감법 시행 이후 과징금 부과현황 및 시사점입니다. - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTE9ONmp6d3VTVEVzdFBQUUprMEFZaXh3SzJ1Wml1dHdHWV9DR2NBQVpsZHJhMU5PSUtWOEwwN1RDbEthcnBYTGcxTHo1Q3hnOXFKeHZIclhiTEE?oc=5 |  |
| icfr | m.ekn.kr | 금융당국, 여전사 내부통제 모범규준 시행...동일부서 5년 초과근무 금지 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzUkZ2RFlzUjE5OUZ4b3ZxOURwN3ZORVo1UWFXTDBrckdQREVSMmVpbUFkU0VqQzlHNkVVVjBvLWRPUURzenpUNkVjZXBrTlpMblpmMDdmWXFjcnc?oc=5 |  |
| icfr | etoday.co.kr | [관심法] 新외감법 비웃는 외국계기업…유한책임회사 전환 꼼수 막는다 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE8wdmN3Unhyc0xVckNseGhEN19nczZCaHMyWHFFZUwwNm9iYzNsSWFjZ3l4YWcyRUt4enFQbHpvMU1ra09yelphYWxWRElMLWtNcThFNw?oc=5 |  |
| icfr | lawtimes.co.kr | 「주식회사등의 외부감사에 관한 법률 시행령」 개정안 입법예고 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1GUXd1R3FkbUJ2eU9BWTVIT1ZDZ2x6dHdOa3JVWmZ1VkxQby03V0dXeVJ3NzNCR1JaV2tjaTEyUTN2ZG5LdmozYUNQYXBjRlhSeHRJTWJmRUVpU09MV1dyWTZBX0RWOU5iLVdlNUJn0gFyQVVfeXFMUEdsbDB4aXg5dWhKMERoOS1NcVh4S3FBT3NRTXc0X0VieXpWZ1VKcWpSMTM4QlBTa24zQTRYSFZmVm1scFhwU1FOYkNSb0gwaWdZLW5sVVB5NlRiYk5NOXlWRk1tWXpBTl9uaFhVd2RPUS13?oc=5 |  |
| icfr | newstomato.com | (신외감법 도입 4년①)회계법인 배만 불린 감사 강화…품질 향상도 '낮다' - 뉴스토마토 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBTdWt1T1hzUXZla043LUxoallBVWtGRHpDOHA0Nnh2c1pXRk16dVR4MUM2UHdBcUx0SXhvZFVDWFQ3QktDd2gtcUxzbWExTnFvQWxLam1KMkVXQnRiQ05XSg?oc=5 |  |
| icfr | 매일경제 | 윤훈수 삼일회계 “외감법 3년 기업 회계 투명성 제고 기여” - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiT0FVX3lxTFA4VjhHOTRoUnJKU1JHaE1pY2ZsY2IxRFJ3b2hqVmJwUU1pV3JTTXNLeFJ5dmwzVnRTQWw4ZWxvZVBqc0pScUpicnp2TW9xRGc?oc=5 |  |
| icfr | ibtomato.com | 신외감법 시대…발등에 불 떨어진 코스닥 - IB토마토 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1wTnhJTjNyNlBDcXBLejBQRm16NmxYYjlGa2htY1poZkVTTVVMcGFkNW15M2xwMUFYRDZlLUN1SEE2M3JpT1oxZ3MtYlFIai1nWHdKTTlkVDB5VFlUTVR6MnAxVFJWendn?oc=5 |  |
| icfr | businesspost.co.kr | 카드사 준법감시조직 확대, '여전업권 내부통제 모범규준' 시행 앞두고 긴장 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9XcUxKY1p0b2VRblVXa2txOXp6OHpwcmRtVXQwMXpqNzI3a25KMFVaeVRqNFhiRWFBd3ZsX19rV0tJQmJDN3l6cHUtN3h4OGhhZVc2N3VKZDQwRjI1MU5fN1NMTjdXaUp0d1ZNdTVOY25IQTA?oc=5 |  |
| icfr | etoday.co.kr | 여전사도 준법감시 인원 의무화된다…내부통제 모범규준 시행 - 이투데이 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE5FQjRaZWtNTGJlSnBSUm5rRU9GczQ5cnVuVEtkeDRKaU4tVVduUUNmVFhxRENMV2FJMkRaZkZOVVJ5aGtYY194TGI5NzNKSXR3T2Zzdg?oc=5 |  |
| icfr | newspim.com | '신외감법 도입' 회계사 인력난 가속도...시간제 고용도 나와 - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE9jN0V1bGFpbDFpcGJOcTRFR0JOR0lCT0ZKUy0yS21MQ1NQYVUwbHY0RWFKRUs4M0cwUVJsZEhuR2tGUjlLUlBDeU4zRjlWRFhpUjg5Ukc0VGY5UzNX?oc=5 |  |
| icfr | newsis.com | 초유의 오스템임플란트 횡령, '신 외감법 무용론' 번지나 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SR1lOd2VmanJnVW9FQXRwSVJYUlIzSkNnRndGNEcyRmlxUGxiUUE4VHkyZUwxbFZOMk1wMWZ0dXh3QUlkOXlUWHNvYlh2Qm80QlhOMGlydTJvTXNyQVF3N9IBeEFVX3lxTE1CUVJtSHR0MHpJa2JOZ1dtODNsZUp4ZlEtZ0g0ZEFpNDVzNHM5RlZndGdpS2xoc3hDcUVuOUsybGxVQUotSzJmdlRadEdPX1lhMlVMTzN2RzJaakNuWmJrZko3ajBfbmVNVXZ6eWpOemh4ZVNrOWEzcQ?oc=5 |  |
| icfr | investchosun.com | 두산에너빌리티, 회계 논란…신 외감법 이후 강화한 제재에 치열한 공방전 예고 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPd3hmMGM1TkJ4dFQwVkt5a3hmYmdZbmctQy1GYnpoR2JyUGN1MURsVWFyUWhtVENCaF9wUk1wZW5sYWhXSmp2OTBLeHFQN0pPRk5ESnZHTndNXzJzbmFjc1E4aTlzcXJOLUNKV3I0UVhhNXdFVS1wbUMtYmR3TElGVTRCMA?oc=5 |  |
| icfr | fortunekorea.co.kr | 글로벌 기업 깜깜이 실적 드러날까… 금융위 외감법 개선 검토 - 포춘코리아 | https://news.google.com/rss/articles/CBMickFVX3lxTE9GQnJfSm5OMk5pOWVUUC14aFBrQUJUZEJuMnVzLS01MU0tM3M5UzA5RzNPTnVfS21iUzI1QzZxNmU0a09iUG1RU0ZEY1hPdUtzNEFDME9pS1JqdmlFZkhULXUyWXh6ejZ5WU8xWTRmMFhYUdIBdkFVX3lxTE1Md0FkSEpRTmxlZENOUXBSRmtDMzBoZjl6dE1xTi1QcmtsN0d0OTR0NXhyVjdGUGpGSlc3dXpoRnNBQldzcWlzU2NzRlhsdlJieGhUS3o0ZUtFcnFTLWdCdmtDbmdaOVVIR0RRMU10LURKRXBIUlE?oc=5 |  |
| icfr | core.asiae.co.kr | [Why&Next]‘회계사의 꽃’ 파트너 승진, 신외감법 도입 후 최저수준 전락 - 아시아경제 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE1GQ0paYVh4cms0bTZZVFotNGI5OUI2cnpILU9TVi1qZmZ1MHFlbnRrZnhRNUJ6Y280OGl4TFV0QkpTOGtOV0UtM2Y2Q1JvdmVJTmxLLUxobk9jLV9CM3locm1B?oc=5 |  |
| icfr | 한국경제 | [한경 CFO Insight] 신외감법 2년...감사비용 70% 폭등 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBCc1VNZVE2U181NVZDQzlZYnpVM2E1MEtxdXRDS00tUGVlN0ZSTFVzNTRhWFQxc1NKUFFtYjVKWEFDUmZkZVItN21jdkJvSFphVUVVY19QNVVlUQ?oc=5 |  |
| icfr | asiae.co.kr | [단독]기업 부담만 키운 신외감법.."4년간 감사보수 84.1% 올랐지만 품질은 '미미" - 아시아경제 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE5RMHZERGlUd2hxZmhqQjV6X3VTcjBBb1c5RG9UU3E3MldUd3VKTUxtTFBMdUt0YXFoYVFmSkJUZU1PdGpUemtDQktTWlpLUnktaEgtM1VPa3lvdUVkejJNbQ?oc=5 |  |
| icfr | khan.co.kr | 은행권, 내부통제 모범규준 마련...고위험 비예금상품 판매시 손실위험 정확히 설명해야 - 경향신문 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBUQ0l5TDdIX0ZNeVBKcWROYW9vZ0liZWJ1bzNGaVZhdHlDdUdYWm1xSWMtWkhQSUJ2LVMyOWQ3NU4xRWhCQ3R3VVBsMWJhMklxYUpJTEhaZ2d0dw?oc=5 |  |
| icfr | lawtimes.co.kr | 「주식회사의 외부감사에 관한 법률」 개정안 통과 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5VcnM5cm1mZGRlZkhFV2xUaUJmRjdpb09IRGFtRE5pcG1rOXFSaVVUT1dhd1oyNW5wUktXMG9UQ0Z5X1lkMDZzcWVaSFFlQ3VPSzFyZDlkZVljT0UxV0J3VUlsaDNENGpxSWZjdmNB0gFyQVVfeXFMTTJWRGVWNGVHdVB4VFhieFZsRmxXZ2c3Xy1DYldEN3NzbHBXRm9GS0J6dm4xRHpfcmZheHA0NFdmUHU5Vk5hZ21HUjVGdTNhcnVnUEh1STBxRzJkRTBuUVI0UUw4TUNMOTZUUm5iTUN5RWdR?oc=5 |  |
| icfr | lawleader.co.kr | 서울변호사회, 공정·투명한 기업내부통제 ‘외감법 개정안’ 환영 - 로리더 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5GQ3FKc2taY0MzOHA0Wkh0eWRMdVEtT2JxWDB4TERqV2xHVmFQUTlUclhId3lNdkg2dmxYQVg5Z29veko5Y1p4OTlDU2pjWFQ1UVhLMzY2eGVia29veG1aUUZ4WDZCU3ljRXctVER30gFyQVVfeXFMTUM5OS1lWURseGwtS1JlT0hRNWt3N1JXT0NwSkUtT3NESGNBQk5jWUVqbk1pZ0F3QWdxZzBQWUsxcXgzM1FGS2czTGVxbzVBaFBTWHp5N21yRDczYzhOUnA3Z0R0RVIxWFp5MjZSSFJVbXdn?oc=5 |  |
| icfr | sentv.co.kr | 한국거래소 코스닥 상장법인 회계지원으로 新외감법 대응 돕는다 - 서울경제TV | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5hTkg0R3pnNzE4dV9SWTdVMDJHbnF4WHpMT0VLdXhyZFZ2NVh2YVlHUGhXUGhqYWNqLVJaZzlmNWJKaENESHFjUFRva2YyQkppUGNkdDBBZm9FWmtNV1B3cmpDdVM?oc=5 |  |
| icfr | 매일경제 | 삼일PwC 윤훈수 대표 연임 신외감법 회계품질 강화 성과 - 매일경제 마켓 | https://news.google.com/rss/articles/CBMiUEFVX3lxTE83a3Z3OEV1NUlXYkduTHJ6SkRldDk1V0JyaVBXdTNqdlFJUnNhVkZybkdRekhNTHFUOVFNWGVvNTVyZzRwOVh6b1dxZU9jM0xQ?oc=5 |  |
| icfr | investchosun.com | 올해 외감법 전면 시행, 표준감사시간제 도입 등 실무적용 진통 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPU094cWNReEdYMkZncmkzdVR4eXkyX1BITTU2RXlEZzhBdDc3eVRSM3B0LUJ3VW85dzFZVF93NHBIVEdXc1ZqdFRXUGN2R0VlQUFadkw4V0ktTVE5N2t0clhDZ0NneUxWa3diWWExT0FhV21GVmpiZkxtN3JmSmo3MnZiRQ?oc=5 |  |
| icfr | news.kbs.co.kr | [자막뉴스] MBN 회계부정, 증선위 “외감법 위반·검찰 고발” 결정 - KBS 뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9MLXBSSGdScURicHhvZXNONHh4Z2NlSmI2S1hmR2o2NTk4RVpEcm1DWVVLTnMxRkdzcnFmZnJVVXc4VENWWVVYNXQxNEFDZk1vNDdCSzBtaTg1WHM?oc=5 |  |
| icfr | businesspost.co.kr | 여전업권 내부통제 모범규준 시행, 임직원 1% 이상을 준법감시 인력 의무화 - 비즈니스포스트 | https://news.google.com/rss/articles/CBMic0FVX3lxTE83TlNjWDRZcGRJM3EwUGNtelFoNWJiNDN0cXJ4NEFtdTlRV2VMNFhZRUFVMjJsb1FvOTl5LWxuYzhraVZTbnItY3paZ1REU3ZCVDFydnJrVzQxU3lUSzlKZHZpYmFhTlZhSlo2eXZZTmtjenc?oc=5 |  |
| icfr | biz.chosun.com | 대우조선해양 회계 조작으로 도입된 ‘신외감법’, 기업 부담에 소폭 후퇴 - Chosunbiz | https://news.google.com/rss/articles/CBMiiAFBVV95cUxNQmQ5eVo0TEJUNlRkN19FSjNSZUtkM3dRVnNJZ1Fyd2o4cFBJUlVFU0xMRTNhSFpSRjhkWlVvV1VUMjJXYjhuSnFzc1gwdW1WWlhUd1RfTHRuNExyc2tka29wOXN2RHBEMDNnNmxqUV9lZ0JJbGRzMkgwczJuLXJ2NGdWeEJoMU9E0gGcAUFVX3lxTE9sZVczell6ZTBVdnVVLVdkam9ZZFJXd2UzNm5oTG4xMlVhMWkwWjFUT21SZHJOVHZuV2ZrU2hhdkpBR0NwZGlzV0ZqNEl0bm5sZkJKXzA5Szc4X2h3WGppQi02YXhVNy05Um9EUzFCbUpsVGdFOXRlZ2JXdElVeGJZTnhkdnQ1cTdhMUdsWXZUMEJDaC13RTJoLVN5cQ?oc=5 |  |
| icfr | 한국세정신문 | 금감원, 상장사 내부회계관리제도 평가·보고기준 마련 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTFBvVVdNMHBLV3hMUzBpZTRsejB5VEp5d0w0UkhLbkxObXJGVk5mN3lDYW8tNUYzdlQ1UDd0cmZQZWsyczRXSWkyMXRINXc1VUQ1djJhODBHaGtoeC01eVE5eVFQS2g?oc=5 |  |
| icfr | 매일경제 | “외부감사 대상인지도 모르는데”…감사인 선임부터 하라는 외감법 - 매일경제 | https://news.google.com/rss/articles/CBMiVEFVX3lxTFBfb3RIa3ZJZXVfMGlqNXVPSzh1bXhyMDdxRXY5Zm9tM2xselczNFhncmwwWGk3VE1McW5RZ1cwY0tydHBEdW5oRWpfUm9JMEVINFdhUg?oc=5 |  |
| icfr | newscj.com | 금감원, 여전업 내부통제 모범규준 4종 제·개정 - 천지일보 | https://news.google.com/rss/articles/CBMiakFVX3lxTFB0QTlNOVN0VHVIT0FTSjljVGVFaGkxV1BCYzRZZnFWNFpCZWMweHFnN000WExSTXhlN1FYTlhZRlZHa0xDcElIa3l2cWF5LXdITktTYjNZQVNYOWNFT3ZPbEEyaXM2MWp5R2c?oc=5 |  |
| icfr | ajunews.com | [경계불문 DX] 신외감법 시행에 ERP 회사 더존비즈온 바빠졌다 - 아주경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5DUVhuQ0cyWmN2YmtERDB3aWRYTmVGMGlfek8yQ3lQTVpkTFdMLTZKVkpqZDN6RnhpQUhLcTVUa19CdlROS25TdUdkcU9rc0IyNkRYMUhKM2tIQQ?oc=5 |  |
| icfr | news2day.co.kr | “新 외감법, 부담 가중” 경제인 앓는 소리 진짜였다… 감사 보수액, 4년새 2배 '훌쩍' - 뉴스투데이 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5Jd2hPSnlTb2h1bmhZbXFvSmI4d1JrZEQwTzV3eFZfX0V5c201YWF6Nlk3YmdhQjlnejN1UjB5TDQ4V1Nfc0R0aUdUTjludGN0QzF5MW9OTl96ZUhtWGc?oc=5 |  |
| icfr | 매일경제 | 신외감법 적용으로 2020년 달라지는 규정. - 매일경제 | https://news.google.com/rss/articles/CBMiU0FVX3lxTFBXT3J2cVgzODYtbnFFZkVxcHVsNHYtd0R5LU54SmRyWXFBTy1UWnU1dHJQYUpoSW5tUlRUTGM2SHc3b0dtN3JPSnBxQUNTSUVwcXhR?oc=5 |  |
| icfr | investchosun.com | 외감법 개정에 연봉 공개하라는데…'발끈'하는 회계법인 임원들 - 인베스트조선 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPR09HalljVnVnT25LS1EyYWQ4b3R5emJ0aUoyUnlTNUFISUNKWlVkc2x6ckl0MkFTbmNFSTJ2Zk5hQkhub0tsNFh6SW5ERGNDb290dEVNdVJUdFI2UWdublRUd0x4a294eFVjeHZReGJZdXRndFh4NFNRajR5RTdmdnVuSQ?oc=5 |  |
| icfr | 한국경제 | 회계기준 위반 내부감사에 과징금…외감법 개정 후 첫사례 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5lQlUwNGVxRFhSVUUzSlRnemExbzQ2M0Zka3ZMS0pna0RFOFZVODRiLWJwN1Z1dF8ydS1JaEdFdXhHeVlUM3c3UHpXZ05oamt6a0NBY000a1NEdw?oc=5 |  |
| icfr | g-enews.com | 여전업권 ‘내부통제 모범규준’ 발표…금융사고 예방 - 글로벌이코노믹 | https://news.google.com/rss/articles/CBMigwFBVV95cUxPdnN1VDh3OWtkWUZQSlUwaGZqdFVtYWpZcC14YXhnMlBKTDlkczNkRl9DQ1drMGRrdE04dzJvaktvYmR0V2JDakp2YkpqUVhZbVdwdC1nY1lNS3NGLVBDU0o0TmxEaV9ocWJxWjhmTzh5S0M3bXRIb1kyaGtTamlKZWtsWQ?oc=5 |  |
| icfr | byline.network | ‘신외감법’ 적용받는 유한회사 – 글로벌 빅테크 기업들 - 바이라인네트워크 | https://news.google.com/rss/articles/CBMiTEFVX3lxTFA5WXBCTzF6LXIyb3R6MDNzazViYWVBNzVjOHVCMlJncXdyUTdxQmdmMTFPNVpNckVFYXBlTVp5TkFZY0MxcWROUy1NdDk?oc=5 |  |
| icfr | donga.com | 카드사 고위험업무 5년 초과 근무 못한다…여전업권 ‘내부통제 모범규준’ 시행 - 동아일보 | https://news.google.com/rss/articles/CBMidkFVX3lxTFB0NUVYMHh1RFBxTUpQTG9IbGVXRkRKRGQzcFdBanRCWUZsbkFlU0c2ZTVhYTdCWDZwRURKYkIyN1hIY1JtYjJyVnVBaW5VMWdteFNvZldWQkhlTHdrdVgyQlgzb1IzcW9uZlRtSGZXaXBkcnd4MFHSAWZBVV95cUxNMVltbFQybjRZSU5tN2w1X2ZOeWFnZ3gyVVFrTkJZTUNiU2NIZjQzc0JOYm40VlNibDVjYXZhTVNZRlgtMU1kWG05WUMzWVR2VXdoRk51QS1nc1JNR19MX3BEV0V5cGc?oc=5 |  |
| icfr | ceoscoredaily.com | 금감원, ‘여전업권 내부통제 모범규준’ 마련 - CEO스코어데일리 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE5uT1g3UWpVTlBNRkRaZ0lXdFpDT1RuekF3QmIwVlE2NFJaTTJYRmZSaU5fRERFUWdoaldUc3BYZ05pU3h6RldDSFA3cUxpME1nMzRtMG1QWmdrNU1jcUgzRDM2WmdnZw?oc=5 |  |
| icfr | etnews.com | 씨에이에스, 新외감법 대응 위한 내부회계관리시스템 'ControlWare' 재출시 - 전자신문 | https://news.google.com/rss/articles/CBMiTkFVX3lxTE03bTFIY0VhM3FDbE83bncta3kwdFFMNHFpY1NVb0lZV3drZWpOWUViNzZSekhXM0VxVmJCZ0VPSmdHQTlocUdkY3IzNlNTQQ?oc=5 |  |
| icfr | paxetv.com | [1분 영상] 최운열 신임 공인회계사회장 "회계투명성 높이려면 신외감법 유지해야...감사 비용은 투자" - 팍스경제TV | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9tWWdmYkxZY2dXTDVBV2xJeFUtLXU0S213RklleTJDZUlCd0ZSQTFyc0FPdjVhYXBGZjBQTXNaUHNsYXpGMzZlMWNMNGMyVlZSNWc2WEd6c0NtX0VibnVjVXphVmdpbldj?oc=5 |  |
| icfr | crowe.com | 감사전 재무제표의 제출 시행 안내(외감법, 2013.12.30 개정) - Crowe | https://news.google.com/rss/articles/CBMiWEFVX3lxTFB3dVdRS2NNTTdZdXQwam9iZ2JmU1ZBcENOMGhER2c1ajh3WWZtZUUtdjg5ckdaZVdJRlNGc1RycGQ4NHBjdHMyOFd6QThCMDRqNkxjd2d4RS0?oc=5 |  |
| icfr | 서울경제 | 카드·캐피탈사 순환근무 강화…금감원 내부통제 모범규준 정비 - 서울경제 | https://news.google.com/rss/articles/CBMiUkFVX3lxTE5yMmlfZHJmeGF0N3BFaW0tS1NmZUZXM2dEQXBCUmM5NHV5aEJwcXNCN0Z4bG5ZWlhsaGpuU3FGUDgwQlZ3NTRWM3R4QVRVUUcyVHfSAVNBVV95cUxPZ2JSaTVKelZ2S2NNQTQtNzRyaHQzODQ2THVqOWFOVHhVaEltN3NpdmRfR3VIaG9WZzRXanRaOWdndkJHYUFMWDRXUWh4NS1HWVFoTQ?oc=5 |  |
| icfr | kbanker.co.kr | 신외감법 적용으로 엄격해진 회계감사, 감사의견이 ‘적정’ 아닌 경우 증가할 수 있어 작성에 주의해야 - DFT 대한금융신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE1wLVB3U1FjWmQtSmEzRy04SENLSUxhbEZwYkZpZ0tMVDUzR3NfcW9waXo3dFVveC1Lb2ljMmlSSjJKWnVham5zLWphVDBibHF5SE1HNTNFUndHWUFyQ2FfTG5Pd0FTeEN5WElj0gFvQVVfeXFMTzJ3cmRERUp4d1BEU1otcUxRNWZkd0wzNFlWRzdpYjhkZGY4Q2Z2WjdoTUd5dXBMVE44SGVoRWNvREhOVUJTOVhpU3VGTWp6anhvcWVyaUVhZjFmZ1V0Z1FUdUtaeGpINEFRMmxSbWhZ?oc=5 |  |
| icfr | zdnet.co.kr | "중견·중소기업도 '신외부감사법' 곧 적용...미리 준비해야" - 지디넷코리아 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE94ODR2UVJKYTdMMjEwVWZRRW9vUlFQdkc0enB5RFBiVTgxRjBKUENtLTFUeXpneU5nZ1k5THlfa05PZWdZZTAyZFFVZFBmaEt6MFlJY2h3?oc=5 |  |
| esg | PwC | 지속가능성(ESG) 공시 제도화 확정 - PwC | https://news.google.com/rss/articles/CBMiqgFBVV95cUxQZFhyeXl2dTMtUEhMSDJRNHlmWGhZVFNuVGt2SzBTYnRzNTJhQ21NVlAzRHk3Ym9ESl9MbWZibnh4aG15V1lnLUdId0ZBY2RqR2VZd25QbjNhSlB5M19wQk5JcXdGVEdpRkFSYjZvRDFRSzRlNVNjSWtQQkV5UUlfSWJoVGFlVTh0MUsxYVZoQmp4MWhDTWxuX0c0V1EyV3B5SHBjX0dZRGNWZw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 미뤄졌던 ESG 공시 의무화, 2028년부터 단계적 시행 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE1BdXB6anZGSm9NNDRObEsyRjJJbGJlOUxnWk8yOFVUVXRsLTAxU0FMUDMwMXo1TXZzakNuanlEeHBaWnpFLXRWR3lXZ0ZJemhIcEo1MDVDX3JONFNvN20w?oc=5 |  |
| esg | ESG경제 | 정부·여당 ESG 공시 입법안 나왔다…제3자 인증 의무화 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE44WUtnTkREZjU4RzdtSFZIcG1PcUo2czNDX0RKdWFITEVsZXppZDk1QU5aS0JMdHRfTVFXOGR3WjVNc3R4eVNKZU9GeXVuNVplZkFIdjhwRmhTcGVxazZxeTNDSzRZbjQ4MUZmOQ?oc=5 |  |
| esg | lawtimes.co.kr | 금융위, 지속가능성(ESG) 공시 로드맵을 통한 제도화 방안 확정 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9HODdkYURIX08xRXZZWV80VG1LOExsYUlhYnhpbUlFWlJ6enFCM3ExRUdkekhEY180Sk9OS3lqenJhQmZ0WHRuVENaVWEyWTZQQ1lUTTkyUFgyT2pxdC01ek1JRXpOWm1hZXhPNTBn0gFyQVVfeXFMUFdFT2FsVlNLc1UyZHRRQUdzOGgzN2FXSWs4dnpXdncxVlMwbUlvRThTNi1OZldobktzSkVvS01PUk1IRHNHWVFXdXh2WXVHZHBMaUlRb1RkeGFBbjJnOVFhZk5pNmloSXp4OFBIdlZpTFV3?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 또 연기…국회 일정에 당정 협의 보류 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE10b2lHcFJxSk1ZN0ZNMUZFLUxzajM4XzktSUZzU1NaQ1B2WDNGX194UF9EUnVOZTJPcjBjTC1FbDI2R0xGSWFQTUc5d01xZ2NVRWZQVEwzcXlQQXM0aFFUYTJmS09iSGZjX2c?oc=5 |  |
| esg | joongang.co.kr | 2028년부터 자산 10조 상장사 ESG공시 의무화…재계선 “기업 부담 가중" - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE00a0pwNnpEYU9UbzdhYUVGWThwVlY3OUlmRzVLaFM0azBDVkpHMGtDMVpPODZuZGJIbTJ4ZEI0XzRiMnV3aXpLbmk0T0QtcU95UXUyVWln?oc=5 |  |
| esg | 임팩트온 | 한정애 의원, ESG 공시 의무화 법안 발의…사업보고서 공시·제3자 인증 의무화 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBvTG5aUFpieFNTQTRBMzNjcWk3X0tjQWlmYWdtT3A3SkhwcUhNZzdqLU5LLXBTeVllZk1IMkNEMGNyanRQNFh6cDlRZmNBZG9GX3RTUk0xZWprZG9icUk2MjBzOWZTMDhQcnc?oc=5 |  |
| esg | lawtimes.co.kr | 지속가능성(ESG) 공시 제도화 방안 확정에 따른 기업의 대응 전략 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTFB2aGRwZ0x1V05meG5NY3I0ZFUtSmQ5bkZQSFN2c19wbzAxNjVZVzRNRElMSDdhWjJPeXdPRUd5Q2RBcWhwVWtQbkxka3FjQW1NOE9IR1dFeGtta3N3YVdOSDZzcTB3NFZjbVd3NHdn0gFyQVVfeXFMT1hzSVFtUURPX2hWY1VYeXYxS1I5OHUxQzE4enl0eFhLOGlFek5tdGxIUWRMNkpyYUdISm5mbmRXQ0V4WXJmT2xmR1J5eno3YW9pamo4MnpoVlkwZmVtLXh6WFRGRjJkd29iRVdJNzAyckRR?oc=5 |  |
| esg | 임팩트온 | KSSB ‘2030년 병목’ 우려…“인증 앞당기고 스코프3 유예 분산해야” - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9hN1YtS0x6aXE5Y0xKZDRWM3AwTmpISnhXQWExOG5nTGdDbXhjT3pIRnduUTB0cl9wd1gxNzhmWFF6cDJ1VzNyWm9oLW52NG9Gbk12SjQ1Wnd2LVlRcE1ncEY1RTAwZFpuaFE?oc=5 |  |
| esg | 임팩트온 | ESG 공시 로드맵 확정, 사업보고서 공시로 시작...2029년 3171개사 영향권 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9iV29YRzlVTjJNb1JmalR6LTZLOXJlajZQeDdUN016eU1SSGNFZm9pWWVLYVhZcEk4OC1WejFaODdFZzFxVlF4aXpwd3pONHVncXp1UlBBQnlZanV6S3NJR19VQk5RQjZkbHc?oc=5 |  |
| esg | 임팩트온 | 【데일리 ESG정책 브리핑】ESG 공시 로드맵 확정, 무인 자율주행차 안전기준 마련 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTFBUNkxVMHJJQmdhQ1JkVTlRbGxqcl9NclhBeHMzWnVIbWlTWVRXLUVsbm9uektFRm5IUDNTaUUzMGpFdE85em80V3p4X2pQMmdQVWsySmZabTZTeVFMVkpRcGwxNjJJVGVSMmc?oc=5 |  |
| esg | 한국경제 | ESG 공시 의무화 시대, '데이터'가 수익률 가른다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE1ETFBnRTJ0eEttX3pfeU9UeE9CSHl0UnQzX3lhenlxVWllRGVQUnV4RDZLZ3BZTzg2WlNTLXNUSHJoWTl1eUl1NjBYd2pPVnc3SzhuTXlNaGZUdw?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] 2028년부터 본격화되는 지속가능성 공시제도, 지금 무엇을 준비할 것인가 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFBjZ0hCNjdsZ18ySnhycVRpbW5jZk1CVkZrZzVVMnQwdUtNRW1PTjZEMjZDSGZCbXJEQTh6cWhfUmkyNWI5cHFNejczel9GVFpaMkhQWm5sN2l1RnRhemdR?oc=5 |  |
| esg | ccej.or.kr | [공동기자회견] 금융위원회는 반쪽짜리 ESG 공시 로드맵을 즉각 폐기하고 국제 기준에 부합하는 법정 공시 체계로 전환하라 - 경제정의실천시민연합 | https://news.google.com/rss/articles/CBMiR0FVX3lxTE1LQk5PUE9HQUtOM3pKNFFYRlY2OHdpSWt3LUpCajlNdl9xY2ZWdDVBUENEaEdOSmV2eV9FS1BWbFNlVUp4T2xr?oc=5 |  |
| esg | 한국경제 | 자산 10조 넘으면 ESG 공시 의무화…상장사 부담 더 커졌다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTFBwMjd4R2ZGNDZMejN3dFVaVy0td3k4LVRyMVBjZGw4RV9Bd1pGNWprbk1XVERmUnlYc2toaEZtUVNVRXg2T1BuQVFqZFpGdXRNWWgzQmJ4QnFEQQ?oc=5 |  |
| esg | m.ekn.kr | ESG 공시 의무화 충돌…“글로벌 기준에 맞춰” vs “기업 부담 적게” - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9EWXdPc0xMbjZHaDlIS3JCaHlveDRwUXV4d0Qzenpud0gzdjRabWQzQW5zMmxyTVJzZmVqUTZYazRfb3h1dlcyaDJTNHJydGpNYnZsY3ZBQnhtVkk?oc=5 |  |
| esg | ESG경제 | 배출권거래제 지침으로 배출량 공시 기업, 보완할 점은? - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9VNEpBRU90eXB6NHRGamZZc3V6Qlhlcl9KMFp4Ynh4NEtick13c2h5Q3BJbkNnY3BhTkVZaEdtVWFQUGpYUnp4dmxqQWlqT243SmR2U3lQcm5GSEtCdDNKREhQejR6dE1ZMVZyNw?oc=5 |  |
| esg | energydaily.co.kr | ESG 공시 '법정 의무화' 추진… 지속가능보고서 제출·검증 의무 강화 - 에너지데일리 | https://news.google.com/rss/articles/CBMickFVX3lxTE41X1hTNERSeFU0a3VfQ3duWjBQVTROSGxxcVFYem9MbVVnaTRfb3JtNGpNSmR2dk1RTmdOd0FPZGJkX2lPaWRnS203R2lYVUw4ZmFPc3JRVEtJUXk1RHVSNGI2YTRnZ3dNc0F3QUoyaW5NQQ?oc=5 |  |
| esg | CPA뉴스 | 2028년 시작되는 지속가능성(ESG) 공시 제도화 - CPA뉴스 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9YWWlTdzE5aE13VmhNQk4yZUJtZ0c1OVFDSzEzTFdlTDM3WnlMTHUxVzVPMVdtTTd0RHNNUko4alpKZXJFcmVlM2x6elFHTmp0TDIzVjVERjdScWk4U3Uza2htRTJuNXBz?oc=5 |  |
| esg | edata.ekn.kr | 2028년 ESG 공시 의무화…10조 이상 기업부터 적용 - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE9JT2doTTBTd2habVdUZVAwSWx6bWZnS0txQnF3SzF2U0ViU3d6TFMzOHBWa2FzMVBoUDY2cF9BRk1RQnZPekpZN2ZDMjdMYnNxcFg0ZjhFVElIY1FtbGc?oc=5 |  |
| esg | joongang.co.kr | [사설] ESG 공시 의무화…기업에 부담 떠안겨선 안 된다 - 중앙일보 | https://news.google.com/rss/articles/CBMiVkFVX3lxTE1hOUU4ajk1NHRSRnpIR2FqQ3FvWjNqOEJFc2kzZW40bjljbzVTdGg5d29zNkpQcTQtSWRMVkhsXzc0V1RWc1VsRWllN000NmtwS0NHT1Vn?oc=5 |  |
| esg | busan.com | 코스피 10조 이상 상장사, 내후년부터 ESG 공시 의무화 - 부산일보 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1SUzNES21YX3JvS0hjM2RrSDRLMWY3T0VWOVBVV2k0UGZiM1NhalJ5MVltcHBPYmNqYlhPZzBuTDBPdDhBVmZOalo2cm5VVWV4SG5za3pieXg0c0J5OTRyMWp6NS1vOW0tS3V5NWM2ckNBeDhu?oc=5 |  |
| esg | news.einfomax.co.kr | "ESG 공시, 홍보가 아니라 책임"…2028년 의무화에 재계 '긴장' - 연합인포맥스 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5SSmtLcFNmdDRLOGhCZTJUX1JpektFVjRFcGN4dWlHVk1BMGVBQmQ4N1RfN2lrOHJrd2RRdXBjLTh3SXduMmRoRnptMkJFNFlPdF85aVFYSFRnNnc3MEFXWXZaQU1CX0dmQXFJUV81Ymk?oc=5 |  |
| esg | hydrogennews.co.kr | ESG 공시 의무화 앞두고 '양극화'…중소 제조기업 지원 관건 - 수소신문 | https://news.google.com/rss/articles/CBMicEFVX3lxTE5kdXpRWlJQTVRseXpxamJseDlTZ0NHOFNmRm0tYjFnMVhVcVc5RXR4SFRMUHVZZ3dLajYyX0pQMHBCWFlkS1FITkFHWmlxZlZ1eEljVWQza2Z0QjU0V2s2NXIxSF85RWtOSEdOMW9SU3XSAXRBVV95cUxPQi1BNnFqNThPQXhiQnp1SVlNTWJuYkhDMnBjTlJGYXJVX195V2hkbkpQSFpsQ1hLQlBsUTlRZHVJeE5jNElZY3NUTzhNT0pLeXl5d0F5R09rcG1INE56dE8xbnk0aXZqZFRnYkRBLXlSdjhmSQ?oc=5 |  |
| esg | 이데일리 | ESG 공시 의무화, 10조 이상 상장사로 확대…제도 안착 시험대 - 마켓인 | https://news.google.com/rss/articles/CBMic0FVX3lxTE9fZ280ZEZXcEFOWWxXV3Z5X2JXcGczQTRPcUNvTXVDdW5hQmlhZEVLTVhJZ0VRYnpJTHQ3cHdlMjg5QmlYZnBWN1BDU2hWZDlRMW5ub1lpMmk4QVFoODZpcndnVE1PcHU5Qmhsbmw1eU5iWHM?oc=5 |  |
| esg | ESG경제 | [ESG 신간] 'KSSB 법정공시 전환 2026' 실전 가이드북 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBrUzRGU3pWdmpXamtLdlFab3psaXNSNWQ4UzVhTm12SDlsNkt1U2xxVFY0VFVGY2JScGxPX1o3cGRaY2JqSlJWT2QxRURKSGItTWVyLW4zY2h6bTNRYy1EOS1YUE9wUWJxamd5ZA?oc=5 |  |
| esg | ESG경제 | KoSIF “ESG 공시 3년 면책 과도…스코프3 유예는 1년이 타당” - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBFQlhHQm1ZdVdfWVhHQ0dJTW9waU95VnhWNWd0Z256M2lMOGRtbjZIU2Y5bU5NQ1lvTVNnZGpKbm1fVnFhbThFbTlTVUkzZFVoa3c1Um5fLUZrU2RCMWVyS0tCRERSNHVQRHJvaw?oc=5 |  |
| esg | ESG경제 | ESG 공시 로드맵, 첫술에 배부를 순 없다 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBPX2hhTW1EMXNjREQ0VUNMX1JwMmNuWERxcm5QQ25RMkNvM0VaTXR6aGwwVmtvcXF1YnY3aWYtUGtsNW1ibFJ3QUtETlVEZ3AxU3lwU0tIam1XaHdvd3pTcXVBQ1BOYUktaWs4VA?oc=5 |  |
| esg | 임팩트온 | ISSB, 자연공시 의무화 대신 '권고' 택했다...10월 초안 공개 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE94NlVxeGhCUm9GM21Gc1Jibm1HWlN0dHVMb2ROYlJHSS1KbHFzNEtmT2JYc1lxS0ZGV3hFblc3cUFZUTBwZG5mMGRNY3YwYTJjMXVYa3ltbkxnSzR2XzNuMkJGcjJ6cUVVNkE?oc=5 |  |
| esg | 임팩트온 | 이웅희 위원, "ESG 공시 로드맵, 당정청 조율 단계"...상반기 발표 목표 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE1FSV9UekJiTzFXSUd6SWYxOWpyY3RIMkFSajZFVC1GYWJhRjYtd3JCTTBkbEpQMWJkcWNpRjN3LV9HSDBCWnFlUE1BbTJpQTdGZDBfV2pwZV85SWN2YXJNN3Q1WmhaODlYYUE?oc=5 |  |
| esg | lawtimes.co.kr | 금융위원회, 지속가능성 공시 로드맵 발표: ESG 공시 제도화의 본격 개막과 시사점 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVEVSX2pWYkx2QUFiakxBejZKeEE4R2NSUTdZTklmaDdSSzBldDd2ampaUnBadjlfWEgtU3FPcHBKNGc1SEM3b2tROFU4NWNZUzVpXzRvNEY1V1oyaHNfZnNIQy1IZjVoZHpHc3l30gFyQVVfeXFMTS1NcDE3Sm5xZVFlbjJ2ajJqVGNpWmRUVFM2X0tjM0tIdE9NSHp2NmtyNEcwc1JPU1o4MXdEVXJVWnJfdmJLN090T1JRU3JEai1aejhxMVhxQXpGdVJvY0xGSTA1NlJIcElPTUoyVlZnUFpR?oc=5 |  |
| esg | bizhankook.com | “맹탕은 아니다” ESG 공시 로드맵 최종안, 각계 반응은? - 비즈한국 | https://news.google.com/rss/articles/CBMiVkFVX3lxTFBiZXVzVUpGMlFLMWY2RHJMMlB1Mk9VZ2VNYXZoQ0RrMzhySmV2WUhBeG5LUC1OTmFyMU8wNFdiR3hMVnZRc0Q4Qm5pcm1NOUVxcWdRMDJB?oc=5 |  |
| esg | 임팩트온 | 스코프3 추정치 줄인다…에코바디스, 공급업체 실데이터 연동 - 임팩트온 | https://news.google.com/rss/articles/CBMiakFVX3lxTE80VVdfcHFzTXVLN1JTb0pZNk44cXQybm1wZ1UyeEluSEx3TzBabG0zUmhfTFd3T2hNQlJoS05PZXFBb3Q0UzV0Vl94Q1VkTjhFbEh6TVcxTE5WbkRTRldMM0VLcEhtWUdJZmc?oc=5 |  |
| esg | electimes.com | ESG 공시 로드맵 확정…10조 이상 코스피 상장사부터 의무화 - 전기신문 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5XUnhUekpXVlVFZEFuR0ZtdldTYlhvX1A4Yk84UVZqc0xCLTVYQVlTT2wwLWZRUkNGb0FpWTZaeEJzUFNXWVpwYlFJQUhvTmR3aEtOS0FKeFVvQzBiVGJObkF4X3phc1VScmJMQdIBcEFVX3lxTE5HcHpjSzJTMnQyakNLT190LUVLX3ZGNXM0LWJKVzA1cXlHcjhVc1dWY1V4OGFrcG42REdfMWJRVmlXVUcwZ2JYTXE5ZE1BamduRllrbGZReTBqbjRUeWVQZUl2cEdfZ09CRVFRemlvS3Q?oc=5 |  |
| esg | news.mtn.co.kr | ESG 공시 의무화 본궤도…기후·거버넌스 대응 주목 - MTN 머니투데이방송 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1ZYjdkVUM3UXFLc1I4MndSOGxjVlBTLVdzQUUtcEdaaU9JSUU3ZVNIY1RuSHRlX0JCMGZYa2NLQUNISG02UmlCWEYxRnBZblB2ZnJVZHhpcHJZejlDcl9TM2Z1QW0?oc=5 |  |
| esg | ESG경제 | ESG공시 로드맵 확정 막판 진통...발표 5월 초로 연기 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5Sd0U3WnpadDd3RUJXbGhrb001NW03SWZPYXI5SUlrX3VtVjBucGJDN1lYUU4taEpNSFZEVjVLaDJwRzNOcUwzSTBsV3JzVWoyZ01BeUp4ajhGbmxJVE9kOVB0NmpIa3RkZE1SQw?oc=5 |  |
| esg | ESG경제 | [해외브리핑] 싱가포르, ESG 공시기준 초안 공개...스코프1·2 먼저 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFB2d2RieWdDdXRHVU1aY2VlSkVIX1hQS2gtencwUkFZWVJwY094Yk0tcFlTZjliWVZ5YUhodU1McW5veTBNN0JRNTgtcDVqMG0tdjI2d0FzdGtUa1ZHTFNJeGt4eVhkaWdRQUV3cA?oc=5 |  |
| esg | entropytimes.co.kr | [황의 e법칙] 기후공시, ESG 공시 이제 법적으로 의무화한다 - 엔트로피타임즈 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE84OVItU3pNTmFmQ1lNdlJKM2hfQlYyemM1Y1VrZnFZOGh4Y0NibkpmdVA1WmNwYXczWE1iTXRVX0VBamxRbktBWERyZGpMN01kVnBrc2NYWVVReEZndHJtUEhMUQ?oc=5 |  |
| esg | socialimpactnews.net | 경제·환경 단체, ESG 공시 로드맵 '실효성 논란’ 제기…"국제 표준 준수해야” - 소셜임팩트뉴스 | https://news.google.com/rss/articles/CBMic0FVX3lxTE5MWWUxdDB2Zm1PSWJWYUJ5aWZnc1pYWE1iVUJ5ekppZ1NrNUJBT3p2bzFFYUF1X0RCMl9hQ3JXSE5sT0V0alA3TnhTa1F2MVRFWldOckNVbzcyRWZYY1phcmthR3ZKeEN2ZmJraGI3eUU5bk0?oc=5 |  |
| esg | yna.co.kr | 이억원 "연결자산 10조 이상 코스피 상장사부터 ESG 공시의무화" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBoQnh0am0tSlNDaGp3WlZvdHV6LUYyOWZYOXVkcEN4clo0S2dCYUJ4bmxROWJCZU1Sc2NQa2Jtd0hic0txM1NRaHo0dXlOSmxvWU9hWF9pR2VTZWPSAWBBVV95cUxQeGtfQmVIWGQ3ZVlhV2VRM19SbVRMWlUyWHBYMnFVLWlfbTdlaEE0VHpCQlR4dFI4VkxPV3BCNkNWWHlkeWgyTjdDQmtjclBfMWRDbmJETHQ0Q25YbkRJWks?oc=5 |  |
| esg | greenpostkorea.co.kr | 4대 금융지주 ‘2025 ESG보고서’ … KSSB 도입 등 "업계 최초" 경쟁 치열 - 그린포스트코리아 | https://news.google.com/rss/articles/CBMidkFVX3lxTFBYTkk4Si1fYThuZk9xdnBYeEE1MG1TTVhQS1RSdTR0Rk9SdVhGYlZvT3E2R2ZXSjlreDR2RTVNZkpvV1BZRGZlMDJIX293RElqM1lieUZrYVZjRER3SWctai0wT19uQTVoTFd5a2NDYzI3aTBmanfSAXpBVV95cUxNZE9FRGVwd1pjMENfc1FlbXZSdVB1aHF5TmppaUpzOXdlVjZkNG9ZVDJfVDczSGhrV1NUMmREM3RYT0VCZGpvMkhzcXNOSnJPWVJ5T1ZqMDRJeTdHa1BjYWxjQ2MteWZ3ekJRX2tzS3ZRYURHUS1zb1lXUQ?oc=5 |  |
| esg | biz.newdaily.co.kr | 'ESG 공시' 2028년부터 의무화 … 10조 이상 코스피 상장사부터 즉시 법정공시 - 뉴데일리 경제 | https://news.google.com/rss/articles/CBMie0FVX3lxTFBELUcwTnlJR2FLSEEzMURnNm1KQVVUNER1QjlWMG5oWURwaEVvTGw3UEJaU0dXMzN2UzNJSWxuM0h4ZmZVQnZibXZvOTRVTEpwencwSFhPQ201S21WYmJidTlLQmZDUWlxby04bkZrTzhnQ3h4dnh0WFVFUdIBgAFBVV95cUxQZndDcUlqNzdqaHo5N2otUUxDTV9yNTFfNVZVUG5wTzFnY0lweUZoUWIwYmtySVE4SkVUd0p6RjhtQU1xZzVqMUE3VzdJeWNmejJaSnlUUkxWRUxJQVFmNHBxVHdDV2Vkckx1MlRld25NMVl0eXNhTFVhdy00Wnpabg?oc=5 |  |
| esg | ESG경제 | 포스코홀딩스, ‘KSSB 공시’ 발빠른 대응...법정공시 TF 가동 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBZU0hCR1BNMjFUY3FHRXZaRWVicy0weEZrSFNKekh3bVRqdE5DbmIyaGo3M3Z1S1JaVzlmbGpmWnpfWjZrSUhhNHFuWWVRd2stTWxfbEtyNE91c29JWE5pUTY1aGRCcFVjajlodA?oc=5 |  |
| esg | hellot.net | ESG 공시 3년 유예에 안심? “지금이 공급망 데이터 준비 골든타임” - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE5iaGx6SGNQX1VPUDZ1cEJqcmg2T3FjM2JoRnV0d2hHWVRuYm8xaEhDd0FnVTItSHphSzVsWmpxd3djTVN5dWtGS0RtajZhTU9IT0ZySFFSbDh2R3pPLVFv?oc=5 |  |
| esg | ESG경제 | ICGN, 한국 ESG공시 로드맵 환영…“다른 시장에 모범사례로 소개” - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBTLTY2U1hGTkZOWWYteWlnNWR0enZjQUY4YVdIb1hYNEZubmhNaGIyX2NUR2NPZUtsTjdCbVNzYmhmODdjUV9PWGpiQWxHVVNmOGJta0VSbzNmRHFxMV9HcXYxWUNjUzFXZlNtZg?oc=5 |  |
| esg | hellot.net | [ESG 칼럼] ESG 경영의 주객전도, 보고서가 아닌 운영체계가 필요하다 - 헬로티 | https://news.google.com/rss/articles/CBMiX0FVX3lxTE9tWktmcTYyVFQ0LXlXN01SNUFBUFB1S1MtY0NVaXVNMUpxd0d6aGFvd0EycU95Z0JzQW93Ul9OQllDRFBTcDFsUjdYZzhfLUVreE92LWFwSmtwd2tpaHJB?oc=5 |  |
| esg | m.ddaily.co.kr | ESG 공시 2028년 법정 의무화… 디스플레이 업계, `스콥3` 탄소·안전 통제 총력 - 디지털데일리 | https://news.google.com/rss/articles/CBMiYkFVX3lxTE5NaEFNUFpxMkltSG5Wc2NMX0VSMTJ4SDdSWHozZjlTU0NsTkVCOEZ6OXU2cFlQQmxaQmFwejJIZEl3dUlWeE5QdGpzQkpYbFdmUUhzS1RhMGo3R1lxMkxFQU1R?oc=5 |  |
| esg | ESG경제 | 이억원 금융위원장, "ESG공시 일본보다 적극적인 안으로 확정" - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE83TWVDTHh5Y091YkphbVBfemk1R01QbXE2RXh3dWowb3JvTDBZdnhJVTZWZnZFWC1Ld2tXcUFnc2o1b0pXQmlFN2lNZlJGRS1LTUpfdW9kN1dvVVd2OHI0bnFNaU1GUTZINHdYVw?oc=5 |  |
| esg | edata.ekn.kr | ESG 공시 의무화 충돌…“글로벌 기준에 맞춰” vs “기업 부담 적게” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5ud29WMHQ5RnNleWFLbDR2TFJfSzh2UXlZWjZoWndQUnp6NHI3NWJmaUlfOFgwcXFSM1liQ1E0MEZZZWhDMXRsZjhiT0g2SW91azQybGw1aGVDSUMxZ0E?oc=5 |  |
| esg | safetimes.co.kr | ESG 공시 2028년부터 의무화 … '그린워싱' 책임 강화 - 세이프타임즈 | https://news.google.com/rss/articles/CBMib0FVX3lxTE9ya3ltZnBNSTJMSjlvbmdSRHdCV243TTl0WGJXYXhMY0xoN2YteEdETDhIcVhIR2pqLXEzbU9TcmsyZ0pkWTJDOXYxMzVQMTh5TExOcFFhRERVOUV5YmdFNUU3X3YzWlFLS2hpR1Aya9IBc0FVX3lxTE5GYnNFWlNVc0RaN1lWVjJyN2JOdnRuSk5wQ1RpNzdxeHI0WDV5OUo3T0pzbUNQQ0FEb2dQOHR3bXJhQ2syYU52VUJyMEl0MGYxclJnampIZkdVQ01kM1hWVGZwZGJCWTkyNGNyT3dTVlVVSFU?oc=5 |  |
| esg | 한국경제 | ESG 공시 로드맵 초안 공개...쟁점과 과제 남겼다 - 한국경제 | https://news.google.com/rss/articles/CBMiWkFVX3lxTE5fUHhtNHpadHZiaHFKSWx1V2Rkd19hZzhkUkp1b1dIUGpMc1ZFWnZMMzhtcjg4cjhTeTNnNlpsYzhRZFNUMzlhN25mbURURVhjT2JvcVVqZUV0Zw?oc=5 |  |
| esg | newstree.kr | 'ESG 공시' 2028년 전격 도입...'자산 10조 이상 상장사' 의무화 - 뉴스;트리 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE54SllKYmtLZ0JmSEMydXBsTmNZVExUSm9wU0JpeUl6bnNCZXg5S1JQdWduMTJ0WjhRbHBxOV9HYVhQbDZRX1dfZTF5YjVESkhaOGR3LVdwaE11ZjlL?oc=5 |  |
| esg | hankookilbo.com | 당정 "2028년 '10조 이상' 코스피 상장사부터 ESG 공시 의무화" - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE4yWXJVNm9pOHdLemdOMlZvX0VpRmJUUVREaXhUR1RNamVHRHY5YS1HRGtkT25yQWprbk5EUVZJdVFHcDdYRnk1M2hEUkIyemtPc2cxR2hJTDdZWld4YXpKdFE5RTRQLXdLWC1EMkZn?oc=5 |  |
| esg | seconomy.kr | ESG 공시 2028년 의무화···자산 10조 기업부터 ‘탄소 성적표’ 공개 - 공유경제신문 | https://news.google.com/rss/articles/CBMiakFVX3lxTE9qMnQ5d3NHZXBuaEV3TV9nbUVLaW4zQ0VvN2owejZfcW1ZVHM5WmRVSVlJaV9XcEJFQzBXSE1TTmRjQzA0S1o3bDRkaUQzWnIwcTBXbFhMUTdCRG9lLVhfbG5tb3FqY3RmMUE?oc=5 |  |
| esg | ddaily.co.kr | ESG 공시 2028년부터 의무화…자산 10조 이상 코스피 상장사부터 적용 - 디지털데일리 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE1YUXNzRnlKOTl2ZEl1M2ZZaUE3UzFEUDdzM1hpTS0wOVZmZU04OGc1LTFLRkFyTHI3VVlVa2VHVm1CMnByMHF1d3htY3lmZXhsN0k5M01aRWVmQ1hDWEsxVzJlU3U?oc=5 |  |
| esg | ESG경제 | [단독] 민주당, 금융위에 ESG공시 로드맵 강화 요구...“법정공시·대상확대 해야” - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5rZXVmOFVQTFhmcThaV25oRm55UGxUalllN1gzenVUVnh1NjJpTlljZ3FYZ2h4MWpGd0dsM1dyRXpudUdnWTJuX0VoU3lfODdwN2V2NjQ3OF8xa1lFWlRYQ2d0UkhMMVliWE9peQ?oc=5 |  |
| esg | m.ekn.kr | 2028년 ESG 공시 의무화…10조 이상 기업부터 적용 - 에너지경제신문 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE1NMnZNc1BLQmQ5TjJVWkVXaDU5NFJVYXBybjMtVEV4WlJtRENCVVAwdk5Nc1drZWxoVlNvTHE2WFduTUtKcXpNazVOTlF4SkdFS1lRVVhDNXNLXzA?oc=5 |  |
| esg | ESG경제 | 국민연금, 금융위에 ESG 공시 로드맵 '전면 수정' 의견 - ESG경제 | https://news.google.com/rss/articles/CBMibEFVX3lxTE9sYWtZaXA5dUczZUZJTGxWWTBuUnMzazBxLUc4cUFGTi03OFFSWFo2Yi03QWNfaVhFckhfTi1BQXUyWjNPeHpwbnA0dGRncnFDVzVKSXFnWHcwQTBXUHlvZXUySGM0VllDNnU5Nw?oc=5 |  |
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

## collect:tax_subject (65건)

| 카테고리 | 출처 | 제목 | 링크 | 비고 |
|---|---|---|---|---|
| tax | yna.co.kr | 野의원모임 "부동산 세법개정안 수정해야…총선 연계 안돼" - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFBzdXhCa01adXlFOGFCRVBMUkJIZW9EU2I3M0JjXzRsZ19Ka0tyQzlhdXhSS0NVSWR2akJlbEFkdUR3V1d6bXhqSlUtN28yTmZ0ZEJpZFRXTzdueDDSAWBBVV95cUxOT3hOTTBjTDFveG83VGYtWFdUZHRXU2Yzbk5FT0tlbUxranYxQXZnOG9nWXQ4cFMxY2Q5Vmk3Sm93aV9HVnFUY0VHWUg2cEU0V0FYd2tsajhxNEFIc3VsaEY?oc=5 |  |
| tax | news.koreanbar.or.kr | [국회단상] 세법개정안과 ‘거주’의 정의 - 법조신문 | https://news.google.com/rss/articles/CBMib0FVX3lxTFBYUmhtbTZ0UFVnckgyalZVakZIbTR6b0RoY0ZkckN0N2RvYzZYVDU4cUVpOGtKT1loUXB1aXhaSUFXMnZmeGw0YjQzbTJpR1NZUXRKVmlsQUl3N1dyemVwckk0eDdMQmV5ZmR6dDdTaw?oc=5 |  |
| tax | 한국세정신문 | 한국세법학회, 16일 창립 40주년 학술대회…'판례 발자취와 새 과세 환경' 주제 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5VYVZIbGVvazFxRkNyRjcxMnk2MFY0SHYzQmNNYUJGb0E1SjVXSWtWNmRpZmc5Z1hZVmNBRlJUQ0Vwcmp4MjZUYjFZSDlqU000QWx3ZTBkRjRkSUFPTjROUy1lQnc?oc=5 |  |
| tax | daenews.co.kr | 정부 세법개정안, 세수 얼마나 바뀌나…국회서 여야·전문가 토론:동아경제신문 & daenews.co.kr - 동아경제 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE9FcWU2RXNFenNRUnYyVUVzdFVjZHdvWGJhbEw2c2VWc0NmaWh2RHV5T29iRUlyVGtseHMyRHkxRlN3RG84QlHSAWJBVV95cUxNc2phRE9Fem1ZUUdTTndwOTlpNlBXNGpwVW1MTEhDeFhiR1hpNWVFU3pkVzFaUEh2UTNSLVJxSjhXdHBHTXNGRGF4TkZTVnVSc2pGSVBSeG9ZeERnNnd5QlBSUQ?oc=5 |  |
| tax | webzine.kacta.or.kr | 세무사회, 2027년부터 바뀌는 개정세법 담은 ‘핵심개정세법’ 국민들에게 공개 - 세무사신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE54cVJsbUJRVUV6VzhNZDdERmNhTEpTZXB0d0hZaUlqQWZvaWEta25nek5vNDVyQVJvRnlnWTdOT010NHhMT3ItM2VyYldiOFlLZjNKRWRjN0V5eF8wN3UtTk5XUGtyZEU3STBiS09n?oc=5 |  |
| tax | sejungilbo.com | 국회예산정책처, 오는 9일 `26 세법개정안 토론회 개최 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE5RRXJZOHc1RzlVakJaMnltS2VRVExTb3l2UHFpeGctSGR2SFJXdFBrWHY1dzAtVW1ob0doeDFBRmo1QWFTRDFwajU4YU1PcVctb1V6YzZNVV9wY2pBYi1VOXROWFRna1UxMllfTQ?oc=5 |  |
| tax | opengo.center | 2027 새해 이렇게 달라집니다 — 제도·세법개정 총정리 - 열린정책뉴스 | https://news.google.com/rss/articles/CBMia0FVX3lxTFBzSVB4MWpKVjQyLVRfbElFOVVPaVNiRjBvSVZXTnZ3XzdKRWxxZkZQUUowRnZWNENMN1d3dm5lN1J0TVhnbW5nWFBZdHNYVUpLQ2xKNVRLblBkdFZ5bmUteXptUk5ta1VtbWlN?oc=5 |  |
| tax | hani.co.kr | 부동산 세제개편 확정…내년 서울 아파트 ‘급매’ 쏟아질까요? - 한겨레 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE5nVE51TlhpcGh0d2pxUUtpZUU1WGtlcXZETS1BMGhjSWlucXdDQXpGSXpfQVJ5VXNkdFhnTVR0VVp0dTZzMGZ4d3FyT0pvZE1Ja0JQVkF5REEzRlBJSkdXeUZya3NYbGhh?oc=5 |  |
| tax | edata.ekn.kr | 실거주 1주택 종부세 공제 14억원으로…오세훈 “1주택자 노후 사다리 걷어차” - 기후에너지데이터뱅크 | https://news.google.com/rss/articles/CBMiXkFVX3lxTE5xUndqSndoajhCaHhQS0YtNXFndFBfZmtqTjg4WElmdFNlTGFwR3BCMmlTcmdnUjVDdFFfYU00VkJOTUpwNXk4anIzMnptcGdhVHlQMGR4YWotWkRQbWc?oc=5 |  |
| tax | karnews.or.kr | 실거주 1주택자 종부세 14억까지 면제…종부세법 개정안 국회 통과 - 한국부동산뉴스 | https://news.google.com/rss/articles/CBMia0FVX3lxTFA0Z204U01RV2E2RVFPQVVwRDVuclVkbkYyTEt4aGlLMkpvZ01fOXN0d1NweUJUMVF0VTg3SXdINkZ4YmF3UkhnV0xHZUFtY1dKQjBZQzh4bk5LUERZUm44OHQwUGJPdUpqb3J3?oc=5 |  |
| tax | yonhapnewstv.co.kr | [속보] 조정지역 일시적 2주택 처분기한 3년→2년 - 연합뉴스TV | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE9rcmtUNUlhbDJrbW9LMUQ5N1M3cDAwWDNDS0RIZHYzUmh2YlcxNVh0OGlhQlZhM0JqaThvUVhKb2Q2dEdtUnA0b2pacDVXNjcydEZfOEJ3WGVjVDRnd0hpb2hhQjVvX1k?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 수정 요구안 전달 - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE5sMlFqLXdHZUlEUFdPeGFQWHlMdDYtZzR6QUNwUUZNb3dWSi16YXlZZ1pTNlpRb01zUTdlQWFZT291azFpdnZjOTI4dXk4cXZtR1BQc2dRckIwcmfSAWBBVV95cUxNTTQ3dmFxMy1LemJvQjhyVFhINVJfTGJzYXBRZUdlSG1yV1VDeGdJbHl1eTVBMUtnX3hCaE5aUnBZVTdqc1V5MnN0LXlOU1ZzTC02VF9DU1NKcmM3ekNRczk?oc=5 |  |
| tax | yna.co.kr | 수도권주거혁신포럼, 정부 세법개정안 관련 입장발표 - 연합뉴스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE9zNWVmTGVocmVRTkJvX2JUNEo5aWdrdUVZLWJmbERNcENycWRqOVJncGR4enh0UnV3ZmNjNGczejV0VmdISXlzNVIzSTRiNHFFamFvOFJWSUlpcF9VWmwxMtIBYEFVX3lxTE9zNWVmTGVocmVRTkJvX2JUNEo5aWdrdUVZLWJmbERNcENycWRqOVJncGR4enh0UnV3ZmNjNGczejV0VmdISXlzNVIzSTRiNHFFamFvOFJWSUlpcF9VWmwxMg?oc=5 |  |
| tax | lawtimes.co.kr | (사)한국세법학회, 학회창립 40주년 기념행사 - 법률신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE1nVy1RLVBsSlYyTTVYYVFHc3Azb0xMYzQ3T3FmQ2wwU2IxcnlnYks0Nzd0UktwRjB5azVtbmNPYlR4Z1JHV0t5T3BiTkNDSVNubjNpRzFib2huVmdfeDE2YU9kcURXTFlaZzVKOU1R0gFyQVVfeXFMTTRtSVVZbW1zM0NlamJIMmJ6UlNyREZsWlctVW15SmdIaHpyakItMXV2el93cFRJc21CYUZ3VnRkU0pwQUlENFE3ZkZ1YXBlU1VuLUdyT3M2VWktUGphVGNrLUNIRXJTTlRGZndkRHNxY0lB?oc=5 |  |
| tax | kyeonggi.com | 추미애 제안 ‘지방세제 개편 3대 과제’ 국회 입법 절차 돌입 - 경기일보 | https://news.google.com/rss/articles/CBMiW0FVX3lxTE9VUkZjcmNGVThXaXFwdlpfS0pUVjVMQXJMYUJ4YnF5TVo0SjRHcXZiekNScnkzeWhaT25kWkhFTlhabGZZdmxnSllpU2YwWG53YjFfT3lzUWlSMkE?oc=5 |  |
| tax | 한국세정신문 | 세무사회, '2026 핵심 개정세법' 자료 국민과 기업에 무료 제공 - 한국세정신문 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE5CVTRMSGx5SUZxZmxOeWtPN2g3X0VSYnZ1U3BXazEwR3Z4bWtQZnNfbjlvc3kya19YbzNuQnBIYVpqNTYzdUVTLXh2d2JJSEJSblFQWkplTnQ0b1RLWHh4NHp1bTE?oc=5 |  |
| tax | hankookilbo.com | 13조 증세라더니 중앙정부 쓸 세수는 '마이너스'… 재정안정성 위협 [2027 나라 살림 대해부] - 한국일보 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9TdWplb0NzVmZMT2lGZU9nZVg2aVVPaEtsVTJHcmdIMU10M3hWR3pYWE0wa01NdllJM2xGYXlKM2dtNlVRd2xwc3BoYmphVkZCSlRCMGFlYURwODJQb3VET1RKYkstMmJKbEFsVkxn0gFzQVVfeXFMUHIzT3RoT1cyd3ZBcTZyX3JSdkFCRkhJRGk2TDVEQ3lPSHBUNy1VU1dsbEFYNVk2VlFlRlBaTGtqQUNVbkJ5WlU2UGY1NFFHazN4Q2MwQUJOdU8wbnRVeHRVZ2otSFRaVTNhQVlHc3llNnBFbw?oc=5 |  |
| tax | m-i.kr | 국힘ㆍ개혁신당 "종부세 폐지해야…내달부터 공급대책 발표" - 매일일보 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE41OXcteDZneThHRTR0bXNQT2x2b3dlbUFVeFRhTkl3bFI3QUJrZDJ2S1Q1Tm51ak1OeExhRlhPZUhDMFdPbGxUZmlkVnk5RGNjNnFRM3ZPaFZkYlRiQVc0Q0ZqTWQ?oc=5 |  |
| tax | everynews.co.kr | 국힘·개혁신당 '수도권 주거 혁신포럼' 의원들 "부동산 세법개정안 전면 수정하라" - 에브리뉴스 EveryNews | https://news.google.com/rss/articles/CBMibkFVX3lxTFBFN2ZhWEk2ZTZqcnNhTWdaY0g3WDl5V09BWkkzZ0EzOWFWdVJPWDlPd1ZNUDZoUGhVSHpnSE41b3c5eWhfVUdESFlzNGhZdzh1QVJLUlk0aVF3cmZJSHNVV3c5Z3hsTnBSbWV6YmxB?oc=5 |  |
| tax | sejungilbo.com | 국민의힘·개혁신당 수도권 의원 모임 “정부 세법 개정안, 국민 이사 발목 잡아…4대 원칙·8대 수정 요구” - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTE1GWWZObzhTMTA5b2lQbjdNQkFZNTQ1cmlDeVVWbEZHWVk3Y3JjNmk2Nl9MbTFyOG5UcTdNYm9pd3V2TWQ5TklVRVhRTzBhaVZ0b2J4RTl5TGczWVJJcUwxQWEtSFRvcVNCaXBVUg?oc=5 |  |
| tax | jejusori.net | 미래기금 이어 세제개편...제주 세입 낙수효과 혼돈 - 제주의소리 | https://news.google.com/rss/articles/CBMia0FVX3lxTE9sMjYzMlVwSzJRMFhCSjFaZGxIZlp5cDFYVjNrbE9UVmdCQ1BiQlV3eDhzcEdyWTh3S3FqenhiaWNGRWctYTJwb0lmWkcxQU0xd3VQUFFpT2pOZUkycDRPMnlVWXZ2aW5BMmdZ?oc=5 |  |
| tax | contents.premium.naver.com | [2026 세제개편] 지금 안 팔면 세금만 4.5억 더 냅니다. 등록임대 아파트 매도 골든타임 총정리 - 네이버 프리미엄콘텐츠 | https://news.google.com/rss/articles/CBMiigFBVV95cUxQWDlDRG51cXFJa0EzNEE4QzMwY1RIQ0IyanVjZ1V2ZG14Qzd5a2x1Z3lZRnU1b1Y2N3Mtakx0eUFHTVhnODNXNWlJYzVrVml3aFJmUzhiMmJSLTNJRjZCblBkRmZhekwyTjBtM1NOTkplVU01QkZ6NnBucnBZTnNrXzZ4Z3E3TktILUE?oc=5 |  |
| tax | news.ifm.kr | 추미애 지사 '지방세제 개편안' 국회로…지방소비세율 25.3%→40.3% - 경인방송 뉴스 | https://news.google.com/rss/articles/CBMiZEFVX3lxTE0yTlpFX243TktMVXNrRWxyUGF4ZjVRNUMzQ1J6Vm5JTFhYM3BLR04zNjFGWkVMeXp5SG9JTE90WHZnajloQkRXNjB6dl82eC1tWURISjV5d3BjYXM2c1FWNVdON0vSAWhBVV95cUxNNWdtNnZSYW0wN0hDR2QzUFRuNFVVOE1WeFBlTXZnSDNjRVRKa2ZaWW5pNHZkbnNkLXZ1b3B6UXRNc0N6NGJWTWpPYXR6RFFXdTllcUNYVFVPMWlJeVhoZmxRT1FXenhNZg?oc=5 |  |
| tax | bukbuissue.com | 지방소비세율 25.3%→40.3% 인상 등 지방세제 구조개편 입법절차 돌입 - 경기북부이슈 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE5aN1FqVDg1Q0dJeE1XRUlSYjEzV0YxeWhPcVlOZl92VGxnN0lRSzAwZmRaelVUYzdEUXpxZkFhVTFKYVktWlE?oc=5 |  |
| tax | news33.net | 국회예산정책처, 9일 2026년 세법개정안 토론회 개최…세수효과·세부담 쟁점 논의 - 창업일보 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE9idnJUV05GRGV0LXQtZU1sM3lDTUdGeWJnek1HRFE1M2RVV2ktdUZaVWRZSFpoa1hBR0NINmg4ZFVkbTZmYXpic01PSEtIZlNxTVdBVU5oN244SWVTZ2JMVzhqb0Nqb0Zn?oc=5 |  |
| tax | m.ignnews.kr | 고동진 의원, 부동산 세제개편안에 강남구민 의견 반영 촉구 - 강남포스트 | https://news.google.com/rss/articles/CBMiY0FVX3lxTE5xU0FuX2xzZWJrSHU3a3dQampWd0ZkeVpCSG83eGVodnJSbmdlb0dJSFdQcVU3T1VydGEzTllRMWg4Rk1FcDNEYjEyY21BclR0MGoxNWZrbW5WUHZLVzFhcjhjTQ?oc=5 |  |
| tax | ppnews.kr | 세법 개정안 통과, 자동차 출고 시점이 가르는 법인차 비용처리 - 검경일보 | https://news.google.com/rss/articles/CBMiZkFVX3lxTFA4QUs1R2sxWktKQldrSkloNVNOQ1E2RkJadjlRQUdpN3ZjYUwxUWhIdnFMcF9XVWdJX2JSWXlySk53cWNESU9PaFZubG9vaFZPUXdubTRZT1pLZ1RJS2RLNGIxaktPdw?oc=5 |  |
| tax | newsis.com | 수도권 주거혁신포럼 재경부 차관에 이재명정부 세법개정안 입장문 전달 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE8za0JJZW5DemVTbVFVNDFicG5uN3FwUl9mTVlkWkJGNTRkOG14TlZzZ1B5RkQtMzV5Yml6SkY2bGp5bTcxSUxWUDh6SjdPZ0lILVdnRThkWXItalJXeFpkMg?oc=5 |  |
| tax | m.koreapolicenews.com | 강유정 후보자 ˝보좌진 전별금 지급은 유권해석·판례 근거˝…교통법규 위반·체납 의혹도 사과:경찰연합신문 - 경찰연합신문 | https://news.google.com/rss/articles/CBMiXEFVX3lxTE5SbXhKUlJSX0RPaThaQVZlcHFkUTZoTXkzb3dWUHhQbFZDcS1Idk9fXzNSVW9TZ3o3NXIzNW5palF4WjJLQmljOWRKa0tQaFBidDZvS1VDYlJFTHAt0gFsQVVfeXFMUEQ2UmRwV05McmVZYzl2X2wycnFRQ2Y0emxvZVJRdVNzclF0UmZkSkpKaWE0cjdYbktRbVVQN3VMUy11ZUJGUVlEUUZ5ZUFKcmxWM3ZUeTFMVUt3MVZwNklIS3Y2YVNkUHFZY2py?oc=5 |  |
| tax | newsnjoy.or.kr | "법 지키고 싶은데 방법 모르겠다"…개정 세법 앞 해외 선교 현장 고민들 - 뉴스앤조이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9hU3p2LTdMRW9YcTVfbkxPV1BnUlJORUt6V0ZySFFtT1dJUXBZbGFwbkNCVGJIbGNMc2NvX2h1b3VTYzlCcWFMamo5Rk9iNFRGQ2VvSThsS05MSFktV05ma0U1LU5LOVFRSWVMUlp3?oc=5 |  |
| tax | 조세일보 | 여야, 부동산 세제개편 우려…'실거주 기준' 의문 [토론회] - 조세일보 | https://news.google.com/rss/articles/CBMiX0FVX3lxTFB4c0QyWWRWeUh4NXhqWVdaWHlVdG1UTVN2V3FfNFFiUFN4dnIwcWU0RGRLV1JkV3lRRTlNYVNVQWhXd0IxMEM2bWR1NDd2aWhUS2tSYUZaR3gycVJjcEtZ?oc=5 |  |
| tax | newsis.com | 이재명 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE05SE94MldYSFducHBCaXhndkpqV2tHaDM4d09YUXhTZHNRMUNnVWtkMEdxM292am5mekxZNEpBY1puakVydmgwdU5MWE4ybGxxNlFkY3lWTTVhNmZHbFBubg?oc=5 |  |
| tax | christiandaily.co.kr | 샬롬나비, 세법 시행령 개정에 “해외 선교비 과세 우려” - 기독일보 | https://news.google.com/rss/articles/CBMiV0FVX3lxTE5rYk12WWY2QzY2SktqY0s4UDYwTnc4azhpcXBpRDhienBKS1E3Zkprc2VwUklIal9pRGRKcW1CdmRSLU5BTUE2UmdFUjYwYjlHbVo0VWhBWdIBXEFVX3lxTE1QNE5tWFA0cWJLaEdOa19PbzVFNDQ0ejhuTzdXLUdWVTlaSm9YejZtV0hJb0E5ZkdBeEY5TC1QN2ozOE1YRFhWdjJUMUxGMll2WVpLV0cwcWNFSWZi?oc=5 |  |
| tax | newsis.com | 수도권주거혁신포럼, 이재명 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFAyWjFiZlRDZjVhTXV6Zjlmc0tjMGI0N0VnV01MUTZ6ajlEc0hLaE03dVZJclU3ZnBZcVRFRlZTRFg4N0EwVTlBb2M1ZzZXN3YtV0QybWUwd0FROTdaaUFYRw?oc=5 |  |
| tax | newsis.com | 정부 세법개정안에 대한 입장 발표 기자회견 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTE1SOTlESlA0SWdaaTdFY21iaU1EMGQ1d1Q1VTRVVEJDYms2U0dTSGJZZjJpT2RyejZMdS16eEYyTy1BZ3NxSHhBTzhudjJkSkhZVHpiTkpPcUlJbU1MSFpXTA?oc=5 |  |
| tax | ulsanpress.net | 윤영석 대표발의 민생 세법 개정안 5건 국회 통과 - 울산신문 | https://news.google.com/rss/articles/CBMibkFVX3lxTE9Fd2NYaWdRaGg2X0M4OVo0ckNsdUxJbU8wWXBqUWNYNllBbkpqMWJXeUc0VWJ0WUE4ZDVPZzAtQm9mYnZxQ3h6S2s5eGxIRlRpU0s5dUFjSEc5b1BmekNuN2J1WGVZYzdkanA5WW9n0gFyQVVfeXFMTkctalZ0MG9DZ1BIanlmNXBtZnJteV9BbnBXdzlxVmdWNE9PVG9DbG80MTVTZlE3ZkhsRVlKSF9mWEVKWXNvU3MtVzJoUDFPa3RGWm5KZTJJcWpEQlc2VmlZemJnNUZSRnpQbjhVS1RBekNB?oc=5 |  |
| tax | sisaissue.com | 이개호 국회의원, 임업인 조세 부담 완화 위한 세법 개정안 발의 - 시사의창 | https://news.google.com/rss/articles/CBMiVEFVX3lxTE44RFFsYXFzQjdnZF84OFRTZnh1ekFHdHJrVkV5UGludnVqODY1bTJKSk1QLXlUaFJnVnFldW9ncWlsQllLdGdqdG1heG9ycTZWYThrMA?oc=5 |  |
| tax | news1.kr | 與 의원에게 정부 세법개정안 수정요구서 전달하는 수도권 주거혁신포럼 - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTE8yMmtWY0ljQ1VvalBiZ3dkbzMyZVRnSE05QnlVZ0hab1dvZXBVNHRSOW9iVUtYWWwwMjFFZTBTTXFSSUpqaDV6SVN1QQ?oc=5 |  |
| tax | ignnews.co.kr | 고동진 국회의원, 세제개편안 보완 촉구 - 강남내일신문 | https://news.google.com/rss/articles/CBMia0FVX3lxTE54XzItSHlHS3phcWJ5cDVhaGxZNWVBdVhVNzRyRHRnYTZXZEtTMkFTeXUtV1lraC16bUJqaURfMUhycjhNM3daWjNNUkVpd3dUV0VweUZTeWZieUxyMXlqNkQtMUtlWnVCX0p3?oc=5 |  |
| tax | sisajournal.com | 등록임대 내년까지 팔아야 중과 피한다…상생임대 특례 종료 - 시사저널 | https://news.google.com/rss/articles/CBMib0FVX3lxTE5xbG0tS1lZTEVaVWpVdTlTSWpKRlBpdlZMTGwtbGpXRWMyUWkyYU5PU3BneEg3QWxhRmlMaGdFRzJZaDZrbHJLQmtObHdqdk42WU95NkFCVHhLSjNzVTNIZHNlZXB2eXNaR3JpVWhMRdIBc0FVX3lxTE1uSXJUSXhxckp1ZkJwT1FUaGJ5bkE1UHd6NzZQMGQxd0ozSHRuYmVJRDdLWE05MHZXamxEWEpWZmxDVERBMTFTeTJwTVJ4cWVCUlJWSHJhQ2xFYk52Zml1QnhSbExPMFBOQVhrbXoxUnZPTDg?oc=5 |  |
| tax | nongaek.com | [논평] 내년도 예산안·세법개정안, 공평과세 외면하고 복지지출 미흡 - 논객닷컴 | https://news.google.com/rss/articles/CBMiZ0FVX3lxTE80b05USlEyX1ZjUzIxS2RCRWxVVV95UkRWMFpkRmhlOTNyY3FfTEMtZ3pxZXcybUJmTDM1UDRxT1UyX20xUUlPZVdzRWFIUVpTR2NyVHhxdW5ndERhdnFSOFlVR1dUalHSAWtBVV95cUxQRHg2TS1nUk1sMV9QYUFfSUNTbGZXUHIwc1ladllUSW45THhURmN0RC1qZFpZVjBmZGNrc202bVZUTXdHQTA4U0FHWmVQYWdkVTdUSExwc0xvN3Zmb0tqamJZSGZhakxOSGtIVQ?oc=5 |  |
| tax | 매일경제 | 2026년 세법개정안 토론회 - 매일경제 | https://news.google.com/rss/articles/CBMiRkFVX3lxTE5GRjhGNk5UVWxaUTVnVFVlN0RUZTc1NmtwN2dnTF9qZm1wTExqbXFmWkc2cndORUs4S0hzLS0tWlRId0xGLWc?oc=5 |  |
| tax | news1.kr | 수도권 주거혁신포럼, 세법개정안 관련 기자회견 - 뉴스1 | https://news.google.com/rss/articles/CBMiS0FVX3lxTE1XUUJraHhFODhSZXJ3ZkxnTGVoc3hKODhJamRKVmo1N2dSUWVjaHhfOFBSZHdzdDIzMmVZaFVvUTVROHNRSjk5c2tIMA?oc=5 |  |
| tax | homedubu.com | 2026 세제개편안 재경위 통과…월세·청약통장·종부세 달라지는 8가지 - 홈두부 | https://news.google.com/rss/articles/CBMiQEFVX3lxTE9fTlZxY1FLSEM0VWFlMHlDMWhVRUdrZzBOLWt3UW5JdUJlV2prQTVYeTNzOUMyWFNZdTlJSmR5SWc?oc=5 |  |
| tax | newsnjoy.or.kr | "정상적 선교는 증여세 걱정 없다…현지인 자산 이전은 해법 없어" - 뉴스앤조이 | https://news.google.com/rss/articles/CBMibkFVX3lxTE5OSGRxOEQxQUREZWJXNVN5UElNb0pXalJjVldtQWZNQ0xMMWhmWTIxQXllaFVPcmgzYXV1VjBzTXJ3aFo0Yi16ck9jams3emVVX1RMRVZUYmctYkI2LXhqYVRKbkZ0bGhEMGl2UmhR?oc=5 |  |
| tax | newspim.com | 野 수도권 의원들 "주거 자유 제한하는 李정부 부동산 세제 개편 수용 불가" - 뉴스핌 | https://news.google.com/rss/articles/CBMiXEFVX3lxTFA3STdKZWkyUHFCU2ktcDMtX1JuVWdjSjhsbFNNZ2RWbDZKNVBsR1owWC1TSUgyRWxneFlLa0JuMEQzOE5LcW5QZDNzS1BuQ1M3Q29FQnpPeWlDdTJL?oc=5 |  |
| tax | sejungilbo.com | [절세가인] 자사주 소각 의무화, 2027년 세법 개정에 대비해야 - 세정일보 | https://news.google.com/rss/articles/CBMibEFVX3lxTFBHVHlrTHZnWlRLS045VkpRMzI5eWNuQkVmV0xYcl82LVIxaF9IWGNuWEVyN0FsdDgzTGVNWGl1QXlzZVR4SkZUU3lNbldidW1OUTZibWhrOWtHSzU1RFZ2VGp3NzF1ckxoOFJKbg?oc=5 |  |
| tax | onseoul.net | 고동진 의원, 이재명 정부의 부동산 세제개편안 관련 강남구민 의견 국회에 전달 - 서울자치신문 | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1BWW9URzFQSURrQ3RaRGVXWE1XeUM3LXhqTXZVNDB3WHRkaUxNMURkNnNHczh5ei1yU0VNU2FHYjNwQWRjN2pEQnV1Q3dDWll4Vjh4czlhLU1ZZndIdXpfQTNaTkU1ZXdH?oc=5 |  |
| tax | suwon.com | 추미애 지사 제안한 지방세제 구조 개편안 국회 입법 절차 돌입 - 수원신문 | https://news.google.com/rss/articles/CBMiZkFVX3lxTE0wNzAwdTRPSEJuYmlseURxMU1ZcTdCNHBWNURCTmF6NHJwVlhHNnBaT0RTMlREZkNRZ0V1VHh0XzFDa1BrMDRtanRnbU42TmI5QWpqRnBDNzFyNXR1dUtEUjRfSFNCdw?oc=5 |  |
| tax | newsis.com | 조 의장, 미래대응기금법 등 예산부수법안 49건 지정 - 뉴시스 | https://news.google.com/rss/articles/CBMiYEFVX3lxTFBJbEhPcURCbV8zcFVpNEs0TFp1Um5CYmpzcEpuU19NNEVtSDdqRC03TmNpMUp5TFI2ZWFEeXN6bmNqYUpoVkhUMF9UNmt2UW1WUkNfRzh6ZEE3ZEZCeC1nb9IBeEFVX3lxTE96aENPcU1CY29DODd3WWYxWFhFNlZyNFdTU2lnSlI5Z0xOelFfMEM3VlBocmZNUFFEUy00eDFmRnVkSVhWcUZUSnNPTV9kUkpYSWRzQkpyZ1NRQWcyM1A2WXlaTlN4NUZ3Wm43ZllmNnVvY1BjYVRTNw?oc=5 |  |
| tax | yna.co.kr | "국세청 세법 개정 건의에 재경부 80% 퇴짜…재탕 174건"(종합) - 연합뉴스 | https://news.google.com/rss/articles/CBMiW0FVX3lxTFB6UUFHY0dqdE41eEpQMml4TE1fRDI3aVcwMG5IMTlmZGxyWTJrQUdPVURyLWFkRHo2WXQzUjFaZzZYYnFLS0I4UHZRS1VwVDQyeXUxUmRlYk1sQzDSAWBBVV95cUxOeDlrTWJMLVFFUHdRdGFKSnZYenV2UWl2UnZxTUtyamE4YUNfSjVfSzNHY2U4eEQ1X096RGc2aE9BN3dMUGlnaE56N1I2c2c0bkZkVTR0a1lJR1pUQWxUSGk?oc=5 |  |
| tax | hani.co.kr | 조정식 의장, 미래대응기금법 등 세입예산안 부수법안 49건 지정 - 한겨레 | https://news.google.com/rss/articles/CBMidEFVX3lxTE1GaDNiYVFWVnZRNnc4bnRlQ3EtZDVob1pia0JGc184V1k0c3RRLXRsWE9fSURGT09vX3FBNEI5Mjc0UkVDc2oxdmUwOHVwdFdGdE5wdmpFQjFrdnpWZHhjUTFZUFNWU3k3VzlONmJ3dHVyRnNs?oc=5 |  |
| tax | dosyahaber.com | 부동산 세법 개정안, 향후 5년간 종부세 5.2조원 더 걷힌다 - Dosya Haber | https://news.google.com/rss/articles/CBMiaEFVX3lxTE1JWFZjajRDRzVTU0pwaDZ0WmtpMExneGJLUnJTb3IyejZ1bWRRUG5OR3hFNzRtMm92UndWSk9hMVNJa1ZQLWxfcmFGYW9ESnhicTZlM29LbFdibnhFbXNjSGk3NmlJUVZ6?oc=5 |  |
| tax | 한국세정신문 | '국세청 세무플랫폼 행정지도' 국세기본법 등 11개 세법 공포 | https://www.taxtimes.co.kr/news/article.html?no=278367 |  |
| tax | sejungilbo.com | 세법 고치는 속도 10년 새 1년 단축…"납세자 패소 땐 더 민감" | https://www.sejungilbo.com/news/articleView.html?idxno=61657 |  |
| tax | sisajournal.com | [시론] 얇아지는 국민 지갑…세제 개편이 시급하다 | https://www.sisajournal.com/news/articleView.html?idxno=397855 |  |
| tax | biz.heraldcorp.com | 세법 개정에 세수 11.7조 늘어…종부세만 12.6조 | https://biz.heraldcorp.com/article/10975801?ref=naver |  |
| tax | thevaluenews.co.kr | 국회예산정책처 "개정세법으로 5년간 세수 11조7427억원 증가" | http://www.thevaluenews.co.kr/news/view.php?idx=204587 |  |
| tax | ftoday.co.kr | 국회예산정책처, 개정세법 세수효과 재추계…5년간 세수 11.7조 증가 | http://www.ftoday.co.kr/news/articleView.html?idxno=372393 |  |
| tax | hansbiz.co.kr | 국회 세법개정으로 5년간 세수 11.7조원 증가…정부안보다 2.8조 축소 | http://www.hansbiz.co.kr/news/articleView.html?idxno=895955 |  |
| tax | ksilbo.co.kr | 여당 주도 '지방세제 개편안' 행안위 의결 | https://www.ksilbo.co.kr/news/articleView.html?idxno=1075825 |  |
| tax | ccdailynews.com | [경제야 놀자!] 국회 통과한 2027년 세법Ⅰ | https://www.ccdailynews.com/news/articleView.html?idxno=2457770 |  |
| tax | munhwa.com | “세제개편 시행되면 5년간 종부세 세부담 2배로…5조→10조” | https://www.munhwa.com/article/11639975?ref=naver |  |
| tax | newsis.com | "세제개편으로 종부세 세부담 5년간 2배…5조→10조" | https://www.newsis.com/view/NISX20261220_0003916283 |  |
| tax | bigtanews.co.kr | [세무, 아! 그렇군] 육아휴직자, 세법상 '상시근로자'일까 | https://www.bigtanews.co.kr/article/view/big202612170004 |  |

