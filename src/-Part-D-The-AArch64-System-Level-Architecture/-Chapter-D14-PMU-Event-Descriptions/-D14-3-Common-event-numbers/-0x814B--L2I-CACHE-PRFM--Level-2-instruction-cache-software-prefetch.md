##### ​0x814B, L2I_CACHE_PRFM, Level
2 instruction cache software prefetch

##### `0x814B`, L2I_CACHE_PRFM, Level 2 instruction cache software prefetch

The counter counts each access counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8281--L2I-CACHE-PRF--Level-2-instruction-cache--prefetch-hit?lang=en#event_l2i_cache_prf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8281--L2I-CACHE-PRF--Level-2-instruction-cache--prefetch-hit?lang=en#event_l2i_cache_prf">L2I_CACHE_PRF</a> that is due to a prefetch instruction.

This includes accesses to the Level 2 instruction or unified cache due to a refill of another cache caused by a prefetch instruction.

Arm recommends that this event is implemented if event <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8149--L2I-CACHE-RD--Level-2-instruction-cache-demand-fetch?lang=en#event_l2i_cache_rd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8149--L2I-CACHE-RD--Level-2-instruction-cache-demand-fetch?lang=en#event_l2i_cache_rd">L2I_CACHE_RD</a> is implemented.
