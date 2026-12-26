##### ​D24.2.233
VTTBR_EL2, Virtualization Translation Table Base
Register

##### D24.2.233 VTTBR_EL2, Virtualization Translation Table Base Register

The VTTBR_EL2 characteristics are:

Purpose  
Holds the base address of the translation table for the initial lookup for stage 2 of an address translation in the EL1&0 translation regime, and other information for this translation regime.

<!-- -->

Configuration  
AArch64 System register VTTBR_EL2 bits \[63:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr">VTTBR[63:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to VTTBR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

VTTBR_EL2 is a 128-bit register that can also be accessed as a 64-bit value. If it is accessed as a 64-bit register, accesses read and write bits \[63:0\] and do not modify bits \[127:64\].

<!-- -->

Attributes  
VTTBR_EL2 is a:

- 128-bit register when FEAT_D128 is implemented and VTCR_EL2.D128 == `'1'`.
- 64-bit register when FEAT_D128 is not implemented or VTCR_EL2.D128 == `'0'`.

###### Field descriptions

<span id="fieldset_aarch64_vttbr_el2_vmsav9_128">VMSAv9_128 variant used when FEAT_D128 is implemented and VTCR_EL2.D128 == `'1'`:</span>  
<div id="aarch64_vttbr_el2_vmsav9_128_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a44?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a44" />

</div>

<span id="field_aarch64_vttbr_el2_vmsav9_128_reserved">Bits \[127:88\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vttbr_el2_vmsav9_128_baddr">BADDR, bits \[87:80, 47:5\] (VMSAv9_128 variant)</span>  
The BADDR field is split as follows:

- BADDR\[50:43\] is bits\[87:80\].
- BADDR\[42:0\] is bits\[47:5\].

Translation table base address:

- Bits A\[55:x\] of the stage 2 translation table base address bits are in register bits\[87:80, 47:x\].
- Bits A\[(x-1):0\] of the stage 2 translation table base address are zero.

Address bit x is the minimum address bit required to align the translation table to the size of the table. x is calculated based on LOG2(StartTableSize), as described in VMSAv9-128. The smallest permitted value of x is 5.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_VTTBR_EL2_VMSAv9_128_Reserved">Bits \[79:64\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_vttbr_el2_vmsav9_128_vmid">VMID, bits \[63:48\]</span>  
<span id="field_aarch64_vttbr_el2_vmsav9_128_vmid_vmid">When FEAT_VMID16 is implemented and VTCR_EL2.VS == `'1'`:</span>  
The VMID for the translation table.

If the implementation has an 8-bit VMID, bits, the upper bits of this field are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_vttbr_el2_vmsav9_128_vmid_conditional">When FEAT_VMID16 is not implemented or VTCR_EL2.VS == `'0'`</span>  
<span id="field_aarch64_vttbr_el2_vmsav9_128_vmid_conditional_reserved">Bits \[63:56\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vttbr_el2_vmsav9_128_vmid_conditional_vmid">VMID, bits \[55:48\]</span>  
The VMID for the translation table.

The VMID is 8 bits when any of the following are true:

- EL2 is using AArch32.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.VS is 0.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16">FEAT_VMID16</a> is not implemented.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[4:3\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vttbr_el2_vmsav9_128_skl">SKL, bits \[2:1\]</span>  
Skip Level. Skip Level determines the number of levels to be skipped from the regular start level of the Non-Secure stage 2 translation table walk.

| **SKL** | **Meaning**                                 |
|---------|---------------------------------------------|
| `'00'`  | Skip 0 level from the regular start level.  |
| `'01'`  | Skip 1 level from the regular start level.  |
| `'10'`  | Skip 2 levels from the regular start level. |
| `'11'`  | Skip 3 levels from the regular start level. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_vttbr_el2_vmsav9_128_cnp">CnP, bit \[0\]</span>  
<span id="field_aarch64_vttbr_el2_vmsav9_128_cnp_cnp">When FEAT_TTCNP is implemented:</span>  
Common not Private. This bit indicates whether each entry that is pointed to by VTTBR_EL2 is a member of a common set that can be used by every PE in the Inner Shareable domain for which the value of VTTBR_EL2.CnP is 1.

| **CnP** | **Meaning**                                                                                                                                                                                                                                  |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | The translation table entries pointed to by VTTBR_EL2 are permitted to differ from the entries for VTTBR_EL2 for other PEs in the Inner Shareable domain. This is not affected by the value of the current VMID.                             |
| `'1'`   | The translation table entries pointed to by VTTBR_EL2 are the same as the translation table entries for every other PE in the Inner Shareable domain for which the value of VTTBR_EL2.CnP is 1 and the VMID is the same as the current VMID. |

This bit is permitted to be cached in a TLB.

> #### Note
>
> If the value of VTTBR_EL2.CnP bit is 1 on multiple PEs in the same Inner Shareable domain and those VTTBR_EL2s do not point to the same translation table entries when using the current VMID, then the results of translations using VTTBR_EL2 are <span class="small">CONSTRAINED UNPREDICTABLE</span>, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh">‘<span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors due to caching of control or data values’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vttbr_el2_vmsav9_128_cnp_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_vttbr_el2_vmsav8_64">VMSAv8_64 variant used when FEAT_D128 is not implemented or VTCR_EL2.D128 == `'0'`:</span>  
<div id="aarch64_vttbr_el2_vmsav8_64_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c7b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c7b" />

</div>

<span id="fieldset_aarch64_vttbr_el2_vmsav8_64_vmid">VMID, bits \[63:48\]</span>  
<span id="field_aarch64_vttbr_el2_vmsav8_64_vmid_vmid">When FEAT_VMID16 is implemented and VTCR_EL2.VS == `'1'`:</span>  
The VMID for the translation table.

If the implementation has an 8-bit VMID, bits, the upper bits of this field are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_vttbr_el2_vmsav8_64_vmid_conditional">When FEAT_VMID16 is not implemented or VTCR_EL2.VS == `'0'`</span>  
<span id="field_aarch64_vttbr_el2_vmsav8_64_vmid_conditional_reserved">Bits \[63:56\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vttbr_el2_vmsav8_64_vmid_conditional_vmid">VMID, bits \[55:48\]</span>  
The VMID for the translation table.

The VMID is 8 bits when any of the following are true:

- EL2 is using AArch32.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.VS is 0.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16">FEAT_VMID16</a> is not implemented.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vttbr_el2_vmsav8_64_baddr">BADDR, bits \[47:1\] (VMSAv8_64 variant)</span>  
Translation table base address, A\[47:x\] or A\[51:x\], bits\[47:1\].

The BADDR field represents a 52-bit address if any of the following apply:

- The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.PS represents an OA size of 52 bits.
- The Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 1.

When VTTBR_EL2.BADDR represents a 52-bit addresses, all of the following apply:

- Register bits\[47:x\] hold bits\[47:x\] of the stage 2 translation table base address, where x is determined by the size of the translation table at the start level.
- The smallest permitted value of x is 6.
- Register bits\[5:2\] hold bits\[51:48\] of the stage 2 translation table base address.
- Bits\[x:0\] of the translation table base address are zero.
- When x\>6 register bits\[(x-1):6\] are <span class="small">RES0</span>.
- Register bit\[1\] is <span class="small">RES0</span>.

Otherwise, all of the following apply:

- Register bits\[47:x\] hold bits\[47:x\] of the stage 2 translation table base address.
- Register bits\[(x-1):1\] are <span class="small">RES0</span>.
- If 52-bit PA is supported, then bits\[51:48\] of the stage 2 translation table base address are treated as `'0000'`.

> #### Note
>
> If BADDR represents a 52-bit address, and the translation table has fewer than eight entries, the table must be aligned to 64 bytes. Otherwise the translation table must be aligned to the size of the table.
>
> For the 64KB granule, if 52-bit PA is not supported, and the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.PS is `'110'` or `'111'`, one of the following <span class="small">IMPLEMENTATION DEFINED</span> behaviors occur:
>
> - BADDR uses the extended format to represent a 52-bit base address.
> - BADDR does not use the extended format.
>
> When the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange indicates that the implementation supports a 56 bit PA size, bits \[55:52\] of the stage 2 translation table base address are zero.

If any VTTBR_EL2\[47:0\] bit that is defined as <span class="small">RES0</span> has the value 1 when a translation table walk is performed using VTTBR_EL2, then the translation table base address might be misaligned, with effects that are <span class="small">CONSTRAINED UNPREDICTABLE</span>, and must be one of the following:

- Bits\[x-1:0\] of the translation table base address are treated as if all the bits are zero. The value read back from the corresponding register bits is either the value written to the register or zero.
- The result of the calculation of an address for a translation table walk using this register can be corrupted in those bits that are nonzero.

The AArch64 Virtual Memory System Architecture chapter describes how x is calculated based on the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.T0SZ, the stage of translation, and the translation granule size.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_vttbr_el2_vmsav8_64_cnp">CnP, bit \[0\]</span>  
<span id="field_aarch64_vttbr_el2_vmsav8_64_cnp_cnp">When FEAT_TTCNP is implemented:</span>  
Common not Private. This bit indicates whether each entry that is pointed to by VTTBR_EL2 is a member of a common set that can be used by every PE in the Inner Shareable domain for which the value of VTTBR_EL2.CnP is 1.

| **CnP** | **Meaning**                                                                                                                                                                                                                                  |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | The translation table entries pointed to by VTTBR_EL2 are permitted to differ from the entries for VTTBR_EL2 for other PEs in the Inner Shareable domain. This is not affected by the value of the current VMID.                             |
| `'1'`   | The translation table entries pointed to by VTTBR_EL2 are the same as the translation table entries for every other PE in the Inner Shareable domain for which the value of VTTBR_EL2.CnP is 1 and the VMID is the same as the current VMID. |

This bit is permitted to be cached in a TLB.

> #### Note
>
> If the value of VTTBR_EL2.CnP bit is 1 on multiple PEs in the same Inner Shareable domain and those VTTBR_EL2s do not point to the same translation table entries when using the current VMID, then the results of translations using VTTBR_EL2 are <span class="small">CONSTRAINED UNPREDICTABLE</span>, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh">‘<span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors due to caching of control or data values’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vttbr_el2_vmsav8_64_cnp_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing VTTBR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, VTTBR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x020);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadVTTBR_EL2()[63:0];
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadVTTBR_EL2()[63:0];
    end;

###### `MSR VTTBR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x020) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteVTTBR_EL2{64}(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteVTTBR_EL2{64}(X{64}(t));
    end;

###### `When FEAT_D128 is implemented MRRS <Xt>, <Xt+1>, VTTBR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().D128En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem128(0x020)[63:0];
            X{64}(t2) = NVMem128(0x020)[127:64];
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x14);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().D128En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        else
            X{128}(t, t2) = DirectReadVTTBR_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{128}(t, t2) = DirectReadVTTBR_EL2();
    end;

###### `When FEAT_D128 is implemented MSRR VTTBR_EL2, <Xt>, <Xt+1>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().D128En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem128(0x020)[63:0] = X{64}(t);
            NVMem128(0x020)[127:64] = X{64}(t2);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x14);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().D128En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        else
            DirectWriteVTTBR_EL2{128}(X{128}(t, t2));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteVTTBR_EL2{128}(X{128}(t, t2));
    end;
