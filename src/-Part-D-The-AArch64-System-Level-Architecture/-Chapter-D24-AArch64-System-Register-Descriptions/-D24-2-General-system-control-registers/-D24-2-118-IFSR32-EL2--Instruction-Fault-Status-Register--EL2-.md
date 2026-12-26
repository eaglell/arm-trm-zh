##### ​D24.2.118
IFSR32_EL2, Instruction Fault Status Register (EL2)

##### D24.2.118 IFSR32_EL2, Instruction Fault Status Register (EL2)

The IFSR32_EL2 characteristics are:

Purpose  
Allows access to the AArch32 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-103-IFSR--Instruction-Fault-Status-Register?lang=en#reg_aarch32_ifsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-103-IFSR--Instruction-Fault-Status-Register?lang=en#reg_aarch32_ifsr">IFSR</a> register from AArch64 state only. Its value has no effect on execution in AArch64 state.

<!-- -->

Configuration  
AArch64 System register IFSR32_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-103-IFSR--Instruction-Fault-Status-Register?lang=en#reg_aarch32_ifsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-103-IFSR--Instruction-Fault-Status-Register?lang=en#reg_aarch32_ifsr">IFSR[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to IFSR32_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented but EL3 is implemented, and EL1 is capable of using AArch32, then this register is not <span class="small">RES0</span>.

<!-- -->

Attributes  
IFSR32_EL2 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_ifsr32_el2_fieldset_0">When TTBCR.EAE == `'0'`:</span>  
<div id="aarch64_ifsr32_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89acf?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89acf" />

</div>

