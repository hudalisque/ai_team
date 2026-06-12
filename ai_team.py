import os
import sys
import datetime

try:
    from openai import OpenAI
    import anthropic
except ImportError:
    print("오류: 필요한 패키지가 설치되지 않았습니다. 터미널에서 다음 명령어를 실행해주세요:")
    print("pip install openai anthropic python-dotenv")
    sys.exit(1)

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


# ── 제외 목록 ────────────────────────────────────────────────────────────────
EXCLUDE_DIRS = {
    'node_modules', '.git', 'dist', 'build', '__pycache__',
    '.venv', 'venv', '.next', '.nuxt', 'coverage', '.pytest_cache',
    '.idea', '.vscode', 'out', 'target', '.gradle', 'vendor'
}
EXCLUDE_FILES = {'.env', '.env.local', '.env.production', '.env.development'}
EXCLUDE_EXTENSIONS = {'.lock', '.min.js', '.min.css', '.map', '.log', '.png',
                      '.jpg', '.jpeg', '.gif', '.svg', '.ico', '.woff', '.ttf',
                      '.eot', '.mp4', '.mp3', '.zip', '.tar', '.gz'}
SOURCE_EXTENSIONS = {
    '.py', '.js', '.ts', '.jsx', '.tsx', '.java', '.go', '.cs',
    '.cpp', '.c', '.h', '.swift', '.kt', '.rb', '.php',
    '.vue', '.svelte', '.rs', '.dart', '.scala', '.md', '.json',
    '.yaml', '.yml', '.toml', '.sh', '.bat', '.ps1'
}
TOKEN_WARN_THRESHOLD = 80000  # ~80k 토큰 초과 시 경고


class SessionLogger:
    """
    Layer 1: raw_sessions/YYYY-MM-DD_HHMMSS_session.log  — append-only, full output
    Layer 2: cognitive_transcripts/YYYY-MM-DD_topic_transcript.md — human-readable reasoning archive
    """

    def __init__(self):
        self.session_time = datetime.datetime.now()
        self.session_id = self.session_time.strftime("%Y-%m-%d_%H%M%S")

        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.raw_dir = os.path.join(base_dir, "logs", "raw_sessions")
        self.cognitive_dir = os.path.join(base_dir, "logs", "cognitive_transcripts")
        os.makedirs(self.raw_dir, exist_ok=True)
        os.makedirs(self.cognitive_dir, exist_ok=True)

        raw_path = os.path.join(self.raw_dir, f"{self.session_id}_session.log")
        self.raw_file = open(raw_path, "a", encoding="utf-8")
        self.cognitive_file = None

    def start_session(self, topic):
        self._raw(f"\n{'='*60}")
        self._raw(f"SESSION START  {self.session_id}")
        self._raw(f"TOPIC: {topic}")
        self._raw(f"{'='*60}\n")

        topic_slug = topic[:40].replace(" ", "_").replace("/", "-")
        date_str = self.session_time.strftime("%Y-%m-%d")
        cognitive_path = os.path.join(
            self.cognitive_dir, f"{date_str}_{topic_slug}_transcript.md"
        )
        self.cognitive_file = open(cognitive_path, "a", encoding="utf-8")

        ts = self.session_time.strftime("%Y-%m-%d %H:%M:%S")
        self.cognitive_file.write(f"# Cognitive Transcript — {topic}\n\n")
        self.cognitive_file.write(
            f"**Session ID:** `{self.session_id}`  \n**Started:** {ts}  \n\n---\n\n"
        )
        self.cognitive_file.flush()

    def _raw(self, text):
        ts = datetime.datetime.now().strftime("%H:%M:%S")
        self.raw_file.write(f"[{ts}] {text}\n")
        self.raw_file.flush()

    def _cognitive(self, text):
        if self.cognitive_file:
            self.cognitive_file.write(text)
            self.cognitive_file.flush()

    def log(self, text):
        self._raw(text)

    def log_agent(self, agent, section, content):
        self._raw(f"\n--- AGENT: {agent} | {section} ---\n{content}\n")
        ts = datetime.datetime.now().strftime("%H:%M")
        self._cognitive(f"## [{ts}] {agent} — {section}\n\n{content}\n\n---\n\n")

    def log_decision(self, label, detail=""):
        self._raw(f"\n[HUMAN DECISION] {label}  {detail}")
        ts = datetime.datetime.now().strftime("%H:%M")
        self._cognitive(f"## [{ts}] Human Decision: {label}\n\n")
        if detail:
            self._cognitive(f"> {detail}\n\n")
        self._cognitive("---\n\n")

    def log_deferred(self):
        self._raw("\n[STATE: DEFERRED] Execution deferred by human authority.")
        ts = datetime.datetime.now().strftime("%H:%M")
        self._cognitive(
            f"## [{ts}] Execution Deferred\n\n"
            "> **Status:** Planning complete. Execution deferred by human.  \n"
            "> Resume by loading this cognitive transcript and the matching raw session log.\n\n---\n\n"
        )

    def end_session(self, status="COMPLETED"):
        self._raw(f"\n{'='*60}")
        self._raw(f"SESSION END  {self.session_id} — {status}")
        self._raw(f"{'='*60}\n")
        self.raw_file.close()
        if self.cognitive_file:
            end_ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self._cognitive(f"---\n\n*Session ended: {end_ts} — {status}*\n")
            self.cognitive_file.close()


