##### ​0x8261,
L2I_LFB_HIT_RD_FHWPRF, Level 2 instruction cache demand fetch line-fill
buffer first hit, recently fetched by hardware prefetcher

##### `0x8261`, L2I_LFB_HIT_RD_FHWPRF, Level 2 instruction cache demand fetch line-fill buffer first hit, recently fetched by hardware prefetcher

The counter counts each demand fetch line-fill buffer first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8271--L2I-LFB-HIT-RD-FPRF--Level-2-instruction-cache-demand-fetch-line-fill-buffer-first-hit--recently-fetched-by-prefetch?lang=en#event_l2i_lfb_hit_rd_fprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8271--L2I-LFB-HIT-RD-FPRF--Level-2-instruction-cache-demand-fetch-line-fill-buffer-first-hit--recently-fetched-by-prefetch?lang=en#event_l2i_lfb_hit_rd_fprf">L2I_LFB_HIT_RD_FPRF</a> where the cache line was fetched by a hardware prefetcher.

That is, the fetch hits a cache line that is in the process of being loaded into the Level 2 instruction or unified cache, and so does not generate a new refill, but has to wait for the previous refill to complete, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81B9--L2I-CACHE-REFILL-HWPRF--Level-2-instruction-cache-refill--hardware-prefetch?lang=en#event_l2i_cache_refill_hwprf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81B9--L2I-CACHE-REFILL-HWPRF--Level-2-instruction-cache-refill--hardware-prefetch?lang=en#event_l2i_cache_refill_hwprf">L2I_CACHE_REFILL_HWPRF</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
