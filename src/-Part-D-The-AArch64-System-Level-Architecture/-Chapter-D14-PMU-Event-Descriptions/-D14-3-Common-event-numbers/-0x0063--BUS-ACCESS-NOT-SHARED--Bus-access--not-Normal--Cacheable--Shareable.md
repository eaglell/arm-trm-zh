##### ​0x0063,
BUS_ACCESS_NOT_SHARED, Bus access, not Normal, Cacheable,
Shareable

##### `0x0063`, BUS_ACCESS_NOT_SHARED, Bus access, not Normal, Cacheable, Shareable

The counter counts each access counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0019--BUS-ACCESS--Bus-access?lang=en#event_bus_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0019--BUS-ACCESS--Bus-access?lang=en#event_bus_access">BUS_ACCESS</a> that is not counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0062--BUS-ACCESS-SHARED--Bus-access--Normal--Cacheable--Shareable?lang=en#event_bus_access_shared" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0062--BUS-ACCESS-SHARED--Bus-access--Normal--Cacheable--Shareable?lang=en#event_bus_access_shared">BUS_ACCESS_SHARED</a>.

For example, the counter counts accesses marked as:

- Normal, Cacheable, Non-shareable.
- Normal, Non-cacheable.
- Device.

> #### Note
>
> It is <span class="small">IMPLEMENTATION DEFINED</span>, how the PE translates the attributes from the translation table entries for a region to the attributes on the bus.
>
> In particular, a region of memory designated as Normal, Cacheable, Inner Shareable, Not Outer Shareable by a translation table entry, might be marked as either shareable or Non-shareable at the boundary of the PE and its closely-coupled caches. This depends on where the <span class="small">IMPLEMENTATION DEFINED</span> boundary lies, between Inner and Outer Shareable.
>
> If the Inner Shareable extends beyond the PE boundary, and the bus indicates the distinction between Inner and Outer Shareable, then either is counted as shareable for the purposes of defining this event.

When FEAT_PMUv3p8 is not implemented, this is an <span class="small">IMPLEMENTATION DEFINED</span> event.
