##### ​0x8299, LL_CACHE_PRFM, Last
level cache software prefetch

##### `0x8299`, LL_CACHE_PRFM, Last level cache software prefetch

The counter counts each access counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8287--LL-CACHE-PRF--Last-level-cache--prefetch-hit?lang=en#event_ll_cache_prf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8287--LL-CACHE-PRF--Last-level-cache--prefetch-hit?lang=en#event_ll_cache_prf">LL_CACHE_PRF</a> that is due to a prefetch instruction.

This includes accesses to the Last level cache due to a refill of another cache caused by a prefetch instruction.

Arm recommends that this event is implemented if event <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8298--LL-CACHE-RW--Last-level-cache-demand-access?lang=en#event_ll_cache_rw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8298--LL-CACHE-RW--Last-level-cache-demand-access?lang=en#event_ll_cache_rw">LL_CACHE_RW</a> is implemented.
