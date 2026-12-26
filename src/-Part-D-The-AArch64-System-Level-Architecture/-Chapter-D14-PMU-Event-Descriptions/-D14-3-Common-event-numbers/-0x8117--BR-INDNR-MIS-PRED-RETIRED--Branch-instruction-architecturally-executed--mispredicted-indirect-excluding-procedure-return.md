##### ​0x8117,
BR_INDNR_MIS_PRED_RETIRED, Branch instruction architecturally executed,
mispredicted indirect excluding procedure return

##### `0x8117`, BR_INDNR_MIS_PRED_RETIRED, Branch instruction architecturally executed, mispredicted indirect excluding procedure return

The counter counts each instruction counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8113--BR-IND-MIS-PRED-RETIRED--Branch-instruction-architecturally-executed--mispredicted-indirect?lang=en#event_br_ind_mis_pred_retired" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8113--BR-IND-MIS-PRED-RETIRED--Branch-instruction-architecturally-executed--mispredicted-indirect?lang=en#event_br_ind_mis_pred_retired">BR_IND_MIS_PRED_RETIRED</a> where if taken, the branch would not be counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x000E--BR-RETURN-RETIRED--Branch-instruction-architecturally-executed--procedure-return--taken?lang=en#event_br_return_retired" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x000E--BR-RETURN-RETIRED--Branch-instruction-architecturally-executed--procedure-return--taken?lang=en#event_br_return_retired">BR_RETURN_RETIRED</a>.

These are all indirect branch instructions, excluding return instructions, on the architecturally executed path, where the branch is mispredicted.