# ── Agent 백엔드 설정 ──────────────────────────────────────────────────────
# CLAUDE_BACKEND 환경변수로 제어:
#   "api"    → Anthropic API 직접 호출 (유료, 자동화/무인 파이프라인용)
#   "manual" → 프롬프트 출력 후 사용자가 Claude Code에서 실행 후 붙여넣기 (구독 활용, 무료)
#
# 전환 방법:
#   .env 에 CLAUDE_BACKEND=api    또는
#   .env 에 CLAUDE_BACKEND=manual
#
# 기본값: manual (Claude Code 구독 활용, 추가 비용 없음)
CLAUDE_BACKEND = os.environ.get("CLAUDE_BACKEND", "manual")


# ── API 호출 ────────────────────────────────────────────────────────────────
def ask_gpt(prompt, system_prompt="You are an expert software architect."):
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content


def ask_claude(prompt, system_prompt="You are an expert senior software developer."):
    if CLAUDE_BACKEND == "manual":
        # Claude Code(구독) 사용 모드 — 프롬프트를 출력하고 사용자가 붙여넣기
        print("\n" + "="*60)
        print("[ Claude Code에 아래 프롬프트를 붙여넣고 응답을 복사하세요 ]")
        print("="*60)
        print(f"[System]\n{system_prompt}\n\n[Prompt]\n{prompt}")
        print("="*60)
        lines = []
        print("\nClaude Code 응답을 붙여넣으세요. 입력 완료 후 빈 줄에서 Enter 두 번:")
        while True:
            line = input()
            if line == "":
                if lines and lines[-1] == "":
                    break
            lines.append(line)
        return "\n".join(lines[:-1] if lines and lines[-1] == "" else lines)
    else:
        # API 모드 — Anthropic API 직접 호출 (ANTHROPIC_API_KEY 필요)
        client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=4000,
            system=system_prompt,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.content[0].text


# ── 파일 수집 (소스코드 분석 모드용) ────────────────────────────────────────
def collect_source_files(project_path):
    collected = []
    for root, dirs, files in os.walk(project_path):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for fname in files:
            if fname in EXCLUDE_FILES:
                continue
            _, ext = os.path.splitext(fname)
            if ext.lower() in EXCLUDE_EXTENSIONS:
                continue
            if ext.lower() not in SOURCE_EXTENSIONS:
                continue
            full_path = os.path.join(root, fname)
            rel_path = os.path.relpath(full_path, project_path)
            try:
                with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                collected.append({'path': rel_path, 'content': content})
            except Exception:
                pass
    return collected


