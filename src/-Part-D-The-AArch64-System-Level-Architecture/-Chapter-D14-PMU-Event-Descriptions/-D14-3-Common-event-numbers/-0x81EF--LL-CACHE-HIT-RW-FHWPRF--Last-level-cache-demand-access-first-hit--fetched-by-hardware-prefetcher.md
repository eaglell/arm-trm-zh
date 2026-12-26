##### ​0x81EF,
LL_CACHE_HIT_RW_FHWPRF, Last level cache demand access first hit,
fetched by hardware prefetcher

##### `0x81EF`, LL_CACHE_HIT_RW_FHWPRF, Last level cache demand access first hit, fetched by hardware prefetcher

The counter counts each demand access first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81FF--LL-CACHE-HIT-RW-FPRF--Last-level-cache-demand-access-first-hit--fetched-by-prefetch?lang=en#event_ll_cache_hit_rw_fprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81FF--LL-CACHE-HIT-RW-FPRF--Last-level-cache-demand-access-first-hit--fetched-by-prefetch?lang=en#event_ll_cache_hit_rw_fprf">LL_CACHE_HIT_RW_FPRF</a> where the cache line was fetched by a hardware prefetcher.

That is, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81BF--LL-CACHE-REFILL-HWPRF--Last-level-cache-refill--hardware-prefetch?lang=en#event_ll_cache_refill_hwprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81BF--LL-CACHE-REFILL-HWPRF--Last-level-cache-refill--hardware-prefetch?lang=en#event_ll_cache_refill_hwprf">LL_CACHE_REFILL_HWPRF</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
