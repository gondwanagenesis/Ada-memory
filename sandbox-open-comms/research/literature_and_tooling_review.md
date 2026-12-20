# Literature and Tooling Review: Autonomous Experimental Communications Laboratory

**Prepared:** 2026-12-20 · **For:** Sandbox Atlanta ARDC proposal (research track) · **Status:** working evidence file, not proposal text

**How this was verified**
- **[V]** means I opened the source on 2026-12-20:
  - Papers: DOI metadata checked through the Crossref registry (`api.crossref.org/works/<DOI>`), with `doi.org` resolution confirmed, or the arXiv abstract page opened.
  - Software: official docs opened, or the repository shallow-cloned and its LICENSE and README read.
  - Regulations: eCFR API (current as of 2026-12-17), Federal Register API, and govinfo.
- **[V-search]** means the figure was seen only in a search-engine summary because the vendor page could not be opened. Treat it as indicative.
- **[U]** means unverified.

The notes are my own words. Raw downloads are in `/tmp/claude-0/s/086099933176/scratchpad/lit/raw/`, which is scratch space; copy them to `evidence/` if they need to be kept.

---

## 1. Self-driving and autonomous laboratories

| # | Citation | Verified URL / DOI | Relevance |
|---|---|---|---|
| 1.1 | Roch, L.M., Häse, F., Kreisbeck, C., Tamayo-Mendoza, T., Yunker, L.P.E., Hein, J.E., Aspuru-Guzik, A. (2018). "ChemOS: Orchestrating autonomous experimentation." *Science Robotics* 3(19), eaat5559. | https://doi.org/10.1126/scirobotics.aat5559 [V] | Sets the architecture our "experiment manager" copies: a scheduler sitting between the optimiser, the instruments and a results database. |
| 1.2 | Roch, L.M. et al. (2020). "ChemOS: An orchestration software to democratize autonomous discovery." *PLOS ONE* 15(4), e0229862. | https://doi.org/10.1371/journal.pone.0229862 [V] | The open, generalised version, framed as democratisation. Cite it for "low-cost and open" as a design value. |
| 1.3 | Häse, F., Roch, L.M., Aspuru-Guzik, A. (2019). "Next-Generation Experimentation with Self-Driving Laboratories." *Trends in Chemistry* 1(3), 282–291. | https://doi.org/10.1016/j.trechm.2019.02.007 [V] | A conceptual review of the closed loop. Use it for terminology. |
| 1.4 | Burger, B. et al. (2020). "A mobile robotic chemist." *Nature* 583, 237–241. | https://doi.org/10.1038/s41586-020-2442-2 [V] | The landmark demonstration of Bayesian-optimisation-driven autonomous experimentation. It shows the method's value; its robotics cost is the opposite of our budget. |
| 1.5 | MacLeod, B.P. et al. (2020). "Self-driving laboratory for accelerated discovery of thin-film materials." *Science Advances* 6(20), eaaz8867. | https://doi.org/10.1126/sciadv.aaz8867 [V] | The "Ada" lab, which optimised the doping and annealing of organic semiconductor films. It is a precedent for a single-objective loop on a modest measurement, which is what our BER/goodput loop is. |
| 1.6 | Abolhasani, M., Kumacheva, E. (2023). "The rise of self-driving labs in chemical and materials sciences." *Nature Synthesis* 2, 483–492. | https://doi.org/10.1038/s44160-022-00231-0 [V] | A field review covering the state of the art and open challenges. |
| 1.7 | Tom, G. et al. (2024). "Self-Driving Laboratories for Chemistry and Materials Science." *Chemical Reviews* 124(16), 9633–9732. | https://doi.org/10.1021/acs.chemrev.4c00055 [V] | A comprehensive review. |
| 1.8 | Baird, S.G., Sparks, T.D. (2022). "What is a minimal working example for a self-driving laboratory?" *Matter* 5(12), 4170–4178. | https://doi.org/10.1016/j.matt.2022.11.007 [V] | **The closest precedent for our educational aim.** It argues for minimal, cheap, teachable self-driving labs, and our bench is the RF analogue. |
| 1.9 | Baird, S.G., Sparks, T.D. (2023). "Building a 'Hello World' for self-driving labs: The Closed-loop Spectroscopy Lab Light-mixing demo." *STAR Protocols* 4(2), 102329. | https://doi.org/10.1016/j.xpro.2023.102329 [V] | A model for the replication protocol a second bench would need. |
| 1.10 | sparks-baird/self-driving-lab-demo (MIT licence). | https://github.com/sparks-baird/self-driving-lab-demo [V, cloned; last commit 2026-07-29] | The README describes a "<$100" light-mixing task and a "<300 USD" colour-matching extension. These are cost anchors for educational self-driving labs. |
| 1.11 | Boiko, D.A., MacKnight, R., Kline, B., Gomes, G. (2023). "Autonomous chemical research with large language models." *Nature* 624, 570–578. | https://doi.org/10.1038/s41586-023-06792-0 [V] | Coscientist is a GPT-4 agent using search, code-execution and lab-automation tools. It is the precedent for our optional LLM layer. |
| 1.12 | Lu, C., Lu, C., Lange, R.T., Foerster, J., Clune, J., Ha, D. (2024). "The AI Scientist." arXiv:2408.06292. Journal version: Lu, C. et al. (2026), "Towards end-to-end automation of AI research," *Nature* 651, 914–919. Follow-on: Yamada, Y. et al. (2025), "The AI Scientist-v2," arXiv:2504.08066. | https://arxiv.org/abs/2408.06292 [V]; https://doi.org/10.1038/s41586-026-10265-5 [V]; https://arxiv.org/abs/2504.08066 [V] | The most visible "AI scientist" work. It is purely computational and uses no physical instruments. |
| 1.13 | Beel, J., Kan, M.-Y., Baumgart, M. (2025). "Evaluating Sakana's AI Scientist: Bold Claims, Mixed Results, and a Promising Future?" arXiv:2502.14297 (SIGIR Forum 2025). | https://arxiv.org/abs/2502.14297 [V] | **The key critique.** It found poor novelty assessment, 42% of experiments failing from coding errors, and flawed or misleading results. We should claim measured optimisation performance, not "discovery". |
| 1.14 | Szymanski, N.J. et al. (2023). "An autonomous laboratory for the accelerated synthesis of inorganic materials." *Nature* 624, 86–91. Critique: Leeman, J. et al. (2024), "Challenges in High-Throughput Inorganic Materials Prediction and Autonomous Synthesis," *PRX Energy* 3, 011002. | https://doi.org/10.1038/s41586-023-06734-w [V]; https://doi.org/10.1103/PRXEnergy.3.011002 [V] | Leeman et al. re-examine all 43 claimed novel products and identify common analysis shortfalls. The lesson is that autonomous claims need independent checks, which our second bench and human audit provide. |
| 1.15 | Ramos, M.C., Collison, C.J., White, A.D. (2025). "A review of large language models and autonomous agents in chemistry." *Chemical Science* 16(6), 2514–2572. | https://doi.org/10.1039/D4SC03921A [V] | Covers the limits of LLM agents. Use it to justify putting the optimiser first and making the LLM optional. |

