##### ​0x00AB,
L2D_CACHE_HIT_RW_FEXT_PROP, Level 2 data cache demand access first hit,
fetched by external propagating transaction

##### `0x00AB`, L2D_CACHE_HIT_RW_FEXT_PROP, Level 2 data cache demand access first hit, fetched by external propagating transaction

The counter counts each demand access first hit counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81CD--L2D-CACHE-HIT-RW--Level-2-data-cache-demand-access-hit?lang=en#event_l2d_cache_hit_rw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81CD--L2D-CACHE-HIT-RW--Level-2-data-cache-demand-access-hit?lang=en#event_l2d_cache_hit_rw">L2D_CACHE_HIT_RW</a> where the cache line was fetched in response to an external propagating transaction.

That is, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x00BE--L2D-CACHE-EXT-PROP--Level-2-data-cache-allocation-due-to-external-propagating-transaction?lang=en#event_l2d_cache_ext_prop" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x00BE--L2D-CACHE-EXT-PROP--Level-2-data-cache-allocation-due-to-external-propagating-transaction?lang=en#event_l2d_cache_ext_prop">L2D_CACHE_EXT_PROP</a> event was generated when the cache line was fetched into the cache.

Only the first hit by a demand access is counted. After this event is generated for a cache line, the event is not generated again for the same cache line while it remains in the cache.
