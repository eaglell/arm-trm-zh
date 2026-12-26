##### ​0x0065, BUS_ACCESS_PERIPH,
Bus access, peripheral

##### `0x0065`, BUS_ACCESS_PERIPH, Bus access, peripheral

The counter counts each access counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0019--BUS-ACCESS--Bus-access?lang=en#event_bus_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0019--BUS-ACCESS--Bus-access?lang=en#event_bus_access">BUS_ACCESS</a> that is not counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0064--BUS-ACCESS-NORMAL--Bus-access--normal?lang=en#event_bus_access_normal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0064--BUS-ACCESS-NORMAL--Bus-access--normal?lang=en#event_bus_access_normal">BUS_ACCESS_NORMAL</a>.

For example, the counter counts accesses to Device memory.

When FEAT_PMUv3p8 is not implemented, this is an <span class="small">IMPLEMENTATION DEFINED</span> event.
