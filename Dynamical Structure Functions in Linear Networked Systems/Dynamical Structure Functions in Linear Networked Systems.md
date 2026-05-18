# Dynamical Structure Functions in Linear Networked Systems

## Abstract

The dynamical structure function (DSF) is a representation of a linear time-invariant system that sits strictly between a transfer function and a full state-space realization. It was introduced to answer a concrete modeling question: when only some variables are measured, what structural information about causal dynamical dependencies among those measured variables is actually inferable from data, without pretending that hidden-state structure is identifiable? In the DSF, the measured variables satisfy
\[
Y(s)=Q(s)Y(s)+P(s)U(s), \qquad G(s)=(I-Q(s))^{-1}P(s),
\]
where \(Q\) captures directed open-loop dependencies among manifest variables and \(P\) captures direct input-to-manifest effects. This factorization preserves substantially more structure than \(G\) alone, but suppresses hidden-state coordinate details that are not invariant or realistically identifiable. That intermediate level of description is the point of the framework, not a side effect. The literature centered on entity["people","Sean C. Warnick","systems theorist"] and collaborators—especially across entity["organization","Brigham Young University","Provo, UT, US"], the entity["organization","University of Cambridge","Cambridge, England, UK"], entity["organization","Imperial College London","London, England, UK"], and the entity["organization","California Institute of Technology","Pasadena, CA, US"]—developed the DSF as a coherent research program spanning structural semantics, identifiability, robust reconstruction, minimal realization, distributed control, vulnerability analysis, and later abstractions of dynamic networks. The framework is mathematically elegant and conceptually clarifying, but its practical reconstruction theory still depends on nontrivial experimental conditions and remains less mature than the structural theory itself. citeturn21view1turn25view1turn27view0turn36view0turn24view0turn38view0turn43view0

## Executive Summary

The DSF was introduced because transfer functions are too weak and state-space models are too strong for many partially observed networked systems. A transfer function \(G\) summarizes only closed-loop input-output behavior; it does not say which measured signals directly drive which other measured signals, because hidden-state-mediated cancellations can produce the same \(G\) under wildly different internal architectures. A state-space model \((A,B,C,D)\), by contrast, can encode a detailed internal graph, but that graph is not invariant under hidden-state coordinate changes and is usually not identifiable from input-output experiments without strong additional assumptions. The DSF formalizes the part of structure that survives this gap: causal dependencies among manifest variables and inputs, after hidden states are eliminated but before all structure is collapsed into \(G\). citeturn20view2turn21view1turn19view4turn27view0turn36view0

Technically, the DSF is not a sparse transfer function. Its entries are transfer functions, but they are organized as a causal factorization \(G=(I-Q)^{-1}P\) in which \(Q_{ij}\) means “measured signal \(y_j\) drives measured signal \(y_i\) in open loop, after hidden states are absorbed into the edge dynamics,” whereas \(G_{ij}\) means only “input \(u_j\) affects output \(y_i\) in closed loop.” These are different semantics. A transfer matrix can be dense while the DSF is sparse, and the same \(G\) can be compatible with many different DSFs. Conversely, the DSF is not a full internal realization: it is invariant to hidden-state coordinate changes, suppresses hidden-state interconnections, and should not be interpreted as a literal physical component graph unless extra assumptions justify that step. citeturn21view1turn25view1turn37view0turn27view3turn28view1

The central theoretical contributions of the DSF literature are fourfold. First, the foundational papers established existence, uniqueness for a fixed manifest/hidden partition, invariance under hidden-state coordinate transformations, and the transfer-function identity \(G=(I-Q)^{-1}P\). Second, reconstruction theory showed that DSF recovery from \(G\) is generically nonunique: for a \(p\)-output DSF with hollow \(Q\), \(p^2-p\) independent pieces of structural information must be fixed to resolve the ambiguity, and classical target specificity is sufficient but not necessary. Third, robust reconstruction work extended exact structural theory to noisy, nonlinear, and finite-data settings using model-selection and polynomial-time heuristics, and later to passive, time-domain, and non-target-specific settings. Fourth, realization theory showed that DSF-minimal realizations can require more states than transfer-function-minimal realizations and may require uncontrollable modes, exposing latent complexity that \(G\) hides. citeturn25view1turn26view0turn24view0turn36view0turn19view3turn33view0turn35view0turn30view0turn30view1turn31view0

Applications have been strongest where full mechanism inference is unrealistic but interaction structure among measured variables matters: systems biology and biochemical reaction networks, social-media influence modeling, structured distributed control, and vulnerability analysis of cyber-physical or networked control systems. In all of these settings, the DSF is useful precisely because it gives a causal interaction model at the measurement level, not because it reconstructs the full physics. citeturn19view3turn36view0turn12search8turn14search13turn38view0turn43view0

The most important unresolved questions are practical and conceptual together: scalable high-dimensional reconstruction; statistically principled inference under severe noise and limited excitation; nonlinear, stochastic, and time-varying generalizations with equally clear semantics; systematic DSF-compatible controller and observer synthesis; and a fuller realization theory for broader system classes. The DSF literature has matured into a rich specialized toolkit, and later work on dynamic-network abstractions and well-posedness broadened the surrounding theory, but the framework has not yet become a standard language across the wider systems community. Its intellectual value remains high, and its practical ceiling is likely not yet reached. citeturn13search0turn13search2turn13search7turn17search15turn11search3turn18search2

## Historical Motivation and Mathematical Foundations

### Why the DSF was introduced

The historical motivation is easiest to state negatively. In many biological, social, and engineered networks, one measures only a subset of the variables. In those regimes, input-output identification may recover a transfer function, but transfer-function sparsity is not a reliable description of internal causal architecture. The foundational DSF papers gave explicit examples where the same \(G\) is compatible with decoupled and coupled internal structures, even when output equations are fixed and realizations are minimal. They also showed a stronger statement: absent additional information, any chosen internal signal structure \(Q\) can be paired with some \(P\) to match a given \(G\). That is exactly why “infer the network from the transfer function” is ill-posed. citeturn20view2turn25view1

The positive motivation is that there is still some meaningful structure to recover, but it lives at the level of manifest signals. In the language developed by Warnick’s group, the DSF encodes a system’s **signal structure**: open-loop causal dependencies among manifest variables. That concept was introduced because it is weaker than complete computational or state-space structure but stronger than transfer sparsity, and because it is invariant to hidden-state coordinate transformations that make naïve internal graphs nonidentifiable. This is the technical content of the often-repeated slogan that the DSF is “intermediate between transfer functions and state-space models.” citeturn27view0turn28view0turn28view1turn19view4

