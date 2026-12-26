##### ​D24.9.2
ERRIDR_EL1, Error Record ID Register

##### D24.9.2 ERRIDR_EL1, Error Record ID Register

The ERRIDR_EL1 characteristics are:

Purpose  
Defines the highest numbered index of the error records that can be accessed through the Error Record System registers.

<!-- -->

Configuration  
AArch64 System register ERRIDR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-2-ERRIDR--Error-Record-ID-Register?lang=en#reg_aarch32_erridr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-2-ERRIDR--Error-Record-ID-Register?lang=en#reg_aarch32_erridr">ERRIDR[31:0]</a>.

This register is present only when FEAT_RAS is implemented. Otherwise, direct accesses to ERRIDR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ERRIDR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_erridr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9f6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9f6" />

</div>

<span id="field_aarch64_erridr_el1_fieldset_0_reserved">Bits \[63:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_erridr_el1_fieldset_0_num">NUM, bits \[15:0\]</span>  
Highest numbered index of the records that can be accessed through the Error Record System registers plus one. Zero indicates no records can be accessed through the Error Record System registers.

Each implemented record is owned by a node. A node might own multiple records.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing ERRIDR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ERRIDR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0101'` | `'0011'` | `'000'` |

    if !IsFeatureImplemented(FEAT_RAS) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TERR == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_TERR() == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().ERRIDR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveSCR_EL3_TERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadERRIDR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if EffectiveSCR_EL3_TERR() == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadERRIDR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadERRIDR_EL1();
    end;
