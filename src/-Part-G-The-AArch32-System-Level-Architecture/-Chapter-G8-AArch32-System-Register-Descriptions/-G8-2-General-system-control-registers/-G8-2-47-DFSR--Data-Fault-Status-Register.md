##### ​G8.2.47
DFSR, Data Fault Status Register

##### G8.2.47 DFSR, Data Fault Status Register

The DFSR characteristics are:

Purpose  
Holds status information about the last data fault.

<!-- -->

Configuration  
This register is banked between DFSR and DFSR_S and DFSR_NS.

AArch32 System register DFSR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-44-ESR-EL1--Exception-Syndrome-Register--EL1-?lang=en#reg_aarch64_esr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-44-ESR-EL1--Exception-Syndrome-Register--EL1-?lang=en#reg_aarch64_esr_el1">ESR_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DFSR are <span class="small">UNDEFINED</span>.

The current translation table format determines which format of the register is used.

<!-- -->

Attributes  
DFSR is a 32-bit register.

This register has the following instances:

- DFSR, when EL3 is not implemented or FEAT_AA64 is implemented.
- DFSR_S, when FEAT_AA32EL3 is implemented.
- DFSR_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<span id="fieldset_aarch32_dfsr_fieldset_0">When TTBCR.EAE == `'0'`:</span>  
<div id="aarch32_dfsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89838?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89838" />

</div>

