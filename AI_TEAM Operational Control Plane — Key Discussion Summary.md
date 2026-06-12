# **AI\_TEAM Operational Control Plane — Key Discussion Summary**

## **For Obsidian / Notion Knowledge Capture**

### **Date: 2026-05-28**

---

# **Context**

오늘 논의의 핵심은 단순 Telegram bot 구현이나 command execution 기능 추가가 아니었다.

우리는:

“Human-governed AI operational control plane”

을 어떻게 설계해야 하는가에 대해 논의했다.

특히:  
Telegram ↔ Claude CLI ↔ local operational environment 구조 위에서,  
AI-native operational system이 어떤 governance doctrine을 가져야 하는지에 대한 논의가 중심이었다.

---

# **Existing System State**

이미 구현되어 있었던 것:

* Telegram ↔ Claude CLI 양방향 통신  
* tg\_daemon relay  
* Telegram 기반 approval / cancel loop  
* operator feedback surface  
* daemonized operational bridge

즉:  
approval topology 자체는 이미 존재하고 있었다.

현재 고민은:

“기존 control plane 위에  
safe execution capability를 어떻게 확장할 것인가”

였다.

---

# **Major Realization**

오늘 가장 중요한 인식 중 하나:

## **“명령 생성”과 “명령 실행”은 다르다.**

Claude는:

* planner  
* assistant  
* constrained executor

일 뿐이며,

최종 authority는:  
항상 human operator가 가진다.

---

# **Core Governance Principle**

## **Default \= NO**

명시적 human approval 없이는:

* autonomy expansion 금지  
* dangerous execution 금지  
* topology modification 금지  
* high-cost execution 금지

이 원칙이 control plane 설계의 핵심 doctrine으로 정리되었다.

---

# **Operational Lessons From Vertex AI Incident**

이번 billing incident 경험이 control plane 설계에 강하게 영향을 미쳤다.

특히 다음 문제들이 중요하게 인식되었다:

* hidden async lifecycle  
* operator-visible state ≠ actual backend state  
* retry amplification  
* authority illusion  
* orchestration visibility gap  
* reconciliation necessity

즉:  
“보이는 상태”  
와  
“실제 backend runtime state”  
가 다를 수 있다는 교훈이 control plane 설계에 직접 반영되기 시작했다.

---

# **Important Technical Concerns**

## **1\. Logging Deficiency**

중요한 문제 발견:

ai\_team planning 과정이 terminal scrollback에만 남았고,  
persistent raw transcript logging이 존재하지 않았다.

결과:

* terminal 앞부분 유실  
* planning reasoning reconstruction 불가능  
* forensic replay 어려움

이 문제로 인해:

## **“session-level append-only transcript logging”**

이 control plane 이전에 반드시 필요한 infrastructure라는 결론에 도달했다.

---

# **2\. State Machine Problems**

현재 state machine 구조에서 발견된 문제:

* intermediate abort path 없음  
* partial execution handling 부족  
* execution lifecycle visibility 부족  
* stale execution risk  
* cancellation semantics 미정리

즉:  
현재는 execution topology보다 governance topology가 더 중요하다는 결론이 나왔다.

---

# **Operational Architecture Framing**

오늘 가장 중요한 framing 변화:

이 시스템은:

“Telegram command bot”

이 아니다.

올바른 framing은:

## **“Human-governed AI operational control plane”**

이다.

즉:  
remote shell convenience가 아니라,

* bounded autonomy  
* operational governance  
* authority boundaries  
* auditability  
* observability  
* reconciliation capability

를 우선하는 방향으로 설계되어야 한다.

---

# **Artifact-Centric Workflow Realization**

오늘 UI/context collapse 경험을 통해 다시 확인된 점:

## **Conversation continuity ≠ authoritative state persistence**

채팅 UI는:

* branch될 수 있고  
* 일부 메시지가 사라질 수 있고  
* rendering이 꼬일 수 있으며  
* timeline이 분기될 수 있다.

반면:  
markdown artifacts는 살아남는다.

따라서:

## **Chat \= discussion layer**

## **Markdown artifact \= authoritative state layer**

라는 doctrine이 더욱 강화되었다.

---

# **Vault / Knowledge Governance Insights**

중요한 topology clarification:

production/  
≠ wiki source feed

production/  
\= operational runtime tree

02\_wiki/  
\= curated semantic knowledge layer

즉:  
wiki는 production mirror가 아니라,  
human-curated semantic distillation layer라는 인식이 정리되었다.

---

# **Current Strategic Direction**

다음 implementation보다 우선되는 것:

1. ai\_team transcript logging  
2. execution observability  
3. state machine redesign  
4. abort/cancellation semantics  
5. authority boundary clarification  
6. governance-first architecture

즉:  
기능 추가보다 operational robustness를 우선하는 방향.

---

# **Meta Observation**

오늘 논의는 단순 개발 discussion이 아니라:

* context topology management  
* artifact-centric operation  
* operational governance  
* AI-native workflow doctrine  
* distributed authority model

에 대한 실제 operational exploration이었다.

이 논의는 이후:

* ai\_team architecture  
* operational doctrine  
* future governance model  
* AI-native production workflow

논의의 기반이 될 가능성이 높다.

