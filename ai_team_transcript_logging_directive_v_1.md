# AI_TEAM — Session Transcript & Cognitive Logging Directive
## Version 0.1
## Status: Draft

---

# 1. Problem Statement

현재 ai_team의 planning / discussion / reasoning 과정은 대부분 terminal scrollback에만 의존하고 있다.

이 구조는 다음 문제를 발생시킨다:

- terminal 앞부분 유실
- scrollback overflow
- session 종료 시 reasoning 과정 소실
- forensic reconstruction 불가능
- planning evolution 추적 불가능
- operational continuity 단절
- discussion artifact 부재

특히 현재 ai_team workflow는:

- long-running cognition continuity
- multi-agent collaboration
- doctrine extraction
- operational reasoning
- architecture evolution

등을 핵심 목표로 하기 때문에,
planning 과정 자체가 중요한 artifact이다.

현재는 final markdown 결과물만 남고:

- intermediate reasoning
- decision drift
- rejected ideas
- discussion flow
- architecture evolution

등이 대부분 사라지고 있다.

또한 현재 ai_team state machine은:

# planning → immediate implementation

방향으로 강하게 coupling 되어 있다.

즉 현재 구조에서는:

- planning session 종료
- human review
- delayed implementation
- later resumption

같은 workflow continuity가 충분히 고려되지 않았다.

실제로 planning 결과를 검토한 뒤:

\"구현은 나중에 하자\"

라고 결정할 수 있어야 하지만, 현재는:

- planning context가 session 종료와 함께 약화되고
- immediate execution path가 사실상 기본 흐름이 되며
- implementation deferral state가 충분히 정의되어 있지 않다.

이는 operationally 중요한 문제다.

왜냐하면 ai_team은 단순 execution engine이 아니라:

# Long-Running Human-Governed Cognition System

을 지향하기 때문이다.

즉:

- planning
- reflection
- delayed execution
- interruption
- later continuation
- re-evaluation

이 모두 first-class operational state로 존재해야 한다.

물론 implementation delay는 일부 context loss를 유발할 수 있다.

하지만 중요한 것은:

# Human Authority To Defer Execution

가 system topology 안에 존재해야 한다는 점이다.

이는 ai_team 철학과도 충돌한다.

---

# 2. Core Principle

AI_TEAM의 transcript logging은:

"디버깅 로그"

를 만드는 것이 아니다.

핵심 목적은:

# Cognitive Continuity Preservation

이다.

즉:

- 사고 흐름 보존
- planning evolution 기록
- operational reasoning archive
- doctrine emergence 추적
- future reconstruction 가능성 확보

를 위한 것이다.

---

# 3. Current Problem

현재 terminal output에는 다음이 혼재되어 있다:

## Valuable Human-Readable Content

예:

- architecture discussion
- planning rationale
- operational insight
- governance reasoning
- doctrine emergence
- implementation tradeoff
- Korean natural language reasoning
- summarized analysis

이런 내용은 보존 가치가 높다.

---

## Low-Value / Noisy Content

예:

- raw chain-of-thought fragments
- internal English scratch reasoning
- execution token stream
- partial planning residue
- temporary generation artifacts
- low-level execution chatter
- repetitive internal planning traces
- non-human-readable inference residue

이런 내용은:

- noise 증가
- transcript readability 저하
- operational review 방해
- artifact quality 저하

를 유발한다.

따라서 ai_team transcript system은:

# "모든 terminal output 저장"

이 아니라:

# Human-Reconstructable Cognitive Logging

을 목표로 해야 한다.

---

# 4. Required Logging Architecture

## Layer 1 — Raw Session Log

목적:
- forensic reconstruction
- debugging
- low-level recovery

특징:
- append-only
- full stdout/stderr
- timestamp 포함
- session start/end marker 포함
- rotation 지원

저장 위치:

```text
ai_team/logs/raw_sessions/
```

파일명:

```text
YYYY-MM-DD_HHMMSS_session.log
```

주의:
이 레이어는 인간 readability보다 completeness 우선.

---

## Layer 2 — Cognitive Transcript

핵심 레이어.

목적:
- 인간이 읽을 수 있는 사고 흐름 보존
- planning evolution archive
- doctrine emergence tracking
- architecture reasoning continuity

이 레이어는:

"AI가 무엇을 생각했는가"

보다:

# "무슨 operational insight가 emergence 되었는가"

에 집중해야 한다.

저장 위치:

```text
ai_team/logs/cognitive_transcripts/
```

파일명:

```text
YYYY-MM-DD_topic_transcript.md
```

---

# 5. Filtering Rules

## Preserve

다음 내용은 transcript에 적극 보존:

- 자연어 planning discussion
- architecture tradeoff analysis
- governance reasoning
- operational insight
- doctrine extraction
- summarized reasoning
- high-level implementation discussion
- human-readable Korean discussion
- meaningful English architectural discussion
- decision rationale
- topology evolution

---

## Exclude

다음 내용은 transcript에서 제거 또는 collapse:

- raw token stream
- fragmented English scratchpad
- invisible chain-of-thought residue
- partial inference fragments
- repetitive internal loops
- temporary execution chatter
- low-level model generation debris
- machine-oriented planning residue
- non-semantic noise

특히:

terminal에 지나가는 영어 text 중:

- 사람이 읽어도 의미 없는 조각
- 중간 inference residue
- 생성 중간 단계 debris

는 transcript quality를 심각하게 저하시킬 수 있다.

---

# 6. Important Distinction

AI_TEAM은:

# Complete Model Introspection

을 목표로 하지 않는다.

오히려:

# Operationally Meaningful Cognitive Reconstruction

을 목표로 한다.

즉:

"모델 내부 token trace"

보다:

"인간과 AI가 함께 도달한 operational insight"

가 더 중요하다.

---

# 7. Transcript Style

Cognitive transcript는:

- terminal dump
- debug output
- raw console export

처럼 보여서는 안 된다.

오히려:

- operational research notebook
- architecture evolution journal
- planning chronicle
- doctrine emergence record

에 가까워야 한다.

---

# 8. Future Direction

향후 ai_team transcript system은:

- semantic indexing
- topic extraction
- doctrine auto-linking
- artifact reference mapping
- continuity reconstruction
- operational memory graph

등과 연결될 가능성이 있다.

따라서 transcript는 단순 로그가 아니라:

# External Cognition Artifact

로 취급되어야 한다.

---

# 9. Immediate Task

우선 구현 목표:

## P0

- session transcript persistence
- append-only session logging
- terminal overflow 방지
- session start/end markers
- raw/full log 저장

---

## P1

- human-readable transcript extraction
- noise filtering
- semantic section grouping
- reasoning summary blocks
- architecture discussion extraction

---

## P2

- transcript indexing
- doctrine extraction
- continuity graph linkage
- artifact auto-reference
- semantic retrieval integration

---

# 10. Final Principle

AI_TEAM의 transcript system은:

"모든 것을 저장한다"

가 목적이 아니다.

핵심은:

# 변화 속에서도 사고 continuity를 reconstruct 가능하게 만드는 것

이다.

완벽한 raw preservation은 오히려 noise가 될 수 있다.

중요한 것은:

- 살아있는 사고 흐름
- operational insight
- doctrine emergence
- 인간과 AI의 공동 reasoning 과정

을 future continuity를 위해 보존하는 것이다.