## 2. Learned and AI-native communications, link adaptation, agentic RF labs

| # | Citation | Verified URL / DOI | Relevance |
|---|---|---|---|
| 2.1 | O'Shea, T., Hoydis, J. (2017). "An Introduction to Deep Learning for the Physical Layer." *IEEE Trans. Cognitive Communications and Networking* 3(4), 563–575. | https://doi.org/10.1109/TCCN.2017.2758370 [V]; arXiv:1702.00832 [V] | The founding end-to-end "autoencoder" paper. Background for any learned-PHY experiments. |
| 2.2 | Dörner, S., Cammerer, S., Hoydis, J., ten Brink, S. (2018). "Deep Learning Based Communication Over the Air." *IEEE JSTSP* 12(1), 132–143. | https://doi.org/10.1109/JSTSP.2017.2784180 [V] | The first over-the-air SDR implementation of a learned transceiver. It documents the simulation-to-hardware gap our bench would measure. |
| 2.3 | Aoudia, F.A., Hoydis, J. (2019). "Model-Free Training of End-to-End Communication Systems." *IEEE JSAC* 37(11), 2503–2516. | https://doi.org/10.1109/JSAC.2019.2933891 [V] | Trains without a differentiable channel model, which bridges to learning directly on hardware. |
| 2.4 | Schmitz, J., von Lengerke, C., Airee, N., Behboodi, A., Mathar, R. (2019). "A Deep Learning Wireless Transceiver with Fully Learned Modulation and Synchronization." ICC 2019 Workshops. | https://arxiv.org/abs/1905.10468 [V] | Prior art showing a learned transceiver, including synchronisation, tested over the air on SDR. |
| 2.5 | Hoydis, J. et al. (2022). "Sionna: An Open-Source Library for Next-Generation Physical Layer Research." arXiv:2203.11854. | https://arxiv.org/abs/2203.11854 [V]; docs v2.2.1 [V] | A GPU link-level simulator. Optional, for simulation baselines. |
| 2.6 | Cammerer, S. et al. (2025). "Sionna Research Kit: A GPU-Accelerated Research Platform for AI-RAN." arXiv:2505.15848 (ICMLCN 2025 demo). | https://arxiv.org/abs/2505.15848 [V] | A real-time 5G testbed built on OpenAirInterface and USRP. The abstract calls it "very affordable" relative to 5G testbeds, but it is far above our cost class. |
| 2.7 | NVIDIA Sionna Research Kit tutorial, "Agentic RF Lab" (Sionna 2.2.1). | https://nvlabs.github.io/sionna/rk/tutorials/agentic_rf_lab/Agentic_RF_Lab.html [V]; BOM https://nvlabs.github.io/sionna/rk/setup/bom.html [V] | See the dedicated subsection after this table: it is the strongest prior art and defines our gap. |
| 2.8 | Aït Aoudia, F., Hoydis, J., Cammerer, S., Maggi, L., Marti, G., Keller, A. (2026). "The AI Telco Engineer: Toward Autonomous Discovery of Wireless Communications Algorithms." arXiv:2604.19803. | https://arxiv.org/abs/2604.19803 [V] | An LLM evolutionary search for channel-estimation and link-adaptation algorithms. In simulation, its results are "competitive with and, in some cases, outperforming conventional baselines". Direct precedent for an LLM-proposer arm. |
| 2.9 | O'Shea, T.J., Corgan, J., Clancy, T.C. (2016). "Convolutional Radio Modulation Recognition Networks." arXiv:1602.04105. Also O'Shea, Roy, Clancy (2018), "Over-the-Air Deep Learning Based Radio Signal Classification," *IEEE JSTSP* 12(1), 168–179. | https://arxiv.org/abs/1602.04105 [V]; https://doi.org/10.1109/JSTSP.2018.2797022 [V] | The RadioML modulation-classification papers. |
| 2.10 | DeepSig RadioML datasets page. | https://www.deepsig.ai/datasets [V] | DeepSig warns that the 2016/2017 datasets "have several known errata" and advises researchers to generate their own. They are licensed **CC BY-NC-SA 4.0 (non-commercial)**. This supports a new, openly licensed, hardware-captured dataset. |
| 2.11 | Combes, R., Proutiere, A., Yun, D., Ok, J., Yi, Y. (2014). "Optimal Rate Sampling in 802.11 Systems." IEEE INFOCOM 2014. | https://doi.org/10.1109/INFOCOM.2014.6848225 [V]; arXiv:1307.7309 [V] | Treats rate selection as a structured bandit. Use it as the bandit baseline. |
| 2.12 | Saxena, V., Jaldén, J., Gonzalez, J.E., Bengtsson, M., Tullberg, H., Stoica, I. (2019). "Contextual Multi-Armed Bandits for Link Adaptation in Cellular Networks." Proc. NetAI '19 (ACM). | https://doi.org/10.1145/3341216.3342212 [V] | SNR-contextual bandits for choosing the modulation and coding scheme. This maps directly onto our SNR-conditioned configuration search. |
| 2.13 | Saxena, V., Tullberg, H., Jaldén, J. (2020). "Reinforcement Learning for Efficient and Tuning-Free Link Adaptation." arXiv:2010.08651. | https://arxiv.org/abs/2010.08651 [V] | Latent Thompson sampling that exploits correlation between parameters, reporting up to 100% throughput gain in simulation. A sample-efficient algorithm to test on hardware. |
| 2.14 | Shahriari, B., Swersky, K., Wang, Z., Adams, R.P., de Freitas, N. (2016). "Taking the Human Out of the Loop: A Review of Bayesian Optimization." *Proc. IEEE* 104(1), 148–175. | https://doi.org/10.1109/JPROC.2015.2494218 [V] | The standard reference for Bayesian optimisation. |
| 2.15 | Goldsmith, A.J., Chua, S.-G. (1997). "Variable-rate variable-power MQAM for fading channels." *IEEE Trans. Communications* 45(10), 1218–1230. | https://doi.org/10.1109/26.634685 [V] | Classic adaptive-modulation theory. It justifies a fixed SNR-threshold table as the conventional baseline. |
| 2.16 | Mitola, J., Maguire, G.Q. (1999). "Cognitive radio: making software radios more personal." *IEEE Personal Communications* 6(4), 13–18. Also Newman, T.R. et al. (2007), "Cognitive engine implementation for wireless multicarrier transceivers," *Wireless Communications and Mobile Computing* 7(9), 1129–1142. | https://doi.org/10.1109/98.788210 [V]; https://doi.org/10.1002/wcm.486 [V] | **Prior art to acknowledge.** Closed-loop radio-parameter optimisation (the "cognitive engine") is a 25-year-old idea. Our contribution is reproducible, low-cost, open measurement. |
| 2.17 | Shannon, C.E. (1948). "A Mathematical Theory of Communication." *Bell System Technical Journal* 27(3), 379–423. Also Polyanskiy, Y., Poor, H.V., Verdú, S. (2010), "Channel Coding Rate in the Finite Blocklength Regime," *IEEE Trans. Information Theory* 56(5), 2307–2359. | https://doi.org/10.1002/j.1538-7305.1948.tb01338.x [V]; https://doi.org/10.1109/TIT.2010.2043769 [V] | Reference ceilings. The finite-blocklength bound is the honest ceiling for short packets. |

