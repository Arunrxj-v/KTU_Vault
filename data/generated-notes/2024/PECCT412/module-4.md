# Introduction to Blockchain Technologies (PECCT412) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Smart contracts turn a blockchain from a ledger into a programmable platform. This module defines smart contracts, templates and oracles, explains deployment, and then examines the Ethereum network and its components: keys and addresses, accounts, and transactions and messages.

## Smart contracts
A **smart contract** is a program stored on a blockchain that automatically executes agreed terms when conditions are met. Nick Szabo coined the term in 1994 for self-enforcing digital agreements; Ethereum made them general-purpose. Properties: deterministic execution, tamper resistance once deployed, transparency, and atomicity (all effects happen or none).

**Templates** are reusable, audited contract patterns - ERC-20 tokens, ERC-721 NFTs, multi-signature wallets, escrow, access control, and upgradeable proxy patterns - which reduce bugs versus writing from scratch. Libraries such as OpenZeppelin provide them.

**Limitations:** bugs are costly and irreversible (The DAO hack, 2016), code is law unless a governance process intervenes, gas costs limit computation, and the data available on-chain is limited - hence oracles.

## Oracles
An **oracle** supplies external data to a smart contract, bridging the deterministic chain and the off-chain world.

**Types:**
- By direction: **inbound** (external data into the chain) and **outbound** (chain events to external systems).
- By trust: **centralized** (one provider - simple but a single point of failure), **decentralized** (many reporters aggregated, e.g. Chainlink price feeds), **consensus-based** or **hardware** oracles (IoT sensors, trusted execution).
- By data: price feeds, randomness (VRF), events, identity/KYC, cross-chain bridges.

Design concerns: manipulation resistance, source authenticity, latency, and the "oracle problem" - garbage in, garbage out on an immutable ledger.

## Deploying smart contracts
A contract is written (e.g. Solidity), compiled to EVM bytecode plus ABI, tested on a local chain, then deployed by a transaction with no `to` address. Deployment costs gas proportional to bytecode size; the contract gets an address derived from the sender and nonce, and execution begins at the constructor. Users then call its functions through transactions. Testnet deployment, audits, and upgrade strategy come first.

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;
contract Counter {
    uint public count;
    function inc() external { count += 1; }
}
```

## The Ethereum network
Ethereum is a public, programmable blockchain launched in 2015 by Vitalik Buterin and others. The **EVM** is a stack-based virtual machine executed by every node, so contracts behave identically everywhere. **Gas** prices computation and storage; users pay a base fee (burned since EIP-1559) plus a priority tip. Blocks were secured by proof of work until "The Merge" in September 2022, when it moved to proof of stake. The network has execution and consensus layers, clients such as Geth and Prysm, and testnets (Sepolia) for development.

## Components of the Ethereum ecosystem
**Keys and addresses:** a private key (256-bit) derives a public key (secp256k1), and the address is the last 20 bytes of the Keccak-256 hash of the public key, written in hex (0x...). Keys sign transactions; addresses identify senders and receivers.

**Accounts** are of two kinds:
- **Externally owned accounts (EOA)** - controlled by a private key; fields: nonce (number of transactions sent), balance, code hash, storage root.
- **Contract accounts** - have code; the same fields but code hash is non-empty. They act only when called.

**Transactions and messages:**
- A **transaction** is a signed message from an EOA containing: nonce, gas price (or max fee/priority fee), gas limit, recipient (`to`), value (wei), data/payload, and signature (v, r, s). It is validated (signature, nonce, balance, gas), executed, and recorded in a block, with a receipt showing status and gas used.
- A **message** (internal call) is passed between accounts during execution - a contract calling another contract - carrying sender, value and data, but without its own signature.

Example: calling a token contract transfers value by updating its internal ledger (balances mapping) in state storage - the token is a contract account, while the holder is an EOA.

**Exam tip:** Learn the difference between an EOA and a contract account, and the fields of a transaction - both appear as short-answer questions.

## Quick self-check
1. Why do smart contracts need oracles? - Because they cannot access off-chain data on their own.
2. What is gas? - The unit pricing computation and storage, paid by the sender.
3. Which account type has code? - Contract accounts; EOAs are controlled by a private key only.
