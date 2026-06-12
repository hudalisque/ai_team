# **AI\_TEAM Research Planning Directive**

## **Telegram ↔ Claude CLI Operational Control Plane**

### **Governance-First Planning Phase**

현재 상태:

이미 구현 완료:

* Telegram ↔ Claude CLI 양방향 통신  
* tg\_daemon relay  
* Telegram 기반 approval / cancel loop  
* operator feedback channel  
* daemonized runtime bridge

즉:  
approval topology 자체는 이미 존재합니다.

현재 목표는:

“기존 human-governed operational control plane 위에  
safe command execution capability를 어떻게 확장할 것인가”

입니다.

중요:  
즉시 implementation 착수 금지.

현재 단계는:  
architecture / governance / authority boundary / operational safety  
연구 및 계획 수립 단계입니다.

---

# **Core Framing**

이 프로젝트를:

“Telegram command bot”

으로 접근하지 말 것.

올바른 framing:

“Human-governed AI operational control plane”

---

# **Existing Operational Topology**

Human Operator  
↓  
Telegram approval surface  
↓  
tg\_daemon  
↓  
Claude CLI  
↓  
local operational environment

핵심 원칙:  
Claude는 planner / assistant / constrained executor이며,  
최종 authority는 human operator입니다.

---

# **Critical Lessons From Vertex AI Incident**

반드시 다음 교훈 반영:

* hidden async lifecycle 위험  
* operator-visible state ≠ actual backend state  
* retry amplification 위험  
* uncontrolled execution drift  
* authority illusion  
* orchestration visibility gap  
* reconciliation necessity

이번 control plane 설계는:  
“편리한 원격 shell”  
가 아니라,

“bounded operational governance system”  
관점으로 접근할 것.

---

# **Research Areas**

## **1\. Authority Boundary Analysis**

명확히 정의:

* Human authority boundary  
* Claude authority boundary  
* daemon authority boundary  
* execution scope  
* escalation scope  
* approval scope

핵심 원칙:

Default \= NO

명시 승인 없는 autonomy expansion 금지.

---

# **2\. Command Classification Matrix**

명령을 최소 다음 레벨로 분류:

## **SAFE**

* status  
* logs  
* search  
* summaries  
* read-only inspection

## **APPROVAL REQUIRED**

* file modification  
* script execution  
* git operations  
* service restart  
* API invocation  
* workflow trigger

## **FORBIDDEN / RESTRICTED**

* recursive delete  
* unrestricted shell  
* credential exposure  
* uncontrolled deployment  
* autonomous retry loops  
* billing-generating actions without explicit confirmation

classification matrix 설계.

---

# **3\. Execution Governance**

분석 대상:

* approval granularity  
* execution timeout handling  
* duplicate execution prevention  
* async execution reconciliation  
* cancellation semantics  
* rollback capability  
* runtime state verification  
* execution/result mismatch handling

특히:  
“명령 전달”  
≠  
“실제 runtime execution 완료”

문제를 어떻게 관리할 것인지 검토.

---

# **4\. Observability & Audit Trail**

반드시 포함:

* command history  
* timestamps  
* approval logs  
* cancellation logs  
* execution logs  
* runtime status tracking  
* rollback history

질문:  
authoritative operational history는 어디 저장되는가?

검토:

* markdown worklogs  
* manifests  
* structured runtime logs  
* execution journal

---

# **5\. Failure & Recovery Doctrine**

다음 상황 분석:

* daemon crash  
* Telegram disconnect  
* stale approval  
* duplicate command  
* timeout  
* partial execution  
* hallucinated execution proposal  
* async drift  
* backend still running after operator cancel

recovery / reconciliation doctrine 설계.

---

# **6\. Cost & Runtime Governance**

반드시 포함:

* billing-sensitive command handling  
* runtime visibility  
* long-running execution monitoring  
* execution lifecycle observability  
* cost guardrails  
* explicit high-cost confirmation

Vertex AI billing incident 교훈 적극 반영.

---

# **7\. Deliverables**

Implementation 착수 전 제출:

1. operational topology diagram  
2. authority boundary model  
3. command classification matrix  
4. execution governance model  
5. approval lifecycle model  
6. observability model  
7. audit trail model  
8. rollback/recovery doctrine  
9. threat model  
10. implementation risk analysis  
11. recommended architecture  
12. governance doctrine draft

현재 단계는 implementation이 아니라:  
governance-first architecture planning 단계입니다.