### The NVIDIA "Agentic RF Lab" in detail (entry 2.7)

**What the agent does**
- An MCP server exposes five tools on a live OpenAirInterface 5G base station (gNB): `get_template`, `submit_estimator`, `list_estimators`, `activate_estimator` and `evaluate_estimator`.
- A coding agent (the tutorial names Claude Code and Cursor) submits C code for the uplink channel estimator.
- The server checks each candidate before it runs: it builds the code, checks for forbidden symbols, checks output and memory with AddressSanitizer, and checks latency.
- It hot-swaps accepted code into the running gNB, with a watchdog that rolls back on failure.
- Each candidate is scored on a reproducible emulated-channel loop of 30 s, measuring throughput, BLER and the selected modulation and coding scheme.

**Hardware it assumes**
- Compute: DGX Spark is recommended; Jetson AGX Thor and Orin are marked "legacy".
- RF: Ettus USRP B210.
- User equipment: Quectel RM520N 5G modem and a programmable SIM.
- RF parts: Mini-Circuits splitters and attenuators.

**Cost class:** about **US$8–10k+** [estimate]. That is B210 $2,483 [V] plus DGX Spark (~$4.7k [V-search]) plus the modem, SIM tools and RF parts.

**The tutorial's own caveats**
- It is "a blueprint and a tech demo for educational purposes".
- "A single evaluation varies by 1 to 2 Mbit/s, which exceeds the differences between these weights."
- The server "has no authentication … use it in an isolated lab network only".