This motivation is especially compelling in systems biology, where time-series measurements often cover only a few proteins, genes, or reporter signals while many biochemical states are hidden; in social or influence networks, where only macroscopic activity signals are observed; in cyber-physical systems, where communication, sensing, and actuation pathways matter as much as behavior; and in distributed control, where communication architecture is poorly captured by controller transfer-matrix sparsity alone. The 2011 systems-biology reconstruction paper, the 2012 identifiability paper motivated by the Per-Arnt-Sim kinase pathway, the 2015 biochemical-subnetwork identification work, and the 2013 controller-design paper all make variants of this point from different applications. citeturn19view3turn36view0turn14search13turn38view0turn11search16

### A precise hierarchy of dynamical description

The DSF literature eventually organized several notions of structure into a hierarchy. A particularly useful comparison is:

| Representation | What it preserves | What it suppresses | Typical ambiguity |
|---|---|---|---|
| State-space realization \((A,B,C,D)\) | Specific hidden-state coordinates; detailed computational graph; input-state-output couplings | Nothing structural at the chosen coordinate level | Many realizations for the same \(G\) due to similarity transforms |
| Dynamical structure function \((Q,P)\) | Open-loop causal dependencies among manifest variables and inputs; hidden-state-mediated dynamics on manifest edges | Hidden-state coordinates, hidden-state graph, many computational details | Many DSFs for the same \(G\) unless extra structural information is given |
| Transfer function \(G\) | Closed-loop input-output behavior only | Manifest-variable decomposition, internal signal routes, hidden-state semantics | Unique as behavior, structurally very weak |

This comparison is not merely philosophical. The 2010 ACC paper on structural representations distinguished complete computational structure, subsystem structure, signal structure, and transfer sparsity, and stressed that these are different mathematical objects, not synonyms. In particular, signal structure graphs have manifest signals as vertices and transfer-function modules as edges, whereas computational and subsystem structures place systems or variables in different roles. That semantic distinction matters any time one tries to interpret a learned graph causally. citeturn28view0turn28view1turn28view2

A careful caveat is needed. The DSF is weaker than a state-space realization only with respect to hidden-state information. If the entire state vector is measured, then the DSF collapses to a state-level signal graph and the ambiguity disappears. The foundational paper states this explicitly: if \(p=n\), the dynamical structure can be reconstructed. At the opposite extreme, repeated abstraction can push the model all the way to a transfer function. Later work on dynamic-network abstractions and dynamical network functions made this “spectrum of structural informativity” explicit, with the DSF occupying one important but non-maximal point on that spectrum. citeturn19view4turn13search0turn13search2turn15search3

A compact chronology of the research program is as follows. The 2006–2008 period introduced DSFs for reverse engineering and established the first necessary-and-sufficient reconstruction conditions. Around 2010–2012, the literature clarified structural semantics, relations among multiple notions of structure, robust reconstruction, and generalized identifiability conditions. The 2013–2016 period extended the theory to polynomial-time robust algorithms, distributed controller design with signal-structure constraints, vulnerability analysis, minimal realization, and passive reconstruction. The 2018–2020 period broadened the surrounding theory toward dynamic-network functions, abstractions, immersions, and well-posedness. More recent work includes stochastic and biological-network inference that uses DSF-style abstractions without necessarily remaining inside the original core lineage. citeturn6search4turn25view1turn27view0turn19view3turn36view0turn33view0turn38view0turn31view0turn35view0turn13search0turn13search7turn11search3turn17search15

### Formal derivation from a partially observed LTI system

The canonical DSF derivation starts from a continuous-time LTI realization in which the measured outputs are partial state measurements:
\[
\begin{bmatrix}\dot y\\ \dot z\end{bmatrix}
=
\begin{bmatrix}
A_{11} & A_{12}\\
A_{21} & A_{22}
\end{bmatrix}
\begin{bmatrix} y\\ z\end{bmatrix}
+
\begin{bmatrix}B_1\\B_2\end{bmatrix}u,
\qquad
y=\begin{bmatrix}I & 0\end{bmatrix}\begin{bmatrix}y\\z\end{bmatrix}.
\]
Taking Laplace transforms under zero initial conditions and eliminating \(Z(s)\) gives
\[
sY = W(s)Y + V(s)U,
\]
with
\[
W(s)=A_{11}+A_{12}(sI-A_{22})^{-1}A_{21}, \qquad
V(s)=B_1+A_{12}(sI-A_{22})^{-1}B_2.
\]
If \(D(s)=\operatorname{diag}(W_{11},\dots,W_{pp})\), then
\[
(sI-D)Y=(W-D)Y+VU,
\]
and dividing by \(sI-D\) yields
\[
Y = QY + PU,
\]
where
\[
Q(s)=(sI-D(s))^{-1}(W(s)-D(s)), \qquad
P(s)=(sI-D(s))^{-1}V(s).
\]
These are the canonical formulas used from the original DSF papers onward. citeturn21view1turn41view1turn35view0

Three details are essential. First, the hidden states are eliminated algebraically through the resolvent \((sI-A_{22})^{-1}\), so DSF edges can encode hidden-state-mediated dynamics. Second, the diagonal part \(D(s)\) is isolated to force \(Q\) to have zero diagonal. This is not cosmetic: it separates each manifest variable’s own local diagonal dynamics from inter-manifest dependence, so that \(Q_{ij}\) for \(i\neq j\) can be interpreted as a directed causal edge from \(y_j\) to \(y_i\). Third, because \((sI-D)^{-1}\) is strictly proper and \(W-D\) is hollow, the nonzero entries of \(Q\) and \(P\) are strictly proper in the basic setting, reinforcing their causal interpretation. citeturn21view1turn19view4

From these formulas, the interpretations are immediate:
\[
Q_{ij}(s)\neq 0 \quad \Longrightarrow \quad y_j \to y_i
\]
means that \(y_j\) has a direct open-loop dynamical effect on \(y_i\) at the manifest level, while
\[
P_{ik}(s)\neq 0 \quad \Longrightarrow \quad u_k \to y_i
\]
means that \(u_k\) directly drives \(y_i\), excluding mediation through other measured variables. The 2012 identifiability paper sharpened this with a theorem: if \(Q_{ij}\neq 0\), then either \(A_{ij}\neq 0\) or there exists a hidden-state path from \(y_j\) to \(y_i\); similarly for nonzero \(P_{ij}\). Thus a DSF edge need not correspond to a direct physical component connection, but it does correspond to a causal dependence not explainable solely by other manifest variables. citeturn37view0

For a fixed manifest/hidden partition of a realization of the above form, the DSF exists and is unique by construction. More importantly, if \(p<n\), the DSF is invariant to any coordinate change applied only to the hidden states. This is one of the most important results in the whole literature. It explains both what the DSF preserves and what it discards: it preserves the causal organization among measured variables while discarding hidden-state coordinate information that cannot be expected to be experimentally meaningful. citeturn19view4

For more general realizations in which outputs are not literally a subset of the state coordinates, later work showed how to transform the system into a canonical form in which manifest variables can play that role, provided the output map has appropriate rank conditions. That broader derivation is one reason the DSF should be understood as a representation of **manifest-variable signal structure**, not merely as a convenient formula for a special partitioned realization. citeturn27view0

