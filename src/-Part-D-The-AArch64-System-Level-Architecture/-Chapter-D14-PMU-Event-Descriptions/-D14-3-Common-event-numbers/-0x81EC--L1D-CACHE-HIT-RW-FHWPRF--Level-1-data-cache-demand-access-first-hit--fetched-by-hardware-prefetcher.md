##### ​0x81EC,
L1D_CACHE_HIT_RW_FHWPRF, Level 1 data cache demand access first hit,
fetched by hardware prefetcher

##### `0x81EC`, L1D_CACHE_HIT_RW_FHWPRF, Level 1 data cache demand access first hit, fetched by hardware prefetcher

The counter counts each demand access first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81FC--L1D-CACHE-HIT-RW-FPRF--Level-1-data-cache-demand-access-first-hit--fetched-by-prefetch?lang=en#event_l1d_cache_hit_rw_fprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81FC--L1D-CACHE-HIT-RW-FPRF--Level-1-data-cache-demand-access-first-hit--fetched-by-prefetch?lang=en#event_l1d_cache_hit_rw_fprf">L1D_CACHE_HIT_RW_FPRF</a> where the cache line was fetched by a hardware prefetcher.

That is, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81BC--L1D-CACHE-REFILL-HWPRF--Level-1-data-cache-refill--hardware-prefetch?lang=en#event_l1d_cache_refill_hwprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81BC--L1D-CACHE-REFILL-HWPRF--Level-1-data-cache-refill--hardware-prefetch?lang=en#event_l1d_cache_refill_hwprf">L1D_CACHE_REFILL_HWPRF</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
