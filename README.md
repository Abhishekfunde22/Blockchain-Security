<h1 align="center">
  <img src="docs/assets/hero-banner.gif" alt="Third Eye: On-Chain Immunity System" width="100%">
</h1>

<p align="center">
  <em>"The blockchain doesn't lie. But attackers do. We watch both."</em>
</p>

<p align="center">
  Third Eye turns blockchain activity into a 3D galaxy you can explore.<br>
  It flags suspicious addresses, explains the evidence in plain English,<br>
  and lets you shield contracts and blacklist attackers on-chain.
</p>

<p align="center">
  <a href="https://base.org"><img src="https://img.shields.io/badge/Built%20on-Base%20Sepolia-0B1228?style=flat-square&labelColor=25305A" alt="Base Sepolia"></a>
  <a href="https://soliditylang.org"><img src="https://img.shields.io/badge/Solidity-0B1228?style=flat-square&logo=solidity&logoColor=7FE0FF" alt="Solidity"></a>
  <a href="https://deepmind.google/technologies/gemini/"><img src="https://img.shields.io/badge/Gemini%203%20Flash-0B1228?style=flat-square&logo=googlegemini&logoColor=A3A4FF" alt="Gemini 3 Flash"></a>
  <a href="https://neo4j.com"><img src="https://img.shields.io/badge/Neo4j-0B1228?style=flat-square&logo=neo4j&logoColor=7FE0FF" alt="Neo4j"></a>
  <a href="https://fastapi.tiangolo.com"><img src="https://img.shields.io/badge/FastAPI-0B1228?style=flat-square&logo=fastapi&logoColor=7FE0FF" alt="FastAPI"></a>
  <a href="https://react.dev"><img src="https://img.shields.io/badge/React-0B1228?style=flat-square&logo=react&logoColor=A3A4FF" alt="React"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-MIT-0B1228?style=flat-square&labelColor=25305A" alt="MIT license"></a>
</p>

<p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#features">Features</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#the-3d-galaxy">3D galaxy</a> ·
  <a href="#ai-forensics">AI forensics</a> ·
  <a href="#smart-contract-layer">Smart contract</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#contributing">Contributing</a>
</p>

---

## Overview

Every transaction on a blockchain is public, yet attacks are still hard to follow. Stolen funds can pass through dozens of wallets in minutes, while a block explorer shows you one address at a time.

Third Eye stores addresses and transactions as a graph, so the connections between them become visible. It looks for behavior that stands out or matches a known attack pattern, asks an AI agent to explain the finding, and records protective action in a smart contract.

Think of it as an immune system for Web3. It watches the network, recognizes threats, and helps you respond before they spread.

Third Eye runs on **Base Sepolia**, the public test network for Base.

## The problem

| Challenge | Why it matters | How Third Eye helps |
|:--|:--|:--|
| **Connected addresses are hard to spot** | One attacker can operate many wallets that look unrelated. | Stores activity as a graph, so shared funding and shared targets show up. |
| **Suspicious patterns hide in volume** | Unusual transfers get lost among ordinary ones. | Runs anomaly detection and pattern matching over the data. |
| **Exploits move quickly** | Funds can be several wallets away before anyone reacts. | Lets you follow a path outward from a flagged address. |
| **Raw evidence is hard to read** | Hashes and hex values mean little to most people. | Generates a plain-English forensic report. |
| **Detection often stops at an alert** | Knowing an address is dangerous doesn't protect anyone by itself. | Connects findings to an on-chain shield and blacklist. |

## How Third Eye responds

<p align="center">
  <img src="docs/assets/immune-response.svg" alt="Five stages: observe on-chain activity with FastAPI, map it in Neo4j, detect threats with ML and PSI engines, explain them with Gemini, and enforce protection through the Guardian contract" width="100%">
</p>

Each stage leaves something you can inspect: the stored graph, the detection result, the written report, or the on-chain record.

## Features

