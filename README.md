<!-- Keep "prefers-color-scheme:dark" unspaced in the max-width sources. For readers who fix GitHub's theme,
     GitHub rewrites the spaced form to match at any width, so desktops would get the compact panels. -->
<p align="center">
  <a href="https://akankshcaimi.github.io/akanksh-caimi-portfolio/threshold/">
    <picture>
      <source media="(max-width: 900px) and (prefers-color-scheme:dark)" srcset="assets/hero-dark-mobile.svg">
      <source media="(max-width: 900px)" srcset="assets/hero-light-mobile.svg">
      <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
      <img src="assets/hero-light.svg" alt="Akanksh Caimi, Applied AI and Software Engineer. MSc Applied Artificial Intelligence, University of Warwick, 2025-26. B.Tech Computer Science and Engineering, IIT Ropar, 2021-25.">
    </picture>
  </a>
</p>

I build AI systems and the software around them. My MSc research was on the mitigation of hallucination in LLMs. I like building things end to end: fine-tuning and evaluation pipelines for LLMs, full-stack web apps, and real-time multiplayer games.

<a href="https://www.linkedin.com/in/akanksh-caimi/"><img src="assets/link-linkedin.svg" height="38" alt="LinkedIn"></a>&nbsp;
<a href="https://akankshcaimi.github.io/akanksh-caimi-portfolio/threshold/"><img src="assets/link-portfolio.svg" height="38" alt="Portfolio"></a>

## Tech stack

<p align="center">
  <a href="#tech-stack">
    <picture>
      <source media="(max-width: 1000px) and (prefers-color-scheme:dark)" srcset="assets/stack-dark-mobile.svg">
      <source media="(max-width: 1000px)" srcset="assets/stack-light-mobile.svg">
      <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
      <img src="assets/stack-light.svg" alt="Languages: Python, TypeScript, JavaScript, Go, Java, C++, C, Bash. AI and ML: PyTorch, Hugging Face, LangChain, TensorFlow, Keras, scikit-learn, OpenCV, Jupyter. Frontend: React, React Native, Expo, Vue.js, Next.js, Tailwind CSS, Vite, shadcn/ui. Backend: Flask, Django, Node.js, Express, Socket.IO, WebRTC, Gunicorn, Sentry. Data: PostgreSQL, Redis, SQLite, MongoDB, Firebase, Neon, pandas, NumPy. Cloud and CI: Docker, Google Cloud, Azure, AWS, Git, GitHub Actions, pytest, Vitest. Learning next: LangGraph, MCP, CrewAI, Pydantic, FastAPI, Kubernetes, Terraform, MLflow.">
    </picture>
  </a>
</p>

## Projects

### LLM hallucination mitigation

<code>Python</code> <code>PyTorch</code> <code>Transformers</code> <code>PEFT</code> <code>LoRA</code> <code>bitsandbytes</code> <code>Datasets</code>

<p align="center">
  <a href="https://github.com/AkankshCaimi/LLM-Abstention-Tuning">
    <picture>
      <source media="(max-width: 1000px) and (prefers-color-scheme:dark)" srcset="assets/arch-abstention-dark-mobile.svg">
      <source media="(max-width: 1000px)" srcset="assets/arch-abstention-light-mobile.svg">
      <source media="(prefers-color-scheme: dark)" srcset="assets/arch-abstention-dark.svg">
      <img src="assets/arch-abstention-light.svg" alt="Pipeline: TriviaQA questions, eight sampled answers each, graded by Qwen2.5-32B, turned into threshold-conditioned pairs, used for LoRA fine-tuning, then evaluated at 12 thresholds. At t = 0.9 the error rate is 3.0% tuned against 18.2% untuned for Mistral-7B, 1.6% against 11.6% for Llama-3.1-8B, and 4.6% against 24.2% for Gemma-2-9B.">
    </picture>
  </a>
</p>

- **Method:** threshold-conditioned SFT. The target is the answer when the base model’s sampled accuracy p reaches the prompt’s confidence threshold t, and “I don’t know.” when it doesn’t.
- **Training:** LoRA (r = 16, α = 32, all linear layers) on Mistral-7B, Llama-3.1-8B and Gemma-2-9B, with bf16, gradient checkpointing and completion-only loss.
- **Evaluation:** a 4-bit Qwen2.5-32B LLM judge (Cohen’s κ = 0.864 against Gemini, inverse-probability weighted, with 10,000 paired bootstrap resamples), then exact McNemar tests of tuned against untuned answers.
- **Result:** at t = 0.9, error on 500 held-out TriviaQA questions is 1.6–4.6% tuned against 11.6–24.2% untuned, at 38–&#8288;54% coverage (71–94% untuned).

