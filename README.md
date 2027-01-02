# Circuit MRI

**어려운 회로 문제에서 처음 막힌 개념을 찾아, 새 회로에서도 스스로 풀 수 있는지 확인하는 AI 학습 도우미입니다.**

한양대학교 융합전자공학부 · 전기회로이론 · RE-WIRE  
2026학년도 동계 HY-Agentic AI Challenge · Track 1

[학생의 풀이 따라가기](docs/student-flow.md) · [교재 10문항 검증](docs/hayt-checks.md) · [필수 개발 작업](planning/issue-index.md)

## 작동 원리

학생이 쓴 앞줄의 값을 다음 식에 넣어 봅니다. 그 식이 맞으면 앞에서 생긴 실수로 보고, 그래도 틀리면 별도의 원인을 찾습니다. 서로 다른 단원에서 같은 판단이 반복되면 두 풀이를 연결해 먼저 복습할 개념을 추천합니다.

```mermaid
flowchart TD
    A["문제와 풀이 확인"] --> B["기준 풀이 검산과 학생 풀이 비교"]
    B --> C{"원인을 좁힐 근거가 충분한가요?"}
    C -->|부족| D["한 번에 한 질문"]
    D -->|새 근거| B
    D -->|중단 또는 한도 도달| E["판단 보류"]
    C -->|충분| F["회로 예측과 시뮬레이션 비교"]
    F --> G["힌트 없이 새 문제 풀기"]
    G -->|새 오류| B
    G -->|답과 이유 모두 맞음| H["개념 지도 갱신"]
```

위 흐름은 학습 설계입니다. 질문은 기본 최대 3회입니다. 학생이 동의하면 2회까지 더 묻습니다. 새 풀이를 바탕으로 한 자동 재진단은 최대 2회입니다. 계산 검증에 실패하면 학생의 오답으로 기록하지 않습니다.

**교재 14.17번 예시**　두 학생이 같은 초기 전류 항을 빠뜨렸습니다. 처음부터 전류를 0 A로 구한 학생에게는 직류 정상상태를, 1 A로 맞게 구한 학생에게는 라플라스 변환을 묻습니다. [두 풀이 비교](docs/hayt-checks.md#같은-오답에서-다른-질문이-나오는-사례)

## 현재 구현 범위

회로를 직접 입력해 Hayt 9판 본문 8문항은 교재 답과, 장말 2문항은 별도 계산 및 ngspice와 대조했습니다. 사진 인식부터 진단까지 앱 전체의 정확도는 아직 측정하지 않았습니다.

## 팀원은 여기서 시작하세요

| 목적 | 바로 가기 |
|---|---|
| 학습 과정과 완료 기준 확인 | [학생 시나리오](docs/student-flow.md) · [기능명세](docs/functional-spec.md) |
| 개발 순서와 범위 확인 | [필수 작업 32건](planning/issue-index.md) · [기획 결정과 일정](planning/planning-review.md) |
| 회로 해석과 오류 판정 | [해석기](src/circuit_solver.py) · [종속전원 RLC 사례](docs/advanced.md) |
| 결과 재현 | [검증 코드](tests) · [교재 대조 결과](docs/hayt-checks.md) |

<details>
<summary><b>회로 해석기와 검증 코드 실행하기</b></summary>

저장소 최상위 폴더에서 Python 3.10 이상과 ngspice 공유 라이브러리로 실행합니다.

```sh
python3 -m pip install sympy
python3 -m tests.check_hayt
python3 -m tests.check_advanced
python3 -m tests.check_rc
```

- **회로**　위쪽 저항을 1·2·3 kΩ으로 바꾼 세 회로의 과도응답과 차단점 이득·위상을 대조했습니다.
- **진단**　같은 응답에 확률 가정을 다르게 적용한 9개 조합 중 하나에서 판단이 달라졌습니다. 이때는 추가 근거를 묻도록 설계했습니다.
- **계산만 확인할 때**　`--math-only`를 붙이면 ngspice 대조만 건너뜁니다.

[회로 해석기](src/circuit_solver.py) · [종속전원 RLC 검증](docs/advanced.md) · [RC 검증 코드](tests/check_rc.py) · [수치와 한계](docs/functional-spec.md#개발-전에-확인한-범위)

</details>

<details>
<summary><b>수업 범위와 참고 교재</b></summary>

Hayt 외 *Engineering Circuit Analysis* 9판 1~15장 중 12·13장을 제외한 13개 장, 91개 절을 기준으로 개념을 연결합니다. 교재 전 범위의 문제 해결 성능은 아직 검증 전입니다.

회로이론을 먼저 듣고 다음 학기 신호와 시스템에서 변환의 의미를 배운 경험을 반영했습니다. s 영역과 주파수 응답이 낯선 학생은 필요할 때만 Ulaby·Yagle의 *Signals & Systems: Theory and Applications* 2판을 참고한 보충 설명을 펼칠 수 있습니다.

</details>

API 키, 신청 서류, 학생 개인정보는 저장소에 올리지 않습니다.
