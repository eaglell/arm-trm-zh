##### ​K1.1.23 Multi-access instructions that load
the PC from Device memory

##### K1.1.23 Multi-access instructions that load the PC from Device memory

Multi-access instructions that load the PC from Device memory when address translation is enabled are <span class="small">UNPREDICTABLE</span> in AArch32 state. From the introduction of the Armv8-A architecture in AArch32 state an implementation must perform one of the following behaviors:

- It loads the PC from the memory location as if the memory location had the Normal Non-cacheable attribute.

- It generates a Permission fault.