MSc dissertation. [Code and results](https://github.com/AkankshCaimi/LLM-Abstention-Tuning)

### Community-centre booking platform

<code>React&nbsp;19</code> <code>Vite</code> <code>Tailwind&nbsp;CSS</code> <code>Python</code> <code>Flask</code> <code>PostgreSQL</code> <code>Docker</code> <code>Google&nbsp;Cloud&nbsp;Run</code> <code>GitHub&nbsp;Actions</code>

<p align="center">
  <a href="https://github.com/AkankshCaimi/community-centre-website">
    <picture>
      <source media="(max-width: 1000px) and (prefers-color-scheme:dark)" srcset="assets/arch-booking-dark-mobile.svg">
      <source media="(max-width: 1000px)" srcset="assets/arch-booking-light-mobile.svg">
      <source media="(prefers-color-scheme: dark)" srcset="assets/arch-booking-dark.svg">
      <img src="assets/arch-booking-light.svg" alt="Architecture: a React 19 client calls a Flask API on Google Cloud Run over /api/v1, which uses psycopg 3 to reach PostgreSQL on Neon. Cloud Scheduler starts hourly Cloud Run jobs from the same Docker image. PostgreSQL enforces one booking per day with a GiST exclusion constraint. GitHub Actions lints, tests and builds the image on every pull request.">
    </picture>
  </a>
</p>

- **API:** Flask 3.1 under `/api/v1`, layered into routes, services and repositories over psycopg 3, with per-IP rate limiting.
- **Data integrity:** a GiST exclusion constraint on a generated `daterange` rules out double bookings, and submissions serialise on a transaction-level advisory lock.
- **Background jobs:** Cloud Scheduler starts hourly Cloud Run jobs that auto-decline stale requests and purge personal data, claiming rows with `FOR UPDATE SKIP LOCKED`.
- **Security:** Argon2id password hashes, session tokens stored as SHA-256 hashes, and `Secure`, `HttpOnly`, `SameSite=Strict` cookies.

Full-stack project, in development. [Code](https://github.com/AkankshCaimi/community-centre-website)

### Chinatown: real-time multiplayer board game

<code>JavaScript</code> <code>Firebase&nbsp;Realtime&nbsp;Database</code> <code>Firebase&nbsp;Auth</code> <code>Web&nbsp;Crypto&nbsp;API</code> <code>GitHub&nbsp;Pages</code>

<p align="center">
  <a href="https://akankshcaimi.github.io/Chinatown-Board-Game/">
    <picture>
      <source media="(max-width: 1000px) and (prefers-color-scheme:dark)" srcset="assets/arch-chinatown-dark-mobile.svg">
      <source media="(max-width: 1000px)" srcset="assets/arch-chinatown-light-mobile.svg">
      <source media="(prefers-color-scheme: dark)" srcset="assets/arch-chinatown-dark.svg">
      <img src="assets/arch-chinatown-light.svg" alt="Architecture: a player&#x27;s action is validated by legal(state, action) and pushed to an ordered log in Firebase Realtime Database. Every client receives the log through onValue, replays it from the seed with a pure reducer, and renders the same state.">
    </picture>
  </a>
</p>

- **State:** event-sourced. A pure reducer replays an ordered action log over a seed, so undo, saves and multiplayer sync share one code path.
- **Concurrency:** clients append with `push()` and replay the same log in the same order, skipping actions that are no longer legal, so simultaneous moves converge.
- **Rooms:** seats are claimed with `runTransaction()`. Presence uses `onDisconnect()` and a 10-second heartbeat, with host failover after 45 seconds.
- **Randomness:** `crypto.getRandomValues()` with rejection sampling, recorded in each action so every replay is deterministic.

Free-time project. [Play it](https://akankshcaimi.github.io/Chinatown-Board-Game/) or read the [code](https://github.com/AkankshCaimi/Chinatown-Board-Game).
