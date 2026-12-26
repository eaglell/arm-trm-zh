##### ​0x8250,
L1I_LFB_HIT_RD_FPRFM, Level 1 instruction cache demand fetch line-fill
buffer first hit, recently fetched by software prefetch

##### `0x8250`, L1I_LFB_HIT_RD_FPRFM, Level 1 instruction cache demand fetch line-fill buffer first hit, recently fetched by software prefetch

The counter counts each demand fetch line-fill buffer first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8270--L1I-LFB-HIT-RD-FPRF--Level-1-instruction-cache-demand-fetch-line-fill-buffer-first-hit--recently-fetched-by-prefetch?lang=en#event_l1i_lfb_hit_rd_fprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8270--L1I-LFB-HIT-RD-FPRF--Level-1-instruction-cache-demand-fetch-line-fill-buffer-first-hit--recently-fetched-by-prefetch?lang=en#event_l1i_lfb_hit_rd_fprf">L1I_LFB_HIT_RD_FPRF</a> where the cache line was fetched in response to a prefetch instruction.

That is, the fetch hits a cache line that is in the process of being loaded into the Level 1 instruction or unified cache, and so does not generate a new refill, but has to wait for the previous refill to complete, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8147--L1I-CACHE-REFILL-PRFM--Level-1-instruction-cache-refill--software-prefetch?lang=en#event_l1i_cache_refill_prfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8147--L1I-CACHE-REFILL-PRFM--Level-1-instruction-cache-refill--software-prefetch?lang=en#event_l1i_cache_refill_prfm">L1I_CACHE_REFILL_PRFM</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
