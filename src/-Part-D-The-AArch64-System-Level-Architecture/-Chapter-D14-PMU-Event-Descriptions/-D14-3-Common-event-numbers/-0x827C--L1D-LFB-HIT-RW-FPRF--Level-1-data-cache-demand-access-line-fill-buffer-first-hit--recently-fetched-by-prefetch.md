##### ​0x827C,
L1D_LFB_HIT_RW_FPRF, Level 1 data cache demand access line-fill buffer
first hit, recently fetched by prefetch

##### `0x827C`, L1D_LFB_HIT_RW_FPRF, Level 1 data cache demand access line-fill buffer first hit, recently fetched by prefetch

The counter counts each demand access line-fill buffer first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x824C--L1D-LFB-HIT-RW--Level-1-data-cache-demand-access-line-fill-buffer-hit?lang=en#event_l1d_lfb_hit_rw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x824C--L1D-LFB-HIT-RW--Level-1-data-cache-demand-access-line-fill-buffer-hit?lang=en#event_l1d_lfb_hit_rw">L1D_LFB_HIT_RW</a> where the cache line was fetched in response to a prefetch instruction or by a hardware prefetcher.

That is, the access hits a cache line that is in the process of being loaded into the Level 1 data or unified cache, and so does not generate a new refill, but has to wait for the previous refill to complete, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x828C--L1D-CACHE-REFILL-PRF--Level-1-data-cache-refill--prefetch-hit?lang=en#event_l1d_cache_refill_prf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x828C--L1D-CACHE-REFILL-PRF--Level-1-data-cache-refill--prefetch-hit?lang=en#event_l1d_cache_refill_prf">L1D_CACHE_REFILL_PRF</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