<span id="field_aarch64_ifsr32_el2_fieldset_0_reserved">Bits \[63:17\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ifsr32_el2_fieldset_0_fnv">FnV, bit \[16\]</span>  
FAR not Valid, for a synchronous External abort other than a synchronous External abort on a translation table walk.

| **FnV** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar">IFAR</a> is valid.                                                            |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar">IFAR</a> is not valid, and holds an <span class="small">UNKNOWN</span> value. |

This field is valid only for a synchronous External abort other than a synchronous External abort on a translation table walk. It is <span class="small">RES0</span> for all other Prefetch Abort exceptions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_IFSR32_EL2_fieldset_0_Reserved">Bits \[15:13\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ifsr32_el2_fieldset_0_ext">ExT, bit \[12\]</span>  
External abort type. This bit can be used to provide an <span class="small">IMPLEMENTATION DEFINED</span> classification of External aborts.

In an implementation that does not provide any classification of External aborts, this bit is <span class="small">RES0</span>.

For aborts other than External aborts this bit always returns 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[11\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ifsr32_el2_fieldset_0_fs">FS, bits \[10, 3:0\]</span>  
The FS field is split as follows:

- FS\[4\] is bit\[10\].
- FS\[3:0\] is bits\[3:0\].

Fault Status bits. Bits \[10\] and \[3:0\] are interpreted together.

| **FS**    | **Meaning**                                                                      | **Applies when**                 |
|-----------|----------------------------------------------------------------------------------|----------------------------------|
| `'00001'` | PC alignment fault.                                                              |                                  |
| `'00010'` | Debug exception.                                                                 |                                  |
| `'00011'` | Access flag fault, level 1.                                                      |                                  |
| `'00101'` | Translation fault, level 1.                                                      |                                  |
| `'00110'` | Access flag fault, level 2.                                                      |                                  |
| `'00111'` | Translation fault, level 2.                                                      |                                  |
| `'01000'` | Synchronous External abort, not on translation table walk.                       |                                  |
| `'01001'` | Domain fault, level 1.                                                           |                                  |
| `'01011'` | Domain fault, level 2.                                                           |                                  |
| `'01100'` | Synchronous External abort, on translation table walk, level 1.                  |                                  |
| `'01101'` | Permission fault, level 1.                                                       |                                  |
| `'01110'` | Synchronous External abort, on translation table walk, level 2.                  |                                  |
| `'01111'` | Permission fault, level 2.                                                       |                                  |
| `'10000'` | TLB conflict abort.                                                              |                                  |
| `'10100'` | <span class="small">IMPLEMENTATION DEFINED</span> fault (Lockdown fault).        |                                  |
| `'11001'` | Synchronous parity or ECC error on memory access, not on translation table walk. | When FEAT_RAS is not implemented |
| `'11100'` | Synchronous parity or ECC error on translation table walk, level 1.              | When FEAT_RAS is not implemented |
| `'11110'` | Synchronous parity or ECC error on translation table walk, level 2.              | When FEAT_RAS is not implemented |

All other values are reserved.

For more information about the lookup level associated with a fault, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#caccbbhh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#caccbbhh">‘The level associated with MMU faults on a Short-descriptor translation table lookup’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_ifsr32_el2_fieldset_0_lpae">LPAE, bit \[9\]</span>  
On taking a Data Abort exception, this bit is set as follows:

| **LPAE** | **Meaning**                                           |
|----------|-------------------------------------------------------|
| `'0'`    | Using the Short-descriptor translation table formats. |
| `'1'`    | Using the Long-descriptor translation table formats.  |

Hardware does not interpret this bit to determine the behavior of the memory system, and therefore software can set this bit to 0 or 1 without affecting operation.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[8:4\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_ifsr32_el2_fieldset_1">When TTBCR.EAE == `'1'`:</span>  
<div id="aarch64_ifsr32_el2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af0c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af0c" />

</div>

<span id="field_aarch64_ifsr32_el2_fieldset_1_reserved">Bits \[63:17\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ifsr32_el2_fieldset_1_fnv">FnV, bit \[16\]</span>  
FAR not Valid, for a synchronous External abort other than a synchronous External abort on a translation table walk.

| **FnV** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar">IFAR</a> is valid.                                                            |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar">IFAR</a> is not valid, and holds an <span class="small">UNKNOWN</span> value. |

This field is valid only for a synchronous External abort other than a synchronous External abort on a translation table walk. It is <span class="small">RES0</span> for all other Prefetch Abort exceptions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_IFSR32_EL2_fieldset_1_Reserved">Bits \[15:13\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ifsr32_el2_fieldset_1_ext">ExT, bit \[12\]</span>  
External abort type. This bit can be used to provide an <span class="small">IMPLEMENTATION DEFINED</span> classification of External aborts.

In an implementation that does not provide any classification of External aborts, this bit is <span class="small">RES0</span>.

For aborts other than External aborts this bit always returns 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[11:10\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_ifsr32_el2_fieldset_1_lpae">LPAE, bit \[9\]</span>  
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

<span id="field_aarch64_ifsr32_el2_fieldset_1_status">STATUS, bits \[5:0\]</span>  
Fault status bits. Possible values of this field are:

| **STATUS** | **Meaning**                                                                          | **Applies when**                 |
|------------|--------------------------------------------------------------------------------------|----------------------------------|
| `'000000'` | Address size fault in translation table base register.                               |                                  |
| `'000001'` | Address size fault, level 1.                                                         |                                  |
| `'000010'` | Address size fault, level 2.                                                         |                                  |
| `'000011'` | Address size fault, level 3.                                                         |                                  |
| `'000101'` | Translation fault, level 1.                                                          |                                  |
| `'000110'` | Translation fault, level 2.                                                          |                                  |
| `'000111'` | Translation fault, level 3.                                                          |                                  |
| `'001001'` | Access flag fault, level 1.                                                          |                                  |
| `'001010'` | Access flag fault, level 2.                                                          |                                  |
| `'001011'` | Access flag fault, level 3.                                                          |                                  |
| `'001101'` | Permission fault, level 1.                                                           |                                  |
| `'001110'` | Permission fault, level 2.                                                           |                                  |
| `'001111'` | Permission fault, level 3.                                                           |                                  |
| `'010000'` | Synchronous External abort, not on translation table walk.                           |                                  |
| `'010101'` | Synchronous External abort on translation table walk, level 1.                       |                                  |
| `'010110'` | Synchronous External abort on translation table walk, level 2.                       |                                  |
| `'010111'` | Synchronous External abort on translation table walk, level 3.                       |                                  |
| `'011000'` | Synchronous parity or ECC error on memory access, not on translation table walk.     | When FEAT_RAS is not implemented |
| `'011101'` | Synchronous parity or ECC error on memory access on translation table walk, level 1. | When FEAT_RAS is not implemented |
| `'011110'` | Synchronous parity or ECC error on memory access on translation table walk, level 2. | When FEAT_RAS is not implemented |
| `'011111'` | Synchronous parity or ECC error on memory access on translation table walk, level 3. | When FEAT_RAS is not implemented |
| `'100001'` | PC alignment fault.                                                                  |                                  |
| `'100010'` | Debug exception.                                                                     |                                  |
| `'110000'` | TLB conflict abort.                                                                  |                                  |

All other values are reserved.

When FEAT_RAS is implemented, `'011000'`, `'011101'`, `'011110'`, and `'011111'` are reserved.

For more information about the lookup level associated with a fault, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#beiegeff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#beiegeff">‘The level associated with MMU faults on a Long-descriptor translation table lookup’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing IFSR32_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, IFSR32_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0101'` | `'0000'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadIFSR32_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadIFSR32_EL2();
    end;

###### `MSR IFSR32_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0101'` | `'0000'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteIFSR32_EL2(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteIFSR32_EL2(X{64}(t));
    end;
