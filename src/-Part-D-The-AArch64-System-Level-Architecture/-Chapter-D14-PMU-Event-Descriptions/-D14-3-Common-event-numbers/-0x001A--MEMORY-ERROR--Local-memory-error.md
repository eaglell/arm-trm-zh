##### ​0x001A, MEMORY_ERROR, Local
memory error

##### `0x001A`, MEMORY_ERROR, Local memory error

The counter counts each occurrence of a memory error signaled by a memory closely coupled to this PE.

The definition of local memories is <span class="small">IMPLEMENTATION DEFINED</span> but includes caches, tightly-coupled memories, and TLB arrays.

Memory error refers to a physical error detected by the hardware, such as a parity or ECC error. It includes errors that are correctable and those that are not. It does not include errors as defined in the architecture, such as MMU faults.

PMCEID0_EL0\[26\] reads as 1 if this event is implemented and 0 otherwise.
