##### ​0x81F1,
L2I_CACHE_HIT_RD_FPRF, Level 2 instruction cache demand fetch first hit,
fetched by prefetch

##### `0x81F1`, L2I_CACHE_HIT_RD_FPRF, Level 2 instruction cache demand fetch first hit, fetched by prefetch

The counter counts each demand fetch first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81C1--L2I-CACHE-HIT-RD--Level-2-instruction-cache-demand-fetch-hit?lang=en#event_l2i_cache_hit_rd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81C1--L2I-CACHE-HIT-RD--Level-2-instruction-cache-demand-fetch-hit?lang=en#event_l2i_cache_hit_rd">L2I_CACHE_HIT_RD</a> where the cache line was fetched in response to a prefetch instruction or by a hardware prefetcher.

That is, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8289--L2I-CACHE-REFILL-PRF--Level-2-instruction-cache-refill--prefetch-hit?lang=en#event_l2i_cache_refill_prf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8289--L2I-CACHE-REFILL-PRF--Level-2-instruction-cache-refill--prefetch-hit?lang=en#event_l2i_cache_refill_prf">L2I_CACHE_REFILL_PRF</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