<span id="field_aarch32_dfsr_fieldset_0_reserved">Bits \[31:17\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dfsr_fieldset_0_fnv">FnV, bit \[16\]</span>  
FAR not Valid, for a synchronous External abort other than a synchronous External abort on a translation table walk.

| **FnV** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar">DFAR</a> is valid.                                                            |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar">DFAR</a> is not valid, and holds an <span class="small">UNKNOWN</span> value. |

This field is valid only for a synchronous External abort other than a synchronous External abort on a translation table walk. It is <span class="small">RES0</span> for all other Data Abort exceptions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch32_dfsr_fieldset_0_aet">AET, bits \[15:14\]</span>  
<span id="field_aarch32_dfsr_fieldset_0_aet_aet">When FEAT_RAS is implemented:</span>  
Asynchronous Error Type. When DFSC is `'010001'`, describes the PE error state after taking the SError exception. Possible values are:

| **AET** | **Meaning**                |
|---------|----------------------------|
| `'00'`  | Uncontainable (UC).        |
| `'01'`  | Unrecoverable state (UEU). |
| `'10'`  | Restartable state (UEO).   |
| `'11'`  | Recoverable state (UER).   |

This field is valid only if the DFSC code is `'010001'`. It is <span class="small">RES0</span> for all other aborts.

In the event of multiple errors taken as a single SError exception, the overall PE error state is reported.

> #### Note
>
> Software can use this information to determine what recovery might be possible. The recovery software must also examine any implemented fault records to determine the location and extent of the error.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dfsr_fieldset_0_aet_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dfsr_fieldset_0_cm">CM, bit \[13\]</span>  
Cache maintenance fault. For synchronous faults, this bit indicates whether a cache maintenance instruction generated the fault.

| **CM** | **Meaning**                                                                                 |
|--------|---------------------------------------------------------------------------------------------|
| `'0'`  | Abort not caused by execution of a cache maintenance instruction.                           |
| `'1'`  | Abort caused by execution of a cache maintenance instruction, or on an address translation. |

On a synchronous Data Abort exception on a translation table walk, this bit is <span class="small">UNKNOWN</span>.

On an asynchronous fault, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dfsr_fieldset_0_ext">ExT, bit \[12\]</span>  
External abort type.

In an implementation that does not provide any classification of External aborts, this bit is <span class="small">RES0</span>.

For aborts other than External aborts this bit always returns 0.

This bit can be used to provide an <span class="small">IMPLEMENTATION DEFINED</span> classification of External aborts.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dfsr_fieldset_0_wnr">WnR, bit \[11\]</span>  
Write not Read bit. Indicates whether the abort was caused by a write or a read instruction.

| **WnR** | **Meaning**                          |
|---------|--------------------------------------|
| `'0'`   | Abort caused by a read instruction.  |
| `'1'`   | Abort caused by a write instruction. |

For faults on the cache maintenance and address translation System instructions in the (coproc==`'1111'`) encoding space this bit always returns a value of 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dfsr_fieldset_0_fs">FS, bits \[10, 3:0\]</span>  
The FS field is split as follows:

- FS\[4\] is bit\[10\].
- FS\[3:0\] is bits\[3:0\].

Fault status bits. Possible values of FS\[4:0\] are:

| **FS**    | **Meaning**                                                                                   | **Applies when**                 |
|-----------|-----------------------------------------------------------------------------------------------|----------------------------------|
| `'00001'` | Alignment fault.                                                                              |                                  |
| `'00010'` | Debug exception.                                                                              |                                  |
| `'00011'` | Access flag fault, level 1.                                                                   |                                  |
| `'00100'` | Fault on instruction cache maintenance.                                                       |                                  |
| `'00101'` | Translation fault, level 1.                                                                   |                                  |
| `'00110'` | Access flag fault, level 2.                                                                   |                                  |
| `'00111'` | Translation fault, level 2.                                                                   |                                  |
| `'01000'` | Synchronous External abort, not on translation table walk.                                    |                                  |
| `'01001'` | Domain fault, level 1.                                                                        |                                  |
| `'01011'` | Domain fault, level 2.                                                                        |                                  |
| `'01100'` | Synchronous External abort, on translation table walk, level 1.                               |                                  |
| `'01101'` | Permission fault, level 1.                                                                    |                                  |
| `'01110'` | Synchronous External abort, on translation table walk, level 2.                               |                                  |
| `'01111'` | Permission fault, level 2.                                                                    |                                  |
| `'10000'` | TLB conflict abort.                                                                           |                                  |
| `'10100'` | <span class="small">IMPLEMENTATION DEFINED</span> fault (Lockdown fault).                     |                                  |
| `'10101'` | <span class="small">IMPLEMENTATION DEFINED</span> fault (Unsupported Exclusive access fault). |                                  |
| `'10110'` | SError exception.                                                                             |                                  |
| `'11000'` | SError exception, from a parity or ECC error on memory access.                                | When FEAT_RAS is not implemented |
| `'11001'` | Synchronous parity or ECC error on memory access, not on translation table walk.              | When FEAT_RAS is not implemented |
| `'11100'` | Synchronous parity or ECC error on translation table walk, level 1.                           | When FEAT_RAS is not implemented |
| `'11110'` | Synchronous parity or ECC error on translation table walk, level 2.                           | When FEAT_RAS is not implemented |

All other values are reserved.

For more information about the lookup level associated with a fault, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#caccbbhh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#caccbbhh">‘The level associated with MMU faults on a Short-descriptor translation table lookup’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dfsr_fieldset_0_lpae">LPAE, bit \[9\]</span>  
On taking a Data Abort exception, this bit is set as follows:

| **LPAE** | **Meaning**                                           |
|----------|-------------------------------------------------------|
| `'0'`    | Using the Short-descriptor translation table formats. |
| `'1'`    | Using the Long-descriptor translation table formats.  |

Hardware does not interpret this bit to determine the behavior of the memory system, and therefore software can set this bit to 0 or 1 without affecting operation.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_DFSR_fieldset_0_Reserved">Bit \[8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dfsr_fieldset_0_domain">Domain, bits \[7:4\]</span>  
The domain of the fault address.

Arm deprecates any use of this field, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#beibbddd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#beibbddd">‘The Domain field in the DFSR’</a>.

This field is <span class="small">UNKNOWN</span> for certain faults where the DFSR is updated and reported using the Short-descriptor FSR encodings, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-4-Summary-of-register-updates-on-faults-taken-to-PL1-modes?lang=en#tbl_beigfefj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-4-Summary-of-register-updates-on-faults-taken-to-PL1-modes?lang=en#tbl_beigfefj">‘Validity of Domain field on faults that update the DFSR when using the Short-descriptor encodings’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch32_dfsr_fieldset_1">When TTBCR.EAE == `'1'`:</span>  
<div id="aarch32_dfsr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a64d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a64d" />

</div>

<span id="field_aarch32_dfsr_fieldset_1_reserved">Bits \[31:17\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dfsr_fieldset_1_fnv">FnV, bit \[16\]</span>  
FAR not Valid, for a synchronous External abort other than a synchronous External abort on a translation table walk.

| **FnV** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar">DFAR</a> is valid.                                                            |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar">DFAR</a> is not valid, and holds an <span class="small">UNKNOWN</span> value. |

This field is valid only for a synchronous External abort other than a synchronous External abort on a translation table walk. It is <span class="small">RES0</span> for all other Data Abort exceptions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch32_dfsr_fieldset_1_aet">AET, bits \[15:14\]</span>  
<span id="field_aarch32_dfsr_fieldset_1_aet_aet">When FEAT_RAS is implemented:</span>  
Asynchronous Error Type. When DFSC is `'010001'`, describes the PE error state after taking the SError exception. Possible values are:

| **AET** | **Meaning**                |
|---------|----------------------------|
| `'00'`  | Uncontainable (UC).        |
| `'01'`  | Unrecoverable state (UEU). |
| `'10'`  | Restartable state (UEO).   |
| `'11'`  | Recoverable state (UER).   |

This field is valid only if the DFSC code is `'010001'`. It is <span class="small">RES0</span> for all other aborts.

In the event of multiple errors taken as a single SError exception, the overall PE error state is reported.

> #### Note
>
> Software can use this information to determine what recovery might be possible. The recovery software must also examine any implemented fault records to determine the location and extent of the error.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dfsr_fieldset_1_aet_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dfsr_fieldset_1_cm">CM, bit \[13\]</span>  
Cache maintenance fault. For synchronous faults, this bit indicates whether a cache maintenance instruction generated the fault.

| **CM** | **Meaning**                                                       |
|--------|-------------------------------------------------------------------|
| `'0'`  | Abort not caused by execution of a cache maintenance instruction. |
| `'1'`  | Abort caused by execution of a cache maintenance instruction.     |

On a synchronous Data Abort exception on a translation table walk, this bit is <span class="small">UNKNOWN</span>.

On an asynchronous fault, this bit is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dfsr_fieldset_1_ext">ExT, bit \[12\]</span>  
External abort type.

In an implementation that does not provide any classification of External aborts, this bit is <span class="small">RES0</span>.

For aborts other than External aborts this bit always returns 0.

This bit can be used to provide an <span class="small">IMPLEMENTATION DEFINED</span> classification of External aborts.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dfsr_fieldset_1_wnr">WnR, bit \[11\]</span>  
Write not Read bit. Indicates whether the abort was caused by a write or a read instruction.

| **WnR** | **Meaning**                          |
|---------|--------------------------------------|
| `'0'`   | Abort caused by a read instruction.  |
| `'1'`   | Abort caused by a write instruction. |

For faults on the cache maintenance and address translation System instructions in the (coproc==`'1111'`) encoding space this bit always returns a value of 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_DFSR_fieldset_1_Reserved">Bit \[10\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dfsr_fieldset_1_lpae">LPAE, bit \[9\]</span>  
On taking a Data Abort exception, this bit is set as follows:

| **LPAE** | **Meaning**                                           |
|----------|-------------------------------------------------------|
| `'0'`    | Using the Short-descriptor translation table formats. |
| `'1'`    | Using the Long-descriptor translation table formats.  |

Hardware does not interpret this bit to determine the behavior of the memory system, and therefore software can set this bit to 0 or 1 without affecting operation.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[8:6\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dfsr_fieldset_1_status">STATUS, bits \[5:0\]</span>  
Fault status bits. Possible values of this field are:

| **STATUS** | **Meaning**                                                                             | **Applies when**                 |
|------------|-----------------------------------------------------------------------------------------|----------------------------------|
| `'000000'` | Address size fault in translation table base register.                                  |                                  |
| `'000001'` | Address size fault, level 1.                                                            |                                  |
| `'000010'` | Address size fault, level 2.                                                            |                                  |
| `'000011'` | Address size fault, level 3.                                                            |                                  |
| `'000101'` | Translation fault, level 1.                                                             |                                  |
| `'000110'` | Translation fault, level 2.                                                             |                                  |
| `'000111'` | Translation fault, level 3.                                                             |                                  |
| `'001001'` | Access flag fault, level 1.                                                             |                                  |
| `'001010'` | Access flag fault, level 2.                                                             |                                  |
| `'001011'` | Access flag fault, level 3.                                                             |                                  |
| `'001101'` | Permission fault, level 1.                                                              |                                  |
| `'001110'` | Permission fault, level 2.                                                              |                                  |
| `'001111'` | Permission fault, level 3.                                                              |                                  |
| `'010000'` | Synchronous External abort, not on translation table walk.                              |                                  |
| `'010001'` | Asynchronous SError exception.                                                          |                                  |
| `'010101'` | Synchronous External abort on translation table walk, level 1.                          |                                  |
| `'010110'` | Synchronous External abort on translation table walk, level 2.                          |                                  |
| `'010111'` | Synchronous External abort on translation table walk, level 3.                          |                                  |
| `'011000'` | Synchronous parity or ECC error on memory access, not on translation table walk.        | When FEAT_RAS is not implemented |
| `'011001'` | Asynchronous SError exception, from a parity or ECC error on memory access.             | When FEAT_RAS is not implemented |
| `'011101'` | Synchronous parity or ECC error on memory access on translation table walk, level 1.    | When FEAT_RAS is not implemented |
| `'011110'` | Synchronous parity or ECC error on memory access on translation table walk, level 2.    | When FEAT_RAS is not implemented |
| `'011111'` | Synchronous parity or ECC error on memory access on translation table walk, level 3.    | When FEAT_RAS is not implemented |
| `'100001'` | Alignment fault.                                                                        |                                  |
| `'100010'` | Debug exception.                                                                        |                                  |
| `'110000'` | TLB conflict abort.                                                                     |                                  |
| `'110100'` | <span class="small">IMPLEMENTATION DEFINED</span> fault (Lockdown).                     |                                  |
| `'110101'` | <span class="small">IMPLEMENTATION DEFINED</span> fault (Unsupported Exclusive access). |                                  |

All other values are reserved.

For more information about the lookup level associated with a fault, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#beiegeff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#beiegeff">‘The level associated with MMU faults on a Long-descriptor translation table lookup’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DFSR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0101'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T5 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T5 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TRVM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TRVM == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadDFSR_NS();
        else
            R(t) = DirectReadDFSR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadDFSR_NS();
        else
            R(t) = DirectReadDFSR();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            R(t) = DirectReadDFSR_S();
        else
            R(t) = DirectReadDFSR_NS();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0101'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T5 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T5 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TVM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TVM == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteDFSR_NS(R(t));
        else
            DirectWriteDFSR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            DirectWriteDFSR_NS(R(t));
        else
            DirectWriteDFSR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            DirectWriteDFSR_S(R(t));
        else
            DirectWriteDFSR_NS(R(t));
        end;
    end;