def build_code_context(files):
    parts = []
    for f in files:
        parts.append(f"### 📄 {f['path']}\n```\n{f['content']}\n```")
    return "\n\n".join(parts)


def estimate_tokens(text):
    return len(text) // 4


def save_analysis_report(logger, project_name, agent_a_name, agent_b_name,
                          a_analysis, b_review, a_response, final_report, final_choice):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    reports_dir = os.path.join(base_dir, "logs", "analysis_reports")
    os.makedirs(reports_dir, exist_ok=True)

    date_str = datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    safe_name = project_name.replace("/", "-").replace("\\", "-")[:30]
    report_path = os.path.join(reports_dir, f"{date_str}_{safe_name}_report.md")

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(f"# 소스코드 분석 보고서 — {project_name}\n\n")
        f.write(f"**분석일시**: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  \n")
        f.write(f"**Agent A (분석)**: {agent_a_name}  \n")
        f.write(f"**Agent B (검증)**: {agent_b_name}  \n")
        f.write(f"**최종 채택**: {final_choice}  \n\n---\n\n")
        f.write(f"## 1. {agent_a_name}의 초기 분석 (A안)\n\n{a_analysis}\n\n---\n\n")
        f.write(f"## 2. {agent_b_name}의 검증 의견 (B안)\n\n{b_review}\n\n---\n\n")
        f.write(f"## 3. {agent_a_name}의 재검토 (B 의견 수신 후)\n\n{a_response}\n\n---\n\n")
        f.write(f"## 4. 최종 보고서 ({final_choice})\n\n{final_report}\n")

    print(f"\n📄 보고서 저장됨: {report_path}")
    logger.log(f"REPORT SAVED: {report_path}")
    return report_path


