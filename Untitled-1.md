## 작업 메모 — 2026-05-28 HH:mm

### 작업 내용
- OPAL + Flow 기반 ParkShow production pipeline 재검토 과정에서 모델별 역할 분리 원칙을 정리함.
- Claude / Gemini / OPAL / Flow / Human의 역할을 구분하고, 모델 간 연결 지점을 자동 파이프라인이 아니라 handoff boundary로 보는 방향을 확정함.
- Gemini/OPAL은 시각적 해석에 강하지만 과도한 harness를 주면 성능이 둔해질 수 있다는 관찰을 반영함.
- Claude는 prompt grammar 분석, 구조화, 가드레일, handoff artifact 작성에 적합하다는 방향으로 정리함.

### 관련 파일
- production/docs/production_language/notes/model_role_handoff_working_note.md
- production/docs/production_language/canonical_prompt_style_notes.md
- production/docs/production_language/short_test_plan.md
- parkshow_prompt (EP02)canonical.md
- parkshow_ep02_prompt_canonical.md

### 결정 사항
- 이 내용은 정식 doctrine이 아니라 working note로 관리함.
- 공유 대상은 내부로 제한함: Claude, production pipeline / OPAL+Flow 방, Notion 작업 메모.
- 외부 공유나 정식 doctrine 승격은 30~60초 controlled test 이후 판단함.
- 기본 역할 분리 원칙:
  - Claude = rails / structure / safety / audit
  - Gemini·OPAL = visual interpretation / generative translation
  - Flow = rendering / platform execution
  - Human = final judgment / editorial authority

### 문제 / 리스크
- Claude가 구조화 작업을 하다가 과잉 이론화 또는 workflow 재설계로 흐를 위험이 있음.
- Gemini/OPAL에 과도한 harness를 주면 영상적 감각이 약해질 수 있음.
- 모델이 바뀌는 handoff 지점에서 output format mismatch, interpretation drift, version confusion이 발생할 수 있음.
- 현재 원칙은 아직 검증된 doctrine이 아니라 다음 OPAL + Flow controlled test에서 확인해야 할 working assumption임.

### 다음 액션
- Claude에게 canonical prompt 2개 기반으로 `canonical_prompt_style_notes.md` 작성 지시.
- 이후 script와 canonical prompt를 함께 사용해 `script_to_clip_prompt_meta_prompt.md` 초안 작성 여부 검토.
- OPAL/Gemini에서 짧은 대본 구간으로 script-to-clip prompt 변환을 테스트.
- Flow에서 canonical image reference 기반으로 소량 clip 생성 후 CapCut에서 audio-first coherence 확인.