##### ​0x83D7, N4_LFB2_HIT_RD, Cache
type 2 at distance 4 demand access line-fill buffer hit, read

##### `0x83D7`, N4_LFB2_HIT_RD, Cache type 2 at distance 4 demand access line-fill buffer hit, read

The counter counts each demand read counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x83C7--N4-LFB-HIT-RD--Cache-at-distance-4-demand-access-line-fill-buffer-hit--read?lang=en#event_n4_lfb_hit_rd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x83C7--N4-LFB-HIT-RD--Cache-at-distance-4-demand-access-line-fill-buffer-hit--read?lang=en#event_n4_lfb_hit_rd">N4_LFB_HIT_RD</a> that hits a recently fetched line in a second cache type at distance 4.

That is, the read hits a cache line that is in the process of being loaded into the cache at distance 4, and so does not generate a new refill, but has to wait for the previous refill to complete.

The definition of cache types in the system is <span class="small">IMPLEMENTATION DEFINED</span>, but must be similar for all devices in the system.
