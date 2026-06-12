# **IDE Embedded AI Team Project**

## **Research Roadmap v0.1**

### **Date: 2026-05-30**

### **Author: Peter**

### **Purpose: AI Team Architecture Research & Development Roadmap**

---

# **1\. Project Vision**

본 프로젝트의 목표는 단순한 AI Agent 구축이 아니다.

우리가 해결하려는 문제는:

어떻게 여러 AI Assistant가 인간과 협업하면서 장기적인 맥락(Context)을 유지할 수 있는가?

이다.

최종 목표는 다음과 같다.

Single Agent  
    ↓  
Multi-Agent Collaboration  
    ↓  
Persistent Multi-Agent System  
    ↓  
Context-Preserving Multi-Agent System  
    ↓  
IDE Embedded Cognitive Workspace

---

# **2\. Core Research Areas**

프로젝트는 크게 다섯 개의 연구 영역으로 구성된다.

A. Agent Architecture  
B. Memory Architecture  
C. Human-AI Collaboration  
D. IDE Integration  
E. Cognitive Systems

---

# **A. Agent Architecture**

## **연구 질문**

* 에이전트 역할은 어떻게 분리되는가?  
* 에이전트 간 협업은 어떤 프로토콜로 이루어지는가?  
* 인간은 어떤 지점에서 개입해야 하는가?

---

## **현재 실험 구조**

GPT  
→ Architect

Claude  
→ Developer

Human  
→ Decision Authority

---

## **학습 목표**

* Role Separation  
* Agent Communication  
* Delegation Structure  
* Validation Structure

---

## **참고 자료**

### **Microsoft AutoGen**