**Why it matters for us:** this is the strongest prior art and it defines our gap. We would run the same loop at about one-tenth the cost, on amateur-band hardware, with open data.

## 3. Open-source SDR tooling and education

| Item | Verified source | Facts | Fit |
|---|---|---|---|
| **GNU Radio** | https://www.gnuradio.org/ [V]; git tags [V] | Stable: **v3.10.12.0**. **4.0.0-RC3** was announced 2026-10-13 and is still a release candidate. | Build on 3.10; treat 4.0 as a watch item. |
| **gr-satellites** | https://gr-satellites.readthedocs.io/ [V]; repo [V] | Decoders for amateur satellites. v5.9.0, **GPL-3.0**. Its `LLM_POLICY.md` allows LLMs to "analyze … review. But not to create". | A model amateur out-of-tree module, and a signal of community norms on LLM use. |
| **PySDR** (Marc Lichtman) | https://pysdr.org/ [V] | Free textbook, **CC BY-NC-SA 4.0**. The Pluto chapter says to transmit first over a cable with an attenuator. It gives TX gain as "−90 to 0 dB", RX gain as 0–74.5 dB, and continuous capture of about 5 MS/s over USB 2.0. | Core curriculum. Link to it rather than copy it, because of the NC licence. |
| **pyadi-iio / libiio** | https://analogdevicesinc.github.io/pyadi-iio/ [V, v0.0.21]; libiio v1.0.0 [V] | Python control of the Pluto. | The simplest optimiser interface. |
| **SoapySDR** | repo [V] | A vendor-neutral SDR API under the Boost Software License 1.0; v0.9.0. | Lets the same code run across devices, which supports the cross-bench claim. |
| **HackRF One / Pro** | https://greatscottgadgets.com/hackrf/one/ [V]; https://hackrf.readthedocs.io/en/latest/hackrf_one.html [V] | 1 MHz–6 GHz, **half-duplex**, maximum input **−5 dBm** ("permanent damage"), maximum TX from −10 dBm to 15 dBm depending on frequency. The Pro covers 100 kHz–6 GHz and is also half-duplex. | Workable but half-duplex and 8-bit. Fixed attenuation is mandatory. |
| **ADALM-PLUTO** | https://wiki.analog.com/university/tools/pluto/devs/specs [V] | AD9363, 1 TX and 1 RX, **full duplex**, 325 MHz–3.8 GHz, ≤20 MHz bandwidth, ≤61.44 MS/s. An ADI-provided "AD9364" unlock (documented in PySDR) extends it to 70 MHz–6 GHz outside the specification. I could not extract its isolation or output-power values [U]. | **Best value node.** Covers the 70 cm, 33 cm, 23 cm and 13 cm amateur bands. |
| **LimeSDR Mini 2.0** | https://limemicro.com/sdr/limesdr-mini-2-0/ [V] | 10 MHz–3.5 GHz, 1 TX and 1 RX, **full duplex**, 30.72 MS/s, USB 3.0. Store shows **"Sold out."** | Not a dependency. |
| **bladeRF 2.0 micro** | https://www.nuand.com/product/bladerf-xa4/ [V price] | Specifications not opened [U]. | An upgrade path. |
| **USRP B200/B210** | https://www.ettus.com/all-products/ub200-kit/ [V] | 70 MHz–6 GHz, 1×1 or 2×2. | A research comparator only. |
| **RTL-SDR Blog V4L** | https://www.rtl-sdr.com/buy-rtl-sdr-dvb-t-dongles/ [V] | **Receive-only.** It replaces the V4 and needs current drivers. | A cheap independent monitor. |

## 4. Bench RF measurement on a budget

**Fixed attenuators**
- Mini-Circuits BW-S10/S20/S30/S40W2+ (2 W, SMA) cost **$45.88** each [V].
- The S30 and S10 showed zero stock on 2026-12-20.

