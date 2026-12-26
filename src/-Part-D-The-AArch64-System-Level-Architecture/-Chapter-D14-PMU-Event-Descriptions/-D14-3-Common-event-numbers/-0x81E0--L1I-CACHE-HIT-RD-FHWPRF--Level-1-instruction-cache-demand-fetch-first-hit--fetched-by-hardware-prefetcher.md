##### ​0x81E0,
L1I_CACHE_HIT_RD_FHWPRF, Level 1 instruction cache demand fetch first
hit, fetched by hardware prefetcher

##### `0x81E0`, L1I_CACHE_HIT_RD_FHWPRF, Level 1 instruction cache demand fetch first hit, fetched by hardware prefetcher

The counter counts each demand fetch first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81F0--L1I-CACHE-HIT-RD-FPRF--Level-1-instruction-cache-demand-fetch-first-hit--fetched-by-prefetch?lang=en#event_l1i_cache_hit_rd_fprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81F0--L1I-CACHE-HIT-RD-FPRF--Level-1-instruction-cache-demand-fetch-first-hit--fetched-by-prefetch?lang=en#event_l1i_cache_hit_rd_fprf">L1I_CACHE_HIT_RD_FPRF</a> where the cache line was fetched by a hardware prefetcher.

That is, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81B8--L1I-CACHE-REFILL-HWPRF--Level-1-instruction-cache-refill--hardware-prefetch?lang=en#event_l1i_cache_refill_hwprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81B8--L1I-CACHE-REFILL-HWPRF--Level-1-instruction-cache-refill--hardware-prefetch?lang=en#event_l1i_cache_refill_hwprf">L1I_CACHE_REFILL_HWPRF</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
