##### ​0x8337,
L1GCS_CACHE_HIT_RW_FHWPRF, Level 1 GCS cache demand access first hit,
fetched by GCS hardware prefetcher

##### `0x8337`, L1GCS_CACHE_HIT_RW_FHWPRF, Level 1 GCS cache demand access first hit, fetched by GCS hardware prefetcher

The counter counts each demand access first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8336--L1GCS-CACHE-HIT-RW--Level-1-GCS-cache-demand-access-hit?lang=en#event_l1gcs_cache_hit_rw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8336--L1GCS-CACHE-HIT-RW--Level-1-GCS-cache-demand-access-hit?lang=en#event_l1gcs_cache_hit_rw">L1GCS_CACHE_HIT_RW</a> where the cache line was fetched by a GCS hardware prefetcher.

That is, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8339--L1GCS-CACHE-REFILL-HWPRF--Level-1-GCS-cache-refill--hardware-prefetch?lang=en#event_l1gcs_cache_refill_hwprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8339--L1GCS-CACHE-REFILL-HWPRF--Level-1-GCS-cache-refill--hardware-prefetch?lang=en#event_l1gcs_cache_refill_hwprf">L1GCS_CACHE_REFILL_HWPRF</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
