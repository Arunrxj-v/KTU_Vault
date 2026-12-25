# Introduction to Blockchain Technologies (PECCT412) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module explains why blockchains need mining and consensus, how decentralized coordination differs from a shared database, and how decentralization is achieved. Key concepts are the Byzantine Generals Problem and the classification of blockchain versions and variants.

## Blockchain versions, variants and use cases
The "generations" describe evolving capability:
- **Blockchain 1.0** - cryptocurrency and payments (Bitcoin).
- **Blockchain 2.0** - smart contracts and programmable assets (Ethereum).
- **Blockchain 3.0** - decentralized applications, broader enterprise use.
- **Blockchain 4.0** - industry-scale integration, interoperability and performance.

**Variants** differ by access and governance (public, private, hybrid, consortium), consensus (PoW, PoS, PBFT), and purpose (currency, supply chain, identity). **Use cases** include payments and remittances, trade finance, provenance and supply chain, digital identity, healthcare records, land titles, energy trading, NFTs and voting.

## Blockchain vs shared database
| Aspect | Blockchain | Shared database |
|---|---|---|
| Control | Distributed/no single owner (public) | Central administrator |
| Trust | Trust in code/consensus, no intermediary | Trust in the operator |
| History | Append-only, tamper-evident | Can be updated/deleted |
| Performance | Lower throughput, higher latency | High throughput, low latency |
| Cost | Consensus and replication overhead | Lower overhead |
| Best fit | Multi-party distrust, auditability | Single organisation, fast updates |

A blockchain is a special kind of replicated database designed for settings where parties do not fully trust each other; when all parties trust one operator, a shared database is usually better.

## The real need for mining and consensus
**Mining** is the process of creating and validating a new block. In proof of work, miners compete to find a nonce such that the block hash is below a target - a puzzle that is hard to solve but trivial to verify. The winner broadcasts the block and earns a reward (new coins plus fees). Mining secures the chain: rewriting history requires redoing the work, and cost makes attacks expensive. In proof of stake, validators lock coins and are chosen to propose/attest, with slashing for misbehaviour.

**Consensus** is the agreement of distributed nodes on a single history despite failures and malicious participants. Types:
- **Proof of Work (PoW)** - probabilistic, permissionless, energy-intensive.
- **Proof of Stake (PoS)** - stake-weighted, energy-efficient, "nothing at stake" needs slashing.
- **Proof of Authority (PoA)** - a known set of validators, fast, permissioned.
- **Practical Byzantine Fault Tolerance (PBFT)** - voting among known nodes, deterministic finality, tolerates f < n/3.
- **Raft/Paxos** - crash fault tolerance only (for permissioned systems).

**Byzantine Generals Problem:** generals must agree to attack or retreat, communicating by messenger where some may be traitors. With f traitors you need at least 3f + 1 generals (n > 3f) for oral messages. It shows agreement is impossible with arbitrary faults unless agreement is probabilistic or the fault fraction is bounded - blockchain handles it by making faults economically costly (PoW/PoS).

**Consensus as distributed coordination:** nodes face latency, message loss, clock skew and partitions. The CAP theorem says a distributed system cannot guarantee consistency, availability and partition tolerance simultaneously; blockchains often choose eventual consistency with probabilistic finality.

## Decentralization
**Decentralization** distributes power, decision-making and data away from a single point. In blockchain: no central server, many replicas, open validation.

**Methods of decentralization:**
- **Disintermediation** - remove the middleman by direct peer transactions.
- **Competition among nodes** - many providers compete for validation rewards.
- **Transparency** - the ledger is public and auditable.

**Routes to decentralization (Buterin's framework):**
- **Architectural** - how many physical computers the system comprises.
- **Political** - how many individuals or organisations control those computers.
- **Logical** - whether the interface and data structure behave as one object (a blockchain looks centralized logically but is decentralized architecturally).

**Full ecosystem decentralization** means all layers - storage, communication, computation, and the value/ownership layer - are decentralized, not just consensus. Most real systems are partially decentralized, and one must check each layer separately.

**Exam tip:** Define decentralization on three axes and always distinguish "distributed" from "decentralized".

## Quick self-check
1. How many faulty generals can n = 4 tolerate? - f = 1 with oral messages (n > 3f).
2. What does CAP theorem say? - You cannot have consistency, availability and partition tolerance all at once.
3. Is a blockchain logically centralized? - Yes - it presents one ledger interface though it runs on many machines.
