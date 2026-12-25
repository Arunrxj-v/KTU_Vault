# Introduction to Blockchain Technologies (PECCT412) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces cryptocurrency and Bitcoin - keys, addresses, transactions and limitations - and surveys major blockchain platforms (Ethereum, Hyperledger, IOTA, EOS, Multichain, BigchainDB), comparing their advantages and disadvantages.

## Cryptocurrency
A **cryptocurrency** is digital money secured by cryptography and maintained by a distributed ledger rather than an issuer or bank. Units are controlled by keys, transfers are signed messages, and supply is set by protocol rules.

**Types:** coins (native to their own chain - Bitcoin, Ether) versus tokens (assets issued on another platform - ERC-20 utility, security, governance, stablecoins); plus privacy coins, and CBDCs (central-bank digital currencies, not decentralized but a related form).

**Applications:** payments and remittances, store of value ("digital gold"), programmability (DeFi, DAOs), tokenised assets, and cross-border settlement. Uses are limited by volatility, regulation and merchant acceptance.

## Bitcoin
Introduced by Satoshi Nakamoto in the 2008 whitepaper "Bitcoin: A Peer-to-Peer Electronic Cash System", it launched in 2009. It is a public, permissionless chain with proof of work (SHA-256), a block time target of 10 minutes, and a capped supply of 21 million coins with a halving every 210,000 blocks.

**Digital keys and addresses:**
- A private key is a 256-bit random number; the public key is derived by elliptic curve multiplication (secp256k1); the address is a hash-based encoding (Base58Check) of the public key.
- "Not your keys, not your coins" - whoever holds the private key controls the coins.
- Loss of the key means permanent loss; a seed phrase backs up the wallet.

**Transactions:** Bitcoin uses the UTXO model - outputs of previous transactions are spent as inputs to new transactions, with change returned to the sender. A transaction is broadcast to nodes, placed in the mempool, selected into a block by a miner, and confirmed as blocks are added. A script (Script) locks outputs to the recipient's key. Fees depend on transaction size and network demand.

**Limitations:** about 7 transactions per second, 10-minute blocks (slow finality), high energy use of PoW, price volatility, irreversible loss on wrong keys, no smart-contract richness on the base layer (upgrades like Taproot and the Lightning network address scaling), and regulatory uncertainty.

## Blockchain platforms
- **Ethereum:** general-purpose public platform with the EVM executing smart contracts in Solidity. Advantages: largest developer ecosystem, tokens and DeFi. Disadvantages: gas fees and congestion, and the complexities of upgradeable contracts and bugs.
- **Hyperledger Fabric:** permissioned enterprise platform from the Linux Foundation; modular consensus, private channels, chaincode in Go/Java/Node. Advantages: privacy, speed, known members. Disadvantages: setup complexity, less decentralized.
- **IOTA:** fee-free machine-to-machine transactions on the Tangle, a directed acyclic graph rather than a block chain. Advantages: feeless, micro-payments, IoT. Disadvantages: coordinator/confirmation history, adoption maturity.
- **EOS:** delegated proof of stake (21 block producers), fast and fee-free transactions with resource staking. Advantages: throughput. Disadvantages: more centralized governance, resource accounting complexity.
- **Multichain:** private/permissioned platform to deploy chains and assets quickly. Advantages: simple asset issuance. Disadvantages: smaller ecosystem.
- **BigchainDB:** blockchain database combining high throughput with querying; stores assets and metadata. Advantages: scalable storage. Disadvantages: permissioning and federation trade-offs.

**How to compare:** permission model, consensus, throughput and latency, smart-contract language, privacy, maturity and governance.

**Exam tip:** Draw the UTXO flow (input -> output + change) - a clear diagram earns marks.

## Quick self-check
1. What is a UTXO? - An unspent transaction output that can be used as an input to a new transaction.
2. How is a Bitcoin address derived? - Public key from the private key by ECC, then hashed and checksum-encoded.
3. Name one advantage and one disadvantage of a permissioned platform. - Advantage: privacy and speed among known members; disadvantage: less decentralization and more setup.