# ── 소스코드 분석 모드 ────────────────────────────────────────────────────────
def run_analysis_mode(logger):
    print("\n" + "="*50)
    print("🔍 소스코드 분석 모드")
    print("="*50)

    # 1. 프로젝트 경로
    project_path = input("\n분석할 프로젝트 폴더 경로를 입력하세요:\n> ").strip().strip('"')
    if not os.path.isdir(project_path):
        print(f"❌ 경로를 찾을 수 없습니다: {project_path}")
        return
    project_name = os.path.basename(project_path)

    # 2. Agent A / B 선택
    print("\nAgent A (분석 담당)를 선택하세요:")
    print("  1. GPT-4o")
    print("  2. Claude")
    a_choice = input("> ").strip()
    if a_choice not in ("1", "2"):
        print("❌ 잘못된 입력입니다.")
        return

    if a_choice == "1":
        agent_a_name, agent_b_name = "GPT", "Claude"
        ask_a = ask_gpt
        ask_b = ask_claude
        sys_a = "You are an expert software architect analyzing source code."
        sys_b = "You are an expert senior software developer doing peer review."
    else:
        agent_a_name, agent_b_name = "Claude", "GPT"
        ask_a = ask_claude
        ask_b = ask_gpt
        sys_a = "You are an expert senior software developer analyzing source code."
        sys_b = "You are an expert software architect doing peer review."

    print(f"\n  Agent A (분석): {agent_a_name}")
    print(f"  Agent B (검증): {agent_b_name}")

    logger.start_session(f"[분석] {project_name}")
    logger.log(f"PROJECT: {project_path} | A={agent_a_name} | B={agent_b_name}")

    # 3. 파일 수집
    print("\n[파일 수집 중...]")
    files = collect_source_files(project_path)
    if not files:
        print("❌ 분석 가능한 소스 파일이 없습니다.")
        return

    code_context = build_code_context(files)
    estimated_tokens = estimate_tokens(code_context)

    print(f"\n수집된 파일 {len(files)}개 (추정 토큰: ~{estimated_tokens:,}):")
    for f in files:
        print(f"  {f['path']}")

    if estimated_tokens > TOKEN_WARN_THRESHOLD:
        print(f"\n⚠️  추정 토큰({estimated_tokens:,})이 권장 한도(80,000)를 초과합니다.")
        print("   일부 파일이 분석에서 제외되거나 응답 품질이 저하될 수 있습니다.")

    confirm = input("\n이 파일들을 분석하겠습니까? (y/n): ").strip().lower()
    if confirm != 'y':
        logger.end_session("CANCELLED")
        return

    logger.log(f"FILES APPROVED: {len(files)} files, ~{estimated_tokens} tokens")

    # 4. Round 1 — Agent A 초기 분석
    print(f"\n[Round 1: {agent_a_name}가 소스코드를 분석합니다...]")
    a_prompt = (
        f"다음은 '{project_name}' 프로젝트의 소스코드야.\n"
        f"아래 항목을 포함해 상세히 분석해줘:\n"
        f"1. 전체 아키텍처 및 구조\n"
        f"2. 주요 모듈/컴포넌트 역할\n"
        f"3. 코드 품질 및 패턴\n"
        f"4. 잠재적 이슈 또는 개선 포인트\n"
        f"5. 기술 스택 및 의존성\n\n"
        f"[소스코드]\n{code_context}"
    )
    a_analysis = ask_a(a_prompt, sys_a)
    print("\n" + "-"*30 + f" [{agent_a_name}의 초기 분석 (A안)] " + "-"*30)
    print(a_analysis)
    print("-" * 80)
    logger.log_agent(agent_a_name, "Initial Analysis (A안)", a_analysis)

    # 5. Round 2 — Agent B 검증 (코드 + A 분석 함께 참조)
    print(f"\n[Round 2: {agent_b_name}가 원본 코드와 {agent_a_name}의 분석을 함께 검토합니다...]")
    b_prompt = (
        f"아래는 '{project_name}' 프로젝트에 대한 {agent_a_name}의 분석 결과야.\n"
        f"원본 소스코드를 직접 보면서 {agent_a_name}의 분석을 검증해줘.\n\n"
        f"다음 관점에서 의견을 제시해줘:\n"
        f"- {agent_a_name} 분석에서 동의하는 부분\n"
        f"- 동의하지 않거나 다르게 보는 부분 (이유 포함)\n"
        f"- {agent_a_name}가 놓친 중요한 사항\n"
        f"- 추가로 주목해야 할 포인트\n\n"
        f"[{agent_a_name}의 분석]\n{a_analysis}\n\n"
        f"[원본 소스코드]\n{code_context}"
    )
    b_review = ask_b(b_prompt, sys_b)
    print("\n" + "-"*30 + f" [{agent_b_name}의 검증 의견 (B안)] " + "-"*30)
    print(b_review)
    print("-" * 80)
    logger.log_agent(agent_b_name, "Peer Review (B안)", b_review)

    # 6. Round 3 — Agent A가 B 피드백 수신 후 재검토
    print(f"\n[Round 3: {agent_a_name}가 {agent_b_name}의 검증 의견을 검토합니다...]")
    a_response_prompt = (
        f"{agent_b_name}가 네 분석에 대해 다음과 같은 검증 의견을 제시했어.\n"
        f"B의 의견을 검토하고 네 입장을 밝혀줘:\n"
        f"- 동의하는 부분과 이유\n"
        f"- 동의하지 않는 부분과 반론\n"
        f"- B의 의견을 반영해 수정할 부분\n\n"
        f"[{agent_b_name}의 검증 의견]\n{b_review}\n\n"
        f"[참고: 원본 소스코드]\n{code_context}"
    )
    a_response = ask_a(a_response_prompt, sys_a)
    print("\n" + "-"*30 + f" [{agent_a_name}의 재검토] " + "-"*30)
    print(a_response)
    print("-" * 80)
    logger.log_agent(agent_a_name, "Response to B's Review", a_response)

    # 7. 사용자 + A 논의 루프
    print(f"\n{'='*20} [논의 단계: {agent_a_name}에게 추가 질문 가능] {'='*20}")
    print("A안, B안, A-2안 결정 전에 궁금한 점을 Agent A에게 물어볼 수 있습니다.")

    discussion_history = []
    while True:
        print("\n  1. Agent A에게 추가 질문")
        print("  2. 최종 결정으로 이동")
        disc_choice = input("\n선택 (1/2): ").strip()

        if disc_choice == "1":
            question = input(f"\n{agent_a_name}에게 질문:\n> ")
            logger.log_decision("User Question", question)
            q_prompt = (
                f"사용자가 분석과 관련해 추가 질문을 했어:\n'{question}'\n\n"
                f"지금까지의 분석 컨텍스트를 바탕으로 답변해줘.\n\n"
                f"[네 초기 분석]\n{a_analysis}\n\n"
                f"[{agent_b_name}의 검증]\n{b_review}\n\n"
                f"[네 재검토]\n{a_response}"
            )
            q_answer = ask_a(q_prompt, sys_a)
            print(f"\n[{agent_a_name}의 답변]\n{q_answer}")
            logger.log_agent(agent_a_name, f"Discussion: {question[:40]}", q_answer)
            discussion_history.append((question, q_answer))

        elif disc_choice == "2":
            break
        else:
            print("❌ 1 또는 2를 입력하세요.")

    # 8. 최종 결정
    print(f"\n{'='*20} [최종 결정] {'='*20}")
    print(f"  1. A안  — {agent_a_name}의 원본 분석 채택")
    print(f"  2. B안  — {agent_b_name}의 검증 의견 채택")
    print(f"  3. A-2안 — {agent_b_name} 의견을 반영한 {agent_a_name}의 수정 분석")
    print(f"  4. 보류 — 아티팩트 저장 후 종료")
    final_choice_input = input("\n선택 (1/2/3/4): ").strip()

    final_report = ""
    final_choice_label = ""

    if final_choice_input == "1":
        final_choice_label = "A안"
        final_report = a_analysis
        logger.log_decision("Final: A안", f"{agent_a_name} original analysis adopted")

    elif final_choice_input == "2":
        final_choice_label = "B안"
        final_report = b_review
        logger.log_decision("Final: B안", f"{agent_b_name} review adopted")

    elif final_choice_input == "3":
        instructions = input("\nA-2안 작성 지시사항 (빈칸이면 B 의견 전체 반영):\n> ").strip()
        final_choice_label = "A-2안"
        logger.log_decision("Final: A-2안", instructions or "전체 반영")
        print(f"\n[{agent_a_name}가 {agent_b_name}의 의견을 반영해 최종 보고서를 작성합니다...]")
        a2_prompt = (
            f"{agent_b_name}의 검증 의견과 네 재검토를 바탕으로, "
            f"수정된 최종 분석 보고서를 작성해줘.\n"
            + (f"추가 지시사항: {instructions}\n\n" if instructions else "\n")
            + f"[{agent_b_name}의 검증 의견]\n{b_review}\n\n"
            f"[네 재검토]\n{a_response}"
        )
        final_report = ask_a(a2_prompt, sys_a)
        print(f"\n[최종 보고서 (A-2안)]\n{final_report}")
        logger.log_agent(agent_a_name, "Final Report (A-2안)", final_report)

    elif final_choice_input == "4":
        logger.log_decision("Defer", "Analysis deferred")
        logger.log_deferred()
        logger.end_session("DEFERRED")
        print("\n📋 분석 아티팩트가 저장되었습니다.")
        return

    else:
        print("❌ 잘못된 입력입니다.")
        logger.end_session("ERROR")
        return

    # 9. 보고서 저장
    if final_choice_input in ("1", "2"):
        final_report = a_analysis if final_choice_input == "1" else b_review

    save_analysis_report(
        logger, project_name, agent_a_name, agent_b_name,
        a_analysis, b_review, a_response, final_report, final_choice_label
    )
    logger.end_session("COMPLETED")
    print(f"\n✅ 분석 완료! 최종 채택: {final_choice_label}")


