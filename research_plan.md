# AI_TEAM Operational Control Plane — Research Plan

## Human-Governed AI Operational Control Plane
### Governance-First Architecture Planning

> 현재는 implementation 단계가 아님.  
> 이 문서는 implementation 착수 전 제출해야 할 12개 deliverable을 포함한다.

---

## 1. Operational Topology Diagram

```
Human Operator
     │
     ▼
Telegram Approval Surface
  ┌──────────────────────┐
  │  approve / cancel /  │
  │  status / logs       │
  └──────────────────────┘
     │
     ▼
tg_daemon (relay layer)
  ┌──────────────────────┐
  │  command queue       │
  │  approval gate       │
  │  execution journal   │
  └──────────────────────┘
     │
     ▼
Claude CLI (constrained executor)
  ┌──────────────────────┐
  │  SAFE commands → 즉시 실행   │
  │  APPROVAL REQUIRED → 대기   │
  │  FORBIDDEN → 거부           │
  └──────────────────────┘
     │
     ▼
Local Operational Environment
  ┌──────────────────────┐
  │  filesystem          │
  │  processes           │
  │  APIs / services     │
  └──────────────────────┘
```

**핵심 원칙:**
- Claude는 planner / assistant / constrained executor
- 최종 authority는 항상 Human Operator
- 모든 실행 경로에 approval gate 존재

---

## 2. Authority Boundary Model

| Actor | Authority 범위 | 제한 사항 |
|-------|--------------|-----------|
| **Human Operator** | 모든 명령 승인/거부, 시스템 설정 변경, escalation 결정 | 없음 (최종 권한자) |
| **Claude CLI** | SAFE 명령 자율 실행, 명령 제안, 결과 요약 | APPROVAL REQUIRED 이상은 반드시 대기 |
| **tg_daemon** | 명령 릴레이, approval 상태 관리, 로그 기록 | 자체 판단으로 명령 실행 불가 |
| **Telegram Surface** | Human에게 알림 전달, 응답 수신 | 명령 실행 권한 없음 |

**Default = NO 원칙:**
- 명시적 승인이 없으면 모든 non-SAFE 명령은 실행되지 않는다.
- autonomy expansion은 human operator가 명시적으로 허가한 경우에만 가능하다.

---

## 3. Command Classification Matrix

### SAFE (즉시 실행 가능)
- `status` — 현재 시스템 상태 조회
- `logs` — 로그 읽기 (read-only)
- `search` — 파일/텍스트 검색
- `summaries` — 실행 결과 요약
- `read-only inspection` — 파일/디렉토리 조회
- `ping` / `health check`

### APPROVAL REQUIRED (Human 승인 필수)
- `file modification` — 파일 생성/수정/삭제
- `script execution` — 스크립트 실행
- `git operations` — commit, push, merge 등
- `service restart` — 서비스/프로세스 재시작
- `API invocation` — 외부 API 호출
- `workflow trigger` — n8n / 자동화 워크플로우 실행
- `package install` — 패키지/의존성 설치

### FORBIDDEN / RESTRICTED (실행 불가)
- `recursive delete` — 재귀적 삭제 (`rm -rf` 류)
- `unrestricted shell` — 제한 없는 쉘 접근
- `credential exposure` — API 키/비밀번호 출력
- `uncontrolled deployment` — 승인 없는 배포
- `autonomous retry loops` — 자동 재시도 루프
- `billing-generating actions without confirmation` — 과금 발생 가능 작업 (Vertex AI 교훈)
- `privilege escalation` — 권한 상승 시도

---

## 4. Execution Governance Model

### Approval Granularity
- 각 명령은 개별 승인을 원칙으로 한다.
- batch 승인은 동일 유형의 저위험 명령에 한해 허용.

### Execution Timeout
- SAFE 명령: 30초 timeout
- APPROVAL REQUIRED 명령: human approval 대기 최대 10분, 실행 최대 5분
- timeout 초과 시: 자동 취소 + human에게 알림

### Duplicate Execution Prevention
- 동일 command_id의 중복 실행 차단
- idempotency key 사용

### Async Execution Reconciliation
- "명령 전달" ≠ "실제 runtime execution 완료"
- 실행 완료 확인 후에만 success 상태 업데이트
- 완료 확인 없는 상태 변경 금지

### Cancellation Semantics
- cancel 명령 수신 시: 가능하면 즉시 중단
- 이미 완료된 명령: cancel 불가, rollback 절차로 이관
- partial execution 상태: 반드시 human에게 보고

---

## 5. Approval Lifecycle Model

