# YC Fall 2026 - Pattern Tutorial

_A guide to thinking like a YC founder. Each pattern takes 4-5 companies from this batch that share one idea, explains why YC funds it, and shows how you could find and build your own version._

> Note: "why YC funds it" is inferred from public company descriptions. YC does not publish its reasons.

---

## How to use this tutorial

1. **Read one pattern at a time.** Don't skim all 10.
2. For each pattern, **open 2 of the company websites** and read their homepage. Ask: *who pays, for what, and why now?*
3. **Do the exercise** at the end of the pattern. Write your answers down.
4. After 3-4 patterns, go to [The idea framework](#the-idea-framework-use-it-on-any-pattern) at the bottom and run your own idea through it.

Each pattern answers the same questions:

| Section | Question it answers |
|---|---|
| The pattern | What do these companies have in common? |
| Why now | Why is this possible or urgent *today* and not 3 years ago? |
| Why YC funds it | What makes it a good startup bet? |
| Why it's useful to you | What can you take from it as a builder? |
| How to find an idea like this | Questions that lead you to your own version |
| How to build it right | First steps, first customer, what to avoid |
| What to learn | The skills you need, and how to learn them |
| Exercise | A small task to make it stick |

---

## Pattern 1: Run the back office of one boring industry

| Company | Website | What it does |
|---|---|---|
| Asakana | [asakana.co](https://www.asakana.co/) | Turns restaurant orders from texts, emails and photos into ERP entries for food distributors |
| Praxis | [runpraxis.ai](https://runpraxis.ai) | Agents run law-firm operations from first inquiry to paid invoice |
| Kairos Health | [kairoshealthai.com](https://kairoshealthai.com) | An AI front desk that answers phones and handles insurance for dentists |
| Lark | [larkagents.com](https://larkagents.com) | Agents handle purchasing, forecasting and inventory for distributors |
| Covera | [covera-agents.com](https://www.covera-agents.com/) | An AI operating system for independent insurance brokers |

**The pattern:** Pick one industry and one painful, repetitive job that a person does by hand every day. Build an agent that does that job end to end.

**Why now:** LLMs can finally read messy inputs like emails, PDFs, photos and phone calls, and take actions in old software. Before 2024, every customer needed a custom integration.

**Why YC funds it:**
- The buyer already pays people to do this job, so the budget exists. You're replacing labor cost, not competing for a software budget.
- "Boring" industries have little competition and low tech adoption.
- One industry means one sales pitch, one set of integrations, and fast word of mouth.

**Why it's useful to you:** This is the most repeatable pattern in the batch. You don't need a research breakthrough, only a deep understanding of one workflow.

**How to find an idea like this:**
- Which jobs do people in your family or network do that involve **retyping, copy-pasting, chasing or calling**?
- Which industries still run on **phone, fax, email and Excel**? Examples are freight, construction, clinics, wholesale and local government.
- Search job boards for roles like "data entry", "billing specialist" or "coordinator". Each role with thousands of openings is a market.

**How to build it right:**
1. **Sit with 5-10 people who do the job.** Watch them work and write down every step.
2. Automate **one step** first, the most painful one, and deliver results by hand behind the scenes if needed ("Wizard of Oz").
3. Charge from day one, priced against the salary you save (for example 30-50% of the cost of one employee).
4. Integrate with the software they already use. Never ask them to switch.
5. Expand to the next step only after the first one works without you.

**Traps:** building a generic tool for "all SMBs", automating something the customer doesn't actually pay for, and skipping the integration work.

**What to learn:**
- Customer discovery. Read *The Mom Test* (Rob Fitzpatrick), the best short book on asking users the right questions.
- Building agents with tool calls. Do the Anthropic agent docs and build one agent that reads an email and fills a form.
- The domain itself. Read the industry's forums and trade magazines until you know their jargon.

**Exercise:** Pick one industry you have access to. Write down 3 jobs in it that involve retyping information, and estimate how many people do each job in your country.

---

## Pattern 2: AI-native services firm (sell the outcome, not the software)

| Company | Website | What it does |
|---|---|---|
| Altair Health | [altair-health.com](https://www.altair-health.com) | Takes over medical billing end to end and gets doctors paid |
| Veltha | [veltha.ai](https://veltha.ai/) | An AI-native claims administrator (TPA) for workers' comp |
| TrueMile | [truemile.ai](https://TrueMile.AI/) | An AI-operated logistics company, starting with trucking |
| Ignition Benefits | [ignitionbenefits.com](https://www.ignitionbenefits.com/) | An AI-native benefits brokerage for small companies |
| Obia | [obia.io](https://obia.io/) | An AI-native commercial real estate brokerage |

**The pattern:** Don't sell a tool to the service company. **Become the service company**, and use AI so that each employee does 5-10x more work.

**Why now:** AI can now do most of the work, but customers don't want to learn new software. They want the result: billing done, a claim closed, an office leased.

**Why YC funds it:**
- Services markets are huge, often far bigger than the software markets in the same industry.
- You capture the full fee (for example a percentage of claims or commissions), not just a SaaS subscription.
- Your margins improve as AI does more of the work, which incumbents with large human teams can't match.

**Why it's useful to you:** If you know a service business well (accounting, brokerage, logistics), you can compete with it today without inventing new technology.

**How to find an idea like this:**
- Which services do small businesses **outsource and complain about**? Bookkeeping, billing, recruiting and insurance are examples.
- Where is the fee a **percentage** (commissions, claims, collections)? A percentage fee means your revenue grows with your customer.
- Which licensed professions can a small team plus AI do? Insurance brokers, customs brokers and tax preparers are examples.

**How to build it right:**
1. Get the license or partner if the service requires one.
2. Do the work **mostly by hand at first** for 3-5 customers, with AI helping.
3. Measure the time spent on each task, then automate the biggest time sink.
4. Track gross margin per customer. It should rise every month.

**Traps:** staying a manual agency forever, running into licensing problems, and promising quality you can't deliver at scale.

**What to learn:** how the industry's economics work (fees, margins, regulation), operations and process design, and building internal tools quickly (Retool, Python scripts, agents).

**Exercise:** Pick one service your city's small businesses pay for. Find its typical fee and estimate how many hours a human spends per customer each month.

---

## Pattern 3: Computers for agents

| Company | Website | What it does |
|---|---|---|
| Boat | [boat.dev](https://boat.dev) | Cloud VMs built for "billions of agents" |
| Orgo | [orgo.ai](https://www.orgo.ai) | Secure, persistent cloud computers for AI workers (1000+ teams) |
| Maritime | [maritime.sh](https://maritime.sh/) | A managed cloud for startups that sell agents |
| Boxes.dev | [boxes.dev](https://boxes.dev) | Runs Claude Code or Codex on unlimited parallel cloud machines |
| Agent 37 | [agent37.com](https://www.agent37.com/cloud) | Persistent sandboxes preloaded with popular agents |

**The pattern:** Every new kind of worker needs its own tools. Humans needed laptops. Agents need always-on, isolated, cheap computers.

**Why now:** Coding agents and computer-use agents went mainstream. Developers now run many agents at once, for hours, and laptops can't do that.

**Why YC funds it:** This is "picks and shovels": whichever agent wins, it needs compute. Usage-based revenue grows with the whole market. There are 5 similar companies in one batch, so YC is clearly betting on the category, not on one company.

**Why it's useful to you:** It shows how to spot **second-order needs**. When a new technology grows fast, ask what it needs that doesn't exist yet.

**How to find an idea like this:** Use agents yourself every day. Write down every time you think "I wish the agent could..." or "this is annoying to set up". Each annoyance is a possible product for other agent builders.

**How to build it right:**
1. Start with one type of agent (for example coding agents) and one pain point (for example "they stop when I close my laptop").
2. Ship fast and open source a piece of it to win developer trust.
3. Compete on speed, price and developer experience. Infrastructure buyers switch quickly.

**Traps:** competing directly with AWS on raw price, and building for a market that exists only on Twitter. Check whether real teams pay.

**What to learn:** Linux, containers and virtual machines (Docker, Firecracker), cloud basics (networking, storage, costs), and how agent harnesses like Claude Code work under the hood.

**Exercise:** Run a coding agent on a real task for one hour. List 3 problems you hit that an infrastructure product could solve.

---

## Pattern 4: Trust and control layer for agents

| Company | Website | What it does |
|---|---|---|
| Stacktrace | [stacktrace.ai](https://stacktrace.ai) | Sees and controls every action an agent takes |
| Armorer Labs | [armorerlabs.com](https://armorerlabs.com) | Security testing for AI agents in regulated industries |
| Hue | [hue.run](https://hue.run/) | Turns real production runs into repeatable agent tests |
| Latent | [runlatent.ai](http://runlatent.ai/) | Catches wrong LLM answers before users see them |
| Papaya | [papaya.fyi](https://papaya.fyi/) | Continuously improves the quality of agents already in production |

**The pattern:** Companies want to deploy agents but are afraid of mistakes, security holes and cost. Whoever makes agents **safe, testable and observable** unlocks adoption.

**Why now:** Agents have moved from demos to production, where mistakes cost money. Regulated industries (banks, health, insurance) can't deploy agents without proof that they're safe.

**Why YC funds it:** Every agent company becomes a potential customer. It's the same playbook that built Datadog (monitoring) and Snyk (security) in the cloud era, repeated for agents.

**Why it's useful to you:** When a technology is powerful but risky, **the trust layer is a business**. This pattern repeats with every major technology shift.

**How to find an idea like this:** Ask companies that ship agents what stops them from giving the agent more autonomy. The answer (fear of wrong actions, data leaks, cost spikes or no audit trail) is the product.

**How to build it right:**
1. Talk to 10 teams running agents in production.
2. Solve one fear with a measurable result, such as "we caught X wrong answers" or "we cut cost by Y%".
3. Integrate in minutes with an SDK and one line of code.

**Traps:** building a dashboard nobody checks, and getting crushed by model providers that ship the same feature for free.

**What to learn:** LLM evaluation (evals), observability concepts (traces, logs, metrics), the basics of security (OWASP Top 10 for LLMs), and prompt injection attacks.

**Exercise:** Build a small agent and write 10 test cases that would catch it doing something wrong. That's your first eval suite.

---

## Pattern 5: "AI writes the code; now who tests it?"

| Company | Website | What it does |
|---|---|---|
| Composal | [composal.ai](https://composal.ai) | Agent swarms that use your product like real users to find bugs |
| Simulithic | [simulithic.com](https://simulithic.com) | AI users test your app on every device and browser |
| Aucert | [aucert.ai](https://www.aucert.ai/) | Expert agents that test mobile app releases in hours |
| OnePatch | [onepatch.dev](https://onepatch.dev) | An AI SRE that catches production incidents and drives them to resolution |
| OpenHack | [openhack.com](https://openhack.com) | An always-on AI security engineer |

**The pattern:** AI made **writing** code 10x faster. The bottleneck moved to **testing, operating and securing** it.

**Why now:** Teams ship far more code with Cursor, Claude Code and Codex, while QA, on-call and security teams didn't grow.

**Why YC funds it:** It sits on the fastest-growing workflow in tech. Every software company is a buyer, and the value is easy to measure in bugs caught and incidents resolved.

**Why it's useful to you:** It teaches **bottleneck thinking**. When one step gets 10x faster, the next step in the chain becomes the new opportunity.

**How to find an idea like this:** Draw the full pipeline of a job (idea → code → test → deploy → monitor → fix). Ask which step just got faster thanks to AI, and which step now has a pile-up.

**How to build it right:** Plug into the tools developers already use (GitHub, CI, Slack). Show results on the customer's own app within the first day. Measure false alarms, because developers drop noisy tools.

**Traps:** too many false positives, and "AI testing" that's really brittle scripts.

**What to learn:** software testing basics (unit, end-to-end, regression), CI/CD (GitHub Actions), browser automation (Playwright), and how SRE teams work (Google's free *SRE Book*).

**Exercise:** Draw the pipeline of any job you know with 6 steps. Mark which step AI sped up and which step is now the bottleneck.

---

## Pattern 6: Connect agents to the messy real world

| Company | Website | What it does |
|---|---|---|
| Pomerado | [pomerado.ai](https://www.pomerado.ai) | Turns any website into an API or MCP server for agents |
| Tilion | [tilion.com](https://tilion.com) | Unblockable, self-healing browser infrastructure for agents |
| Phone Harness | [phone-harness.com](https://phone-harness.com/) | Lets agents tap, type and scroll on your phone (3,800+ GitHub stars) |
| Ploid | [ploid.com](https://ploid.com) | People data built for agents |
| Wondersearch | [wondersearch.com](https://wondersearch.com) | Semantic search for agents, without embeddings |

**The pattern:** Agents are smart but **blind and handless** without access to data and software. These companies build the "hands and eyes": connectors, browsers, data and search.

**Why now:** MCP and tool use became standard, but most of the world's software (legacy portals, mobile apps) has no API.

**Why YC funds it:** Each agent builder needs these connectors and doesn't want to build them. Developer adoption spreads fast, and open source creates distribution (Phone Harness's GitHub stars are its proof).

**Why it's useful to you:** It's a good entry point if you're a strong developer without a domain: build a useful open-source tool, get users, then sell a hosted version.

**How to find an idea like this:** Ask which systems you wish your agent could use but can't. Common answers are government portals, bank sites, WhatsApp, and old company software.

**How to build it right:** Open source the core, measure stars and real usage, then charge for the hosted, reliable, scaled version. Reliability is the product.

**Traps:** violating websites' terms of service, and fragile scrapers that break every week.

**What to learn:** MCP (Model Context Protocol, build one MCP server), browser automation (Playwright), APIs and data pipelines, and how to grow an open-source project.

**Exercise:** Build an MCP server that gives an agent access to one website or tool you use. Then share it on GitHub.

---

## Pattern 7: Data and tools for physical AI (robots)

| Company | Website | What it does |
|---|---|---|
| Hemlock | [hemlock.inc](https://hemlock.inc) | Collects force and contact data from workers wearing EMG sensors |
| Preload | [preload.ai](https://preload.ai) | Multimodal hardware (tactile gloves, EMG) to collect robot training data |
| Runtime.si | [runtime.si](https://runtime.si/) | Tests robot policies in thousands of simulated worlds |
| Dreamscale Labs | [dreamscalelabs.com](https://dreamscalelabs.com) | Real-time cloud inference for robots |
| Silica | [silicamachines.com](https://silicamachines.com/) | Affordable actuators that sense force |

**The pattern:** Robot foundation models are where LLMs were around 2020. The bottleneck isn't the model but **data, testing, compute and hardware parts**.

**Why now:** Generalist robot models (from Physical Intelligence, Google and others) work in demos, but there's no "internet of robot data" to train them on.

**Why YC funds it:** Physical AI could be bigger than LLMs, and the infrastructure layer is still wide open. Data companies like Scale AI became huge during the last AI wave.

**Why it's useful to you:** It shows how to enter a frontier field early without building the hardest part, the model itself.

**How to find an idea like this:** Read robotics research papers (the "limitations" sections) and talk to robotics engineers. Whatever they say is missing is your product.

**How to build it right:** Partner with 1-2 robotics labs as design partners, deliver data or tools they can't get elsewhere, and price per dataset or per hour.

**Traps:** building hardware without a buyer, and data nobody trains on.

**What to learn:** robotics basics (ROS 2, kinematics), simulation tools (Isaac Sim, MuJoCo), and how imitation learning works (try the free LeRobot tutorials from Hugging Face).

**Exercise:** Read the limitations section of 2 recent robot-learning papers and list the 3 most-mentioned missing pieces.

---

## Pattern 8: Power and hardware for the AI buildout

| Company | Website | What it does |
|---|---|---|
| Applied Kinetics | [appliedkinetics.ai](https://appliedkinetics.ai) | End-to-end manufacturing of transformers, switchgear and cooling for data centers |
| Viraj Aero | [viraj-aero.com](https://www.viraj-aero.com/) | Gas turbines that give data centers power and cooling water off-grid |
| Talos | [talos-us.com](https://www.talos-us.com/) | Predictive maintenance for large power transformers |
| Micora | [micora.com](https://micora.com) | Solar microgrids in a box, built anywhere in days |

**The pattern:** AI's limit is now **electricity and physical equipment**, not intelligence. These companies sell the equipment everyone is waiting for.

**Why now:** Data centers wait years for grid connections and transformers. Demand exploded faster than supply chains could follow.

**Why YC funds it:** There's urgent demand from buyers with deep pockets, large contract sizes, and real defensibility in manufacturing know-how. It also matches YC's push for American hard tech.

**Why it's useful to you:** It's a reminder to **follow the money downstream**. When everyone builds AI, sell what AI needs physically.

**How to find an idea like this:** Ask what the lead time is (how long buyers wait) for parts in a booming industry. Long lead times mean unmet demand.

**How to build it right:** Get letters of intent or pre-orders before building, start by integrating or redesigning existing parts, and hire people from the industry.

**Traps:** underestimating capital and certification time, and the risk of a single customer.

**What to learn:** electrical engineering basics, energy markets, manufacturing and supply-chain fundamentals, and how to read industry reports (IEA, utility filings).

**Exercise:** Find 3 news articles about data centers delayed by power. List which equipment caused each delay.

---

## Pattern 9: Cheap defense at volume

| Company | Website | What it does |
|---|---|---|
| Keres | [keresaero.com](https://www.keresaero.com/) | Reusable unmanned jet interceptors that kill drones |
| Polemos Industries | [lokberg.com](https://lokberg.com/) (as listed) | AI-guided ballistic missiles cheap enough to field in numbers |
| Streamline Systems | [streamlinesystems.ltd](https://streamlinesystems.ltd/) | Precision navigation for drones without GPS |
| Kairox Systems | [kairoxsys.com](http://www.kairoxsys.com/) | Autonomous drones that both fly and swim |

**The pattern:** Modern conflicts showed that **cheap, numerous, autonomous systems** beat expensive, rare ones. Startups can build these faster than traditional defense contractors.

**Why now:** Cheap drones changed warfare, GPS jamming is widespread, and governments now buy from startups (the Anduril effect).

**Why YC funds it:** Defense budgets are huge and growing, the pace of incumbents is slow, and YC has openly asked for defense startups.

**Why it's useful to you:** It shows that **cost disruption** is a pattern of its own. Make something 10x cheaper and you change who can buy it and how many.

**How to find an idea like this:** Look for expensive things used in large numbers, or systems with a single point of failure (like GPS).

**How to build it right:** Build a working prototype fast (Aviern in this batch flew its aircraft in 2 months), get government pilot contracts, and handle export rules and compliance early.

**Traps:** long government sales cycles, export restrictions (ITAR), and ethical and legal limits. Know where you stand.

**What to learn:** embedded systems and control (PX4 or ArduPilot for drones), the basics of how government procurement works, and the regulations that apply in your country.

**Exercise:** Pick one expensive system and estimate its unit cost. Ask what a version 10x cheaper would need to give up.

---

## Pattern 10: The agent becomes the device

| Company | Website | What it does |
|---|---|---|
| Cyclon | [cyclon.ai](https://cyclon.ai/) | A phone where AI is the interface, not apps |
| sintem | [sintem.co](https://sintem.co) | An agentic phone that does your busywork |
| Vexo | [vexoai.com](https://www.vexoai.com/) | An AI bracelet that remembers your day and acts before you ask |
| antimattr | [antimattr.one](https://www.antimattr.one/project-mnemosyne) | A voice-first ring and earphones for talking to agents |

**The pattern:** If agents do the work, **apps and screens matter less**. New hardware is designed around talking to agents instead of tapping on apps.

**Why now:** Voice AI is fast and natural, models can control phones and computers, and on-device AI chips are getting cheap.

**Why YC funds it:** Platform shifts create new device winners (the iPhone in 2007). It's a high-risk, high-reward consumer bet, a small slice of the batch.

**Why it's useful to you:** It's practice in **imagining the end state**. If a technology fully works, what does daily life look like, and what device fits that life?

**How to find an idea like this:** Track what you do on your phone for one day. Mark which actions an agent could do from one sentence you speak.

**How to build it right:** Prototype with off-the-shelf parts, get it onto real wrists or ears quickly, and measure daily use, not downloads.

**Traps:** hardware costs, competing with Apple, Google and OpenAI, and privacy concerns.

**What to learn:** voice AI pipelines (speech-to-text, LLM, text-to-speech), basic hardware prototyping (Arduino, ESP32), and product design for habits.

**Exercise:** Log your phone use for one day and count how many actions an agent could replace.

---

## The idea framework (use it on any pattern)

Run your idea through these 8 questions. If you can't answer one, that's your next thing to research.

| # | Question | Good answer looks like |
|---|---|---|
| 1 | **Who exactly is the customer?** | A job title in an industry, for example "billing manager at a dental clinic", not "businesses" |
| 2 | **What painful task do you replace?** | Something they do every day or week, by hand |
| 3 | **What do they pay for it today?** | A salary, an agency fee, or a tool they hate |
| 4 | **Why now?** | A new model ability, a law, a cost drop, or a crisis |
| 5 | **Why you?** | You did the job, know the industry, or have a technical edge |
| 6 | **What's the smallest version you can sell in 2 weeks?** | One step, done for one customer, possibly by hand |
| 7 | **How do you get the first 10 customers?** | Your network, an industry forum, or cold outreach to a list |
| 8 | **How does it get bigger?** | The next step in the workflow, the next industry, or more volume |

## Three thinking habits from this batch

1. **Follow the bottleneck.** When one step gets faster, the next step jams (patterns 3, 5, 8).
2. **Sell the outcome, not the tool.** Customers pay for "done", not for software (patterns 1, 2).
3. **Build for the new worker.** Agents are a new kind of worker that needs computers, tools, trust and data (patterns 3, 4, 6).

## Your learning path (in order)

1. **Week 1:** Read *The Mom Test*, and watch YC's free "How to Get Startup Ideas" talk on YouTube (Jared Friedman).
2. **Week 2:** Build one small agent with tool use (Anthropic docs or Claude Agent SDK).
3. **Week 3:** Pick one pattern above and interview 5 people in that industry.
4. **Week 4:** Build the smallest version, give it to one person, and charge something, even a little.
5. **Ongoing:** Read the next YC batch with this skill and compare which patterns grew.
