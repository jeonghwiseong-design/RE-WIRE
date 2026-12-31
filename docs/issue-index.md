# Circuit MRI 개발 순서

[기능명세서](functional-spec.md) · [기획 결정](planning-review.md) · [마일스톤](https://github.com/jeonghwiseong-design/RE-WIRE/milestones)

기획 번호(CM) 순으로 정리했습니다. GitHub 번호를 누르면 해당 작업의 요구사항과 검수 항목이 열립니다. 선행 열에서 먼저 완료할 작업을 확인하세요.

P0 필수 32건 · P1 확장 22건 · P2 후속 4건

| GitHub | 개발 작업 | 우선순위 | 마일스톤 | 선행 |
|---|---|---|---|---|
| [#1](https://github.com/jeonghwiseong-design/RE-WIRE/issues/1) | [CM-001] 제출 일정과 개발·검수 역할 합의 | P0 | M0 준비 · 12/29~1/3 | 없음 |
| [#2](https://github.com/jeonghwiseong-design/RE-WIRE/issues/2) | [CM-002] 같은 2 ms를 낸 두 풀이의 기준표 고정 | P0 | M0 준비 · 12/29~1/3 | [#1](https://github.com/jeonghwiseong-design/RE-WIRE/issues/1) |
| [#3](https://github.com/jeonghwiseong-design/RE-WIRE/issues/3) | [CM-003] Claude와 로컬 계산 모듈의 경계 설정 | P0 | M0 준비 · 12/29~1/3 | [#1](https://github.com/jeonghwiseong-design/RE-WIRE/issues/1) |
| [#4](https://github.com/jeonghwiseong-design/RE-WIRE/issues/4) | [CM-004] 문항 버전과 관찰 이력을 SQLite에 연결 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#3](https://github.com/jeonghwiseong-design/RE-WIRE/issues/3) |
| [#7](https://github.com/jeonghwiseong-design/RE-WIRE/issues/7) | [CM-005] 유료 요청의 상한과 장애 복구 구현 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#4](https://github.com/jeonghwiseong-design/RE-WIRE/issues/4) |
| [#8](https://github.com/jeonghwiseong-design/RE-WIRE/issues/8) | [CM-006] Streamlit 진단 화면과 단계별 작업 영역 구성 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#4](https://github.com/jeonghwiseong-design/RE-WIRE/issues/4) |
| [#12](https://github.com/jeonghwiseong-design/RE-WIRE/issues/12) | [CM-007] 사진·텍스트 통합 입력과 예제 시작 제공 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#2](https://github.com/jeonghwiseong-design/RE-WIRE/issues/2), [#8](https://github.com/jeonghwiseong-design/RE-WIRE/issues/8) |
| [#17](https://github.com/jeonghwiseong-design/RE-WIRE/issues/17) | [CM-008] 이미지 가림·전송 확인·원본 삭제 구현 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#12](https://github.com/jeonghwiseong-design/RE-WIRE/issues/12) |
| [#16](https://github.com/jeonghwiseong-design/RE-WIRE/issues/16) | [CM-009] 네 가지 시작 상태와 자기평가 수집 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#12](https://github.com/jeonghwiseong-design/RE-WIRE/issues/12) |
| [#18](https://github.com/jeonghwiseong-design/RE-WIRE/issues/18) | [CM-010] 혼합 필기 한 장에서 원본·변환·풀이 분리 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#7](https://github.com/jeonghwiseong-design/RE-WIRE/issues/7), [#17](https://github.com/jeonghwiseong-design/RE-WIRE/issues/17) |
| [#19](https://github.com/jeonghwiseong-design/RE-WIRE/issues/19) | [CM-011] 원본과 디지털 회로도를 대조하고 수정 허용 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#18](https://github.com/jeonghwiseong-design/RE-WIRE/issues/18) |
| [#20](https://github.com/jeonghwiseong-design/RE-WIRE/issues/20) | [CM-012] 단위·초기조건·지원 범위에 따라 검산 분기 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#19](https://github.com/jeonghwiseong-design/RE-WIRE/issues/19) |
| [#5](https://github.com/jeonghwiseong-design/RE-WIRE/issues/5) | [CM-013] 13개 장과 91개 절의 개념 관계 인덱스 구축 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#2](https://github.com/jeonghwiseong-design/RE-WIRE/issues/2) |
| [#9](https://github.com/jeonghwiseong-design/RE-WIRE/issues/9) | [CM-014] 오개념 카드와 교재 근거를 연결 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#5](https://github.com/jeonghwiseong-design/RE-WIRE/issues/5) |
| [#11](https://github.com/jeonghwiseong-design/RE-WIRE/issues/11) | [CM-015] 진단 질문과 응답 확률표 검수 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#9](https://github.com/jeonghwiseong-design/RE-WIRE/issues/9) |
| [#6](https://github.com/jeonghwiseong-design/RE-WIRE/issues/6) | [CM-016] RC 기준 계산기와 수치 동등성 판정 구현 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#2](https://github.com/jeonghwiseong-design/RE-WIRE/issues/2), [#3](https://github.com/jeonghwiseong-design/RE-WIRE/issues/3) |
| [#10](https://github.com/jeonghwiseong-design/RE-WIRE/issues/10) | [CM-017] 분압형 RC의 ngspice 검산과 불일치 처리 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#6](https://github.com/jeonghwiseong-design/RE-WIRE/issues/6) |
| [#21](https://github.com/jeonghwiseong-design/RE-WIRE/issues/21) | [CM-018] 첫 배포에서 혼합 사진부터 검산까지 인수 | P0 | M1 첫 배포와 RC 검산 · 1/4~10 | [#16](https://github.com/jeonghwiseong-design/RE-WIRE/issues/16), [#20](https://github.com/jeonghwiseong-design/RE-WIRE/issues/20), [#11](https://github.com/jeonghwiseong-design/RE-WIRE/issues/11), [#10](https://github.com/jeonghwiseong-design/RE-WIRE/issues/10) |
| [#22](https://github.com/jeonghwiseong-design/RE-WIRE/issues/22) | [CM-019] 풀이 의존관계에서 최초 오류와 파생 오류 분리 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#16](https://github.com/jeonghwiseong-design/RE-WIRE/issues/16), [#20](https://github.com/jeonghwiseong-design/RE-WIRE/issues/20), [#9](https://github.com/jeonghwiseong-design/RE-WIRE/issues/9), [#10](https://github.com/jeonghwiseong-design/RE-WIRE/issues/10) |
| [#23](https://github.com/jeonghwiseong-design/RE-WIRE/issues/23) | [CM-020] 다른 단원의 공통 선수 개념과 경쟁 가설 추출 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#22](https://github.com/jeonghwiseong-design/RE-WIRE/issues/22) |
| [#25](https://github.com/jeonghwiseong-design/RE-WIRE/issues/25) | [CM-021] 서술 응답 분류와 베이즈 갱신 구현 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#11](https://github.com/jeonghwiseong-design/RE-WIRE/issues/11), [#23](https://github.com/jeonghwiseong-design/RE-WIRE/issues/23) |
| [#26](https://github.com/jeonghwiseong-design/RE-WIRE/issues/26) | [CM-022] 정보이득 최대 질문 또는 진단 실험 선정 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#25](https://github.com/jeonghwiseong-design/RE-WIRE/issues/25) |
| [#27](https://github.com/jeonghwiseong-design/RE-WIRE/issues/27) | [CM-023] 3회 기본 진단과 추가 2회 동의·종료 분기 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#26](https://github.com/jeonghwiseong-design/RE-WIRE/issues/26) |
| [#24](https://github.com/jeonghwiseong-design/RE-WIRE/issues/24) | [CM-024] 오개념과 기준 이론의 예측이 갈리는 반례 생성 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#9](https://github.com/jeonghwiseong-design/RE-WIRE/issues/9), [#10](https://github.com/jeonghwiseong-design/RE-WIRE/issues/10), [#23](https://github.com/jeonghwiseong-design/RE-WIRE/issues/23) |
| [#28](https://github.com/jeonghwiseong-design/RE-WIRE/issues/28) | [CM-025] 학생의 예측을 먼저 받고 검증 파형과 비교 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#27](https://github.com/jeonghwiseong-design/RE-WIRE/issues/27), [#24](https://github.com/jeonghwiseong-design/RE-WIRE/issues/24) |
| [#29](https://github.com/jeonghwiseong-design/RE-WIRE/issues/29) | [CM-026] 학생의 기호로 원리 설명과 식 수정 연결 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#28](https://github.com/jeonghwiseong-design/RE-WIRE/issues/28) |
| [#30](https://github.com/jeonghwiseong-design/RE-WIRE/issues/30) | [CM-027] 미노출 변형 문제로 수치와 근거 분리 평가 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#29](https://github.com/jeonghwiseong-design/RE-WIRE/issues/29) |
| [#31](https://github.com/jeonghwiseong-design/RE-WIRE/issues/31) | [CM-028] 재진단 횟수 제한과 검증 근거 요약 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#30](https://github.com/jeonghwiseong-design/RE-WIRE/issues/30) |
| [#32](https://github.com/jeonghwiseong-design/RE-WIRE/issues/32) | [CM-029] 부분 지도에 근거 기반 4단계 상태 표시 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#31](https://github.com/jeonghwiseong-design/RE-WIRE/issues/31) |
| [#33](https://github.com/jeonghwiseong-design/RE-WIRE/issues/33) | [CM-030] 13개 장 대표 경로를 통합 검수 | P0 | M2 진단·교정·기록 연결 · 1/11~17 | [#21](https://github.com/jeonghwiseong-design/RE-WIRE/issues/21), [#32](https://github.com/jeonghwiseong-design/RE-WIRE/issues/32) |
| [#34](https://github.com/jeonghwiseong-design/RE-WIRE/issues/34) | [CM-031] 두 팀원 교차 검증과 회귀 결과 집계 | P0 | M3 자체 검증 · 1/18~24 | [#33](https://github.com/jeonghwiseong-design/RE-WIRE/issues/33) |
| [#40](https://github.com/jeonghwiseong-design/RE-WIRE/issues/40) | [CM-032] 최종 배포 고정과 제출 링크 점검 | P0 | M4 제출 및 유지 · 1/25~2/5 | [#34](https://github.com/jeonghwiseong-design/RE-WIRE/issues/34) |
| [#36](https://github.com/jeonghwiseong-design/RE-WIRE/issues/36) | [CM-033] 신호와 시스템 보충 설명을 선택 제공 | P1 | 옵션 · 핵심 기능 통과 후 | [#29](https://github.com/jeonghwiseong-design/RE-WIRE/issues/29) |
| [#35](https://github.com/jeonghwiseong-design/RE-WIRE/issues/35) | [CM-034] 소자값 조절과 최신 계산 결과만 반영 | P1 | 옵션 · 핵심 기능 통과 후 | [#28](https://github.com/jeonghwiseong-design/RE-WIRE/issues/28) |
| [#37](https://github.com/jeonghwiseong-design/RE-WIRE/issues/37) | [CM-035] 전체 지도와 현재 문제 지도 전환 및 근거 열람 | P1 | 옵션 · 핵심 기능 통과 후 | [#32](https://github.com/jeonghwiseong-design/RE-WIRE/issues/32) |
| [#39](https://github.com/jeonghwiseong-design/RE-WIRE/issues/39) | [CM-036] Blind Spot 후보와 교정 이력 조회 | P1 | 옵션 · 핵심 기능 통과 후 | [#32](https://github.com/jeonghwiseong-design/RE-WIRE/issues/32) |
| [#41](https://github.com/jeonghwiseong-design/RE-WIRE/issues/41) | [CM-037] 선수 경로와 첫 복습 이유 추천 | P1 | 옵션 · 핵심 기능 통과 후 | [#32](https://github.com/jeonghwiseong-design/RE-WIRE/issues/32) |
| [#15](https://github.com/jeonghwiseong-design/RE-WIRE/issues/15) | [CM-038] 신규 오개념 후보 검토 대기열 구현 | P1 | 옵션 · 핵심 기능 통과 후 | [#9](https://github.com/jeonghwiseong-design/RE-WIRE/issues/9) |
| [#42](https://github.com/jeonghwiseong-design/RE-WIRE/issues/42) | [CM-039] 교재 키워드·의미·그래프 검색 결합 | P1 | 옵션 · 핵심 기능 통과 후 | [#29](https://github.com/jeonghwiseong-design/RE-WIRE/issues/29) |
| [#14](https://github.com/jeonghwiseong-design/RE-WIRE/issues/14) | [CM-040] 검산 지원 목록을 다른 선형 회로로 확장 | P1 | 옵션 · 핵심 기능 통과 후 | [#10](https://github.com/jeonghwiseong-design/RE-WIRE/issues/10) |
| [#43](https://github.com/jeonghwiseong-design/RE-WIRE/issues/43) | [CM-041] 파형 확대·커서·측정점 선택 구현 | P1 | 옵션 · 핵심 기능 통과 후 | [#35](https://github.com/jeonghwiseong-design/RE-WIRE/issues/35) |
| [#44](https://github.com/jeonghwiseong-design/RE-WIRE/issues/44) | [CM-042] 여러 장의 풀이 순서와 대상 소문항 확인 | P1 | 옵션 · 핵심 기능 통과 후 | [#19](https://github.com/jeonghwiseong-design/RE-WIRE/issues/19) |
| [#45](https://github.com/jeonghwiseong-design/RE-WIRE/issues/45) | [CM-043] 인식 중 자기평가와 실제 모듈 상태 병행 | P1 | 옵션 · 핵심 기능 통과 후 | [#16](https://github.com/jeonghwiseong-design/RE-WIRE/issues/16), [#18](https://github.com/jeonghwiseong-design/RE-WIRE/issues/18) |
| [#46](https://github.com/jeonghwiseong-design/RE-WIRE/issues/46) | [CM-044] 단계별 대화 접기와 중간 질문 후 복귀 | P1 | 옵션 · 핵심 기능 통과 후 | [#30](https://github.com/jeonghwiseong-design/RE-WIRE/issues/30) |
| [#47](https://github.com/jeonghwiseong-design/RE-WIRE/issues/47) | [CM-045] 수식·이미지 영역·소자 강조 연결 | P1 | 옵션 · 핵심 기능 통과 후 | [#19](https://github.com/jeonghwiseong-design/RE-WIRE/issues/19), [#22](https://github.com/jeonghwiseong-design/RE-WIRE/issues/22) |
| [#48](https://github.com/jeonghwiseong-design/RE-WIRE/issues/48) | [CM-046] 태블릿·모바일 레이아웃과 수식 미리보기 | P1 | 옵션 · 핵심 기능 통과 후 | [#16](https://github.com/jeonghwiseong-design/RE-WIRE/issues/16), [#19](https://github.com/jeonghwiseong-design/RE-WIRE/issues/19) |
| [#49](https://github.com/jeonghwiseong-design/RE-WIRE/issues/49) | [CM-047] 교정·반복·최근성에 따른 개인 이력 가중치 적용 | P1 | 옵션 · 핵심 기능 통과 후 | [#32](https://github.com/jeonghwiseong-design/RE-WIRE/issues/32) |
| [#50](https://github.com/jeonghwiseong-design/RE-WIRE/issues/50) | [CM-048] 진단 종료 후 확률 변화와 근거 요약 열기 | P1 | 옵션 · 핵심 기능 통과 후 | [#31](https://github.com/jeonghwiseong-design/RE-WIRE/issues/31) |
| [#51](https://github.com/jeonghwiseong-design/RE-WIRE/issues/51) | [CM-049] 복수 원인 교정 순서와 재발 전략 선택 | P1 | 옵션 · 핵심 기능 통과 후 | [#31](https://github.com/jeonghwiseong-design/RE-WIRE/issues/31) |
| [#52](https://github.com/jeonghwiseong-design/RE-WIRE/issues/52) | [CM-050] 전이 문항 난이도 조절 | P1 | 옵션 · 핵심 기능 통과 후 | [#30](https://github.com/jeonghwiseong-design/RE-WIRE/issues/30) |
| [#53](https://github.com/jeonghwiseong-design/RE-WIRE/issues/53) | [CM-051] 게스트와 계정 기록 분리 및 삭제·내보내기 | P1 | 옵션 · 핵심 기능 통과 후 | [#32](https://github.com/jeonghwiseong-design/RE-WIRE/issues/32) |
| [#56](https://github.com/jeonghwiseong-design/RE-WIRE/issues/56) | [CM-052] 오류별 이력 검색과 동일·변형 재도전 | P1 | 옵션 · 핵심 기능 통과 후 | [#53](https://github.com/jeonghwiseong-design/RE-WIRE/issues/53) |
| [#57](https://github.com/jeonghwiseong-design/RE-WIRE/issues/57) | [CM-053] 첫 화면 분기와 접이식 탐색 메뉴 연결 | P1 | 옵션 · 핵심 기능 통과 후 | [#53](https://github.com/jeonghwiseong-design/RE-WIRE/issues/53) |
| [#54](https://github.com/jeonghwiseong-design/RE-WIRE/issues/54) | [CM-054] 이의 제기 재검증과 판정 정정 구현 | P1 | 옵션 · 핵심 기능 통과 후 | [#32](https://github.com/jeonghwiseong-design/RE-WIRE/issues/32) |
| [#58](https://github.com/jeonghwiseong-design/RE-WIRE/issues/58) | [CM-055] 1·3·7일 복습과 시험 범위 필터 연결 | P2 | 후속 · 일정 미정 | [#41](https://github.com/jeonghwiseong-design/RE-WIRE/issues/41), [#53](https://github.com/jeonghwiseong-design/RE-WIRE/issues/53) |
| [#55](https://github.com/jeonghwiseong-design/RE-WIRE/issues/55) | [CM-056] 이미지 확대·영역 질문·직접 표시 확장 | P2 | 후속 · 일정 미정 | [#47](https://github.com/jeonghwiseong-design/RE-WIRE/issues/47) |
| [#13](https://github.com/jeonghwiseong-design/RE-WIRE/issues/13) | [CM-057] 수동 다크모드의 회로·수식 대비 검수 | P2 | 후속 · 일정 미정 | [#8](https://github.com/jeonghwiseong-design/RE-WIRE/issues/8) |
| [#59](https://github.com/jeonghwiseong-design/RE-WIRE/issues/59) | [CM-058] 권한 분리된 검증 대시보드와 버전별 실패 추적 | P2 | 후속 · 일정 미정 | [#34](https://github.com/jeonghwiseong-design/RE-WIRE/issues/34), [#53](https://github.com/jeonghwiseong-design/RE-WIRE/issues/53) |