| Feature | How it's built | What you get |
|:--|:--|:--|
| **3D blockchain galaxy** | React and a 3D force graph, in `Galaxy3D.tsx` | Clusters, hubs, and odd connections you can see and explore |
| **Event ingestion** | FastAPI service, in `main.py` | On-chain activity flows into the graph and the analysis queue |
| **Anomaly detection** | Python ML engine, in `ml_engine.py` | Addresses that behave differently from the rest stand out |
| **Pattern-Signature Intelligence (PSI)** | Signature engine, in `psi_engine.py` | Activity that resembles a known attack pattern gets flagged |
| **AI forensic reports** | Gemini 3 Flash agent, in `forensic_agent.py` | A readable explanation of what happened and why it looks suspicious |
| **Contract shielding** | `ThirdEyeGuardian.sol` | Protection for a vulnerable contract, recorded on-chain |
| **On-chain blacklist** | `ThirdEyeGuardian.sol` | A public record of flagged addresses that anyone can verify |
| **Audit trail** | Audit logger, in `audit.py` | A history of security activity to review later |
| **Web3 sign-in** | Privy | Email or social login, with no seed phrase to handle |

## Architecture

```mermaid
flowchart TB
    chain(["Base Sepolia activity"])

    api["FastAPI ingestor<br/>main.py"]
    graphdb[("Neo4j<br/>transaction graph")]
    queue[["Celery + Redis<br/>tasks.py"]]

    subgraph ANALYSIS["Analysis"]
        engines["ML + PSI engines<br/>core/"]
        agent["Gemini agent<br/>forensic_agent.py"]
    end

    subgraph FRONTEND["React dashboard"]
        galaxy["3D galaxy<br/>Galaxy3D.tsx"]
        sidebar["Forensic panel<br/>Sidebar.tsx"]
        shield["Shield action<br/>useShield.ts"]
    end

    privy["Privy<br/>sign-in and wallet"]
    guardian{{"ThirdEyeGuardian.sol"}}

    chain --> api
    api -->|stores activity| graphdb
    api -->|queues analysis| queue
    queue --> agent
    graphdb --> engines
    graphdb -->|nodes and links| galaxy
    engines -->|findings| sidebar
    agent -->|report| sidebar
    sidebar -->|informs| shield
    privy --> shield
    shield -->|transaction| guardian

    classDef core fill:#0c1433,stroke:#7fe0ff,color:#f1f6ff
    classDef ui fill:#15133a,stroke:#a392ff,color:#f1f6ff
    classDef store fill:#0a1d33,stroke:#86cbff,color:#f1f6ff
    classDef guard fill:#2a1a0e,stroke:#ffb25c,color:#fff3e4
    class chain,api,queue,engines,agent core
    class galaxy,sidebar,shield,privy ui
    class graphdb store
    class guardian guard
    style ANALYSIS fill:transparent,stroke:#4a5f9e
    style FRONTEND fill:transparent,stroke:#6a5cb0
```

**Ingestion and storage.** FastAPI is the entry point. It receives blockchain activity, writes it to Neo4j through an async driver in `database.py`, and hands slower work to Celery. Redis carries those jobs, so the API stays responsive while analysis runs in the background.

**Analysis.** The ML engine looks for behavior that is unusual. The PSI engine looks for behavior that resembles known attack signatures. The Gemini agent turns an investigation into a written report.

**Presentation and enforcement.** The dashboard shows the graph as a galaxy and the findings in a side panel. Protective actions go from the dashboard to `ThirdEyeGuardian.sol`, using the account the user signed in with through Privy.

### Life of a blockchain event

1. **Observe.** Activity on Base Sepolia reaches the FastAPI ingestor.
2. **Store.** The addresses and the relationship between them are written to Neo4j.
3. **Queue.** FastAPI hands the analysis work to a Celery worker through Redis.
4. **Detect.** The ML and PSI engines examine the graph for anomalies and known patterns.
5. **Explain.** The Gemini agent writes a forensic report in plain English.
6. **Review.** The galaxy and the forensic panel present the finding.
7. **Enforce.** A shield or blacklist action is recorded in `ThirdEyeGuardian.sol`.