# ── 코드 생성 모드 (기존) ─────────────────────────────────────────────────────
def run_generation_mode(logger):
    user_task = input("\n어떤 프로그램을 만들고 싶으신가요?\n(예: 웹크롤링 후 엑셀로 저장하는 파이썬 스크립트)\n> ")

    logger.start_session(user_task)
    logger.log(f"USER TASK: {user_task}")

    if user_task.lower().startswith("@gpt"):
        prompt = user_task.split(maxsplit=1)[1] if len(user_task.split(maxsplit=1)) > 1 else ""
        print("\n[GPT에게 전달 중...]")
        result = ask_gpt(prompt)
        print(result)
        logger.log_agent("GPT", "Direct Query", result)
        logger.end_session("DIRECT_QUERY")
        return
    elif user_task.lower().startswith("@claude"):
        prompt = user_task.split(maxsplit=1)[1] if len(user_task.split(maxsplit=1)) > 1 else ""
        print("\n[Claude에게 전달 중...]")
        result = ask_claude(prompt)
        print(result)
        logger.log_agent("Claude", "Direct Query", result)
        logger.end_session("DIRECT_QUERY")
        return

    print("\n[1단계: ChatGPT가 초기 설계를 진행합니다...]")
    logger.log("STAGE 1: GPT architecture design")
    gpt_design = ask_gpt(
        f"다음 요구사항을 바탕으로 프로그램의 시스템 아키텍처와 설계도를 단계별로 자세히 작성해줘.\n요구사항: {user_task}"
    )
    print("\n" + "-"*30 + " [ChatGPT의 초기 설계] " + "-"*30)
    print(gpt_design)
    print("-" * 80 + "\n")
    logger.log_agent("GPT", "Architecture Design", gpt_design)

    print("[2단계: Claude가 설계를 검토하고 구현 제안을 합니다...]")
    logger.log("STAGE 2: Claude implementation review")
    claude_review_prompt = (
        f"다음은 GPT가 작성한 초기 설계도야. 이 설계를 검토하고, 어떤 라이브러리와 방식으로 구현하는 것이 가장 좋을지 "
        f"너의 의견과 구체적인 구현 계획을 제안해줘.\n\n[GPT 설계도]\n{gpt_design}"
    )
    claude_proposal = ask_claude(claude_review_prompt)
    print("\n" + "-"*30 + " [Claude의 구현 제안] " + "-"*30)
    print(claude_proposal)
    print("-" * 80 + "\n")
    logger.log_agent("Claude", "Implementation Proposal", claude_proposal)

    session_status = "COMPLETED"

    while True:
        print("\n" + "="*20 + " [인간 개입: 최종 판결 대기] " + "="*20)
        print("1. 승인 (Claude에게 이 제안대로 코딩 지시)")
        print("2. ChatGPT에게 Claude의 제안 검증받기 (Cross-check)")
        print("3. 수동 피드백 (Claude에게 직접 수정 지시)")
        print("4. 구현 보류 — 플래닝 아티팩트 저장 후 종료")
        choice = input("\n메뉴를 선택해주세요 (1/2/3/4): ").strip()

        if choice == "1":
            logger.log_decision("Approve", "Proceeding to final implementation")
            print("\n[3단계: Claude가 최종 코딩을 시작합니다...]")
            logger.log("STAGE 3: Claude final coding")
            claude_code_prompt = (
                f"내가 너의 제안을 승인했어. 이제 다음 설계와 너의 제안을 바탕으로 완성된 전체 코드를 작성해줘. "
                f"코드는 복사하기 쉽게 마크다운으로 제공해줘.\n\n[GPT 설계도]\n{gpt_design}\n\n[너의 제안]\n{claude_proposal}"
            )
            final_code = ask_claude(claude_code_prompt)
            print("\n" + "-"*30 + " [Claude의 최종 완성 코드] " + "-"*30)
            print(final_code)
            print("-" * 80 + "\n")
            logger.log_agent("Claude", "Final Implementation Code", final_code)
            print("🎉 모든 작업이 완료되었습니다!")
            break

        elif choice == "2":
            logger.log_decision("Cross-check", "GPT validating Claude's proposal")
            print("\n[Cross-check: ChatGPT에게 Claude의 제안이 타당한지 묻습니다...]")
            logger.log("CROSS-CHECK: GPT validating Claude proposal")
            gpt_check_prompt = (
                f"내가 처음에 이런 요구사항을 줬고({user_task}), 네가 설계도를 짜줬잖아. "
                f"그걸 바탕으로 Claude가 다음과 같은 구현 방식을 제안했어.\n\n[Claude의 제안]\n{claude_proposal}\n\n"
                f"원작자인 네 입장에서 볼 때 Claude의 제안이 타당한지, 보안이나 효율성, 라이브러리 선택에 문제가 없는지 날카롭게 검증해줘."
            )
            gpt_opinion = ask_gpt(gpt_check_prompt)
            print("\n" + "-"*30 + " [ChatGPT의 검증 의견] " + "-"*30)
            print(gpt_opinion)
            print("-" * 80 + "\n")
            logger.log_agent("GPT", "Cross-check Validation", gpt_opinion)
            print("💡 이제 양쪽의 의견을 모두 들으셨습니다. 1번이나 3번을 선택해 최종 판결을 내려주세요.")

        elif choice == "3":
            feedback = input("\nClaude에게 전달할 피드백(수정 지시사항)을 자유롭게 입력하세요:\n> ")
            logger.log_decision("Manual Feedback", feedback)
            print("\n[Claude가 지시사항을 반영하여 수정안을 다시 작성 중입니다...]")
            logger.log("STAGE: Claude revising proposal")
            claude_proposal = ask_claude(
                f"내가 방금 너의 제안에 대해 다음과 같은 피드백을 줬어: '{feedback}'. "
                f"이 피드백을 반영해서 다시 구현 제안을 해줘.\n\n이전 제안: {claude_proposal}"
            )
            print("\n" + "-"*30 + " [Claude의 수정된 구현 제안] " + "-"*30)
            print(claude_proposal)
            print("-" * 80 + "\n")
            logger.log_agent("Claude", "Revised Implementation Proposal", claude_proposal)

        elif choice == "4":
            logger.log_decision("Defer Execution", "Human deferred implementation. Planning artifact preserved.")
            logger.log_deferred()
            session_status = "DEFERRED"
            print("\n📋 플래닝 아티팩트가 저장되었습니다. 구현은 나중에 재개할 수 있습니다.")
            break

        else:
            print("❌ 잘못된 입력입니다. 1, 2, 3, 4 중에서 선택해주세요.")

    logger.end_session(session_status)


# ── 메인 ─────────────────────────────────────────────────────────────────────
def main():
    if not os.environ.get("OPENAI_API_KEY") or not os.environ.get("ANTHROPIC_API_KEY"):
        print("오류: '.env' 파일에 OPENAI_API_KEY 와 ANTHROPIC_API_KEY 를 설정해주세요!")
        return

    logger = SessionLogger()

    print("\n" + "="*50)
    print("🚀 AI 개발팀 (GPT & Claude) 가동")
    print("="*50)
    print("\n모드를 선택하세요:")
    print("  1. 새 코드 생성  (GPT 설계 → Claude 구현)")
    print("  2. 소스코드 분석 (A 분석 → B 검증 → 사용자 결정)")
    mode = input("\n선택 (1/2): ").strip()

    if mode == "2":
        run_analysis_mode(logger)
    elif mode == "1":
        run_generation_mode(logger)
    else:
        print("❌ 1 또는 2를 입력하세요.")
        logger.end_session("ERROR")


if __name__ == "__main__":
    main()
