##### ​0x81DE,
L3D_CACHE_HIT_RW_FPRFM, Level 3 data cache demand access first hit,
fetched by software prefetch

##### `0x81DE`, L3D_CACHE_HIT_RW_FPRFM, Level 3 data cache demand access first hit, fetched by software prefetch

The counter counts each demand access first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81FE--L3D-CACHE-HIT-RW-FPRF--Level-3-data-cache-demand-access-first-hit--fetched-by-prefetch?lang=en#event_l3d_cache_hit_rw_fprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81FE--L3D-CACHE-HIT-RW-FPRF--Level-3-data-cache-demand-access-first-hit--fetched-by-prefetch?lang=en#event_l3d_cache_hit_rw_fprf">L3D_CACHE_HIT_RW_FPRF</a> where the cache line was fetched in response to a prefetch instruction.

That is, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8153--L3D-CACHE-REFILL-PRFM--Level-3-data-cache-refill--software-prefetch?lang=en#event_l3d_cache_refill_prfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8153--L3D-CACHE-REFILL-PRFM--Level-3-data-cache-refill--software-prefetch?lang=en#event_l3d_cache_refill_prfm">L3D_CACHE_REFILL_PRFM</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
