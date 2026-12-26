##### ​K1.1.21 Out of range VA

##### K1.1.21 Out of range VA

If the PE executes an instruction for which the instruction address, size, and alignment mean it contains the bytes `0xFFFF_FFFF` and `0x0000_0000`, then the bytes that wrap around and appear to be from `0x0000_0000` onwards come from an <span class="small">UNKNOWN</span> address.

If the PE executes a load or store instruction for which the calculated address, total access size, and alignment mean it accesses bytes `0xFFFF_FFFF` and `0x0000_0000`, then the bytes that wrap around and appear to be from `0x0000_0000` onwards come from an <span class="small">UNKNOWN</span> address.
