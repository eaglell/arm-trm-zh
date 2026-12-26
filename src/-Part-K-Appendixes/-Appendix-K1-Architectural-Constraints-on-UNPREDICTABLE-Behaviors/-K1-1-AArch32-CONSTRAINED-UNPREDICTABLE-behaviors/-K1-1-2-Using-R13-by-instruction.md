##### ​K1.1.2 Using R13 by instruction

##### K1.1.2 Using R13 by instruction

In prior versions of the architecture, the use of R13 by instruction as a named register specifier was described as <span class="small">UNPREDICTABLE</span> in the pseudocode. From the introduction of the Armv8-A architecture, the use of R13 as a named register specifier is not <span class="small">UNPREDICTABLE</span>, unless this is specifically stated, and R13 can be used in the regular form. Bits\[1:0\] of R13 are not treated as SBZP in the Armv7 architecture or <span class="small">RES0</span> in the Armv8 and later architectures, but can hold any values programmed into them.
