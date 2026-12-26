##### ​G8.1.4 About AArch32 System register
accesses

##### G8.1.4 About AArch32 System register accesses

The following subsections give more information about accesses to the AArch32 System registers:

<div>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-4-About-AArch32-System-register-accesses?lang=en#beicedeg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-4-About-AArch32-System-register-accesses?lang=en#beicedeg">Ordering of reads of System registers</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-4-About-AArch32-System-register-accesses?lang=en#beibbdij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-4-About-AArch32-System-register-accesses?lang=en#beibbdij">Accessing 32-bit System registers</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-4-About-AArch32-System-register-accesses?lang=en#beihgcfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-4-About-AArch32-System-register-accesses?lang=en#beihgcfd">Accessing 64-bit System registers</a>

</div>

###### G8.1.4.1 Ordering of reads of System registers

Reads of the System registers can occur out of order with respect to earlier instructions executed on the same PE, provided that both:

- Any data dependencies between the instructions, as specified in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-2-General-behavior-of-System-registers?lang=en#cbhjiabf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-2-General-behavior-of-System-registers?lang=en#cbhjiabf">Synchronization of changes to AArch32 System registers</a>, including read-after-read dependencies, are respected.

- The reads to the register do not occur earlier than the most recent <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> to its architectural position in the instruction stream.

> #### Note
>
> In particular, the values read from System registers that hold self-incrementing counts, such as the Performance Monitors counters or the Generic Timer counter or timers, could be accessed from any time after the previous <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a>. For example, where a memory access is used to communicate a read of such a counter, an `ISB` must be inserted between the read of the memory location that is known to have returned its data, either as a result of a condition on that data or of the read having completed, and the read of the counter, if it is necessary that the counter returns a count value after the memory communication.

###### G8.1.4.2 Accessing 32-bit System registers

Software accesses most 32-bit System registers using the generic `MCR` and `MRC` System register access instructions, specifying some or all of the parameters {`coproc`, `CRn`, `opc1`, `CRm`, `opc2`}, where:

`coproc`  
Identifies the primary region of the System register encoding space. Takes one of the values:

`p14`  
Encoded as `0b1110`.

`p15`  
Encoded as `0b1111`.

`CRn`  
Takes a value in the range `c0`- `c15`, encoded the corresponding 4-bit binary value, `0b0000` - `0b1111`.

In the (`coproc`== `0b1110`) encoding space, the `opc1` value identifies the System register functional group, and `CRn` is the most significant identifier for the required register within that group.

In the (`coproc`== `0b1111`) encoding space, `CRn` is the most significant identifier for the required register.

`opc1`  
Takes a value in the range 0 - 7, encoded as its 3-bit binary value.

In the (`coproc`== `0b1110`) encoding space, the `opc1` value identifies the System register functional group, and can take the following values:

`0`  
Debug System registers.

`1`  
Trace System registers.

`7`  
Legacy Jazelle System registers.

In the (`coproc`== `0b1111`) encoding space, opc1 can take any value in the range 0 - 7.

`CRm`  
Takes a value in the range `c0`- `c15`, encoded the corresponding 4-bit binary value, `0b0000` - `0b1111`.

`opc2`  
Takes a value in the range 0 - 7, encoded as its 3-bit binary value.

`opc2` is optional in the `MCR` and `MRC` instruction syntax, and if no value is specified the encoding defaults to `0b000`.

`Rt`  
A general-purpose register to hold a 32-bit value to transfer to or from the System register. Takes a value in the range `R0` - `R14`, encoded as the corresponding 4-bit binary value, `0b0000` - `0b1110`.

This means an `MCR` or `MRC` access to a specific 32-bit System register uses:

- A unique combination of `coproc`, `CRn`, `opc1`, `CRm`, and `opc2`, to specify the required System register.

- A general-purpose register, `Rt`, for the transferred 32-bit value.

See also:

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-108-MCR?lang=en#isa_mcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-108-MCR?lang=en#isa_mcr">MCR</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-116-MRC?lang=en#isa_mrc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-116-MRC?lang=en#isa_mrc">MRC</a>.

A small number of AArch32 debug System registers are accessed using `LDC` or `STC` instructions. In these cases, the register to be accessed is identified in the instruction syntax by the use of `p14, c5` where:

`p14`  
Identifies that the access is to the (`coproc` == `0b1110`) encoding space.

`c5`  
Identifies the target debug System register.

See the instruction descriptions:

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-65-LDC--immediate-?lang=en#isa_ldc_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-65-LDC--immediate-?lang=en#isa_ldc_i">LDC (immediate)</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-66-LDC--literal-?lang=en#isa_ldc_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-66-LDC--literal-?lang=en#isa_ldc_l">LDC (literal)</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-217-STC?lang=en#isa_stc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-217-STC?lang=en#isa_stc">STC</a>.

The only uses of `LDC` and `STC` permitted in Armv8-A are:

- An `LDC` access to load data from memory to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-19-DBGDTRTXint--Debug-Data-Transfer-Register--Transmit?lang=en#reg_aarch32_dbgdtrtxint" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-19-DBGDTRTXint--Debug-Data-Transfer-Register--Transmit?lang=en#reg_aarch32_dbgdtrtxint">DBGDTRTXint</a>, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-65-LDC--immediate-?lang=en#isa_ldc_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-65-LDC--immediate-?lang=en#isa_ldc_i">LDC (immediate)</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-66-LDC--literal-?lang=en#isa_ldc_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-66-LDC--literal-?lang=en#isa_ldc_l">LDC (literal)</a>.