**Programmable attenuation**
- Mini-Circuits ZX76-31R5A-PPS+ is a 0–31.5 dB digital step attenuator, DC–4 GHz, **$142.06** [V].
- It is driven by a microcontroller.
- It is the key enabler for repeatable automated SNR sweeps.

**Monitor splitter:** ZN2PD2-50-S+, $105.62 [V].

**Instruments**
- tinySA Ultra: about $139–261 [V-search]. Sellers are listed at https://tinysa.org/wiki/pmwiki.php?n=Main.Buying [V].
- NanoVNA-H4: about $60–82 [V-search].
- LiteVNA: about $212–216 [V-search].
- Re-quote all three before budgeting.

**Shield boxes**
- Commercial Ramsey boxes cost about $1,400 or more [V-search].
- A DIY metal box with SMA bulkheads is the budget path [U].

**Practical issues.** These come from verified specifications plus standard practice; Phase 0 must measure them.
1. **Damage and compression.** HackRF's −5 dBm input limit is verified; Pluto's is not. Use ≥60 dB of fixed attenuation between any TX and any RX before adding variable attenuation.
2. **Leakage floor.** Board and cable radiation can bypass the attenuators and cap the achievable path loss. Measure it with a terminated chain, and shield if needed.
3. **Clock realism.** Single-Pluto loopback shares one oscillator, so there is no carrier frequency offset. Two Plutos give realistic synchronisation conditions.
4. **USB 2.0.** The Pluto streams about 5 MS/s continuously, which is ample for narrowband amateur-legal waveforms.

## 5. Reticulum, MeshChat, RNode

**Reticulum (manual v1.6.2)** — https://reticulum.network/manual/ [V]
- A cryptographic mesh networking stack for slow links: at least 5 bit/s, a 500-byte MTU and half-duplex.
- Interfaces (whatis.html):
  - Ethernet/WiFi; TCP and UDP over IP.
  - LoRa via RNode.
  - KISS TNCs and AX.25 KISS.
  - Serial; I2P; stdio pipes.
  - Custom Python interfaces.
- Design goals include "Encryption by default" and "Unlicensed use" over ISM, PMR, CB, LoRa or WiFi (understanding.html).
- Cryptography: X25519/Ed25519, AES-256-CBC and HMAC-SHA256.

**What the manual says about amateur radio** (verbatim; nothing more specific appears in the whatis, understanding, interfaces, hardware, zen or software pages):