### Signal structure is not subsystem structure or physical structure

One of the most useful semantic results is that signal structure and subsystem interconnection structure are different objects. The 2010 ACC paper already distinguished them formally, and the 2015 Allerton paper on shared hidden state made the warning sharper: the signal structure recovered by a DSF or related graphical model should not be interpreted as the interconnection pattern of distinct subsystems unless additional assumptions are satisfied. Shared hidden states can make the manifest signal graph look very different from any literal subsystem graph. citeturn28view2turn27view3

This gives a clean answer to the report’s central interpretive question. The DSF preserves:  
\[
\text{manifest-to-manifest causal architecture} + \text{manifest-input direct effects}
\]
at the level of measured signals. It suppresses:
\[
\text{hidden-state coordinates} + \text{hidden-state interconnection graph} + \text{many computational details}.
\]
That suppression is not a weakness to apologize for. It is what makes the representation structurally meaningful under partial observation. If one insists on a full hidden-state graph without enough information to identify it, the result is not “more complete”; it is simply non-unique. citeturn19view4turn27view3turn36view0

## Identifiability and Reconstruction

### Why a transfer function does not determine a DSF

Every DSF induces a transfer function through
\[
G(s)=(I-Q(s))^{-1}P(s).
\]
The converse is false in general. The 2007 reconstruction paper showed this geometrically by rearranging \((I-Q)G=P\) into a linear operator equation whose nullspace has dimension \(p^2-p\) in the DSF case. The transfer function determines the row-space component of \((Q,P)\), but not the nullspace component. Equivalently, the set of DSFs consistent with a given \(G\) has \(p^2-p\) degrees of freedom when \(Q\) is hollow. The 2012 identifiability paper restated this as an explicit parameterization of the solution set \(S_G\). citeturn25view0turn25view1turn37view2

This is the structural ambiguity problem in its cleanest form. If one knows only \(G\), not only the exact edge dynamics but even the Boolean edge pattern of \((Q,P)\) may be nonidentifiable. The original paper proved a particularly stark corollary: given any \(G\) and any chosen internal-structure matrix \(Q\), there exists some \(P\) so that \((Q,P)\) is consistent with \(G\). That is why DSF recovery requires more than standard system identification. citeturn25view1

The literature framed this as a problem of additional structural information. In the generic DSF setting with \(p\) measured outputs and square \(Q\), at least \(p^2-p\) pieces of structural information must be known to select the correct nullspace component. In the early literature this was often stated as “knowing \(p^2-p\) transfer functions of \(Q\) or \(P\)” under generic conditions such as no zero rows or columns in \(G\). Later work generalized the notion of identifiability conditions beyond zeros to include known linear relations among entries. That broader formulation matters once one moves beyond target-specific designs. citeturn25view1turn24view1turn24view0

### Necessary and sufficient conditions for reconstruction

The 2008 reconstruction result can be summarized at three levels.

At the most abstract level: the DSF can be reconstructed from \(G\) **if and only if** the component of \((Q,P)\) in the nullspace of the reconstruction operator is known. This is the foundational theorem. citeturn25view1

At the level of counting conditions: if \(G\) has no entirely zero row or column, then at least \(p^2-p\) transfer-function entries of \(Q\) or \(P\) must be known in order to determine the DSF. This is the most commonly cited necessary-and-sufficient condition from the early papers. citeturn25view1

At the special-case engineering level: if \(m=p\), \(G\) is full rank, and each input affects one measured state first and no others first—classical **target specificity**, which makes \(P\) diagonal—then the DSF is uniquely recoverable from \(H=G^{-1}\) via
\[
Q_{ij}(s)=-\frac{H_{ij}(s)}{H_{ii}(s)}, \qquad
P_{ii}(s)=\frac{1}{H_{ii}(s)}.
\]
This explicit formula is one of the reasons target specificity became so influential in the literature, especially in systems biology, where input design can sometimes approximate such stimulation patterns. citeturn26view0

The 2012 identifiability-conditions paper and later the 2019 dissertation generalized this viewpoint. Instead of focusing only on diagonal \(P\), they encoded arbitrary identifiability conditions by a matrix \(K\) and showed that reconstruction is possible precisely when the induced map \(M=LK\) is injective and the known transfer-function data vector lies in the range of \(M\). In the broader dynamical network function (DNF) setting, the identifiability index is \(p^2\); for a DSF, because the diagonal of \(Q\) is known to be zero, the index drops to \(p^2-p\). This formulation clarifies two points that are easy to miss in the older literature: first, target specificity is sufficient but not necessary; second, “identifiability conditions” are best understood as structural side information, distinct from “informativity,” which refers to the richness of the actual data. citeturn36view0turn24view0turn24view1

This distinction between structural identifiability and data informativity is crucial. In the frequency-domain results, the transfer function \(G\) is typically assumed already identified from informative data. In practice that means one needs both: enough excitation to estimate \(G\), and enough structural prior knowledge to invert \(G\mapsto(Q,P)\). The literature is explicit that either ingredient can fail. citeturn24view1turn35view0

### What changes with limited inputs, limited measurements, or passive data

The early DSF theory assumes that all manifest variables are measured. If fewer node signals are measured, one is in a different identifiability regime, closer to later dynamic-network identification literature than to the original DSF setting. Work by other groups, such as the dynamic-network identifiability literature around Van den Hof and Bazanella, emphasizes graph-theoretic conditions for recovering module dynamics when not all nodes are measured and when the topology is partly known. That literature is adjacent to DSFs but not equivalent: it typically treats networks whose nodes are all dynamical signals linked by modules, whereas DSFs treat measured manifest variables after hidden states have already been abstracted away. citeturn18search2turn9search5turn18search3

Within the DSF lineage itself, the number and placement of inputs matter sharply. The 2007 paper discusses cases \(m<p-1\), \(m=p-1\), \(m=p\), and \(m>p\). If there are too few independent inputs and no information on internal structure, reconstruction is impossible; with \(m=p-1\), exact knowledge of \(P\) can suffice; with square full-rank \(G\), diagonal \(P\) gives the clean target-specific case; and extra inputs above \(p\) do not automatically remove ambiguity because the effective rank is still bounded by \(p\). These results explain why excitation placement is as important as excitation richness. citeturn26view0

The literature also warns against a common shortcut: reconstructing “structure” from steady-state gain alone. The 2007 paper exhibits a third-order system whose reduced network is fully connected dynamically but appears disconnected at \(s=0\). Thus static-response inference can be dramatically misleading even in very small linear systems. This warning remains relevant well beyond the DSF literature. citeturn26view0

### Robust reconstruction under noise, model mismatch, and nonlinearity

