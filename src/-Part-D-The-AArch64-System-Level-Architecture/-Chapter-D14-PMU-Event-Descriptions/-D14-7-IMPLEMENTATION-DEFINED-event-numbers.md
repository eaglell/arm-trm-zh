#### ​D14.7 IMPLEMENTATION DEFINED
event numbers

#### D14.7 <span class="small">IMPLEMENTATION DEFINED</span> event numbers

Arm recommends that implementers establish a standardized numbering scheme for their <span class="small">IMPLEMENTATION DEFINED</span> events, with common definitions, and common event numbers, applied to all of their implementations. In general, the recommended approach is for standardization across implementations with common features. However, Arm recognizes that attempting to standardize the encoding of microarchitectural features across too wide a range of implementations is not productive.

The Arm architecture guarantees not to define any event prefixed with *IMP\_* as part of the standard Arm architecture.

Arm strongly recommends that at least the following classes of event are identified in the <span class="small">IMPLEMENTATION DEFINED</span> events:

- Separating each of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0023--STALL-FRONTEND--No-operation-sent-for-execution-due-to-the-frontend?lang=en#event_stall_frontend" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0023--STALL-FRONTEND--No-operation-sent-for-execution-due-to-the-frontend?lang=en#event_stall_frontend">STALL_FRONTEND</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x003E--STALL-SLOT-FRONTEND--No-operation-sent-for-execution-on-a-Slot-due-to-the-frontend?lang=en#event_stall_slot_frontend" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x003E--STALL-SLOT-FRONTEND--No-operation-sent-for-execution-on-a-Slot-due-to-the-frontend?lang=en#event_stall_slot_frontend">STALL_SLOT_FRONTEND</a> events to count holes in instruction availability.

- Separating each of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0024--STALL-BACKEND--No-operation-sent-for-execution-due-to-the-backend?lang=en#event_stall_backend" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0024--STALL-BACKEND--No-operation-sent-for-execution-due-to-the-backend?lang=en#event_stall_backend">STALL_BACKEND</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x003D--STALL-SLOT-BACKEND--No-operation-sent-for-execution-on-a-Slot-due-to-the-backend?lang=en#event_stall_slot_backend" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x003D--STALL-SLOT-BACKEND--No-operation-sent-for-execution-on-a-Slot-due-to-the-backend?lang=en#event_stall_slot_backend">STALL_SLOT_BACKEND</a> events, to count, for example, cumulative duration of stalls, unavailability of execution resources, or missed superscalar issue opportunities.

- Miss rates for additional levels of caches and TLBs.

- Any external events passed to the PE through an <span class="small">IMPLEMENTATION DEFINED</span> mechanism.

- Cumulative duration of a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.{A, I, F} interrupt mask set to 1.

- Cumulative occupancy for resource queues, such as data access queues, and entry/exit counts, so that average latencies can be determined, separating out counts for key resources that might exist. An implementation might also provide registers in the <span class="small">IMPLEMENTATION DEFINED</span> space to further extend such counts, for example by specifying a minimum latency for an event to be counted.

- Any other microarchitectural features that the implementer considers are valuable to count.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, <span class="small">IMPLEMENTATION DEFINED</span> events are permitted to count all of:

- *Granule Protection Table* (GPT) accesses.

- For address translations subject to *Granule Protection Checks* (GPC):

  - TLB hits. These are called *GPT-related TLB hits*.

  - TLB misses. These are called *GPT-related TLB misses*.

The range of possible <span class="small">IMPLEMENTATION DEFINED</span> event numbers is described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-2-The-PMU-event-number-space-and-common-events?lang=en#cacidecj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-2-The-PMU-event-number-space-and-common-events?lang=en#cacidecj">The PMU event number space and common events</a>.

It is not required that implementations document the behavior of all <span class="small">IMPLEMENTATION DEFINED</span> PMU events, including which PMU event numbers are used for these <span class="small">IMPLEMENTATION DEFINED</span> events. However, Arm strongly recommends that implementations do include and document <span class="small">IMPLEMENTATION DEFINED</span> PMU events. In particular events related to microarchitectural characteristics of the implementation not covered by Common events.
