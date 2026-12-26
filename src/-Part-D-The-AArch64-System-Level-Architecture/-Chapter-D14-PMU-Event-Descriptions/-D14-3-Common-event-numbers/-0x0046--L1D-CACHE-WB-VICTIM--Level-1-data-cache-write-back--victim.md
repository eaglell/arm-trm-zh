##### ​0x0046,
L1D_CACHE_WB_VICTIM, Level 1 data cache write-back, victim

##### `0x0046`, L1D_CACHE_WB_VICTIM, Level 1 data cache write-back, victim

The counter counts each write-back counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0015--L1D-CACHE-WB--Level-1-data-cache-write-back?lang=en#event_l1d_cache_wb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0015--L1D-CACHE-WB--Level-1-data-cache-write-back?lang=en#event_l1d_cache_wb">L1D_CACHE_WB</a> that occurs because of a capacity eviction due to a line being allocated into the cache..

It is <span class="small">IMPLEMENTATION DEFINED</span> whether this includes capacity evictions due to an agent other the PE counting the event. For example, a stashing request from outside of the PE, or an allocation due to another PE that shares the cache.

In all cases, the event is counted only if the eviction is also an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0015--L1D-CACHE-WB--Level-1-data-cache-write-back?lang=en#event_l1d_cache_wb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0015--L1D-CACHE-WB--Level-1-data-cache-write-back?lang=en#event_l1d_cache_wb">L1D_CACHE_WB</a> event. This means that, if the cache is shared, the eviction is counted only if it is attributable to the PE counting the event, as defined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0015--L1D-CACHE-WB--Level-1-data-cache-write-back?lang=en#event_l1d_cache_wb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0015--L1D-CACHE-WB--Level-1-data-cache-write-back?lang=en#event_l1d_cache_wb">L1D_CACHE_WB</a>.

When FEAT_PMUv3p8 is not implemented, this is an <span class="small">IMPLEMENTATION DEFINED</span> event.
