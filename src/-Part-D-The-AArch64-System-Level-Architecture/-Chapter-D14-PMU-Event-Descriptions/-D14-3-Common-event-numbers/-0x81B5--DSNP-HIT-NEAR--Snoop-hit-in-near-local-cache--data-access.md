##### ​0x81B5, DSNP_HIT_NEAR, Snoop
hit in near local cache, data access

##### `0x81B5`, DSNP_HIT_NEAR, Snoop hit in near local cache, data access

The counter counts each snoop counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81B4--DSNP-HIT--Snoop-hit--data?lang=en#event_dsnp_hit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x81B4--DSNP-HIT--Snoop-hit--data?lang=en#event_dsnp_hit">DSNP_HIT</a> that hits in a cache outside of the cache hierarchy of this PE in the local PE cluster.

The event is counted by the PE generating the snoop, not the PE being snooped.