Exact identifiability results are only the first layer. In practice, measured data are noisy, models are mismatched, and many motivating systems are only approximately LTI near an operating point. The 2011 Automatica paper on robust dynamical network structure reconstruction addressed this by introducing a distance from measured data to each candidate Boolean network structure. In one formulation, with \(X=P^{-1}(I-Q)\), the distance to a candidate Boolean structure can be written as
\[
\alpha_k=\inf_{X\in X_k}\|GX-I\|_2^2,
\]
which is convex under suitable norm choices. The method then penalizes overly dense structures using AIC-type criteria, because the fully connected model otherwise overfits noisy data exactly as high-order transfer models do in standard identification. citeturn19view3turn32view1turn32view0

That paper is important historically because it moved the DSF literature from exact structural statements into realistic reconstruction in systems-biology-style settings with noise and nonlinearities. Its shortcomings are also instructive: exhaustive Boolean search scales poorly, and the “true” structure is often statistically indistinguishable from slightly denser competitors under realistic noise levels. Those are not accidents of one paper; they are manifestations of the reconstruction problem itself. citeturn19view3turn32view0

The 2013 robust signal-structure reconstruction paper pushed the algorithmic side further. It removed target-specificity restrictions from earlier polynomial-time methods, gave greedy Algorithms M2 and M3 for reconstructible networks, reduced the candidate-set complexity considered by the improved method from \(O(p^4)\) to \(O(p^2)\), and proposed a customized model-selection score—Chetty–Warnick information criterion—because standard AIC scaling favored fully connected networks under noise. The same paper emphasized simple experimental lessons: repeated experiments and more data points improve reconstruction materially, while large noisy networks likely face sharply worsening sample requirements. citeturn33view0turn34view2turn34view3

The 2016 passive-reconstruction paper then moved to discrete-time, time-domain inference with all inputs active simultaneously and drawn from a Gaussian process, rather than one-at-a-time targeted perturbations. Its importance is conceptual as much as algorithmic: it showed that DSF reconstruction is not intrinsically tied to active, targeted stimulation experiments, and that non-target-specific systems can be handled in the time domain as well. citeturn35view0

The biology-facing branch of the literature also pursued subnetwork composition. The 2015 biochemical-reaction-network paper proposed recovering global network structure by reconstructing a sequence of DSF subnetworks when only a limited number of high-resolution sensors are available simultaneously. More recent work outside the original core lineage used DSF-like models for biological circuit transients and stochastic continuous-time networks, including a 2021 genetic-circuit paper and a 2022 Bayesian inference paper for stochastic dynamical networks derived from SDEs. These later works suggest that the DSF idea remains attractive whenever mechanism-rich hidden states coexist with sparse, noisy, low-frequency measurements. citeturn14search13turn17search15turn11search3

## Realization, Control Design, and Security

### Minimal realization theory

A major conceptual payoff of the DSF is that it reveals complexity invisible to \(G\). The transfer-function minimal realization problem is classical: the minimal order equals the Smith–McMillan degree, and minimal realizations have no uncontrollable or unobservable modes. The DSF realization problem is different. Because one must realize both the behavior and the prescribed signal structure, a DSF-minimal realization can require higher order than a transfer-function-minimal realization, and can even require uncontrollable modes. The 2014 paper “On minimal realisations of dynamical structure functions” and the 2015/2017 techniques for constructing realizations make this point forcefully. citeturn31view0turn19view2turn30view0

This is not a small technical wrinkle. It means that DSFs do not merely add structure to a transfer function for free. They constrain realization in ways that can force additional latent dynamics. The 2015 TCNS paper states three particularly important consequences: some DSFs require uncontrollable modes; the minimal order needed to realize a DSF can exceed the minimal order of its associated transfer function; and when uncontrollable modes are necessary, the same DSF may admit both stable and unstable minimal realizations even when its transfer function is fixed. citeturn19view2turn30view0

For a simplified class of systems—those with simple poles and no zeros—the 2015/2017 realization work proves that a minimal-order realization can be achieved using a constant diagonal matrix \(R^\*\), which reduces the degree-minimization step to a structured pole-cancellation problem on \(N[sQ\ sP]\). This is not yet a complete realization theory for arbitrary DSFs, but it gives a workable constructive result for an important subclass. citeturn30view1

A simple but revealing lesson follows. Transfer-function minimality answers the question “what is the smallest behavioral system that reproduces \(G\)?” DSF minimality answers the different question “what is the smallest system that reproduces \(G\) **and** preserves this manifest-variable causal decomposition?” The second question can legitimately have a larger answer. That insight is one of the strongest arguments that the DSF captures real structure not visible in black-box behavior. citeturn31view0turn30view0

### Structured and distributed controller design

The DSF framework also entered controller synthesis. The 2013 ECC paper by entity["people","Anurag Rai","control researcher"] and Warnick argued that transfer-matrix sparsity is often too weak a structural constraint for distributed control because a controller can have a dense transfer function while still respecting a sparse communication or signal architecture. Using the controller’s own DSF, they proposed synthesizing a stabilizing controller with prescribed signal structure by adding controller links sequentially. Their main theorem states that the procedure either returns a stabilizing controller with the desired signal structure or proves that no controller with that signal structure can stabilize the plant. citeturn38view0turn42view0turn42view2

The technical mechanism is important. Links in \(P\) are designed first, then links in \(Q\), with care taken to avoid unstable pole-zero cancellations in \(PG\) and later in \(QS\), where \(S=(I-PG)^{-1}\) is the plant seen by the \(Q\)-part of the controller. A supporting theorem from feedback interconnection theory is used to show that avoiding such cancellations preserves the relevant controllability and observability of unstable modes. This is a distinctly DSF-flavored design logic: communication and causal structure are imposed at the level of manifest signals, not merely as zero constraints on the final closed-loop transfer matrix. citeturn42view1

The same paper also positions DSF-based design relative to quadratic invariance. Quadratic-invariance methods convexify certain sparsity-constrained controller problems, but they work in the space of controller transfer matrices and require compatibility between plant and controller sparsity patterns. The DSF literature’s claim is not that it replaces quadratic invariance, but that signal-structure constraints can better match communication architecture and causal dependencies than transfer sparsity alone. That claim is persuasive, although the synthesis theory remains much less developed than the reconstruction theory. citeturn38view0

### Vulnerability, secure architectures, and destabilization

The DSF was also used for cyber-physical vulnerability analysis. The central idea is to treat destabilizing attacks as structured perturbations on manifest-variable links and quantify vulnerability by the smallest perturbation needed to destabilize the system. In the 2014 CDC paper on distributed and coordinated destabilization attacks, perturbations are introduced directly in the DSF domain, allowing single-link and multi-link attack models to be analyzed in terms of transfer functions “seen” by each attacked link. citeturn43view0

