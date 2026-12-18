<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-banner-mobile.svg">
  <img src="assets/hero-banner.svg" width="100%" alt="Hey, I'm Varsshan. Full-stack developer and aspiring agentic AI engineer in Chennai, India. Building AI systems that understand, reason, and act.">
</picture>

<p align="center">
  <a href="#selected-projects">Projects</a> &nbsp; · &nbsp;
  <a href="#my-toolkit">Toolkit</a> &nbsp; · &nbsp;
  <a href="#learning-roadmap">Roadmap</a> &nbsp; · &nbsp;
  <a href="#connect">Contact</a>
</p>

I'm **Amirthavarsshan K (Varsshan)**, a full-stack developer in Chennai, Tamil Nadu, India. I'm studying B.Sc. Computer Science with AI & ML at Bharath Institute of Higher Education and Research (BIHER).

I coordinate and write code for [College LMS](https://github.com/BIHER-LMS/College-LMS). Designing three views of the same attendance record for students, lecturers and department heads got me interested in system architecture, access control and backend performance.

With my [Windows MCP server](https://github.com/VarsshanCoder/Custom-Computer-Use-Mcp-Server), I'm exploring how AI agents can verify desktop actions. I'm also learning about agent frameworks and memory-efficient local inference. **My 2029 goal is to become a Forward Deployed Engineer** building agentic AI products alongside their users.

<details>
<summary>Run <code>whoami</code> · My current learning goals</summary>
<br>
<img src="assets/terminal-intro.svg" width="100%" alt="My current focus is agentic AI, harness engineering, MCP servers, multi-agent orchestration and production AI systems.">
</details>

## Selected projects

<a href="https://github.com/VarsshanCoder/Swaro-Muisc-App">
<picture>
  <source media="(max-width: 600px)" srcset="assets/projects/swaro-mobile.svg">
  <img src="assets/projects/swaro.svg" width="100%" alt="SWARO · Music discovery design. Read the public Aura Music specification.">
</picture>
</a>

<a href="https://github.com/BIHER-LMS/College-LMS">
<picture>
  <source media="(max-width: 600px)" srcset="assets/projects/college-lms-mobile.svg">
  <img src="assets/projects/college-lms.svg" width="100%" alt="College LMS · Project coordinator and developer. View the academic management platform.">
</picture>
</a>

<picture>
  <source media="(max-width: 600px)" srcset="assets/projects/varsh-sandbox-mobile.svg">
  <img src="assets/projects/varsh-sandbox.svg" width="100%" alt="Varsh Sandbox · Planned workspace for isolated agent execution, tool calls and monitoring.">
</picture>

<a href="https://github.com/VarsshanCoder/JARVIS-OS-Agentic-AI-Assistant-for-Android">
<picture>
  <source media="(max-width: 600px)" srcset="assets/projects/jarvis-mobile.svg">
  <img src="assets/projects/jarvis.svg" width="100%" alt="JARVIS · Android voice assistant prototype with Kotlin and a Python backend.">
</picture>
</a>

<a href="https://github.com/VarsshanCoder/Student-OS-AI">
<picture>
  <source media="(max-width: 600px)" srcset="assets/projects/student-os-mobile.svg">
  <img src="assets/projects/student-os.svg" width="100%" alt="Student OS AI · ScholarOS study tools with notes, tutoring, flashcards and attendance.">
</picture>
</a>

<details>
<summary>Project notes and implementation status</summary>

- **[SWARO](https://github.com/VarsshanCoder/Swaro-Muisc-App)** · The public repository describes the music app under the name Aura Music. My plans include agentic search, recommendations based on listening history, weather-responsive backgrounds, playback, library management and faster streaming. I'm considering TypeScript, Node.js and Supabase alongside Flutter, Dart and AI APIs.
- **[College LMS](https://github.com/BIHER-LMS/College-LMS)** · In development. I coordinate the project and contribute code. The student, faculty and department head portals include role-based access, assignments, attendance, analytics and AI-assisted learning. The stack includes TypeScript, React, Redux, Tailwind, Node.js, Express, Prisma, PostgreSQL and Supabase.
- **Varsh Sandbox** · Planned. I want to trace each agent's decisions, tool calls and context changes during a task. I'm considering Electron, TypeScript, Python, MCP and LLM APIs.
- **[JARVIS](https://github.com/VarsshanCoder/JARVIS-OS-Agentic-AI-Assistant-for-Android)** · The Android prototype includes voice input, wake-word code and a command executor. Desktop control, browser automation and multi-agent task planning are goals.
- **[Student OS AI](https://github.com/VarsshanCoder/Student-OS-AI)** · In development as ScholarOS. The API includes tutor chat, study plans, flashcards, notes and attendance. I'm exploring assignment assistance, exam preparation and timetable management.

</details>

## My toolkit

Purple outlines mark what I'm learning. The other icons show tools and techniques I've used.

<p align="center">
  <img src="assets/skills/languages.svg" width="405" alt="Python, TypeScript, JavaScript, Dart, Kotlin, SQL, C, C++ and Java. Exploring Rust.">
  <img src="assets/skills/ai-engineering.svg" width="405" alt="PyTorch, TensorFlow, scikit-learn, NumPy, pandas, NLP and Hugging Face. Exploring LLM evaluation and advanced RAG.">
  <img src="assets/skills/agentic-ai.svg" width="405" alt="MCP, tool calls, AI agents, CrewAI, LangChain and retrieval. Exploring LangGraph and harness engineering.">
  <img src="assets/skills/infrastructure.svg" width="405" alt="Groq, Gemini and OpenAI APIs. Exploring Ollama, llama.cpp, vLLM and GGUF.">
  <img src="assets/skills/frontend.svg" width="405" alt="React, Next.js, Redux, Vite, Tailwind, HTML, CSS and Flutter. Exploring Electron.">
  <img src="assets/skills/backend.svg" width="405" alt="Node.js, Express, FastAPI, REST, Prisma, PostgreSQL and Supabase. Exploring Hono, gRPC and Auth0.">
</p>

<details>
<summary>Data, deployment and development tools</summary>

| Area | Used in my work | Learning or exploring |
| --- | --- | --- |
| Agents | LangChain, function calling, generative AI | Context engineering, agent orchestration, multi-agent systems, n8n |
| Inference | LLM APIs, machine learning | Model quantization, local LLM inference, memory optimization |
| Services and storage | WebSockets, Zod, Redis, MySQL, MongoDB | Firebase, Auth0 |
| Infrastructure | Docker, GitHub Actions, Git, GitHub, Linux | AWS S3, Vercel, Cloudflare |
| Developer tools | VS Code, Postman, Google Colab, Kaggle | Cursor, Antigravity, Claude Code, Codex, Figma, Blender |

</details>

## How I think about agents

If I ask an assistant to open a file, a successful tool call tells me the command ran. I still want the assistant to check which file is on screen before it replies. That's the verification step in this **conceptual architecture I'm exploring**.

<p align="center">
  <img src="assets/agent-architecture.svg" width="610" alt="User request to AI orchestrator, planning and reasoning, specialized agents, MCP servers and tools, memory retrieval, execution and verification, then a final response.">
</p>

## Learning roadmap

My goal is to go from building full-stack products to deploying and maintaining AI systems with users. These are my learning targets through 2029.

<picture>
  <source media="(max-width: 600px)" srcset="assets/career-roadmap-mobile.svg">
  <img src="assets/career-roadmap.svg" width="100%" alt="2026 foundations and product development. Goals for 2027 include agent engineering and evaluation, then production AI and internships in 2028, and forward deployment in 2029.">
</picture>

Longer term, I want to contribute to open-source AI infrastructure and study autonomous reasoning and AGI. I'd love to work on these problems with teams at Google, Microsoft, NVIDIA, OpenAI or Anthropic.

## GitHub activity

<a href="https://github.com/VarsshanCoder?tab=repositories">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/github-stats-mobile.svg">
    <img src="assets/github-stats.svg" width="100%" alt="Public repositories, stars, followers, contributions, current streak, monthly activity and top languages by repository count.">
  </picture>
</a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snake-dark.svg">
  <img src="assets/snake-light.svg" width="100%" alt="Animated snake following active days in VarsshanCoder's GitHub contribution calendar.">
</picture>

<details>
<summary>Recent public activity and featured repository stats</summary>
<br>
<img src="assets/activity.svg" width="100%" alt="Recent public development events and the stars, forks and last push dates for five repositories.">

The calendar and streak use my public GitHub contribution graph. The streak includes today if I've contributed, otherwise it ends yesterday. Language counts use the primary language of each original public repository. The monthly chart includes the current month to date.

</details>

## Connect

I'm happy to compare notes on agent verification, local inference or building software for students. Reach me at [amirthavarsshan0806@gmail.com](mailto:amirthavarsshan0806@gmail.com).

<p align="center">
  <a href="https://github.com/VarsshanCoder"><img src="assets/social/github.svg" width="154" alt="GitHub"></a>
  <a href="https://www.linkedin.com/in/amirthavarsshan-k-90860341a"><img src="assets/social/linkedin.svg" width="154" alt="LinkedIn"></a>
  <a href="https://www.instagram.com/build.with_varsshan/"><img src="assets/social/instagram.svg" width="154" alt="Instagram"></a>
  <a href="mailto:amirthavarsshan0806@gmail.com"><img src="assets/social/email.svg" width="154" alt="Email"></a>
</p>

<img src="assets/footer.svg" width="100%" alt="Learning how intelligence works. Building what intelligence can do. Designed and built by Varsshan.">
