##### ​0x0012, BR_PRED, Predictable branch
instruction speculatively executed

##### `0x0012`, BR_PRED, Predictable branch instruction speculatively executed

The counter counts each branch or other change in the program flow that the branch prediction resources are capable of predicting.

If all branches are subject to prediction, for example a BTB or BTAC, then all branches are predictable branches.

If branches are decoded before the predictor, so that the branch prediction logic dynamically predicts only some branches, for example conditional and indirect branches, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether other branches are counted as predictable branches. Arm recommends that all branches are counted.

An implementation might include other structures that predict branches, such as a loop buffer that predicts short backwards direct branches as taken. Each execution of such a branch is a predictable branch. Terminating the loop might generate a misprediction event that is counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0010--BR-MIS-PRED--Branch-instruction-speculatively-executed--mispredicted-or-not-predicted?lang=en#event_br_mis_pred" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0010--BR-MIS-PRED--Branch-instruction-speculatively-executed--mispredicted-or-not-predicted?lang=en#event_br_mis_pred">BR_MIS_PRED</a>.

If no program-flow prediction resources are implemented, this event is optional, but Arm recommends that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0012--BR-PRED--Predictable-branch-instruction-speculatively-executed?lang=en#event_br_pred" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0012--BR-PRED--Predictable-branch-instruction-speculatively-executed?lang=en#event_br_pred">BR_PRED</a> counts all branches.

It is <span class="small">IMPLEMENTATION DEFINED</span> when the branch is counted. Arm recommends that it is counted when the branch is resolved, that is, at the same point in the instruction pipeline as when the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0010--BR-MIS-PRED--Branch-instruction-speculatively-executed--mispredicted-or-not-predicted?lang=en#event_br_mis_pred" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0010--BR-MIS-PRED--Branch-instruction-speculatively-executed--mispredicted-or-not-predicted?lang=en#event_br_mis_pred">BR_MIS_PRED</a> event would be counted if the branch resolves as mispredicted.

PMCEID0_EL0\[18\] reads as 1 if this event is implemented and 0 otherwise.
