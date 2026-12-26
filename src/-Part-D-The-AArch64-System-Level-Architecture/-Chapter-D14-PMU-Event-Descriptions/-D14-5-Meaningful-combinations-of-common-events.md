#### ​D14.5 Meaningful combinations of common
events

#### D14.5 Meaningful combinations of common events

The meaningful combinations listed in this section comprise a numerator event and a denominator event.

In many cases, the definition of the numerator event, \<EVENT_NUMERATOR\>, is defined such that it counts each event \<X\> counted by the denominator event, \<EVENT_DENOMINATOR\>, when some condition \<COND\> is true.

This means that there is a meaningful ratio between \<EVENT_NUMERATOR\> and \<EVENT_DENOMINATOR\> that describes the proportion of \<X\> counted by \<EVENT_DENOMINATOR\> for which \<COND\> applies.

This does not mean that there is a requirement that if \<EVENT_NUMERATOR\> is implemented that \<EVENT_DENOMINATOR\> is also implemented.

A *meaningful combination* means that any microarchitectural conditions that affect the counting of events apply equally to all the events. This typically means that they are counted at the same place in the pipeline, so that, for example, they are equally affected by pipeline flushes to discard speculatively executed operations following a mispredicted branch.

The following tables list the highlighted combinations:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-1-Refill-events-and-associated-access-events?lang=en#mdsec_refill_events_associated_access_events" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-1-Refill-events-and-associated-access-events?lang=en#mdsec_refill_events_associated_access_events">Refill events and associated access events</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-2-Latency-events?lang=en#mdsec_latency_events_combinations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-2-Latency-events?lang=en#mdsec_latency_events_combinations">Latency events</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-3-Cache-hit-events-and-associated-data-source-events?lang=en#mdsec_cache_hit_events_and_date_source_events" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-3-Cache-hit-events-and-associated-data-source-events?lang=en#mdsec_cache_hit_events_and_date_source_events">Cache hit events and associated data source events</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-4-Cache-line-state-tracking-events?lang=en#mdsec_cache_line_state_tracking_events" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-4-Cache-line-state-tracking-events?lang=en#mdsec_cache_line_state_tracking_events">Cache line state tracking events</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-5-TLB-events?lang=en#mdsec_combination_tlb_events" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-5-TLB-events?lang=en#mdsec_combination_tlb_events">TLB events</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-6-At-retirement-events?lang=en#mdsec_at_retirement_events" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-6-At-retirement-events?lang=en#mdsec_at_retirement_events">At-retirement events</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-7-Speculatively-executed-operation-events?lang=en#mdsec_scalar_equivalent_operations_events" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-7-Speculatively-executed-operation-events?lang=en#mdsec_scalar_equivalent_operations_events">Speculatively executed operation events</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-8-Bytes-loaded-and-stored-events?lang=en#mdsec_byte_loaded_stored_events" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-8-Bytes-loaded-and-stored-events?lang=en#mdsec_byte_loaded_stored_events">Bytes loaded and stored events</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-9-Overall-vector-utilization-events?lang=en#mdsec_vector_utilization_events" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-9-Overall-vector-utilization-events?lang=en#mdsec_vector_utilization_events">Overall vector utilization events</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-10-Vector-loop-efficiency-events?lang=en#mdsec_vector_loop_events" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-5-Meaningful-combinations-of-common-events/-D14-5-10-Vector-loop-efficiency-events?lang=en#mdsec_vector_loop_events">Vector loop efficiency events</a>.
