# Thirty milestones for quantum tracking

[Learning guide and chapter links](README.md) · [Proof map](../science/README.md)

The first eleven questions build the experiment from registers and measurements. The next nineteen follow the receiver and the two lower bounds to a common comparison. W refers to Watrous (2018), with section links in the [guide](README.md). Each source link goes to the project argument that uses the idea.

## Background and preliminaries

### M01 · Which object carries the sign?

Separate a hidden classical register from the qubit it prepares. This identifies what the receiver may read.

Start here · W 2.1 · [Model](../science/model.md)

### M02 · Why are the two states confusable?

Project one signal onto the other. The amplitude determines the probability of silence after a change.

Builds on M01 · W 3.1.1 · [Model](../science/model.md)

### M03 · How do several signals combine?

Multiply conditional vector overlaps. Each differing slot contributes one factor to a path overlap.

Builds on M02 · W 2.1 · [Converse](../science/converse.md)

### M04 · Where does dependence enter?

Average products over the Markov path. This explains why optimizing each label separately can fail.

Builds on M01, M03 · W 1.2 · [Model](../science/model.md)

### M05 · What information does an effect supply?

Translate a positive effect into an outcome probability and identify its kernel on an impossible outcome.

Builds on M02 · W 2.3 · [Model](../science/model.md)

### M06 · What survives measurement?

Distinguish a probability from the unnormalized output of an instrument. The trace records the branch weight.

Builds on M05 · W 2.2–2.3 · [Receiver](../science/receiver.md)

### M07 · What counts as quantum storage?

Classify a waiting input, a reset qubit and a stored click. Draw the memory boundary between arrivals.

Builds on M06 · W 2.1–2.3 · [Model](../science/model.md)

### M08 · Why can’t a future input alter a report?

Sum over later outcomes and use trace preservation. Prefix probabilities depend only on available carriers.

Builds on M06, M07 · W 2.2 · [Model](../science/model.md)

### M09 · What is the cost of a moved boundary?

Count the labels between two switch positions. Compare that distance with a single exact-hit score.

Builds on M03, M08 · W 1.2 · [Converse](../science/converse.md)

### M10 · Why use a Gram matrix?

Represent inner products as a positive matrix. Removing a common projection leaves another Gram matrix.

Builds on M03, M05 · W 1.1 · [Certificate](../science/certificate.md)

### M11 · Which experiment is being optimized?

Combine access, memory and deadlines into the two risks. Explain why a long run must precede the rare-flip limit.

Builds on M04, M07, M08, M09 · W 1.2, 2.3 · [Model](../science/model.md)

## Narrative and innovation

### M12 · Why reveal the previous sign?

Use conditional independence to reproduce any past memory at a block boundary. Identify the direction of the bound.

Builds on M11 · W 2.1 · [Model](../science/model.md)

### M13 · What can a limiting policy do on a constant input?

Use compactness at fixed length and the cost of a constant guess to force zero false reports in the limit.

Builds on M12 · W 1.2 · [Model](../science/model.md)

### M14 · Why does one change suffice for a lower bound?

Keep each single-flip term and drop other nonnegative losses. Retain the full block denominator.

Builds on M13 · W 1.2 · [Model](../science/model.md)

### M15 · How good is immediate tracking?

Sum squared prefix overlaps and compare with the one-bit recurrence. This sets the scale for delay.

Builds on M05, M14 · W 3.1.1 · [Model](../science/model.md)

### M16 · Why might an immediate click hurt?

Move the reporting deadline by a slot. A first-arrival click now puts the boundary one slot early.

Builds on M09, M15 · W 2.3 · [Receiver](../science/receiver.md)

### M17 · Where does interference enter?

Trace both paths through the two-qubit unitary. Explain how a silent outcome preserves an amplitude.

Builds on M06, M16 · W 2.2–2.3 · [Receiver](../science/receiver.md)

### M18 · How does a single switch predict the slope?

Connect survival probabilities with the fixed point of the matched and mismatched memory blocks. Check early and late errors separately.

Builds on M11, M17 · W 2.2 · [Receiver](../science/receiver.md)

### M19 · Which receiver parameter wins?

Minimize the displacement cost in the interior and handle the unreachable memory state at the endpoint.

Builds on M18 · W 1.2 · [Receiver](../science/receiver.md)

### M20 · How can an arbitrary output string be bounded?

Group records by their number of opposite signs. Explain why rearrangements can only add to the count difference.

Builds on M09, M14 · W 2.3 · [Converse](../science/converse.md)

### M21 · Why is negative lag excluded?

Locate the first prefix that must contain an opposite report. Invoke the unchanged-input condition only there.

Builds on M08, M13, M20 · W 2.3 · [Converse](../science/converse.md)

### M22 · What fixes the diagonal sums?

Sum over the grouped effects including the all-zero record. Recover the overlap times a boundary factor.

Builds on M03, M10, M21 · W 1.1 · [Converse](../science/converse.md)

### M23 · What information is left after projection?

Subtract the common part of the shifted vectors. The remaining positive matrix accounts for the freedom in the detector.

Builds on M10, M22 · W 1.1 · [Certificate](../science/certificate.md)

### M24 · Why does the shift pick out index zero?

Compare consecutive absolute weights. Their difference changes sign at the early click.

Builds on M16, M23 · W 1.1 · [Certificate](../science/certificate.md)

### M25 · How does a witness give a lower bound?

Separate the loss into a known term and two nonnegative traces. Check positivity with a rank-one subtraction.

Builds on M23, M24 · W 1.1 · [Certificate](../science/certificate.md)

### M26 · Where does equality come from?

Match the receiver series to the witness kernel and remove the block boundary factor by geometric domination.

Builds on M19, M22, M25 · W 1.1–1.2 · [Certificate](../science/certificate.md)

### M27 · Can a continuous classical record escape the argument?

Represent a node and its continuation as a convex combination. Recover a finite tree preserving the reported probabilities.

Builds on M07, M13 · W 1.2, 2.3 · [Classical](../science/classical.md)

### M28 · Which histories matter at a deadline?

Update the unresolved likelihood mass on unchanged histories. Use the overlap to limit evidence available after a single measurement. Check that the two confidence values in the [four-state policy](../science/classical-delay.md) saturate the overlap constraint.

Builds on M05, M27 · W 3.2 · [Classical](../science/classical.md)

### M29 · Why does the same record constrain successive reports?

Combine the two possible target labels with the drift in square-root likelihood. Telescope the rational tangent bound. In the [stationary calculation](../science/classical-delay.md), separate a late correction from a premature report and recover the coefficient 0.94670764.

Builds on M18, M28 · W 1.2 · [Classical](../science/classical.md)

### M30 · When is a qubit worth keeping?

Choose a late deadline in the [finite-tree argument](../science/classical-delay.md) and budget the boundary loss while waiting for a known sign. Reconcile the immediate benchmark, one-slot equality and classical gap. Explain why their scope excludes finite-rate optimality and a universal overlap law.

Builds on M15, M26, M29 · W 2.2–2.3 · [Synthesis](../science/README.md)

Apply the equality case to [prediction](../science/prediction.md). Track the first opposite report, reconstruct the surviving overlaps and use W 5.35–5.36 to check the direction of the work bound.