For single-link attacks on an open-loop system, the paper shows that a link is vulnerable only if the corresponding perturbation sees nonzero feedback. Under the chosen attack model, links in \(P\) are never vulnerable in an open-loop system; only links in \(Q\) can be vulnerable. If \(M_{ij}\) is the transfer function seen by a perturbation at link \(Q_{ij}\), then small-gain reasoning yields a threshold
\[
\|\Delta\|_\infty = \frac{1}{\|M_{ij}\|_\infty},
\]
so the vulnerability of the link is
\[
v_{ij}=\|M_{ij}\|_\infty.
\]
Consequently, the overall system vulnerability is the maximum such norm over vulnerable links. citeturn43view0

This leads to an arresting conclusion: with respect to that destabilizing-perturbation model, an open-loop architecture with no \(Q\)-links is completely secure, because there is no feedback pathway through which the perturbation can be amplified. The same paper extends the analysis to coordinated multi-link attacks and proves a separability result in feedback systems: under appropriate attack restrictions, modifying controller structure need not inadvertently increase plant vulnerability, though minimizing overall vulnerability of a fixed closed-loop behavior over possible structures remained unsolved in that paper. citeturn43view0

Viewed broadly, the security literature uses the DSF in three ways: as a model of intrinsic feedback pathways, as a representation on which attack channels can be placed directly, and as a design lens for asking which architectures are inherently more or less attackable. Those are valuable insights, but they should not be overstated. This is not yet a mature theory of stealthy cyber attacks in the modern detection-theoretic sense; it is a structured-perturbation and destabilization analysis at the manifest-signal level. citeturn43view0

## Relationship to Adjacent Formalisms

### Granger causality, graphical models, and dynamic-network identification

The DSF literature often uses the language of causality, but it is not identical to entity["people","C. W. J. Granger","econometrician"] causality. Granger causality is fundamentally a predictability concept defined for stochastic processes: a variable \(x\) Granger-causes \(y\) if the past of \(x\) improves prediction of \(y\) beyond the past of other variables. The DSF, by contrast, is a deterministic or transfer-function-based factorization of an LTI system that encodes open-loop manifest dependencies. The two frameworks may agree in special linear Gaussian settings with suitable innovation models, but they answer different questions and use different objects. DSF edges are rational transfer functions in a causal factorization; Granger edges are statements about incremental predictive information. citeturn10search0turn36view0

Similarly, dynamic Bayesian networks and time-series graphical models also represent dependencies over time, but they are probabilistic graphical formalisms rather than transfer-function-valued signal factorizations. In a DBN, edges encode conditional dependence relations in a probabilistic model; in frequency-domain graphical models for stationary time series, the graph is linked to inverse spectral density structure. The DSF graph instead assigns a dynamic module \(Q_{ij}(s)\) or \(P_{ij}(s)\) to each edge and is tied directly to continuous- or discrete-time control-theoretic realizability. That makes it more interpretable for control and network reconstruction, but less general as a probabilistic causal model. citeturn10search2turn10search10turn10search1

The DSF also differs from adjacent dynamic-network identification literatures associated with module representations. In the Van den Hof line of work, a linear dynamic network is typically modeled by node signals connected by transfer modules, often with one module per directed edge among measured nodes. That is close in spirit to a DSF, but the semantics differ: DSFs are explicitly abstractions of partially observed state-space systems at the level of manifest variables, whereas module-network models usually take the network nodes themselves as the modeling primitives. The DSF literature later moved toward that broader viewpoint through dynamical network functions, abstractions, and well-posedness, but the original DSF remains a specific intermediate representation motivated by partial observation. citeturn9search5turn18search3turn13search0turn15search3

The relation to the Materassi–Innocenti topological-identification literature is comparable. That work studies reconstruction of network topology from dynamical data, often in a spectral or process-network framework. It shares the problem setting—structure from dynamics—but not the DSF’s specific semantics or transfer-factorization formula. The DSF should therefore be viewed as one rigorous answer among several to the network-reconstruction problem, not as the only network formalism in systems theory. citeturn9search4turn9search12

### Structured realization theory, subsystem structure, and LFT viewpoints

Imposing sparsity directly on \(A,B,C,D\) is not the same as specifying a DSF. A sparse state matrix depends on hidden-state coordinates and can change under similarity transformations; a DSF is designed precisely to remove that coordinate dependence for hidden states. The 2010 ACC and 2015 Allerton papers therefore distinguish **complete computational structure**, **subsystem structure**, and **signal structure**. Confusing them leads directly to misinterpretation of recovered graphs. citeturn28view0turn28view1turn27view3

There is also a useful LFT interpretation. Because the transfer function can be written as \(G=(I-Q)^{-1}P\), a DSF can be viewed as a structured feedback interconnection among manifest signals, with \(Q\) playing the role of an internal structured feedback matrix and \(P\) injecting exogenous inputs. That viewpoint is not merely metaphorical; the subsystem-structure paper explicitly notes that subsystem structure can be represented via LFTs, while signal structure gives another, fundamentally different graph over manifest variables. This helps explain why DSFs look natural in both reconstruction and security: they expose feedback pathways directly among manifest variables. citeturn28view2turn43view0

### Nonlinear normal forms and zero dynamics

The DSF is an LTI representation, so it is not a nonlinear normal form. Still, there is a deep conceptual comparison worth making. In nonlinear control, the Byrnes–Isidori normal form separates externally visible output coordinates from internal coordinates whose evolution under the output constraint defines the system’s zero dynamics. As reviewed by entity["people","Alberto Isidori","control theorist"], zero dynamics describe the internal dynamics compatible with keeping the output identically zero; the inverse-system viewpoint is related but not generally equivalent, especially outside SISO settings. citeturn38view3turn40view3

The analogy to DSFs is this: both frameworks separate “manifest” or externally visible behavior from internal dynamics that are not directly observed. In a DSF derivation, hidden states are eliminated and their effect is pushed into transfer modules on manifest-variable edges. In nonlinear normal-form analysis, internal coordinates are retained explicitly and linked to output behavior through relative-degree structure and the zero-dynamics manifold. In both cases, the intellectually central move is to distinguish the coordinates or variables defining external behavior from the internal dynamics that remain after that distinction. citeturn21view1turn38view3

But the analogy has limits that should be stated clearly. Zero dynamics are the internal dynamics compatible with a **particular output constraint**, usually \(y\equiv 0\). A DSF does not describe zero dynamics; it describes manifest-variable couplings for arbitrary inputs and trajectories in an LTI model. Likewise, a nonlinear normal form is a coordinate representation of the full system, while a DSF is an invariant factorization that deliberately suppresses hidden-state coordinates. So the DSF is best compared not to zero dynamics themselves, but to the broader methodological idea of extracting a reduced, externally meaningful structure while refusing to over-interpret internal coordinates that are not uniquely determined. citeturn38view3turn40view3

## Applications and Worked Examples

### Applications by domain

