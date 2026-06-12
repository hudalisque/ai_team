# Operation Guard Model

## Core Insight

AI team의 목적은 인간을 루프에서 빼는 것이 아니라,
인간이 봐야 할 위험만 보이게 만드는 것이다.

Human-in-the-loop는 human이 모든 줄을 검수한다는 뜻이 아니다.
Human은 최종 권한자이지만, line-by-line verifier가 아니다.

## Role Separation

- Planner: 작업 계획 작성
- Verifier: 위험 동사, 원본 영향성, runtime dependency 누락 검토
- Executor: 승인된 작업만 실행
- Recorder: 변경 내역, 위험, 결과 기록
- Human: 최종 방향 판단과 승인

## Required Guard Functions

1. Operation Verb Guard
2. Runtime Dependency Check
3. Source-of-Truth Impact Check
4. Original Folder Protection
5. Execution Approval Summary
6. Post-Execution Audit Log

## Principle

사람이 모든 지시문을 읽는 구조가 아니라,
위험이 사람 앞으로 올라오는 구조여야 한다.