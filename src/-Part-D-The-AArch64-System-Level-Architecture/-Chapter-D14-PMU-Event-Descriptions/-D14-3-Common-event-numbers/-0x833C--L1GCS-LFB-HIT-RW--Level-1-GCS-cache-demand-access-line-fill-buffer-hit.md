##### ​0x833C, L1GCS_LFB_HIT_RW,
Level 1 GCS cache demand access line-fill buffer hit

##### `0x833C`, L1GCS_LFB_HIT_RW, Level 1 GCS cache demand access line-fill buffer hit

The counter counts each demand access counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8336--L1GCS-CACHE-HIT-RW--Level-1-GCS-cache-demand-access-hit?lang=en#event_l1gcs_cache_hit_rw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8336--L1GCS-CACHE-HIT-RW--Level-1-GCS-cache-demand-access-hit?lang=en#event_l1gcs_cache_hit_rw">L1GCS_CACHE_HIT_RW</a> that hits a recently fetched line in a Level 1 cache.

That is, the access hits a cache line that is in the process of being loaded into the Level 1 cache, and so does not generate a new refill, but has to wait for the previous refill to complete.
