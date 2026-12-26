##### ​0x8249, L2D_LFB_HIT_WR, Level
2 data cache demand access line-fill buffer hit, write

##### `0x8249`, L2D_LFB_HIT_WR, Level 2 data cache demand access line-fill buffer hit, write

The counter counts each demand access counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81C9--L2D-CACHE-HIT-WR--Level-2-data-cache-demand-access-hit--write?lang=en#event_l2d_cache_hit_wr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81C9--L2D-CACHE-HIT-WR--Level-2-data-cache-demand-access-hit--write?lang=en#event_l2d_cache_hit_wr">L2D_CACHE_HIT_WR</a> that hits a recently fetched line in the Level 2 data or unified cache.

That is, the access hits a cache line that is in the process of being loaded into the Level 2 data or unified cache, and so does not generate a new refill, but has to wait for the previous refill to complete.
