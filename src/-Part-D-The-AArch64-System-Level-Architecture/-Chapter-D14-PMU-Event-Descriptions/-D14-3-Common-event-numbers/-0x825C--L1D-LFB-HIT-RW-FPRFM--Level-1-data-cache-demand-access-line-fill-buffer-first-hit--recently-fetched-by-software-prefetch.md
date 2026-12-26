##### ​0x825C,
L1D_LFB_HIT_RW_FPRFM, Level 1 data cache demand access line-fill buffer
first hit, recently fetched by software prefetch

##### `0x825C`, L1D_LFB_HIT_RW_FPRFM, Level 1 data cache demand access line-fill buffer first hit, recently fetched by software prefetch

The counter counts each demand access line-fill buffer first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x827C--L1D-LFB-HIT-RW-FPRF--Level-1-data-cache-demand-access-line-fill-buffer-first-hit--recently-fetched-by-prefetch?lang=en#event_l1d_lfb_hit_rw_fprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x827C--L1D-LFB-HIT-RW-FPRF--Level-1-data-cache-demand-access-line-fill-buffer-first-hit--recently-fetched-by-prefetch?lang=en#event_l1d_lfb_hit_rw_fprf">L1D_LFB_HIT_RW_FPRF</a> where the cache line was fetched in response to a prefetch instruction.

That is, the access hits a cache line that is in the process of being loaded into the Level 1 data or unified cache, and so does not generate a new refill, but has to wait for the previous refill to complete, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8146--L1D-CACHE-REFILL-PRFM--Level-1-data-cache-refill--software-prefetch?lang=en#event_l1d_cache_refill_prfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8146--L1D-CACHE-REFILL-PRFM--Level-1-data-cache-refill--software-prefetch?lang=en#event_l1d_cache_refill_prfm">L1D_CACHE_REFILL_PRFM</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