```
[명령 수신]
     │
     ▼
[분류 확인] ──FORBIDDEN──▶ [거부 + 로그]
     │
  SAFE / APPROVAL REQUIRED
     │
  SAFE ──────────────────▶ [즉시 실행] ──▶ [결과 로그]
     │
  APPROVAL REQUIRED
     │
     ▼
[Pending Queue 등록]
     │
     ▼
[Telegram → Human 알림]
     │
     ├── approve ──▶ [실행] ──▶ [결과 로그] ──▶ [Human에게 완료 보고]
     │
     ├── cancel ───▶ [취소 로그] ──▶ [Human에게 취소 확인]
     │
     └── timeout ──▶ [자동 취소 로그] ──▶ [Human에게 timeout 알림]
```

**Stale Approval 처리:**
- 승인 후 일정 시간(기본 5분) 내 실행 안 되면 승인 무효화
- 재승인 요청

---

## 6. Observability Model

### 실시간 모니터링
- 현재 실행 중인 명령 목록
- Pending approval 목록
- daemon 상태 (alive / degraded / down)
- 마지막 실행 시간

### Metrics
- 명령 실행 수 (SAFE / APPROVAL / FORBIDDEN 별)
- approval 승인률 / 거부률
- 평균 approval 대기 시간
- 실행 실패율
- timeout 발생 빈도

### Alerting
- daemon crash → Telegram 즉시 알림
- Telegram disconnect → 알림 채널 fallback
- 연속 실패 3회 → human escalation
- 과금 임계값 초과 → 즉시 알림 + 실행 중단

---

## 7. Audit Trail Model

### 저장 위치
- primary: `ai_team/logs/execution_journal.jsonl`
- backup: 일별 rotation + 압축 보관

### 각 로그 항목 포함 정보
```json
{
  "timestamp": "ISO 8601",
  "command_id": "uuid",
  "command_type": "SAFE | APPROVAL_REQUIRED | FORBIDDEN",
  "command_text": "...",
  "requester": "human | claude | daemon",
  "approval_status": "auto | approved | rejected | timeout | cancelled",
  "approved_by": "human_operator",
  "approved_at": "ISO 8601",
  "execution_start": "ISO 8601",
  "execution_end": "ISO 8601",
  "execution_result": "success | failure | partial | cancelled",
  "output_summary": "...",
  "error": null,
  "rollback_available": true
}
```

### Immutability
- 로그는 append-only
- 기존 항목 수정 불가
- 삭제 시 human 명시 승인 + 삭제 기록 별도 보관

---

## 8. Rollback / Recovery Doctrine

### Rollback 가능 명령
- 파일 수정: 수정 전 원본 백업 후 실행
- git operations: 이전 commit hash 기록
- 서비스 재시작: 이전 상태 snapshot

### Rollback 불가 명령
- 외부 API 호출 (side effect 불가역)
- 이메일 / 메시지 전송
- 과금 발생 작업

### Recovery 절차
| 상황 | 대응 |
|------|------|
| daemon crash | 자동 재시작 + human 알림 + 실행 중 명령 상태 reconcile |
| Telegram disconnect | 명령 queue 유지, reconnect 후 재개 |
| stale approval | 승인 무효화 + 재승인 요청 |
| duplicate command | 두 번째 실행 차단 + human에게 보고 |
| partial execution | 즉시 중단 + human에게 상세 보고 + rollback 여부 질문 |
| backend still running after cancel | 강제 종료 시도 + 실패 시 human 에스컬레이션 |
| hallucinated execution proposal | 실행 전 human approval 단계에서 차단 |

---

## 9. Threat Model

### 위협 시나리오

| 위협 | 설명 | 완화 방법 |
|------|------|-----------|
| **Authority Illusion** | Claude가 승인된 것처럼 착각하고 실행 | 명시적 approval token 없이는 실행 불가 |
| **Retry Amplification** | 실패 시 자동 재시도로 부작용 누적 | autonomous retry 금지, human 승인 후 재시도 |
| **Async Drift** | 실행 상태와 operator 인식 불일치 | 실행 완료 확인 후에만 상태 업데이트 |
| **Stale Context** | 오래된 승인으로 다른 상황에 실행 | approval TTL 적용 |
| **Credential Exposure** | API 키 / 비밀번호 출력 | FORBIDDEN 분류, 출력 필터링 |
| **Billing Runaway** | 과금 발생 명령 무제한 실행 | 명시적 과금 확인 단계 + 임계값 차단 |
| **Telegram Spoofing** | 허가되지 않은 사용자의 명령 주입 | 허가된 chat_id / user_id만 수신 |
| **Hidden Async Lifecycle** | 백엔드가 cancel 후에도 계속 실행 | 실행 상태 주기적 확인 + 강제 종료 권한 |
| **Orchestration Visibility Gap** | 실행 중 무슨 일이 일어나는지 모름 | 실시간 상태 스트리밍 + 상세 로그 |

---

## 10. Implementation Risk Analysis