In systems biology, the DSF was motivated by exactly the problem that first made network reconstruction scientifically urgent: infer causal regulatory structure from partial, noisy time-series data without claiming a full biochemical mechanism. The 2011 robust-reconstruction paper is framed around biology, the 2012 identifiability paper around the Per-Arnt-Sim kinase pathway, and the 2015 biochemical-subnetwork paper around global network identification when only a few sensors are available at a time. A later 2021 genetic-circuit paper and a 2022 Bayesian stochastic-network paper show the framework continuing to attract biological use wherever transient responses matter and hidden biochemical states dominate. citeturn19view3turn36view0turn14search13turn17search15turn11search3

In social and influence networks, the DSF contributes a dynamic notion of “who moves whom” among measured activity signals. The 2017 social-media application converted tweet streams into topic signals and used passive DSF reconstruction to identify trend setters among popular users. The key contribution of the DSF there was not black-box forecasting, but a causal-dynamical graph among measured activities. citeturn12search8

In distributed control, the DSF gives structural constraints that align more naturally with communication and signal-routing architecture than raw transfer-matrix sparsity. The controller-design literature uses this to ask whether a prescribed signal architecture can stabilize the plant and to build controllers link by link when it can. citeturn38view0turn42view2

In cyber-physical security and vulnerability analysis, the DSF makes attack surfaces visible at the level of exposed signal interconnections. This supports link-vulnerability metrics, coordinated destabilization analyses, and questions about secure architectures. The key contribution is to expose feedback pathways through which small structured perturbations can destabilize the system, not merely to compute an overall robust-stability margin. citeturn43view0

### Worked Example 1: deriving \(Q\), \(P\), and \(G\)

Consider the partially observed continuous-time system
\[
\dot y_1=-a\,y_1+c\,z+u_1,\qquad
\dot y_2=e\,y_1-d\,y_2+u_2,\qquad
\dot z=-f\,z+g\,y_2,
\]
with measured variables \(y_1,y_2\), hidden state \(z\), and inputs \(u_1,u_2\). Then
\[
A_{11}=\begin{bmatrix}-a&0\\ e&-d\end{bmatrix},\quad
A_{12}=\begin{bmatrix}c\\0\end{bmatrix},\quad
A_{21}=\begin{bmatrix}0&g\end{bmatrix},\quad
A_{22}=[-f],\quad
B_1=I,\quad B_2=0.
\]
Eliminating \(z\) gives
\[
W(s)=A_{11}+A_{12}(s+f)^{-1}A_{21}
=
\begin{bmatrix}
-a & \dfrac{cg}{s+f}\\[2mm]
e & -d
\end{bmatrix},
\]
so
\[
D(s)=\operatorname{diag}(-a,-d).
\]
Hence
\[
Q(s)=
\begin{bmatrix}
0 & \dfrac{cg}{(s+a)(s+f)}\\[3mm]
\dfrac{e}{s+d} & 0
\end{bmatrix},
\qquad
P(s)=
\begin{bmatrix}
\dfrac{1}{s+a} & 0\\[3mm]
0 & \dfrac{1}{s+d}
\end{bmatrix}.
\]
Therefore
\[
G(s)=(I-Q)^{-1}P
=
\frac{1}{1-q_{12}q_{21}}
\begin{bmatrix}
p_1 & q_{12}p_2\\
q_{21}p_1 & p_2
\end{bmatrix},
\]
with \(q_{12},q_{21},p_1,p_2\) the corresponding entries above. The important structural fact is that \(Q_{12}\neq 0\) even though the direct manifest coupling \(A_{12}^{(1,2)}\) is zero among measured states; the edge \(y_2\to y_1\) exists in the DSF only because of the hidden path \(y_2\to z\to y_1\). That is exactly the sort of causal dependency the DSF preserves and transfer-function sparsity obscures. citeturn21view1turn37view0

### Worked Example 2: same transfer function, different DSFs

Let
\[
G(s)=
\begin{bmatrix}
\dfrac{1}{s+1}\\[2mm]
\dfrac{1}{(s+1)(s+2)}
\end{bmatrix}.
\]
Two distinct DSFs consistent with this same \(G\) are:

**DSF A (decoupled manifest variables)**
\[
Q_A(s)=\begin{bmatrix}0&0\\0&0\end{bmatrix},
\qquad
P_A(s)=
\begin{bmatrix}
\dfrac{1}{s+1}\\[2mm]
\dfrac{1}{(s+1)(s+2)}
\end{bmatrix}.
\]

**DSF B (manifest coupling \(y_1\to y_2\))**
\[
Q_B(s)=\begin{bmatrix}0&0\\ \dfrac{1}{s+2}&0\end{bmatrix},
\qquad
P_B(s)=
\begin{bmatrix}
\dfrac{1}{s+1}\\[2mm]
0
\end{bmatrix}.
\]

Indeed,
\[
(I-Q_B)^{-1}P_B
=
\begin{bmatrix}
1&0\\
\dfrac{1}{s+2}&1
\end{bmatrix}
\begin{bmatrix}
\dfrac{1}{s+1}\\[2mm]
0
\end{bmatrix}
=
\begin{bmatrix}
\dfrac{1}{s+1}\\[2mm]
\dfrac{1}{(s+1)(s+2)}
\end{bmatrix}
=G.
\]
So the same input-output dynamics can mean either “the input drives both outputs directly” or “the input drives \(y_1\), which then drives \(y_2\).” This is the minimal mathematical illustration of why a DSF is not determined by \(G\). citeturn20view2turn25view1

### Worked Example 3: when identifiability succeeds and when it fails

Take the square, invertible transfer function
\[
G(s)=
\begin{bmatrix}
\dfrac{1}{s+1} & \dfrac{1}{(s+1)(s+2)}\\[2mm]
0 & \dfrac{1}{s+2}
\end{bmatrix}.
\]
Because \(G\) is upper triangular,
\[
H(s)=G(s)^{-1}=
\begin{bmatrix}
s+1 & -1\\
0 & s+2
\end{bmatrix}.
\]

If we assume **target specificity**, i.e. \(P\) is diagonal, then the 2008 formula gives
\[
P_{11}=\frac{1}{H_{11}}=\frac{1}{s+1},\qquad
P_{22}=\frac{1}{H_{22}}=\frac{1}{s+2},
\]
and
\[
Q_{12}=-\frac{H_{12}}{H_{11}}=\frac{1}{s+1},\qquad
Q_{21}=0.
\]
So the DSF is uniquely identified:
\[
Q(s)=\begin{bmatrix}0&\dfrac{1}{s+1}\\[2mm]0&0\end{bmatrix},\qquad
P(s)=\begin{bmatrix}\dfrac{1}{s+1}&0\\[2mm]0&\dfrac{1}{s+2}\end{bmatrix}.
\]

If, however, we do **not** assume target specificity or any equivalent structural information, then ambiguity returns immediately. One alternative is simply
\[
Q(s)=0,\qquad P(s)=G(s),
\]
which is also consistent with the same \(G\). Thus the data identify the transfer function, but not the signal structure, until the nullspace ambiguity is removed by additional structural knowledge. That is the DSF identifiability problem in one page of algebra. citeturn26view0turn37view2turn24view0