> "If you're using Reticulum on amateur radio spectrum, you might want to use the AX.25 KISS interface. This way, Reticulum will automatically encapsulate it's traffic in AX.25 and also identify your stations transmissions with your callsign and SSID. Only do this if you really need to! … A more efficient way is to use the plain KISS interface with the beaconing functionality described above." Warning: "Radio frequency spectrum is a legally controlled resource, and legislation varies widely around the world. It is your responsibility to be aware of any relevant regulation for your location, and to make decisions accordingly." (https://reticulum.network/manual/interfaces.html, "AX.25 KISS Interface")

The RNode and KISS interfaces offer optional `id_callsign` and `id_interval` beacons.

On unencrypted operation:

> "Reticulum also offers … unencrypted packets (for local broadcast purposes only)." … "Plain destinations are only reachable directly, and packets addressed to plain destinations are never transported over multiple hops … To be transportable over multiple hops in Reticulum, information must be encrypted, since Reticulum uses the per-packet encryption to verify routing paths and keep them alive." (https://reticulum.network/manual/understanding.html)

On encryption as a design principle: "It is not optional. It is not a plugin. … If you were to strip the encryption from Reticulum, the routing would break." (https://reticulum.network/manual/zen.html)

**Interpretation (not legal advice).** The manual claims no amateur-band compliance and has no unencrypted multi-hop mode. Under §97.113(a)(4), US amateur use is therefore limited at most to single-hop "plain" destinations with callsign ID. Routed Reticulum, including MeshChat messaging, belongs on Part 15 ISM (RNode LoRa) or IP links.

**Licence red flag.** The Reticulum License (https://reticulum.network/manual/license.html [V]) is MIT-style text with two added conditions:
- No use in systems that can "purposefully do harm to human beings".
- It "shall not be used, directly or indirectly, in the creation of an artificial intelligence, machine learning or language model training dataset, including but not limited to any use that contributes to the training or development of such a model or algorithm."

**This conflicts directly with an AI/ML lab that publishes datasets.** Keep Reticulum out of the ML and data pipeline, or get legal review. The manual's "Brandolini's Reference" chapter and the RNode README also condemn LLM-generated Reticulum derivatives, so any AI assistance must be disclosed and human-accountable.

**MeshChat (upstream)** — https://github.com/liamcottle/reticulum-meshchat [V, cloned]
- **MIT licence**, latest tag **v2.4.0** (2026-07-06), last commit 2026-11-12.
- A desktop and web client (Electron, Docker, Raspberry Pi, Termux).
- Features: LXMF messaging, files, Nomad Network pages, propagation nodes, and beta Codec2 voice calls.
- It runs "Over low-powered, license-free, ISM band LoRa Radio, with an RNode".
- The Reticulum manual now lists **MeshChatX**, a separate project, instead.

**RNode firmware** — https://github.com/markqvist/RNode_Firmware [V]
- **GPL-3.0**, tag v1.17.
- Supported boards:
  - LilyGO: T-Beam, T-Beam Supreme, T3S3, LoRa32 v1.0/2.0/2.1, T-Deck, T-Echo.
  - Heltec: LoRa32 v2/v3/v4, T114.
  - RAK4631.
  - Seeed XIAO ESP32S3 with Wio-SX1262.
  - Homebrew ATmega and ESP32 builds.
- Prices:
  - **Heltec WiFi LoRa 32 V3: $18.90–20.90** [V].
  - **LilyGO T-Beam: from $30.77** [V].
- A two-node LoRa kit therefore costs under $100.

## 6. Regulatory facts (US; eCFR current as of 2026-12-17)

Source: the eCFR renderer API, `https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-47?part=97&section=…` [V].

**§97.113** (last amended 2014). The task brief's paragraph numbers are slightly off. The actual structure is:
- **(a)(2)** bans "Communications for hire or for material compensation, direct or indirect, paid or promised".
- **(a)(3)** bans communications in which the licensee or control operator "has a pecuniary interest, including communications on behalf of an employer".
- **The teacher exception is (a)(3)(iii)**, not (c): "A control operator may accept compensation as an incident of a teaching position during periods of time when an amateur station is used by that teacher as a part of classroom instruction at an educational institution."
- **(a)(4)** bans "messages encoded for the purpose of obscuring their meaning".
- *Implication:* grant-paid staff should not be control operators for on-air transmissions. Whether a hackerspace counts as an "educational institution" is unresolved [U].

**§97.309**
- (a)(4) allows "any technique whose technical characteristics have been documented publicly".
- Under (b), unspecified codes must not obscure meaning, and the FCC can require a "record, convertible to the original information".
- *Implication:* waveforms the agent generates must be documented and logged in decodable form.

**§97.307 symbol rate**
- FCC 23-93, **88 FR 85126, published 2023-12-07, effective 2024-01-08** (https://www.federalregister.gov/documents/2023/12/07/2023-26770/ [V]; text via govinfo [V]):
  - Removed the HF 300-baud limits and the 1,200-baud limit on 28.0–28.3 MHz.
  - Replaced them with a **2.8 kHz bandwidth limit**.
  - 300 baud remains on 2200 m and 630 m.
- The companion FNPRM (88 FR 85171 [V]) proposed dropping the VHF/UHF limits but is **not adopted**. Current limits:
  - **6 m and 2 m:** 19.6 kbaud / 20 kHz.
  - **1.25 m (222–225 MHz) and 70 cm:** 56 kbaud / 100 kHz.
  - **33 cm and up:** no symbol-rate cap.
- 91 FR 1405 (2026-01-14, effective 2026-02-13) changed only the 60 m paragraph.

**§97.5(b)(2) club station.** Held by a trustee "designated by an officer of the club" who holds an operator licence. The club must have "at least four persons", "a name, a document of organization, management, and a primary purpose devoted to amateur service activities".

**Club licence process.** The FCC does **not** issue new club licences directly.
- §97.17(b)(2) routes applications through a 501(c)(3) **Club Station Call Sign Administrator (CSCSA)**.
- FCC Public Notice **DA 25-766 (2025-08-27)** added Central Alabama VEC (https://docs.fcc.gov/public/attachments/DA-25-766A1.pdf [V]).
- ARRL lists five CSCSAs: ARRL VEC, W5YI-VEC, W4VEC, CAVEC and Anchorage ARC VEC (https://www.arrl.org/club-call-signs [V]).
- Steps: register a club **FRN** in CORES (not a personal FRN), then file **Form 605-C** signed by the trustee and a second officer.
- A person may be trustee of only one club station.
- The FCC fee is **$35** (47 CFR 1.1102 [V]).

**Automatic control and station ID**
- §97.221(b) allows automatically controlled data stations on **6 m and shorter** wavelengths, plus listed HF sub-bands.
- §97.119 requires station ID at the end of each communication and at least every 10 minutes.

**Part 15**
- §15.1(b): radiators not complying with Part 15 "must be licensed".
- §15.3(o): an intentional radiator emits RF "by radiation or induction".
- §15.3(z): an unintentional radiator sends RF "by conduction … not intended to emit RF energy by radiation".
- §15.23: home-built devices (≤5, not marketed, not from a kit) need no equipment authorisation but require "good engineering practices".
- §15.209: radiated limits, e.g., 200 µV/m at 3 m for 216–960 MHz and 500 µV/m above 960 MHz.
- §15.5: no harmful interference.
- *Interpretation [not legal advice]:* a cabled, terminated bench with leakage below §15.209 limits is defensible without a licence. Running it on amateur frequencies with a licensed control operator present removes doubt.

**Part 5.** §5.3 covers "Experimentations in scientific or technical radio research" [V]. It is only needed for non-amateur frequencies or compensated on-air work.

## 7. Related open projects and the gap

| Project | Verified source | Relevance |
|---|---|---|
| **FreeDV / RADE** | https://freedv.org/ [V]; Rowe, D., Valin, J.-M. (2025), "RADE: A Neural Codec for Transmitting Speech over HF Radio Channels," Proc. WASPAA 2025, arXiv:2505.06671 [V]; ARDC grant Feb 2023, $420,486, https://www.ardc.net/apply/grants/2023-grants/enhancing-hf-digital-voice-with-freedv/ [V] | **Key precedent.** An autoencoder physical layer is already FreeDV's "flagship mode" on amateur HF, funded by ARDC. Frame our project as complementary *measurement and education infrastructure*. |
| **OpenMesh Voice Network** (ARDC, Oct 2025, $33,000) | https://www.ardc.net/apply/grants/2025-grants/grant-openmesh-voice-network/ [V] | An open 70 cm mesh carrying voice and data: 50 kHz channel, TDMA, strong FEC. **Its AI component is "AI based voice compression" (~4,800 bps)**, which is a neural codec, not an experiment-running agent. |
| **HamSCI** | https://hamsci.org/ [V] | "Ham Radio Science Citizen Investigation". A precedent for rigorous amateur citizen science and a possible collaborator (not contacted). |
| **OpenAirInterface / srsRAN** | https://openairinterface.org/ [V] (OAI Public License V1.1); https://www.srsran.com/ [V] | Open 5G stacks. Out of scope. |
| **M17** | https://github.com/M17-Project/M17_spec [V; GPL-2.0]; m17project.org returned 403 | An open ham digital-radio protocol. A candidate "documented waveform". |
| **Codec 2 / freedv-gui** | git tags [V] (codec2 1.3.0; freedv-gui v2.4.1) | Open low-rate voice building blocks. |
| **Open OTA-autoencoder repositories** | [U]: GitHub search is not reachable here | The literature (2.2, 2.4) shows implementations exist. I did not confirm a maintained amateur repository. |

**The gap.** Each piece exists separately:
- Agentic hardware-in-the-loop labs, but at $8–10k+ and specific to 5G (NVIDIA).
- Learned PHY in amateur use (RADE).
- Cheap self-driving-lab teaching demos, but outside RF.
- RF datasets, but with errata and a non-commercial licence (RadioML).

Nothing verified offers an **affordable (<$1k), two-node, closed-loop SDR bench on amateur bands, with pre-registered baselines, an openly licensed hardware-captured dataset, and cross-bench replication**.

---

## Hardware price table (checked 2026-12-20)

| Item | Price (USD) | Vendor URL | Notes |
|---|---|---|---|
| ADALM-PLUTO | **253.32** | https://www.digikey.com/en/products/detail/analog-devices-inc/ADALM-PLUTO/6624230 | Read through a page fetch (curl got 403). Full duplex. |
| HackRF One | 339.95 (**retired** listing) | https://www.sparkfun.com/hackrf-one.html | Half-duplex. |
| HackRF Pro | 400.00 (backorder) | https://www.sparkfun.com/hackrf-pro.html | Half-duplex. |
| LimeSDR Mini 2.0 | **[U]**: "Sold out" (placeholder $10,000); RigPix $502 (2026-01) | https://store.limemicro.com/products/limesdr-mini-2-0 | Full duplex. |
| bladeRF 2.0 micro xA4 / xA9 | 540 / 860 | https://www.nuand.com/shop/ | — |
| USRP B200 / B210 (board only) | 1,521 / 2,483 | https://www.ettus.com/all-products/ub200-kit/ ; /ub210-kit/ | — |
| RTL-SDR Blog V4L (dongle / with antenna kit) | 37.95 / 47.95 | https://www.rtl-sdr.com/buy-rtl-sdr-dvb-t-dongles/ | Receive only. |
| Mini-Circuits BW-S{10,20,30,40}W2+ | 45.88 each | https://www.minicircuits.com/WebStore/dashboard.html?model=BW-S40W2%2B | S30 and S10 out of stock. |
| Mini-Circuits ZX76-31R5A-PPS+ | 142.06 | same site, model ZX76-31R5A-PPS%2B | Step attenuator. |
| Mini-Circuits ZN2PD2-50-S+ | 105.62 | same site | Optional. |
| tinySA Ultra | ~139–261 [V-search] | seller list on tinysa.org | Re-quote. |
| NanoVNA-H4 / LiteVNA | ~60–82 / ~212–216 [V-search] | — | Optional. |
| Ramsey shield box | ≥~1,400 [V-search] | TestEquity / Saelig | Use a DIY alternative. |
| Heltec LoRa32 V3 / LilyGO T-Beam | 18.90–20.90 / from 30.77 | heltec.org ; lilygo.cc | RNode boards. |
| NVIDIA DGX Spark | ~4,699 [V-search] | — | For comparing cost class only. |

---

## Implications for the research design

**Feasibility.** High, provided the claims stay modest. A two-Pluto conducted bench can search over modulation, coding, framing, symbol rate and power using GNU Radio or Python. NVIDIA's tutorial validates the agent-testbed pattern: MCP tools, sandboxed checks, rollback and reproducible channel loops. The self-driving-lab literature validates the optimiser loop. Our novelty is cost, openness, amateur relevance and replication, not the concept (2.16).

**Risks and mitigations**
1. *Evaluation noise larger than the effects being measured*, as NVIDIA's own tutorial reports. Pre-register replicate counts, confidence intervals and a minimum detectable effect.
2. *AI overclaiming* (1.13, 1.14). Make Bayesian optimisation or Thompson sampling the primary arm. Make the LLM arm optional and compare it at equal trial budget. A human audits every on-air waveform.
3. *Unverified Pluto RF limits.* Characterise them in Phase 0 with ≥60 dB of fixed attenuation and an independent receiver.
4. *Regulatory exposure* under §97.113(a)(2)–(4) and §97.309. Keep year 1 conducted-only. Do on-air work under the club station with volunteer control operators.
5. *Licences and community norms:* the Reticulum licence's ML clause, and the LLM policies of Reticulum and gr-satellites. Run Reticulum as a separate community-networking education track, kept out of the ML pipeline, and disclose AI assistance.
6. *Supply:* LimeSDR is sold out and SparkFun has retired the HackRF One. Standardise on Pluto, with SoapySDR for portability.

**Defensible research questions**
- **RQ1 (sample efficiency).** With SNR set by the step attenuator plus digital AWGN, does a closed-loop optimiser over a discrete space (modulation × FEC rate × symbol rate × frame length × TX gain) reach at least 95% of oracle goodput in fewer trials than random search? Does it beat a fixed SNR-threshold table?
  - **Baselines:** exhaustive grid (the oracle), fixed adaptive-modulation table (2.15), blinded hand-tuning by experienced operators, random search, and bandits (2.11–2.13).
  - **Ceilings:** Shannon capacity and the finite-blocklength bound (2.17).
- **RQ2 (reproducibility).** After calibration, do two independently built benches agree on throughput-versus-SNR curves and configuration rankings? Use pre-stated tolerances, for example an SNR offset of ≤1 dB and Kendall τ ≥ 0.8.
- **RQ3 (exploratory).** At equal budget, does an LLM proposer lower regret compared with Bayesian optimisation? How often does it violate constraints? Publish negative results.

**Recommended bench (one node pair)**
- RF chain: Pluto A TX → 30 dB pad → ZX76 step attenuator (0–31.5 dB) → 30 dB pad → Pluto B RX. That gives 60–91.5 dB of path loss.
- Terminate unused ports.
- Send feedback out of band through the host.
- Add an RTL-SDR V4L as an independent monitor.
- A Raspberry Pi Pico controls the attenuator.
- The host runs GNU Radio 3.10, pyadi-iio and an experiment manager. The manager logs configuration, firmware versions, attenuator state and temperature.
- Publish data under CC BY 4.0.

**Bill of materials (excluding host computer)**

| Line | Cost |
|---|---|
| 2 × Pluto | $506.64 |
| 2 × 30 dB pads | $91.76 |
| Step attenuator | $142.06 |
| RTL-SDR V4L | $37.95 |
| **Verified subtotal** | **$778.41** |
| Cables, adapters, terminations, Pico, hub [U estimate] | +$60–100 |
| **Total** | **≈ $840–880** |

- Adding a tinySA Ultra brings the total to about $1,000.
- **Cheapest credible two-node bench:** 2 × Pluto + 2 × 30 dB pads + cables ≈ **$630**. SNR is then varied only through the Pluto's software TX gain and digital AWGN.
- RQ2 requires **two** benches, about $1.7k.

**Explicitly out of scope**
- Encrypted traffic or Reticulum routing on amateur frequencies.
- Reticulum or MeshChat in any ML or dataset role.
- 5G/OAI, MIMO and GPU-scale model training.
- HF power amplifiers.
- Unattended on-air agents in year 1.
- Claims of "discovery", "beating Shannon" or new theory.
- Paid or contract services that §97.113 prohibits.

---

## Not verified (for the outstanding-information register)

- Pluto TX/RX isolation, maximum output and maximum safe input (the ADI values are in graphics; analog.com was unreachable).
- LimeSDR Mini 2.0 price and availability.
- tinySA, NanoVNA, LiteVNA, shield-box and DGX Spark prices (search summaries only).
- bladeRF specifications.
- Whether a hackerspace is an "educational institution" under §97.113(a)(3)(iii).
- Part 15 status of a conducted bench.
- How far Reticulum's ML clause reaches.
- srsRAN licence.
- A maintained amateur OTA-autoencoder repository.
- M17 website.