### 높은 위험
| 위험 | 설명 | 대응 |
|------|------|------|
| **과금 사고** | Vertex AI 사례 재발 | billing-generating 명령 explicit confirmation 필수 |
| **권한 크리프** | 점진적 autonomy 확대 | Default=NO 원칙 엄격 적용 |
| **로그 손실** | daemon crash 시 실행 기록 유실 | append-only journal + 즉시 flush |

### 중간 위험
| 위험 | 설명 | 대응 |
|------|------|------|
| **approval fatigue** | 너무 많은 승인 요청으로 human이 무감각 | SAFE 범위 신중히 확장, batch 승인 검토 |
| **timeout 오판** | 느린 작업을 실패로 잘못 판단 | 작업 유형별 timeout 조정 |
| **Telegram rate limit** | 메시지 폭주로 알림 누락 | 메시지 throttling + fallback 채널 |

### 낮은 위험
| 위험 | 설명 | 대응 |
|------|------|------|
| **context window 초과** | 긴 실행 로그 처리 | 요약 + 핵심 정보만 Claude에 전달 |
| **encoding 오류** | 한글 경로 / 명령어 처리 | UTF-8 강제, 경로 테스트 |

---

## 11. Recommended Architecture

### 핵심 구성 요소

```
┌─────────────────────────────────────────────┐
│              Human Operator                  │
│         (Telegram Client)                    │
└─────────────────┬───────────────────────────┘
                  │ approve / cancel / query
                  ▼
┌─────────────────────────────────────────────┐
│           tg_daemon (Gateway)                │
│  ┌─────────────┐  ┌──────────────────────┐  │
│  │ Command     │  │ Approval Gate        │  │
│  │ Classifier  │  │ (TTL + token)        │  │
│  └─────────────┘  └──────────────────────┘  │
│  ┌─────────────────────────────────────────┐ │
│  │ Execution Journal (append-only)         │ │
│  └─────────────────────────────────────────┘ │
└─────────────────┬───────────────────────────┘
                  │ SAFE: 즉시 / APPROVAL: 게이트 통과 후
                  ▼
┌─────────────────────────────────────────────┐
│           Claude CLI (Executor)              │
│  - SAFE 명령 실행                            │
│  - 결과 구조화 및 요약                       │
│  - 실행 상태 보고                            │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│      Local Operational Environment           │
└─────────────────────────────────────────────┘
```

### 기술 스택 (권고)
- **tg_daemon**: Python (현행 유지)
- **Command Journal**: JSONL append-only file
- **Approval State**: in-memory + file backup
- **Telegram**: python-telegram-bot (현행 유지)
- **향후 확장**: SQLite (journal 이관 시)

---

## 12. Governance Doctrine Draft

### 핵심 원칙

**1. Human Authority는 절대적이다**
Claude는 제안하고 실행을 보조하지만, 결정권은 항상 human에게 있다.

**2. Default = NO**
명시적 승인이 없으면 SAFE 범위를 벗어난 어떤 작업도 실행되지 않는다.

**3. 가시성은 권리다**
Human operator는 언제든지 현재 실행 상태, 대기 중인 명령, 전체 실행 이력을 조회할 수 있어야 한다.

**4. 취소는 항상 가능해야 한다**
실행 중인 모든 명령은 원칙적으로 취소 가능해야 한다. 취소 불가 명령은 실행 전 human에게 명시적으로 고지한다.

**5. 과금은 명시적 확인이 필요하다**
과금 가능성이 있는 모든 작업은 예상 비용을 포함한 명시적 확인을 요구한다.

**6. 실패는 조용히 묻히지 않는다**
모든 실패, partial execution, 예외는 human에게 즉시 보고된다.

**7. Autonomy expansion은 점진적이고 명시적이다**
SAFE 범위 확장 또는 자동화 수준 증가는 human operator의 명시적 결정으로만 이루어진다.

**8. Vertex AI 교훈은 영구 반영된다**
- hidden async lifecycle 위험 인식
- operator-visible state ≠ actual backend state
- retry amplification 차단
- uncontrolled execution drift 방지

---

## 다음 단계

> 이 문서의 모든 항목에 대해 Human Operator의 검토 및 승인 후  
> implementation 단계로 진입한다.

**검토 체크리스트:**
- [ ] 1. Operational topology diagram 승인
- [ ] 2. Authority boundary model 승인
- [ ] 3. Command classification matrix 승인
- [ ] 4. Execution governance model 승인
- [ ] 5. Approval lifecycle model 승인
- [ ] 6. Observability model 승인
- [ ] 7. Audit trail model 승인
- [ ] 8. Rollback/recovery doctrine 승인
- [ ] 9. Threat model 승인
- [ ] 10. Implementation risk analysis 승인
- [ ] 11. Recommended architecture 승인
- [ ] 12. Governance doctrine draft 승인
