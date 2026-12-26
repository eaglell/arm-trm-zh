##### ​0x83C4, N1_LFB_HIT_RD, Cache
at distance 1 demand access line-fill buffer hit, read

##### `0x83C4`, N1_LFB_HIT_RD, Cache at distance 1 demand access line-fill buffer hit, read

The counter counts each demand read counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x83A0--N1-CACHE-HIT-RD--Cache-at-distance-1--demand-access-hit--read?lang=en#event_n1_cache_hit_rd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x83A0--N1-CACHE-HIT-RD--Cache-at-distance-1--demand-access-hit--read?lang=en#event_n1_cache_hit_rd">N1_CACHE_HIT_RD</a> that hits a recently fetched line in a cache at distance 1.

That is, the read hits a cache line that is in the process of being loaded into the cache at distance 1, and so does not generate a new refill, but has to wait for the previous refill to complete.
