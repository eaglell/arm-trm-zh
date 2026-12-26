##### ​0x811E, BR_INDNR_RETIRED,
Branch instruction architecturally executed, indirect excluding
procedure return

##### `0x811E`, BR_INDNR_RETIRED, Branch instruction architecturally executed, indirect excluding procedure return

The counter counts each instruction counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x811D--BR-IND-RETIRED--Instruction-architecturally-executed--indirect-branch?lang=en#event_br_ind_retired" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x811D--BR-IND-RETIRED--Instruction-architecturally-executed--indirect-branch?lang=en#event_br_ind_retired">BR_IND_RETIRED</a> that is not counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x810E--BR-RETURN-ANY-RETIRED--Branch-instruction-architecturally-executed--procedure-return?lang=en#event_br_return_any_retired" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x810E--BR-RETURN-ANY-RETIRED--Branch-instruction-architecturally-executed--procedure-return?lang=en#event_br_return_any_retired">BR_RETURN_ANY_RETIRED</a>.

These are all indirect branch instructions, excluding return instructions, on the architecturally executed path.