- An `STC` access to store data to memory from <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-17-DBGDTRRXint--Debug-Data-Transfer-Register--Receive?lang=en#reg_aarch32_dbgdtrrxint" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-17-DBGDTRRXint--Debug-Data-Transfer-Register--Receive?lang=en#reg_aarch32_dbgdtrrxint">DBGDTRRXint</a>, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-217-STC?lang=en#isa_stc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-217-STC?lang=en#isa_stc">STC</a>.

A small number of AArch32 System registers are accessed using `MRS`, `MSR`, `VMRS`, or `VMSR` instructions, see the appropriate register and instruction description for more information, see:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-289-MRS?lang=en#isa_mrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-289-MRS?lang=en#isa_mrs">MRS</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-121-MSR--immediate-?lang=en#isa_msr_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-121-MSR--immediate-?lang=en#isa_msr_i">MSR (immediate)</a>,

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-122-MSR--register-?lang=en#isa_msr_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-122-MSR--register-?lang=en#isa_msr_r">MSR (register)</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-144-VMRS?lang=en#isa_vmrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-144-VMRS?lang=en#isa_vmrs">VMRS</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-145-VMSR?lang=en#isa_vmsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-145-VMSR?lang=en#isa_vmsr">VMSR</a>.

> #### Note
>
> - For example:
>
>   - The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-8-APSR--Application-Program-Status-Register?lang=en#reg_aarch32_apsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-8-APSR--Application-Program-Status-Register?lang=en#reg_aarch32_apsr">APSR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-34-CPSR--Current-Program-Status-Register?lang=en#reg_aarch32_cpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-34-CPSR--Current-Program-Status-Register?lang=en#reg_aarch32_cpsr">CPSR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-128-SPSR--Saved-Program-Status-Register?lang=en#reg_aarch32_spsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-128-SPSR--Saved-Program-Status-Register?lang=en#reg_aarch32_spsr">SPSR</a> are accessed using `MRS` or `MSR` instructions.
>
>   - The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0">MVFR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1">MVFR1</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2">MVFR2</a> are accessed using `VMRS` or `VMSR` instructions.
>
> - In addition, the banked register forms of the `MRS` and `MSR` instructions can be used to access some System registers associated with PE modes other than the mode in which the PE is currently executing, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-119-MRS--Banked-register-?lang=en#isa_mrs_br" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-119-MRS--Banked-register-?lang=en#isa_mrs_br">MRS (Banked register)</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-120-MSR--Banked-register-?lang=en#isa_msr_br" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-120-MSR--Banked-register-?lang=en#isa_msr_br">MSR (Banked register)</a>.

###### G8.1.4.3 Accessing 64-bit System registers

Software accesses a 64-bit System register using the generic `MCRR` and `MRRC` System register access instructions, specifying the parameters {`coproc`, `CRm`, `opc1`}, where:

`coproc`  
Identifies the primary region of the System register encoding space. Takes one of the values:

`p14`  
Encoded as `0b1110`.

`p15`  
Encoded as `0b1111`.

`CRm`  
Takes a value in the range `c0`- `c15`, encoded the corresponding 4-bit binary value, `0b0000` - `0b1111`.

In the (`coproc`== `0b1110`) encoding space, the `opc1` value identifies the System register functional group, and `CRm` is the most significant identifier for the required register within that group.

In the (`coproc`== `0b1111`) encoding space, `CRm` is the most significant identifier for the required register.

`opc1`  
Takes a value in the range 0 - 15, encoded as its 3-bit binary value.

In the (`coproc`== `0b1110`) encoding space, the `opc1` value identifies the System register functional group, and can take the following values:

`0`  
Debug System registers.

`1`  
Trace System registers.

In the (`coproc`== `0b1111`) encoding space, opc1 can take any value in the range 0 - 15.

`Rt`  
A general-purpose register to hold bits\[31:0\] of the value to transfer to or from the System register. Takes a value in the range `R0` - `R14`, encoded as the corresponding 4-bit binary value, `0b0000` - `0b1110`.

`Rt2`  
A general-purpose register to hold bits\[63:32\] of the value to transfer to or from the System register. Takes a value in the range `R0` - `R14`, encoded as the corresponding 4-bit binary value, `0b0000` - `0b1110`.

This means an `MCRR` or `MRRC` access to a specific 64-bit System register uses:

- A unique combination of `coproc`, `CRm` and `opc1`, to specify the required 64-bit System register.

- Two general-purpose registers, each holding 32 bits of the value to transfer.

This means a PE can access a 64-bit System register using:

- An `MCRR` instruction to write to a System register, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-109-MCRR?lang=en#isa_mcrr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-109-MCRR?lang=en#isa_mcrr">MCRR</a>.

- An `MRRC` instruction to read a System register, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-117-MRRC?lang=en#isa_mrrc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-117-MRRC?lang=en#isa_mrrc">MRRC</a>.

When using an `MCRR` or `MRRC` instruction the System register access is 64-bit atomic.

Some 64-bit registers also have an `MCR` and `MRC` encoding. The `MCR` and `MRC` encodings for these registers access the least significant 32 bits of the register. For example, to access the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par">PAR</a>, software can:

- Use the following instructions to access all 64 bits of the register:

      MRRC p15, 0, <Rt>, <Rt2>, c7    ; Read 64-bit PAR into Rt (low word) and Rt2 (high word)

      MCRR p15, 0, <Rt>, <Rt2>, c7    ; Write Rt (low word) and Rt2 (high word) to 64-bit PAR

- Use the following instructions to access the least-significant 32 bits of the register:

      MRC p15, 0, <Rt>, c7, c4, 0    ; Read PAR[31:0] into Rt

      MCR p15, 0, <Rt>, c7, c4, 0    ; Write Rt to PAR[31:0]