### Worked Example 4: a DSF can reveal more latent complexity than \(G\)

Consider the DSF
\[
Q(s)=0,\qquad
P(s)=
\begin{bmatrix}
\dfrac{1}{s+1}\\[2mm]
\dfrac{1}{s+1}
\end{bmatrix}.
\]
As a DSF, this describes **two distinct manifest variables**, each with first-order local dynamics driven directly by the same input:
\[
\dot y_1=-y_1+u,\qquad \dot y_2=-y_2+u.
\]
A DSF-compatible realization therefore has order at least \(2\), because it must realize two distinct manifest states. Yet the associated transfer function
\[
G(s)=
\begin{bmatrix}
\dfrac{1}{s+1}\\[2mm]
\dfrac{1}{s+1}
\end{bmatrix}
\]
has McMillan degree \(1\): a one-state realization \( \dot x=-x+u,\ y_1=x,\ y_2=x \) reproduces the same input-output behavior. That one-state realization does **not** preserve the prescribed signal structure, because it identifies the two manifest variables with a single state. So the transfer function hides structural multiplicity that the DSF makes explicit. This simple example illustrates the general phenomenon proved in the minimal-realization literature: DSF-compatible order can exceed transfer-function-minimal order, and in more sophisticated examples the extra complexity appears as unavoidable latent or uncontrollable modes. citeturn31view0turn30view0

### Optional Worked Example 5: a controller-architecture vignette

Suppose a plant’s transfer matrix is full, but the desired controller signal structure is cyclic:
\[
u_1 \leftarrow y_2,\qquad u_2 \leftarrow y_3,\qquad u_3 \leftarrow y_1,
\]
with no other controller links. A transfer-matrix sparsity view would treat the plant/controller pair as unstructured once internal feedback densifies the maps. A DSF view instead keeps the architectural question visible: can one stabilize the plant with exactly those signal links and no others? The 2013 DSF controller-design result says that the sequential link-construction procedure either succeeds or certifies impossibility within that signal architecture. That is a stronger and more communication-faithful structural statement than “find a sparse \(K(s)\).” citeturn38view0turn42view2

## Critical Assessment and Open Problems

### Strengths and limitations

The DSF framework has several durable strengths. It is mathematically precise; it answers a real identifiability problem rather than inventing a new model class for its own sake; it is invariant to hidden-state coordinate changes; it separates open-loop manifest dependence from closed-loop input-output behavior; and it bridges system identification, network reconstruction, structural realization, and architecture-aware control/security questions in a coherent way. The later literature on dynamic-network abstractions and well-posedness strengthens this assessment by showing that the DSF belongs to a broader theory of structural abstraction, rather than being an isolated trick. citeturn19view4turn27view0turn13search0turn13search7

Its limitations are equally real. Most of the mature theory is LTI. Exact reconstruction theory often assumes that the transfer function has already been identified perfectly and that enough structural side information is available to remove nullspace ambiguity. Robust reconstruction exists, but compared with the elegance of the structural theory it remains heuristic, computationally delicate, and experimentally demanding. DSF edges are easy to misread as direct physical edges; the literature explicitly warns against that interpretation. Minimal realization theory is deep but not yet complete in general. And the DSF literature, while coherent and influential in certain circles, remains concentrated in a relatively small research lineage rather than becoming a dominant standard across systems theory. citeturn19view3turn33view0turn27view3turn30view1

The most balanced verdict is this: the DSF has remained a specialized but powerful framework with untapped potential. It has not displaced state-space realization theory, stochastic graphical causality, or dynamic-network module identification. It does something narrower and, in the right regimes, more exact: it formalizes the strongest causal network structure one can hope to identify reliably among manifest variables when hidden-state architecture is fundamentally underdetermined. citeturn36view0turn18search2turn10search1turn10search2

### Open problems and research directions

A concise status map is:

| Theme | Status |
|---|---|
| Nonlinear DSF-like representations with clear signal semantics | Mostly open; only conceptual analogies and local linearization-based use are established |
| Stochastic DSFs and probabilistic causality links | Active but limited; promising in recent Bayesian/stochastic-network work |
| Time-varying, switched, and hybrid DSFs | Largely open |
| High-dimensional scalable reconstruction with statistical guarantees | Active but still underdeveloped |
| Reconstruction under severe input limitations or partial measurement | Active more broadly in dynamic-network literature than in core DSF work |
| General minimal realization algorithms for broad DSF classes | Open |
| DSF-based controller/observer co-design | Largely open |
| Security/stealth analysis beyond destabilization metrics | Open |
| ML-assisted DSF learning with preserved interpretability | Plausible and largely unexplored |

These judgments follow naturally from the literature. Nonlinear structure theory is a major open frontier because the DSF’s clean meaning depends heavily on linear elimination and transfer-function algebra. Stochastic extensions are promising, as shown by recent Bayesian continuous-time work, but they do not yet produce a universally accepted “stochastic DSF” with the same canonical status as in the LTI case. Scalable reconstruction remains hard because structural ambiguity and finite-data uncertainty compound quickly with network size. The later dynamic-network literature offers graph-theoretic advances for partial measurement and excitation, but integration with DSF semantics is still incomplete. citeturn11search3turn18search2turn13search0turn31view0turn43view0turn38view3

Two open problems seem especially consequential. The first is a truly mature statistical DSF identification theory: finite-sample guarantees, uncertainty quantification on edges and dynamics, and principled experiment design under realistic constraints. The second is a broader realization-and-design theory: if a desired signal structure is specified, what is the minimal-order controller or observer consistent with that structure, and when do robustness or stealth constraints force extra latent dynamics? Those questions would connect the strongest parts of the DSF program—semantics, identifiability, realization, control, and security—into a more complete engineering toolkit. citeturn24view0turn30view0turn42view2turn43view0

## Conclusion and Bibliography

### Conclusion

The DSF contributes a precise lesson to systems theory: **behavior, causal structure among measured variables, and full internal realization are different levels of description, and they should not be conflated**. A transfer function captures behavior but erases manifest-level causal decomposition. A state-space model can encode complete computational structure, but most of that structure is nonidentifiable once hidden states are present. The DSF isolates the structural content that remains meaningful under partial observation: open-loop causal dependencies among manifest variables and direct input-to-manifest effects. That is why it is useful. citeturn21view1turn19view4turn27view0

The DSF’s deeper conceptual lesson is that “more detailed” is not automatically “more informative.” Hidden-state structure that changes under arbitrary coordinate transformations is not always the right object of inference. The DSF shows that one can deliberately suppress nonidentifiable detail and thereby obtain a representation that is both mathematically invariant and experimentally relevant. That is the reason the framework remains compelling for network reconstruction, architecture-aware control, and vulnerability analysis in partially observed systems. citeturn19view4turn27view3turn38view0turn43view0

