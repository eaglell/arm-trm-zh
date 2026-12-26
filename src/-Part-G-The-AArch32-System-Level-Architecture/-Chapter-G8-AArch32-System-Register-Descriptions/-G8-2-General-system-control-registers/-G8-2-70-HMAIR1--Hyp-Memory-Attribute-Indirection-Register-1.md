##### ​G8.2.70
HMAIR1, Hyp Memory Attribute Indirection Register 1

##### G8.2.70 HMAIR1, Hyp Memory Attribute Indirection Register 1

The HMAIR1 characteristics are:

Purpose  
Along with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-69-HMAIR0--Hyp-Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_hmair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-69-HMAIR0--Hyp-Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_hmair0">HMAIR0</a>, provides the memory attribute encodings corresponding to the possible AttrIndx values in a Long-descriptor format translation table entry for stage 1 translations for memory accesses from Hyp mode.

AttrIndx\[2\] indicates the HMAIR register to be used:

- When AttrIndx\[2\] is 0, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-69-HMAIR0--Hyp-Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_hmair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-69-HMAIR0--Hyp-Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_hmair0">HMAIR0</a> is used.
- When AttrIndx\[2\] is 1, HMAIR1 is used.

<!-- -->

Configuration  
AArch32 System register HMAIR1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-129-MAIR-EL2--Memory-Attribute-Indirection-Register--EL2-?lang=en#reg_aarch64_mair_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-129-MAIR-EL2--Memory-Attribute-Indirection-Register--EL2-?lang=en#reg_aarch64_mair_el2">MAIR_EL2[63:32]</a>.

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HMAIR1 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
HMAIR1 is a 32-bit register.

###### Field descriptions

<span id="fieldset_aarch32_hmair1_fieldset_0">When TTBCR.EAE == `'1'`:</span>  
<div id="aarch32_hmair1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a8d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a8d" />

</div>

<span id="field_aarch32_hmair1_fieldset_0_attrn">Attr\<n\>, bits \[8(n-4)+7:8(n-4)\], for n = 7 to 4</span>  
The memory attribute encoding for an AttrIndx\[2:0\] entry in a Long descriptor format translation table entry, where:

- AttrIndx\[2:0\] gives the value of \<n\> in Attr\<n\>.
- AttrIndx\[2\] defines which MAIR to access. Attr7 to Attr4 are in MAIR1, and Attr3 to Attr0 are in MAIR0.

Bits \[7:4\] are encoded as follows:

| Attr\<n\>\[7:4\]      | Meaning                                                                        |
|-----------------------|--------------------------------------------------------------------------------|
| `'0000'`              | Device memory. See encoding of Attr\<n\>\[3:0\] for the type of Device memory. |
| ‘00RW’, RW not `'00'` | Normal memory, Outer Write-Through Transient.                                  |
| `'0100'`              | Normal memory, Outer Non-cacheable.                                            |
| ‘01RW’, RW not `'00'` | Normal memory, Outer Write-Back Transient.                                     |
| ‘10RW’                | Normal memory, Outer Write-Through Non-transient.                              |
| ‘11RW’                | Normal memory, Outer Write-Back Non-transient.                                 |

R = Outer Read-Allocate policy, W = Outer Write-Allocate policy.

The meaning of bits \[3:0\] depends on the value of bits \[7:4\]:

| Attr\<n\>\[3:0\]      | Meaning when Attr\<n\>\[7:4\] is `'0000'` | Meaning when Attr\<n\>\[7:4\] is not `'0000'`                |
|-----------------------|-------------------------------------------|--------------------------------------------------------------|
| `'0000'`              | Device-nGnRnE memory                      | <span class="small">UNPREDICTABLE</span>                     |
| ‘00RW’, RW not `'00'` | <span class="small">UNPREDICTABLE</span>  | Normal memory, Inner Write-Through Transient                 |
| `'0100'`              | Device-nGnRE memory                       | Normal memory, Inner Non-cacheable                           |
| ‘01RW’, RW not `'00'` | <span class="small">UNPREDICTABLE</span>  | Normal memory, Inner Write-Back Transient                    |
| `'1000'`              | Device-nGRE memory                        | Normal memory, Inner Write-Through Non-transient (RW=`'00'`) |
| ‘10RW’, RW not `'00'` | <span class="small">UNPREDICTABLE</span>  | Normal memory, Inner Write-Through Non-transient             |
| `'1100'`              | Device-GRE memory                         | Normal memory, Inner Write-Back Non-transient (RW=`'00'`)    |
| ‘11RW’, RW not `'00'` | <span class="small">UNPREDICTABLE</span>  | Normal memory, Inner Write-Back Non-transient                |

R = Inner Read-Allocate policy, W = Inner Write-Allocate policy.

The R and W bits in some Attr\<n\> fields have the following meanings:

| R or W | Meaning     |
|--------|-------------|
| `'0'`  | No Allocate |
| `'1'`  | Allocate    |

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, stage 1 Inner Write-Back Cacheable, Outer Write-Back Cacheable memory types have the XS attribute set to 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing HMAIR1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'1010'` | `'0010'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T10 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T10 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadHMAIR1();
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            R(t) = DirectReadHMAIR1();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'1010'` | `'0010'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T10 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T10 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteHMAIR1(R(t));
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            DirectWriteHMAIR1(R(t));
        end;
    end;
