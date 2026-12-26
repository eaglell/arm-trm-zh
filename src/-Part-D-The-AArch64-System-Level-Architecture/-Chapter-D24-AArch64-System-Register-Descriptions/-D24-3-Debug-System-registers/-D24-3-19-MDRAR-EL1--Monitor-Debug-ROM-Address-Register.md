##### ​D24.3.19
MDRAR_EL1, Monitor Debug ROM Address Register

##### D24.3.19 MDRAR_EL1, Monitor Debug ROM Address Register

The MDRAR_EL1 characteristics are:

Purpose  
Defines the base physical address of a 4KB-aligned memory-mapped debug component, usually a ROM table that locates and describes the memory-mapped debug components in the system. Use of this register is deprecated.

<!-- -->

Configuration  
AArch64 System register MDRAR_EL1 bits \[63:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-12-DBGDRAR--Debug-ROM-Address-Register?lang=en#reg_aarch32_dbgdrar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-12-DBGDRAR--Debug-ROM-Address-Register?lang=en#reg_aarch32_dbgdrar">DBGDRAR[63:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to MDRAR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
MDRAR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_mdrar_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a606?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a606" />

</div>

<span id="field_aarch64_mdrar_el1_fieldset_0_reserved">Bits \[63:56\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_mdrar_el1_fieldset_0_romaddr">ROMADDR, bits \[55:12\]</span>  
<span id="fieldset_aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_0">ROMADDR encoding when FEAT_D128 is implemented and MDRAR_EL1.Valid != `'00'`</span>  
<div id="aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a309?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a309" />

</div>

<span id="field_aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_0_romaddr">ROMADDR, bits \[43:0\]</span>  
Bits \[55:12\] of the ROM table physical address.

Bits \[11:0\] of the ROM table physical address are zero.

For implementations with fewer than 56 physical address bits, the corresponding upper bits of this field are <span class="small">RES0</span>

In an implementation that includes EL3, ROMADDR is an address in Non-secure PA space. It is <span class="small">IMPLEMENTATION DEFINED</span> whether the ROM table is also accessible in Secure PA space. If FEAT_RME is implemented, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the ROM table is also accessible in the Root or Realm PA spaces.

Arm strongly recommends that bits ROMADDR\[(PAsize-1):32\] are zero in any system where the implementation only supports execution in AArch32 state.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="fieldset_aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_1">ROMADDR encoding when FEAT_D128 is not implemented, FEAT_LPA is implemented, and MDRAR_EL1.Valid != `'00'`</span>  
<div id="aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b129?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b129" />

</div>

<span id="field_aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_1_reserved">Bits \[43:40\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_1_romaddr">ROMADDR, bits \[39:0\]</span>  
Bits \[51:12\] of the ROM table physical address.

Bits \[11:0\] of the ROM table physical address are zero.

For implementations with fewer than 52 physical address bits, the corresponding upper bits of this field are <span class="small">RES0</span>

In an implementation that includes EL3, ROMADDR is an address in Non-secure PA space. It is <span class="small">IMPLEMENTATION DEFINED</span> whether the ROM table is also accessible in Secure PA space. If FEAT_RME is implemented, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the ROM table is also accessible in the Root or Realm PA spaces.

Arm strongly recommends that bits ROMADDR\[(PAsize-1):32\] are zero in any system where the implementation only supports execution in AArch32 state.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="fieldset_aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_2">ROMADDR encoding when FEAT_D128 is not implemented, FEAT_LPA is not implemented, and MDRAR_EL1.Valid != `'00'`</span>  
<div id="aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c59?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c59" />

</div>

<span id="field_aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_2_reserved">Bits \[43:36\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_2_romaddr">ROMADDR, bits \[35:0\]</span>  
Bits \[39:12\] of the ROM table physical address.

Bits \[11:0\] of the ROM table physical address are zero.

For implementations with fewer than 48 physical address bits, the corresponding upper bits of this field are <span class="small">RES0</span>

In an implementation that includes EL3, ROMADDR is an address in Non-secure PA space. It is <span class="small">IMPLEMENTATION DEFINED</span> whether the ROM table is also accessible in Secure PA space. If FEAT_RME is implemented, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the ROM table is also accessible in Root or Realm PA spaces.

Arm strongly recommends that bits ROMADDR\[(PAsize-1):32\] are zero in any system where the implementation only supports execution in AArch32 state.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="fieldset_aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_3">ROMADDR encoding when MDRAR_EL1.Valid == `'00'`</span>  
<div id="aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_3_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a56c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a56c" />

</div>

<span id="field_aarch64_mdrar_el1_fieldset_0_romaddr_fieldset_3_reserved">Bits \[43:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

<!-- -->

<span id="field_AArch64_MDRAR_EL1_fieldset_0_Reserved">Bits \[11:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_mdrar_el1_fieldset_0_valid">Valid, bits \[1:0\]</span>  
This field indicates whether the ROM Table address is valid.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Valid** | **Meaning**                                                   |
|-----------|---------------------------------------------------------------|
| `'00'`    | ROM Table address is not valid. Software must ignore ROMADDR. |
| `'11'`    | ROM Table address is valid.                                   |

Other values are reserved.

Arm recommends implementations set this field to zero.

Access to this field is RO.

###### Accessing MDRAR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MDRAR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'000'` | `'0001'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && MDCR_EL2().[TDE,TDRA] != '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadMDRAR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadMDRAR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMDRAR_EL1();
    end;
