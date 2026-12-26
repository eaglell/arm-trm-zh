##### ​0x00AC,
L3D_CACHE_EXT_PROP, Level 3 data cache allocation due to external
propagating transaction

##### `0x00AC`, L3D_CACHE_EXT_PROP, Level 3 data cache allocation due to external propagating transaction

The counter counts each operation that writes into the level 3 data cache that is initiated by an external propagating transaction.

These are allocations of cache lines in the Level 3 data cache that are not refills counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x002A--L3D-CACHE-REFILL--Level-3-data-cache-refill?lang=en#event_l3d_cache_refill" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x002A--L3D-CACHE-REFILL--Level-3-data-cache-refill?lang=en#event_l3d_cache_refill">L3D_CACHE_REFILL</a>. This includes allocations triggered by:

- A memory update on another PE with an associated store shared hint.
- A stashing memory update from a device.
