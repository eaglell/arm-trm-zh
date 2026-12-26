##### ​0x001D, BUS_CYCLES, Bus
cycle

##### `0x001D`, BUS_CYCLES, Bus cycle

The counter increments on every cycle of the interface at the boundary of the PE and its closely-coupled caches. Where this boundary lies with respect to any implemented caches is <span class="small">IMPLEMENTATION DEFINED</span>.

> #### Note
>
> If the implementation clocks the external memory interface at the same rate as the processor hardware, then the counter counts every cycle.

PMCEID0_EL0\[29\] reads as 1 if this event is implemented and 0 otherwise.