```mermaid
%%{init: {"sequence": {"width": 116, "actorMargin": 16}}}%%
sequenceDiagram
    participant Chain as Base Sepolia
    participant API as FastAPI
    participant DB as Neo4j
    participant Engines as ML + PSI
    participant Worker as Celery + Gemini
    participant UI as Dashboard
    participant Guardian as Guardian

    Chain->>API: Transaction activity
    API->>DB: Store activity
    API->>Worker: Queue analysis
    DB->>UI: Graph data for the galaxy
    DB->>Engines: Graph data
    Engines-->>UI: Anomalies and pattern matches
    Worker-->>UI: Forensic report
    Note over UI: Human review
    UI->>Guardian: Shield or blacklist
```

## The 3D galaxy

<p align="center">
  <img src="docs/assets/blockchain-galaxy.gif" alt="Illustration of a 3D transaction graph: clusters of wallets around bright hubs, with a path traced outward from one flagged wallet" width="100%">
  <br>
  <sub>Concept illustration, not a screenshot. It shows a path being traced outward from one flagged wallet.</sub>
</p>

The galaxy is the transaction graph drawn in three dimensions. A force layout pulls connected addresses together and pushes unrelated ones apart, so structure appears without anyone arranging it.

| In the galaxy | On the blockchain |
|:--|:--|
| A point | An address |
| A line between points | Transaction activity linking two addresses |
| A dense cluster | Addresses that mostly deal with each other |
| A bright hub | An address with many connections, such as a popular contract |
| A thin bridge between clusters | A link worth checking, since funds can cross groups there |

The seed script loads 5,000 nodes, so you have a full galaxy to explore from the first run.

## AI forensics

Detection engines can tell you that an address looks unusual. They don't tell you the story. The forensic agent uses **Gemini 3 Flash** to write that story in plain English, and the result appears in the dashboard's forensic panel. It runs as a background job, so a slow model response doesn't hold up the interface.

A report mixes several kinds of information, and they don't all deserve the same trust:

| Type | Example | How far to trust it |
|:--|:--|:--|
| **On-chain fact** | A transfer happened between two addresses | Anyone can verify it on a block explorer |
| **Detection result** | The ML or PSI engine flagged an address | A signal that can be wrong in either direction |
| **AI interpretation** | Gemini's explanation of what the activity means | A reading of the evidence that needs human review |

> [!IMPORTANT]
> A Gemini report doesn't prove that an address is malicious. Check the underlying transactions before you shield a contract or blacklist an address.

## Smart contract layer

`ThirdEyeGuardian.sol` is where a finding becomes a public, verifiable action. It supports two kinds of protection:

- **Shield:** marks a vulnerable contract as protected.
- **Blacklist:** flags an address as malicious.

```mermaid
flowchart LR
    finding["Finding and<br/>forensic report"] --> review{"Does the evidence<br/>hold up?"}
    review -->|No| watch["Keep watching"]
    review -->|Yes| sign["Sign the transaction<br/>in the dashboard"]
    sign --> guardian{{"ThirdEyeGuardian.sol"}}
    guardian --> shield["Shield a contract"]
    guardian --> black["Blacklist an address"]

    classDef core fill:#0c1433,stroke:#7fe0ff,color:#f1f6ff
    classDef ui fill:#15133a,stroke:#a392ff,color:#f1f6ff
    classDef guard fill:#2a1a0e,stroke:#ffb25c,color:#fff3e4
    class finding,watch core
    class review,sign ui
    class guardian,shield,black guard
```

> [!NOTE]
> A blacklist entry only protects contracts that check it. It can't stop a flagged address from using contracts that don't.

The contract uses OpenZeppelin libraries. Read [`contracts/ThirdEyeGuardian.sol`](contracts/ThirdEyeGuardian.sol) for its functions, events, and access rules.

