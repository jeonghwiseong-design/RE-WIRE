# Circuit MRI 화면별 작업 안내

[홈](../README.md) · [학습 과정](../docs/student-flow.md) · [개발 작업](issue-index.md) · [기능명세](../docs/functional-spec.md) · [기획 결정](planning-review.md)

**필수 32건**은 바로 보입니다. 확장 22건과 후속 4건은 해당 화면 아래에서 펼칠 수 있습니다.

| 찾는 기능 | 바로 가기 |
|---|---|
| 문제를 가져올 때 | [첫 화면](#01-처음-앱을-열면) · [사진과 필기](#02-필기한-사진을-올리면) · [풀이 상태](#03-풀이-상태를-알려주면) |
| 원인을 찾을 때 | [회로 검산](#04-회로와-계산을-확인하면) · [진단 질문](#05-왜-틀렸는지-좁혀-가면) |
| 이해했는지 확인할 때 | [반례 실험](#06-회로를-바꿔-실험하면) · [재평가](#07-원리를-이해하고-다시-풀면) · [개념 지도와 복습](#08-학습을-마치고-돌아오면) |
| 개발하고 점검할 때 | [팀 검수](#09-팀에서-준비하고-검수할-일) · [선행 작업 표](#개발-순서와-선행-작업) · [검증 결과](../docs/functional-spec.md#개발-전에-확인한-범위) |

<details>
<summary><b>역할별 시작점과 첫 통합 점검</b></summary>

먼저 [역할과 일정 #1](https://github.com/jeonghwiseong-design/RE-WIRE/issues/1)을 함께 확인하세요. **103개**는 기획에서 정한 세부 동작의 수이고, **58개**는 이를 묶은 GitHub 작업 수입니다.

| 하려는 일 | 먼저 열어볼 곳 |
|---|---|
| **기획** · 어떤 답을 근거로 판단할지 정하기 | [두 풀이 비교 #2](https://github.com/jeonghwiseong-design/RE-WIRE/issues/2) → [장별 판단표](../docs/functional-spec.md#장별-오류-판단표) |
| **개발** · 사진 인식과 계산 연결하기 | [역할 분리 #3](https://github.com/jeonghwiseong-design/RE-WIRE/issues/3) → [기록 #4](https://github.com/jeonghwiseong-design/RE-WIRE/issues/4) 또는 [RC 계산기 #6](https://github.com/jeonghwiseong-design/RE-WIRE/issues/6) |
| **공동 검수** · 사진 한 장으로 처음부터 확인하기 | [첫 배포 점검 #21](https://github.com/jeonghwiseong-design/RE-WIRE/issues/21) → [검수 시나리오 9개](../docs/functional-spec.md#85-인수-시나리오와-자체-검증) |

[58개 작업과 선행 관계](issue-index.md#개발-순서와-선행-작업)　·　[기능명세서](../docs/functional-spec.md)　·　[103개 기획 결정](planning-review.md)　·　[전체 이슈](https://github.com/jeonghwiseong-design/RE-WIRE/issues)


**첫 통합 점검**　[#6](https://github.com/jeonghwiseong-design/RE-WIRE/issues/6) RC 검산 후 [#14](https://github.com/jeonghwiseong-design/RE-WIRE/issues/14)의 [종속전원 RLC 사례](../docs/advanced.md)를 [#21](https://github.com/jeonghwiseong-design/RE-WIRE/issues/21)에서 함께 확인합니다. 나머지 회로 확장은 별도입니다.

</details>

## 01 처음 앱을 열면

> “어제 풀던 문제부터 이어서 할 수 있나요?”

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#8](https://github.com/jeonghwiseong-design/RE-WIRE/issues/8) | 왼쪽에 질문 하나, 오른쪽에 지금 필요한 회로나 파형이 보이나요? | 필수 |

<details>
<summary><b>확장·후속 3건 보기</b></summary>

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#57](https://github.com/jeonghwiseong-design/RE-WIRE/issues/57) | 처음 온 학생에게는 예제가, 풀이가 남은 학생에게는 이어하기가 보이나요? | 확장 |
| [#48](https://github.com/jeonghwiseong-design/RE-WIRE/issues/48) | 태블릿을 세로로 돌려도 수식과 제출 버튼이 잘 보이나요? | 확장 |
| [#13](https://github.com/jeonghwiseong-design/RE-WIRE/issues/13) | 어두운 화면에서도 전압 극성과 회로선이 분명한가요? | 후속 |

</details>

[↑ 화면 목록](#circuit-mri-화면별-작업-안내)

## 02 필기한 사진을 올리면

> “문제 위에 노드랑 전류 방향을 그렸는데 지우고 올려야 하나요?” 그대로 올리면 됩니다.

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#12](https://github.com/jeonghwiseong-design/RE-WIRE/issues/12) | 사진을 붙여 넣거나 글로 질문하거나 예제로 시작할 수 있나요? | 필수 |
| [#17](https://github.com/jeonghwiseong-design/RE-WIRE/issues/17) | 이름을 가리고 전송할 부분을 확인할 수 있나요? 확인 후 원본을 지우나요? | 필수 |
| [#18](https://github.com/jeonghwiseong-design/RE-WIRE/issues/18) | 손으로 그린 전류 화살표를 실제 전류원으로 잘못 읽지 않나요? | 필수 |
| [#19](https://github.com/jeonghwiseong-design/RE-WIRE/issues/19) | 1 kΩ을 7 kΩ으로 읽었다면 그 값만 고치고 다시 계산할 수 있나요? | 필수 |

<details>
<summary><b>확장·후속 3건 보기</b></summary>

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#44](https://github.com/jeonghwiseong-design/RE-WIRE/issues/44) | 풀이 사진이 여러 장이면 순서를 정하고 원하는 소문항을 고를 수 있나요? | 확장 |
| [#47](https://github.com/jeonghwiseong-design/RE-WIRE/issues/47) | 수식을 누르면 대응하는 소자와 사진 속 위치를 찾을 수 있나요? | 확장 |
| [#55](https://github.com/jeonghwiseong-design/RE-WIRE/issues/55) | 사진을 확대해 특정 지점만 표시하고 질문할 수 있나요? | 후속 |

</details>

[↑ 화면 목록](#circuit-mri-화면별-작업-안내)

## 03 풀이 상태를 알려주면

> “한 줄도 못 썼어요.” 이때는 답을 요구하지 않고 구할 물리량부터 묻습니다.

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#16](https://github.com/jeonghwiseong-design/RE-WIRE/issues/16) | 오답·중단·시작 불가·정답 불안에 따라 다르게 시작하나요? 정답 확신 5단계와 원리 설명 4단계를 구분하나요? | 필수 |

<details>
<summary><b>확장·후속 2건 보기</b></summary>

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#45](https://github.com/jeonghwiseong-design/RE-WIRE/issues/45) | 사진을 읽는 동안 자기평가를 할 수 있고 답이 먼저 노출되지 않나요? | 확장 |
| [#46](https://github.com/jeonghwiseong-design/RE-WIRE/issues/46) | 중간에 다른 질문을 해도 원래 풀던 단계로 돌아오나요? | 확장 |

</details>

[↑ 화면 목록](#circuit-mri-화면별-작업-안내)

## 04 회로와 계산을 확인하면

> “계산기가 잘못 읽은 것도 제 실수로 남나요?” 검산이 맞지 않으면 판정을 멈춥니다.

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#20](https://github.com/jeonghwiseong-design/RE-WIRE/issues/20) | 단위나 초기 전압이 빠졌을 때 꼭 필요한 정보만 다시 묻나요? | 필수 |
| [#6](https://github.com/jeonghwiseong-design/RE-WIRE/issues/6) | 0.0005 s와 0.5 ms를 같은 답으로 인정하나요? | 필수 |
| [#10](https://github.com/jeonghwiseong-design/RE-WIRE/issues/10) | 이론값과 시뮬레이션이 다르면 학생의 오답 처리를 중단하나요? | 필수 |
| [#22](https://github.com/jeonghwiseong-design/RE-WIRE/issues/22) | 첫 줄의 잘못된 저항값 때문에 생긴 뒤쪽 계산 오류를 구별하나요? | 필수 |

<details>
<summary><b>확장·후속 1건 보기</b></summary>

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#14](https://github.com/jeonghwiseong-design/RE-WIRE/issues/14) | 다른 회로를 추가할 때 검산할 수 있는 조건을 분명히 표시하나요? | 확장 |

</details>

[↑ 화면 목록](#circuit-mri-화면별-작업-안내)

## 05 왜 틀렸는지 좁혀 가면

> “시정수도 틀리고 차단 주파수도 틀렸어요.” 두 풀이에서 같은 저항 연결을 잘못 판단했는지 확인합니다.

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#5](https://github.com/jeonghwiseong-design/RE-WIRE/issues/5) | [장별 판단표](../docs/functional-spec.md#장별-오류-판단표)에서 노드법을 쓰면 KCL을 보고, 쓰지 않은 메시법은 제외하나요? | 필수 |
| [#9](https://github.com/jeonghwiseong-design/RE-WIRE/issues/9) | 전압원을 단락했다면 전원 처리 대신 두 저항의 양 끝 노드를 확인하나요? | 필수 |
| [#11](https://github.com/jeonghwiseong-design/RE-WIRE/issues/11) | [같은 2 ms](../docs/functional-spec.md#같은-2-ms를-구별하는-법)라도 2 kΩ을 썼을 때와 0.0005 s까지 맞혔을 때 첫 질문이 다른가요? | 필수 |
| [#23](https://github.com/jeonghwiseong-design/RE-WIRE/issues/23) | 5·8장에서 반복된 병렬 오판을 묶되 15장의 Hz 환산 실수는 따로 남기나요? | 필수 |
| [#26](https://github.com/jeonghwiseong-design/RE-WIRE/issues/26) | 후보를 가장 잘 구별할 질문이나 실험을 먼저 고르나요? | 필수 |
| [#25](https://github.com/jeonghwiseong-design/RE-WIRE/issues/25) | 학생이 답하면 가능한 원인별 확률이 바뀌나요? 모호한 답은 다시 확인하나요? | 필수 |
| [#27](https://github.com/jeonghwiseong-design/RE-WIRE/issues/27) | 기본 3회 뒤에는 동의를 받고 최대 2회만 더 묻나요? 확실하지 않으면 판단을 미루나요? | 필수 |

<details>
<summary><b>확장·후속 3건 보기</b></summary>

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#49](https://github.com/jeonghwiseong-design/RE-WIRE/issues/49) | 이미 고친 실수와 최근 반복한 실수를 다르게 반영하나요? | 확장 |
| [#50](https://github.com/jeonghwiseong-design/RE-WIRE/issues/50) | 어떤 답 때문에 진단이 바뀌었는지 학생이 펼쳐 볼 수 있나요? | 확장 |
| [#15](https://github.com/jeonghwiseong-design/RE-WIRE/issues/15) | 처음 보는 풀이 오류는 검토를 거친 뒤에만 진단에 쓰나요? | 확장 |

</details>

[↑ 화면 목록](#circuit-mri-화면별-작업-안내)

## 06 회로를 바꿔 실험하면

> “R₁을 두 배로 바꾸면 시정수도 두 배가 될까요?” 학생이 먼저 예측한 뒤 파형을 공개합니다.

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#24](https://github.com/jeonghwiseong-design/RE-WIRE/issues/24) | 학생이 생각한 규칙과 올바른 규칙의 결과가 분명히 갈리는 회로를 골랐나요? | 필수 |
| [#28](https://github.com/jeonghwiseong-design/RE-WIRE/issues/28) | 예측을 제출한 뒤 두 곡선을 같은 축에서 비교할 수 있나요? | 필수 |

<details>
<summary><b>확장·후속 3건 보기</b></summary>

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#35](https://github.com/jeonghwiseong-design/RE-WIRE/issues/35) | 저항을 연속으로 바꾸면 마지막에 선택한 값의 결과가 보이나요? | 확장 |
| [#43](https://github.com/jeonghwiseong-design/RE-WIRE/issues/43) | 파형을 확대해서 원하는 순간의 전압을 읽을 수 있나요? | 확장 |
| [#51](https://github.com/jeonghwiseong-design/RE-WIRE/issues/51) | 원인이 여러 개라면 어떤 것부터 고쳐야 하는지 알려주나요? | 확장 |

</details>

[↑ 화면 목록](#circuit-mri-화면별-작업-안내)

## 07 원리를 이해하고 다시 풀면

> “해설을 보니까 알겠어요.” 이번에는 힌트 없이 새 회로를 풀고 식을 고른 이유까지 확인합니다.

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#29](https://github.com/jeonghwiseong-design/RE-WIRE/issues/29) | 학생이 사용한 기호와 방향을 유지하면서 고칠 식을 보여주나요? | 필수 |
| [#30](https://github.com/jeonghwiseong-design/RE-WIRE/issues/30) | 답은 맞지만 이유가 틀렸을 때 두 결과를 따로 보여주나요? | 필수 |
| [#31](https://github.com/jeonghwiseong-design/RE-WIRE/issues/31) | 새 풀이가 있을 때만 다시 진단하고 두 번 뒤에는 복습으로 넘기나요? | 필수 |

<details>
<summary><b>확장·후속 3건 보기</b></summary>

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#36](https://github.com/jeonghwiseong-design/RE-WIRE/issues/36) | 요청했을 때만 신호와 시스템에서 배울 수학적 배경을 펼치나요? | 확장 |
| [#42](https://github.com/jeonghwiseong-design/RE-WIRE/issues/42) | 현재 문제의 기호와 조건에 맞는 교재 설명을 찾나요? | 확장 |
| [#52](https://github.com/jeonghwiseong-design/RE-WIRE/issues/52) | 같은 개념을 새 조건에 적용하는 문제의 난이도를 조절할 수 있나요? | 확장 |

</details>

[↑ 화면 목록](#circuit-mri-화면별-작업-안내)

## 08 학습을 마치고 돌아오면

> “다음 시험 전에 어디부터 다시 볼까요?” 개념을 누르면 복습이 필요한 이유와 관련 풀이가 보입니다.

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#32](https://github.com/jeonghwiseong-design/RE-WIRE/issues/32) | 미확인·확인 필요·취약·숙달을 구분하고 같은 실수를 중복 집계하지 않나요? | 필수 |

<details>
<summary><b>확장·후속 7건 보기</b></summary>

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#37](https://github.com/jeonghwiseong-design/RE-WIRE/issues/37) | 지금 풀던 문제의 지도와 전체 수업 지도를 오갈 수 있나요? | 확장 |
| [#39](https://github.com/jeonghwiseong-design/RE-WIRE/issues/39) | 자신 있게 틀렸던 개념과 이후에 고친 기록을 볼 수 있나요? | 확장 |
| [#41](https://github.com/jeonghwiseong-design/RE-WIRE/issues/41) | 가장 먼저 복습할 개념과 그 이유를 함께 보여주나요? | 확장 |
| [#53](https://github.com/jeonghwiseong-design/RE-WIRE/issues/53) | 내 학습 기록만 확인하고 내려받거나 삭제할 수 있나요? | 확장 |
| [#56](https://github.com/jeonghwiseong-design/RE-WIRE/issues/56) | 지난 오답을 찾아 같은 문제 또는 다른 변형 문제로 다시 풀 수 있나요? | 확장 |
| [#54](https://github.com/jeonghwiseong-design/RE-WIRE/issues/54) | 잘못된 진단에 이의를 제기하고 정정 결과를 지도에 반영할 수 있나요? | 확장 |
| [#58](https://github.com/jeonghwiseong-design/RE-WIRE/issues/58) | 시험 범위로 좁혀 1일·3일·7일 뒤 복습할 문제를 볼 수 있나요? | 후속 |

</details>

[↑ 화면 목록](#circuit-mri-화면별-작업-안내)

## 09 팀에서 준비하고 검수할 일

> 학생에게 보이는 화면 뒤에서 두 사람이 함께 챙길 일입니다.

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#1](https://github.com/jeonghwiseong-design/RE-WIRE/issues/1) | 신청·배포·검수 담당과 기한을 서로 확인했나요? | 필수 |
| [#2](https://github.com/jeonghwiseong-design/RE-WIRE/issues/2) | 같은 2 ms를 적은 두 풀이의 첫 질문이 달라야 한다는 기준을 정했나요? | 필수 |
| [#3](https://github.com/jeonghwiseong-design/RE-WIRE/issues/3) | AI 연결 없이도 계산을 시험하고 실제 연결 성공과 구별할 수 있나요? | 필수 |
| [#4](https://github.com/jeonghwiseong-design/RE-WIRE/issues/4) | 사진 인식값을 고치기 전후의 풀이 기록을 구분하나요? | 필수 |
| [#7](https://github.com/jeonghwiseong-design/RE-WIRE/issues/7) | 유료 호출 한도나 오류로 멈췄을 때 입력을 잃지 않고 재개할 수 있나요? | 필수 |
| [#21](https://github.com/jeonghwiseong-design/RE-WIRE/issues/21) | 첫 배포에서 실제 필기 사진 한 장으로 인식부터 검산까지 확인했나요? | 필수 |
| [#33](https://github.com/jeonghwiseong-design/RE-WIRE/issues/33) | 13개 장의 대표 문제로 입력부터 재평가까지 흐름을 확인했나요? | 필수 |
| [#34](https://github.com/jeonghwiseong-design/RE-WIRE/issues/34) | 두 사람이 판정을 대조하고 수정한 뒤 이전에 되던 문제도 다시 풀어 봤나요? | 필수 |
| [#40](https://github.com/jeonghwiseong-design/RE-WIRE/issues/40) | 제출할 버전을 정하고 심사 기간 동안 링크를 유지할 수 있나요? | 필수 |

<details>
<summary><b>확장·후속 1건 보기</b></summary>

| 작업 | 이렇게 확인해 보세요 | 범위 |
|---|---|---|
| [#59](https://github.com/jeonghwiseong-design/RE-WIRE/issues/59) | 팀만 버전별 실패 사례와 검사 결과를 확인할 수 있나요? | 후속 |

</details>

[↑ 화면 목록](#circuit-mri-화면별-작업-안내)

## 개발 순서와 선행 작업

<details>
<summary><b>기획 번호별 전체 표 펼치기 · 58건</b></summary>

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

</details>
