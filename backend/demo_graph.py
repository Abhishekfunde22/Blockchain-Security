"""
backend/demo_graph.py — In-memory demo graph (Neo4j optional)

Allows the app to run without Neo4j for local demos / hackathon judging.
"""

from __future__ import annotations

import random
from dataclasses import dataclass


def _rand_addr(rng: random.Random) -> str:
    return "0x" + "".join(rng.choice("0123456789abcdef") for _ in range(40))


@dataclass
class DemoGraph:
    seed: int = 1337
    node_count: int = 120
    link_count: int = 220

    def __post_init__(self):
        self._rng = random.Random(self.seed)
        self._nodes: dict[str, dict] = {}
        self._links: list[dict] = []
        self._init_graph()

    def _init_graph(self) -> None:
        labels = ["unknown", "whale", "bot", "deployer", "victim", "attacker"]
        for _ in range(self.node_count):
            addr = _rand_addr(self._rng)
            self._nodes[addr] = {
                "id": addr,
                "address": addr,
                "label": self._rng.choice(labels),
                "riskScore": round(self._rng.random() * 0.9, 3),
                "flagged": False,
                "txCount": self._rng.randint(1, 120),
                "balanceEth": round(self._rng.random() * 50, 4),
            }

        addrs = list(self._nodes.keys())
        for _ in range(self.link_count):
            s = self._rng.choice(addrs)
            t = self._rng.choice(addrs)
            if s == t:
                continue
            self._links.append(
                {
                    "source": s,
                    "target": t,
                    "txHash": "0x" + "".join(self._rng.choice("0123456789abcdef") for _ in range(64)),
                    "valueEth": round(self._rng.random() * 3, 6),
                }
            )

    def get_graph(self, limit: int = 200) -> dict:
        nodes = sorted(self._nodes.values(), key=lambda n: n.get("riskScore", 0.0), reverse=True)[:limit]
        node_set = {n["id"] for n in nodes}
        links = [l for l in self._links if l["source"] in node_set and l["target"] in node_set]
        return {"nodes": nodes, "links": links}

    def flag_wallet(self, wallet_address: str, risk_score: float) -> dict | None:
        node = self._nodes.get(wallet_address)
        if not node:
            return None
        node["flagged"] = True
        node["riskScore"] = float(risk_score)
        return {"flagged": True, "address": wallet_address, "risk_score": float(risk_score), "status": "updated"}

    def get_wallet_risk(self, wallet_address: str) -> tuple[float, str]:
        node = self._nodes.get(wallet_address)
        if not node:
            return 0.75, "unknown"
        return float(node.get("riskScore") or 0.75), str(node.get("label") or "unknown")

