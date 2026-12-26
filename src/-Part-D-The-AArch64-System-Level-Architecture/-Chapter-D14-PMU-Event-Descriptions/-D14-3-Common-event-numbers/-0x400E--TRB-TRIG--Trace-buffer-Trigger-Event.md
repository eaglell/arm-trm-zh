##### ​0x400E, TRB_TRIG, Trace buffer
Trigger Event

##### `0x400E`, TRB_TRIG, Trace buffer Trigger Event

The counter counts each trace buffer Trigger Event.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether this event can be counted by the PMU.

PMCEID0_EL0\[46\] reads as 1 if this event is implemented and can be counted by the PMU, and 0 otherwise.