[https://github.com/microsoft/autogen](https://github.com/microsoft/autogen)

중점:

* Agent Conversation  
* Multi-Agent Workflow  
* Delegation Architecture

주의:

AutoGen 자체를 사용하는 것이 목적이 아니라

AutoGen의 설계 철학을 이해하는 것이 목적이다.

---

# **B. Memory Architecture**

## **연구 질문**

* 기억은 무엇인가?  
* 어떤 기억을 저장해야 하는가?  
* 어떤 기억은 버려야 하는가?  
* 장기 기억과 단기 기억은 어떻게 구분되는가?

---

## **핵심 개념**

### **Working Memory**

현재 세션

예:

* 현재 작업  
* 현재 문제  
* 현재 컨텍스트

---

### **Episodic Memory**

과거 경험

예:

* 회의 기록  
* 프로젝트 이력  
* 의사결정 로그

---

### **Semantic Memory**

장기 축적 지식

예:

* 기술 지식  
* 도메인 지식  
* 규칙

---

## **프로젝트 적용**

Working Memory  
→ 현재 IDE 세션

Episodic Memory  
→ Session Log  
→ Cognitive Transcript

Semantic Memory  
→ Knowledge Base  
→ Documentation

---

## **참고 연구자**

### **Endel Tulving**

핵심 개념:

* Episodic Memory  
* Semantic Memory

---

## **핵심 연구 목표**

현재 대부분의 AI 시스템은 Semantic Memory 중심이다.

본 프로젝트는 Episodic Memory를 중심으로 설계한다.

---

# **C. Human-AI Collaboration**

## **연구 질문**

* 인간은 언제 개입해야 하는가?  
* 인간은 최종 의사결정권자인가?  
* AI는 제안자인가 실행자인가?

---

## **현재 시스템의 강점**

현재 프로토타입은 이미 다음을 지원한다.

Approve

Cross-check

Feedback

Defer

---

이는 Human Authority가 유지되는 구조다.

---

## **핵심 원칙**

AI  
\=  
Advisor

Human  
\=  
Authority

---

## **추천 도서**

### **The Design of Everyday Things**

Author: Don Norman

학습 포인트:

* Human-System Interaction  
* Cognitive Design  
* Decision Support Systems

---

# **D. IDE Integration**

## **1차 목표**

AI Team을 IDE 내부에 내장한다.

---

## **연구 질문**

* IDE는 어떻게 확장되는가?  
* 에이전트는 IDE 내부에서 어떤 역할을 수행하는가?  
* 개발자의 워크플로우를 방해하지 않는 방법은 무엇인가?

---

## **핵심 학습 주제**

### **Language Server Protocol (LSP)**

중요도: 매우 높음

대상:

* VSCode  
* Cursor  
* Windsurf  
* Codex  
* 기타 IDE

---

## **학습 목표**

* IDE Extension Architecture  
* LSP Protocol  
* Context Injection  
* Tool Integration

---

## **참고 문서**

Language Server Protocol Specification

[https://microsoft.github.io/language-server-protocol/](https://microsoft.github.io/language-server-protocol/)

---

# **E. Cognitive Systems**

## **연구 질문**

* 인간의 사고는 어떻게 이루어지는가?  
* Agent State는 무엇인가?  
* Goal은 어떻게 유지되는가?  
* 의사결정은 어떤 순환 구조를 가지는가?

---

## **참고 이론**

### **Soar**

주제:

* Goal  
* Working Memory  
* Decision Cycle

---

### **ACT-R**

주제:

* Human Cognition  
* Memory Systems  
* Cognitive Modeling

---

## **기대 효과**

Agent를 단순 챗봇이 아닌

"지속적인 사고 시스템"

으로 바라볼 수 있게 된다.

---

# **3\. Priority Papers**

이번 프로젝트와 직접적으로 관련된 핵심 논문

---

## **Priority 1**

### **ReAct**

Reasoning \+ Acting

학습 내용:

* Agent 행동 루프  
* Tool Use  
* 계획과 실행 결합

---

## **Priority 2**

### **Generative Agents (Stanford, 2023\)**

필독

주제:

* 기억을 가진 에이전트  
* 사회적 상호작용  
* 행동 생성

본 프로젝트와 가장 가까운 연구

---

## **Priority 3**

### **MemGPT**

주제:

* LLM Memory Architecture  
* External Memory  
* Context Management

현재 진행 중인

Memory Externalization 연구와 직접 연결됨

---

# **4\. LoRA Positioning**

LoRA는 중요하지만 최우선 연구 주제는 아니다.

---

## **LoRA가 적합한 영역**

Agent Personality

Reporting Style

Reasoning Style

Behavior Pattern

예:

* Pepper  
* Jessica

---

## **LoRA가 적합하지 않은 영역**

Meeting Notes

Project State

Customer Information

Task History

이들은 Memory Layer에 저장해야 한다.

---

## **원칙**

Identity  
→ Internalized

Memory  
→ Externalized

---

# **5\. 3-Month Execution Plan**

## **Month 1**

Research

* Generative Agents  
* MemGPT  
* LSP

Deliverable:

* Research Notes  
* Architecture Summary

---

## **Month 2**

Prototype

목표:

IDE Embedded AI Team Prototype

구성:

* GPT  
* Claude  
* Gemini

Deliverable:

* Multi-Agent Prototype

---

## **Month 3**

Persistence

목표:

* Session Resume  
* Cognitive Transcript Reuse  
* Agent Handoff

Deliverable:

* Persistent AI Team Prototype

---

# **6\. Long-Term Research Theme**

본 프로젝트의 핵심 연구 질문은 다음과 같다.

How can multiple AI assistants preserve identity, memory, and context continuity while collaborating with humans over long periods of time?

---

## **Research Keywords**

Identity Persistence

Memory Externalization

Context Preservation

Agent Handoff

Cognitive Continuity

Human Authority

IDE Embedded AI Team

---

# **Final Assessment**

현재 구현된 Python 프로토타입은:

AI Team  
X

AI Team Simulator v0.1  
O

이다.

그러나 이는 충분히 가치 있는 출발점이며,

이미 Orion Intelligence Brief에서 검증된

"다중 모델 협업의 실제 효용"

을 일반화할 수 있는 가능성을 보여준다.

다음 단계는 새로운 아이디어가 아니라,

그 경험을 재현 가능한 아키텍처로 발전시키는 것이다.

