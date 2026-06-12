# AI Agent Team Communication System - MVP Requirements

## 목적

GPT와 Claude 기반의 에이전트 팀 시스템에서
인간 사용자가 특정 에이전트에게만 메시지를 전달하거나,
전체 에이전트에게 브로드캐스팅할 수 있는 최소 기능(MVP)을 구현한다.

초기 목표는 복잡한 조직 구조나 권한 체계를 만드는 것이 아니라,
에이전트 간 정보 흐름을 단순하게 분리하고 실험 가능하게 만드는 것이다.

---

# 핵심 컨셉

현재 시스템은 모든 인간 입력이 모든 에이전트에게 동시에 전달되는 Broadcast 구조이다.

```text
Human → GPT + Claude
```

이를 다음과 같이 확장한다.

```text
Human → GPT only
Human → Claude only
Human → All Agents
```

---

# MVP 요구사항

## 1. 에이전트 지정 메시지

사용자는 입력 메시지 앞에 태그를 붙여 특정 에이전트에게만 메시지를 전달할 수 있어야 한다.

### 예시

```text
@GPT 이 구조를 장기 전략 관점에서 다시 검토해줘
```

→ GPT만 입력을 받는다.
→ Claude는 이 메시지를 알지 못한다.

---

```text
@Claude 이 설계의 실제 구현 난이도를 평가해줘
```

→ Claude만 입력을 받는다.
→ GPT는 이 메시지를 알지 못한다.

---

## 2. 기본 브로드캐스트 모드

태그가 없는 일반 입력은 기존처럼 모든 에이전트에게 전달된다.

### 예시

```text
이제 두 의견을 종합해서 최종 결론을 정리해줘
```

→ GPT와 Claude 모두 입력을 받는다.

---

# 정보 흐름 규칙

## Private Mode

```text
@GPT
@Claude
```

형태의 메시지는 지정된 에이전트만 듣고 응답한다.

다른 에이전트는:

* 메시지를 알 수 없음
* 응답 내용을 볼 수 없음
* 내부 컨텍스트에 저장되지 않음

---

## Broadcast Mode

태그가 없는 입력은:

* 모든 에이전트가 입력을 공유
* 모든 에이전트가 응답 가능

현재 시스템의 기본 동작을 유지한다.

---

# MVP 범위 제외 항목 (추후 고려)

현재 단계에서는 아래 기능은 구현하지 않는다.

* Observer Mode
* Silent Listening
* Agent-to-Agent private messaging
* Permission hierarchy
* Shared memory synchronization
* Context visibility rules
* Multi-room architecture
* Persistent operational memory
* Debate orchestration
* Automatic role negotiation

이 기능들은 실제 사용 중 필요성이 확인되면 점진적으로 추가한다.

---

# 설계 철학

현재 목표는 완벽한 AI 조직 구조를 설계하는 것이 아니다.

과도한 초기 설계는:

* 복잡성 증가
* 디버깅 난이도 증가
* 실험 속도 저하

를 유발할 수 있다.

따라서 현재는:

```text
Simple > Perfect
Working > Overdesigned
```

원칙을 따른다.

---

# 향후 확장 가능성

향후 다음 기능으로 확장 가능하다.

* /sync
* Observer agents
* Shared operational memory
* Role persistence
* Human escalation system
* Agent governance layer
* Multi-agent debate topology
* Project-specific memory context

하지만 현재 단계에서는
“특정 에이전트에게만 말할 수 있는 기능” 자체를 우선 구현하고 검증한다.

# 최종 요청

위 요구사항이 overengineering 없이
현재 스크립트에 최소 수정으로 구현 가능한지 먼저 검토해줘.

검토 시 아래 원칙을 따른다:

- 현재 구조를 최대한 유지할 것
- 불필요한 추상화나 framework 도입 금지
- MVP 범위를 벗어나는 기능은 구현하지 말 것
- 단순하고 디버깅 가능한 구조를 우선할 것

검토 후:

1. 현재 코드에서 어떤 부분을 최소 수정하면 되는지 설명하고
2. 예상되는 영향 범위를 간단히 정리하고
3. 구현 전에 추가 결정이 필요한 사항이 있다면 인간 사용자에게 질문할 것
4. 구현 가능하다고 판단되면 실제 수정 코드를 제안할 것