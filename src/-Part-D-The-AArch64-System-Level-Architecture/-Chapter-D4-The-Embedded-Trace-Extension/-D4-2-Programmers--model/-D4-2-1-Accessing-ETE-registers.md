##### ​D4.2.1
Accessing ETE registers

##### D4.2.1 Accessing ETE registers

<div class="documents-inline-definition-list">

I <sub>VYNRB</sub>  
<div id="vynrb">

The ETE architecture provides registers for programming the ETE trace unit and reading back the programmed settings. These registers can be accessed by using one or more of the following access mechanisms:

- An external debug interface, for use by an external debugger.

- System instructions, for use by self-hosted software running on the PE being traced.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NBPML</sub>  
<div id="nbpml">

When register accesses occur simultaneously from multiple access mechanisms, the trace unit behaves as if all accesses occur atomically in any order.

</div>

</div>

###### D4.2.1.1 External debug interface

<div class="documents-inline-definition-list">

I <sub>KPYGY</sub>  
<div id="kpygy">

The external debug interface defines an address-mapped peripheral that occupies 4KB of address space.

> #### Note
>
> The PE does not have to be in Debug state to program the ETE registers.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TBMWG</sub>  
<div id="tbmwg">

Unless otherwise stated in this section, information for supported access sizes for external debug interface is covered in <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-1-Supported-access-sizes-and-Endianness?lang=en#babbgiff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-1-Supported-access-sizes-and-Endianness?lang=en#babbgiff">Supported access sizes and Endianness</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VQWLY</sub>  
<div id="vqwly">

The trace unit supports the following access sizes:

- Word-aligned 32-bit accesses to access 32-bit registers or either half of a 64-bit register mapped to a doubleword-aligned pair of adjacent 32-bit locations.

- Doubleword-aligned 64-bit accesses to access 64-bit registers mapped to a doubleword-aligned pair of adjacent 32-bit locations. The order in which the two halves are accessed is not specified.

> #### Note
>
> This means that a system implementing the Debug registers using a 32-bit bus, such as AMBA APB in CoreSight systems, with a wider system interconnect must implement a bridge between the system and the debug bus that can split 64-bit accesses.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VNNPF</sub>  
<div id="vnnpf">

All registers are only single-copy atomic at word granularity.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KYDTQ</sub>  
<div id="kydtq">

The trace unit does not support the following accesses:

- Byte.

- Halfword.

- Unaligned word. These accesses are not single-copy atomic at word granularity.

- Unaligned doubleword. These accesses are not single-copy atomic at doubleword granularity.

- Doubleword accesses to a pair of 32-bit locations that are not a doubleword-aligned pair forming a 64-bit register.

- Quadword or higher.

- Exclusives.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CFRFW</sub>  
<div id="cfrfw">

For accesses from the external debug interface, the size of an access is determined by the interface. In an Arm Debug Interface compliant Memory Access Port, MEM-AP, this is specified by the MEM-AP CSW register. The CoreSight APB-AP supports only word accesses.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YFRMG</sub>  
<div id="yfrmg">

The behavior of the accesses that are unsupported by the trace unit is <span class="small">CONSTRAINED UNPREDICTABLE</span> and is one of the following:

- Accesses generate an External abort, and writes set the accessed register or registers to an <span class="small">UNKNOWN</span> value or values.

- Reads return <span class="small">UNKNOWN</span> data and writes are ignored.

- Reads return <span class="small">UNKNOWN</span> data and writes set the accessed register or registers to an <span class="small">UNKNOWN</span> value. This is the Arm preferred behavior.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YSHRS</sub>  
<div id="yshrs">

For accesses from the external debug interface which return an error response when <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-25-AllowExternalTraceAccess?lang=en#asl_func_allowexternaltraceaccess_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-25-AllowExternalTraceAccess?lang=en#asl_func_allowexternaltraceaccess_1"><code>AllowExternalTraceAccess</code></a>`()` returns FALSE, EDPRSR.STAD is only set to 1 when this is the highest priority cause of the error. The following causes are higher priority than <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-25-AllowExternalTraceAccess?lang=en#asl_func_allowexternaltraceaccess_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-25-AllowExternalTraceAccess?lang=en#asl_func_allowexternaltraceaccess_1"><code>AllowExternalTraceAccess</code></a>`()`:

- The trace unit Core power domain is powered down.

- The OS Lock is locked and the register is defined to return an error response due to the OS Lock being locked.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KQMKX</sub>  
<div id="kqmkx">

Accesses from the external debug interface to unimplemented or Reserved trace unit registers behave as follows:

- When the trace unit core power domain is off, the access returns an error.

- Otherwise:

  - For accesses in the range of offsets `0xF00` to `0xFFC`, the access behaves as RES0H.

  - For accesses in the range of offsets `0x000` to `0xEFC`:

    - When the OS Lock is locked, the response is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of an error response or behaving as <span class="small">RES0</span>H.

    - When the OS Lock is unlocked and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-25-AllowExternalTraceAccess?lang=en#asl_func_allowexternaltraceaccess_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-25-AllowExternalTraceAccess?lang=en#asl_func_allowexternaltraceaccess_1"><code>AllowExternalTraceAccess</code></a>`()` returns FALSE, the response is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of an error response or behaving as <span class="small">RES0</span>H.

    - Otherwise, the access behaves as RES0H.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WXKDP</sub>  
<div id="wxkdp">

Reads of write-only registers are Reserved.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SVSNR</sub>  
<div id="svsnr">

Writes to read-only registers are Reserved.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WTJFD</sub>  
<div id="wtjfd">

For accesses that return an error, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-4-Memory-mapped-accesses-to-the-external-debug-interface/-H8-4-1-Register-access-permissions-for-memory-mapped-accesses?lang=en#cihgdega" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-4-Memory-mapped-accesses-to-the-external-debug-interface/-H8-4-1-Register-access-permissions-for-memory-mapped-accesses?lang=en#cihgdega">Behavior of a not permitted memory-mapped access</a> for more details on how this error is handled.

</div>

</div>

###### D4.2.1.2 System instructions

<div class="documents-inline-definition-list">

R <sub>VGVTS</sub>  
<div id="vgvts">

Instructions with `CRn >= 0b1000` are not allocated for accessing trace unit registers.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SGPQB</sub>  
<div id="sgpqb">

While the PE is in EL0, all accesses are <span class="small">UNDEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WCXDT</sub>  
<div id="wcxdt">

For consistency with the Arm architecture, System instruction accesses to registers which are not implemented generate an Undefined Instruction exception. These accesses include:

- Writes to read-only registers.

- Reads from write-only registers.

- Accesses to registers which are not present due to the configuration of the trace unit.

</div>

</div>
