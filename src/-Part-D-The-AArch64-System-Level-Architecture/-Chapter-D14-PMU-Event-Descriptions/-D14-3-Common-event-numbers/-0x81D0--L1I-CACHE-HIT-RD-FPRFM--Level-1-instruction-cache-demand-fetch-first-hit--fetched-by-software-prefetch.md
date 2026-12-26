##### ​0x81D0,
L1I_CACHE_HIT_RD_FPRFM, Level 1 instruction cache demand fetch first
hit, fetched by software prefetch

##### `0x81D0`, L1I_CACHE_HIT_RD_FPRFM, Level 1 instruction cache demand fetch first hit, fetched by software prefetch

The counter counts each demand fetch first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81F0--L1I-CACHE-HIT-RD-FPRF--Level-1-instruction-cache-demand-fetch-first-hit--fetched-by-prefetch?lang=en#event_l1i_cache_hit_rd_fprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81F0--L1I-CACHE-HIT-RD-FPRF--Level-1-instruction-cache-demand-fetch-first-hit--fetched-by-prefetch?lang=en#event_l1i_cache_hit_rd_fprf">L1I_CACHE_HIT_RD_FPRF</a> where the cache line was fetched in response to a prefetch instruction.

That is, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8147--L1I-CACHE-REFILL-PRFM--Level-1-instruction-cache-refill--software-prefetch?lang=en#event_l1i_cache_refill_prfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8147--L1I-CACHE-REFILL-PRFM--Level-1-instruction-cache-refill--software-prefetch?lang=en#event_l1i_cache_refill_prfm">L1I_CACHE_REFILL_PRFM</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