| Network setting | Value |
|:--|:--|
| Network | Base Sepolia |
| Chain ID | `84532` |
| Public RPC | `https://sepolia.base.org` |
| Block explorer | [sepolia.basescan.org](https://sepolia.basescan.org) |

## Graph intelligence

Some questions are awkward for a table and natural for a graph. Who funded these wallets? Where did the money go next? What do these addresses have in common?

```mermaid
flowchart LR
    funder(("Funding<br/>wallet")) --> a(("Wallet A"))
    funder --> b(("Wallet B"))
    funder --> c(("Wallet C"))
    a --> target["Target contract"]
    b --> target
    c --> target
    target --> collector(("Collector<br/>wallet"))

    classDef wallet fill:#0c1433,stroke:#7fe0ff,color:#f1f6ff
    classDef hot fill:#2a1a0e,stroke:#ffb25c,color:#fff3e4
    classDef contract fill:#15133a,stroke:#a392ff,color:#f1f6ff
    class a,b,c wallet
    class funder,collector hot
    class target contract
```

In this example, wallets A, B, and C look unrelated when viewed one at a time. The graph shows that one wallet funded all three, they all called the same contract, and the proceeds went to a single collector.

You can explore the stored graph yourself in Neo4j Browser:

```cypher
// See which node and relationship types exist
CALL db.schema.visualization();

// Count nodes by type
MATCH (n)
RETURN labels(n) AS type, count(*) AS total
ORDER BY total DESC;

// Find the ten most connected nodes
MATCH (n)-[r]-()
RETURN n, count(r) AS connections
ORDER BY connections DESC
LIMIT 10;
```

## Technology stack

| Layer | Technology | Role |
|:--|:--|:--|
| **Frontend** | React, TypeScript, Vite, Tailwind CSS | Dashboard and forensic panel |
| **Visualization** | 3D force graph | Interactive transaction galaxy |
| **Backend** | FastAPI | Event ingestion, API, and HMAC validation |
| **Database** | Neo4j 5 | Addresses, transactions, and their relationships |
| **Background jobs** | Celery, Redis | Runs slow analysis outside the request cycle |
| **AI** | Gemini 3 Flash | Writes forensic reports |
| **Machine learning** | Python ML and PSI engines | Anomaly detection and pattern matching |
| **Blockchain** | Solidity, OpenZeppelin, Base Sepolia | Shield and blacklist enforcement |
| **Authentication** | Privy | Email and social sign-in for Web3 |
| **Infrastructure** | Docker Compose | Local supporting services |

## Project structure

```text
third-eye/
├── .env.example                   # Template for your settings
├── docker-compose.yml             # Local supporting services
├── README.md
│
├── backend/
│   ├── main.py                    # FastAPI entry point and HMAC middleware
│   ├── database.py                # Neo4j async driver
│   ├── tasks.py                   # Celery background tasks
│   ├── deploy_contract.py         # Deploys the Guardian contract
│   ├── requirements.txt
│   ├── agent/
│   │   └── forensic_agent.py      # Gemini forensic analysis
│   └── core/
│       ├── ml_engine.py           # ML anomaly detection
│       ├── psi_engine.py          # Pattern-Signature Intelligence
│       └── audit.py               # Audit trail logger
│
├── contracts/
│   ├── ThirdEyeGuardian.sol       # Shield and blacklist contract
│   └── package.json               # OpenZeppelin dependency
│
├── frontend/
│   ├── index.html
│   ├── vite.config.ts
│   ├── tailwind.config.ts
│   └── src/
│       ├── App.tsx
│       ├── main.tsx
│       ├── components/
│       │   ├── Galaxy3D.tsx       # 3D force graph
│       │   └── Sidebar.tsx        # Forensic Intelligence panel
│       └── pages/
│           └── Dashboard.tsx      # Main layout
│
├── scripts/
│   └── seed_galaxy.py             # Loads 5,000 nodes into Neo4j
│
└── docs/
    └── assets/                    # README graphics
```

## Getting started

### Prerequisites

- Python 3.11 or later
- Node.js 20 or later
- Docker, or your own Neo4j 5 and Redis instances
- A Gemini API key and a Privy app
- A wallet with test ETH on Base Sepolia, if you plan to deploy the contract

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/third-eye.git third-eye
cd third-eye
cp .env.example .env
```

Open `.env` and fill in your values. [Configuration](#configuration) lists what you need and where to get it.

### 2. Start Neo4j and Redis

```bash
docker compose up -d
```

If you already run Neo4j or Redis elsewhere, point `.env` at those instances instead. Neo4j AuraDB works too.

### 3. Start the backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

The API is now running at `http://localhost:8000`.

### 4. Start the Celery worker

Open a second terminal:

```bash
cd backend
source .venv/bin/activate      # Windows: .venv\Scripts\activate
celery -A tasks worker --loglevel=info
```

On Windows, add `--pool=solo` to the end of the Celery command.

### 5. Seed the galaxy

Open a third terminal in the project root:

```bash
source backend/.venv/bin/activate      # Windows: backend\.venv\Scripts\activate
python scripts/seed_galaxy.py
```

### 6. Start the frontend

```bash
cd frontend
npm install
npm run dev
```

Open the local address that Vite prints in the terminal.

### 7. Deploy the contract

You only need this step for your own copy of the Guardian contract. From the project root, with the virtual environment active:

```bash
cd contracts
npm install
cd ../backend
python deploy_contract.py
```

> [!WARNING]
> Deploy from a new wallet that holds only test ETH. Never put the private key of a wallet with real funds in `.env`.

## Configuration

All settings live in `.env`. The exact variable names are in `.env.example`.

| Service | What you need | Where to get it |
|:--|:--|:--|
| **Neo4j** | Connection URI, username, password | Your local instance or [Neo4j AuraDB](https://neo4j.com/free-graph-database/) |
| **Redis** | Connection URL | Your local instance |
| **Gemini** | API key | [Google AI Studio](https://aistudio.google.com) |
| **Privy** | App credentials | [Privy dashboard](https://dashboard.privy.io) |
| **Base Sepolia** | RPC URL, deployer private key | [Base network details](https://docs.base.org/get-started/connect-to-base) and [test ETH faucets](https://docs.base.org/tools/network-faucets) |
| **HMAC** | A shared secret | Generate one with the command below |

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## Troubleshooting

| What you see | What to try |
|:--|:--|
| The galaxy is empty | Run the seed script, then check the Neo4j credentials in `.env`. |
| Forensic reports never arrive | Confirm the Celery worker is running, Redis is reachable, and the Gemini key is valid. |
| Celery starts on Windows but tasks fail | Start the worker with `--pool=solo`. |
| Internal requests are rejected | Make sure both services use the same HMAC secret. |
| Contract deployment fails for lack of funds | Get test ETH from a [Base Sepolia faucet](https://docs.base.org/tools/network-faucets). |
| The wallet is on the wrong network | Switch to Base Sepolia, chain ID `84532`. |

## Security model

- **Signed internal calls:** service-to-service requests are validated with HMAC-SHA256.
- **Public enforcement:** shields and blacklist entries live on-chain, where anyone can check them.
- **No seed phrases:** Privy handles sign-in through email or social accounts.
- **Secrets stay out of source:** keys and credentials are read from `.env`, which must never be committed.

Third Eye is built for a test network. Get an independent audit of the contract before you use it with real funds.

If you find a vulnerability, please report it privately to the maintainers rather than opening a public issue.

## Contributing

Contributions are welcome. These areas are a good place to start:

- **Detection:** new PSI signatures or better anomaly scoring
- **Visualization:** filters, search, and performance for larger graphs
- **Smart contract:** tests and gas improvements
- **Documentation:** setup notes for more platforms

To contribute:

1. Fork the repository and create a branch for your change.
2. Keep each pull request to one topic.
3. Explain what changed and how you tested it.
4. Add a screenshot for any change to the interface.

## License

MIT © 2026 Third Eye Team

<p align="center">
  <br>
  <img src="docs/assets/third-eye-logo.svg" alt="Third Eye emblem" width="72">
</p>
