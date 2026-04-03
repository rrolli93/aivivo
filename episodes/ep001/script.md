# AI in Vivo — Episode 1
## AlphaFold 3 Changed Everything. Here's What Actually Happened.

*Generated using Claude (Anthropic API)*

---

[HOOK]
$3 trillion. That's the estimated value of the global pharmaceutical industry. And in 2024, a single AI system called AlphaFold 3 upended the entire field. We're talking about a 76% accuracy on predicting how proteins bind to small molecules - a crucial metric for drug discovery that previous computational methods struggled to crack. This was a game-changer, and it immediately sparked major deals with big pharma. We're going to break down exactly what happened with AlphaFold 3, and why it's the most important AI breakthrough you've never heard of.

[CONTEXT]
AlphaFold 2 was already a breakthrough - the first system to accurately predict the 3D structure of proteins from their amino acid sequence. But there was a crucial gap for drug discovery. Knowing the shape of a protein is like knowing the shape of a lock, but you also need to know how a key (a small molecule drug) fits into that lock. That's what's called the protein-ligand binding pose, and that's where AlphaFold 2 fell short.

[THE STORY]
Enter AlphaFold 3. Published in Nature in May 2024 by the Abramson, Evans, and O'Neill team at DeepMind, this was the first AI system that could accurately predict not just protein structures, but how those proteins bind to anything - small molecules, DNA, RNA, other proteins. The benchmark number here is 76% accuracy on the PoseBusters dataset, which measures protein-ligand binding pose prediction. Previous state-of-the-art computational methods were under 50%.

This breakthrough immediately paid off in the real world. In early 2024, DeepMind's spinout Isomorphic Labs announced two major pharma partnerships - a $1.7 billion deal with Eli Lilly and a $1.2 billion deal with Novartis, both centered on using AlphaFold 3 for drug discovery. This was a huge commercial validation, showing that big pharma was willing to bet big on this technology.

But the release of AlphaFold 3 wasn't without controversy. Unlike the fully open-sourced AlphaFold 2, DeepMind only released the model weights for non-commercial research. The academic community cried foul, calling it a regression from the open science ethos. DeepMind said this was to prevent misuse, but it left a sour taste.

And AlphaFold 3 still has its limits. It struggles with intrinsically disordered proteins, which make up about 30% of the human proteome and include important cancer targets like c-Myc. These proteins don't have a fixed 3D structure, and AlphaFold 3's static predictions aren't a good fit. It also falters on predicting binding poses for completely novel drug scaffolds that the model has never seen before.

[THE AI ANGLE]
So AlphaFold 3 was a breakthrough, but it's just one piece of a much larger shift happening in the field of AI-assisted drug discovery. We're moving from the era of just predicting protein structures to the era of actually designing proteins and small molecules from scratch.

Systems like ESM3 from EvolutionaryScale can generate brand new protein sequences with desired properties. RFdiffusion from the Baker Lab uses diffusion models to design protein binders de novo. And you can combine these generative models with AlphaFold 3 to create a full design loop - RFdiffusion designs a candidate, AlphaFold 3 verifies the complex, ESM3 optimizes the sequence, and then you synthesize and test.

What used to take years of crystallography and wet lab work can now be done in a computational pipeline in a matter of days. This is the real revolution that's going underappreciated.

[WHY IT MATTERS]
The implications are staggering. Insilico Medicine just put the first fully AI-designed small molecule drug, INX-315, into Phase 2 clinical trials in 2024. This CDK12 inhibitor was generated end-to-end by their AI platforms. And the economics are brutal - computational hit validation costs around $50,000, compared to $5 million for a traditional high-throughput screening campaign. That's a 100x difference.

We're seeing pipeline timelines compressed from 3-5 years down to 12-18 months, and costs slashed from $50 million to $5-10 million. This is going to completely reshape the economics and timelines of drug discovery. The pharmaceutical industry has never faced a threat like this before.

[TAKEAWAY]
The big question we have to ask is: who will control the future of drug discovery? Will it be the traditional pharmaceutical giants, or will it be the new generation of AI-first biotech companies? Because if the latter, then the balance of power in a $3 trillion industry is about to shift dramatically. The legacy players better get ready.