### Bibliography

**Foundational DSF and reconstruction papers**

- Gonçalves, Howes, and Warnick, *Dynamical Structure Functions for the Reverse Engineering of LTI Networks* (CDC 2007): introduction of the DSF, derivation of \(Q\) and \(P\), uniqueness for a fixed partition, hidden-state-coordinate invariance, and the first transfer-function relation \(G=(I-Q)^{-1}P\). citeturn21view1turn19view4turn25view1
- Gonçalves and Warnick, *Necessary and Sufficient Conditions for Dynamical Structure Reconstruction of LTI Networks* (IEEE TAC 2008): nullspace characterization, \(p^2-p\) ambiguity, and target-specific closed-form recovery when \(P\) is diagonal. citeturn2search4turn25view1turn26view0
- Adebayo, Southwick, Chetty, Yeung, Yuan, Gonçalves, Grose, Prince, Stan, and Warnick, *Dynamical Structure Function Identifiability Conditions Enabling Signal Structure Reconstruction* (CDC 2012): complete structural side-information viewpoint, parameterization of all DSFs consistent with \(G\), and general identifiability conditions. citeturn36view0turn37view0turn37view2

**Semantics and representation theory**

- Yeung, Gonçalves, Sandberg, and Warnick, *Representing Structure in Linear Interconnected Dynamical Systems* (ACC 2010): distinction among computational, subsystem, signal, and transfer structures. citeturn27view0turn28view0turn28view1turn28view2
- Warnick, *Shared Hidden State and Network Representations of Interconnected Dynamical Systems* (Allerton 2015): signal structure need not equal subsystem interconnection, especially with shared hidden states. citeturn27view3
- Chetty and Warnick, *Meanings and Applications of Structure in Networks of Dynamic Systems* (preprint 2014): broader conceptual consolidation of the program. citeturn0search4
- Woodbury, *Representation and Reconstruction of Linear, Time-Invariant Networks* (PhD dissertation, 2019): comprehensive synthesis, identifiability-index formalization, DNF generalization, abstractions, immersions, and reconstruction algorithms. citeturn19view1turn24view0turn24view1
- Woodbury, Dankers, and Warnick, *Dynamic Networks: Representations, Abstractions, and Well-Posedness* (CDC 2018), and related well-posedness/abstraction papers. citeturn13search0turn15search3

**Robust, noisy, and passive reconstruction**

- Yuan, Stan, Warnick, and Gonçalves, *Robust Dynamical Network Structure Reconstruction* (Automatica 2011): noisy/nonlinear reconstruction using distance-to-structure and model selection. citeturn19view3turn32view0turn32view1
- Chetty, Hayden, Gonçalves, and Warnick, *Robust Signal-Structure Reconstruction* (CDC 2013): reconstruction for all reconstructible systems, improved polynomial-time methods, and customized model selection. citeturn33view0turn34view2turn34view3
- Chetty, Eliason, and Warnick, *Passive Reconstruction of Non-Target-Specific Discrete-Time LTI Systems* (ACC 2016): time-domain passive reconstruction under simultaneous Gaussian excitation. citeturn35view0

**Minimal realization**

- Yuan, Glover, and Gonçalves, *On Minimal Realisations of Dynamical Structure Functions* (2014/2015): DSF-compatible order can exceed transfer-function-minimal order; partial state-space information is recoverable from DSF beyond \(G\). citeturn31view0
- Yuan, Rai, Yeung, Stan, Warnick, and Gonçalves, *A Minimal Realization Technique for the Dynamical Structure Function of a Class of LTI Systems* (TCNS 2017): constructive realization for a subclass; uncontrollable modes may be necessary. citeturn19view2turn30view0turn30view1

**Control, security, and applications**

- Rai and Warnick, *A Technique for Designing Stabilizing Distributed Controllers with Arbitrary Signal Structure Constraints* (ECC 2013): sequential DSF-based controller synthesis with existence certification. citeturn38view0turn42view0turn42view1turn42view2
- Chetty, Woodbury, Vaziripour, and Warnick, *Vulnerability Analysis for Distributed and Coordinated Destabilization Attacks* (CDC 2014): attack perturbations in the DSF domain, link vulnerability metrics, and separability results. citeturn43view0
- Rai, Ward, Roy, and Warnick, *Vulnerable Links and Secure Architectures in the Stabilization of Networks of Controlled Dynamical Systems* (ACC 2012): early secure-architecture strand in the DSF program. citeturn13search17turn39view1
- Yeung, Kim, Gonçalves, and entity["people","Richard M. Murray","control theorist"], *Global Network Identification from Reconstructed Dynamical Structure Subnetworks* (CDC 2015): biochemical-reaction-network application with limited sensors. citeturn14search13
- Chetty, Woodbury, Brewer, Lee, and Warnick, *Applying a Passive Network Reconstruction Technique to Twitter Data in Order to Identify Trend Setters* (CCTA 2017): social/influence application. citeturn12search8

**Adjacent literature used for comparison**

- Granger, *Investigating Causal Relations by Econometric Models and Cross-Spectral Methods* (Econometrica 1969): classical Granger-causality reference. citeturn10search0
- Bach and Jordan, *Learning Graphical Models for Stationary Time Series* (IEEE TSP 2004): time-series graphical-model comparison point. citeturn10search1
- Murphy, *Dynamic Bayesian Networks* (2002): probabilistic sequential-model comparison point. citeturn10search2turn10search10
- Materassi and Innocenti, *Topological Identification in Networks of Dynamical Systems* (IEEE TAC 2010): adjacent dynamic-network reconstruction theory. citeturn9search4turn9search12
- Kivits and Van den Hof, *On Representations of Linear Dynamic Networks* (2018): module-network representation theory adjacent to DSFs. citeturn9search5turn18search3
- Bazanella, Gevers, Hendrickx, and Parraga, *Identifiability of Dynamical Networks: Which Nodes Need Be Measured?* (2017): partial-measurement identifiability in adjacent dynamic-network frameworks. citeturn18search2
- Isidori, *The Zero Dynamics of a Nonlinear System* (European Journal of Control 2013): nonlinear normal-form and zero-dynamics comparison point. citeturn38view3turn40view3

**Broader biological and stochastic context**

- Hecker et al., *Gene Regulatory Network Inference: Data Integration in Dynamic Models — A Review* (BioSystems 2009): broader systems-biology reconstruction context. citeturn11search5turn11search16
- Wang, Jin, and entity["people","Jorge Goncalves","control theorist"], *Bayesian Inference of Stochastic Dynamical Networks* (2022): recent stochastic continuous-time DSF-style extension. citeturn11search3
- *Data-driven Network Models for Genetic Circuits from Time-Series Data* (Journal of The Royal Society Interface 2021): later biological use of DSF-style network models. citeturn17search15