##### ​G8.2.122
PRRR, Primary Region Remap Register

##### G8.2.122 PRRR, Primary Region Remap Register

The PRRR characteristics are:

Purpose  
Controls the top-level mapping of the TEX\[0\], C, and B memory region attributes.

<!-- -->

Configuration  
This register is banked between PRRR and PRRR_S and PRRR_NS.

AArch32 System register PRRR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-128-MAIR-EL1--Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_mair_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-128-MAIR-EL1--Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_mair_el1">MAIR_EL1[31:0]</a> when (EL3 is not implemented or EL3 is using AArch64) and TTBCR.EAE == `'0'`.

AArch32 System register PRRR bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0">MAIR0[31:0]</a> when EL3 is not implemented or EL3 is using AArch64.

AArch32 System register PRRR bits \[31:0\] (PRRR_S) are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0">MAIR0[31:0]</a> (MAIR0_S) when EL3 is using AArch32.

AArch32 System register PRRR bits \[31:0\] (PRRR_NS) are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0">MAIR0[31:0]</a> (MAIR0_NS) when EL3 is using AArch32.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to PRRR are <span class="small">UNDEFINED</span>.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0">MAIR0</a> and PRRR are the same register, with a different view depending on the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.EAE:

- When it is set to 0, the register is as described in PRRR.
- When it is set to 1, the register is as described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0">MAIR0</a>.

<!-- -->

Attributes  
PRRR is a 32-bit register.

This register has the following instances:

- PRRR, when EL3 is not implemented or FEAT_AA64 is implemented.
- PRRR_S, when FEAT_AA32EL3 is implemented.
- PRRR_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<span id="fieldset_aarch32_prrr_fieldset_0">When TTBCR.EAE == `'0'`:</span>  
<div id="aarch32_prrr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2a7?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2a7" />

</div>

<span id="field_aarch32_prrr_fieldset_0_nosn">NOS\<n\>, bit \[n+24\], for n = 7 to 0</span>  
Not Outer Shareable. NOS\<n\> is the Outer Shareable property for memory attributes n, if the region is mapped as Normal memory that is not Inner Non-cacheable, Outer Non-cacheable, and the appropriate PRRR.{NS0, NS1} field identifies the region as shareable. n is the value of the concatenation of the {TEX\[0\], C, B} bits from the Translation table descriptor. The possible values of each NOS\<n\> field other than NOS6 are:

| **NOS\<n\>** | **Meaning**                       |
|--------------|-----------------------------------|
| `'0'`        | Memory region is Outer Shareable. |
| `'1'`        | Memory region is Inner Shareable. |

The value of this bit is ignored if the region is:

- Device memory
- Normal memory that is at least one of:
  - Inner Non-cacheable, Outer Non-cacheable.
  - Identified by the appropriate PRRR.{NS0, NS1} field as Non-shareable.

The meaning of the NOS6 field is <span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_prrr_fieldset_0_reserved">Bits \[23:20\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_prrr_fieldset_0_ns1">NS1, bit \[19\]</span>  
Mapping of S = 1 attribute for Normal memory regions. This field is used in determining the Shareability of a memory region that is mapped to Normal memory and both:

- Is not Inner Non-cacheable, Outer Non-cacheable.
- Has the S bit in the Translation table descriptor set to 1.

| **NS1** | **Meaning**                                                                                                                                |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Region is Non-shareable.                                                                                                                   |
| `'1'`   | Region is shareable. The value of the appropriate PRRR.NOS\<n\> field determines whether the region is Inner Shareable or Outer Shareable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_prrr_fieldset_0_ns0">NS0, bit \[18\]</span>  
Mapping of S = 0 attribute for Normal memory regions. This field is used in determining the Shareability of a memory region that is mapped to Normal memory and both:

- Is not Inner Non-cacheable, Outer Non-cacheable.
- Has the S bit in the Translation table descriptor set to 0.

| **NS0** | **Meaning**                                                                                                                                |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Region is Non-shareable.                                                                                                                   |
| `'1'`   | Region is shareable. The value of the appropriate PRRR.NOS\<n\> field determines whether the region is Inner Shareable or Outer Shareable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_prrr_fieldset_0_ds1">DS1, bit \[17\]</span>  
Mapping of S = 1 attribute for Device memory. From Armv8.0, all types of Device memory are Outer Shareable, and therefore this bit is <span class="small"><span class="small">RES1</span></span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_prrr_fieldset_0_ds0">DS0, bit \[16\]</span>  
Mapping of S = 0 attribute for Device memory. From Armv8.0, all types of Device memory are Outer Shareable, and therefore this bit is <span class="small"><span class="small">RES1</span></span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_prrr_fieldset_0_trn">TR\<n\>, bits \[2n+1:2n\], for n = 7 to 0</span>  
TR\<n\> is the primary TEX mapping for memory attributes n, and defines the mapped memory type for a region with attributes n. n is the value of the concatenation of the {TEX\[0\], C, B} bits from the Translation table descriptor. The possible values for each field other than TR6 are:

| **TR\<n\>** | **Meaning**          |
|-------------|----------------------|
| `'00'`      | Device-nGnRnE memory |
| `'01'`      | Device-nGnRE memory  |
| `'10'`      | Normal memory        |

The value `'11'` is reserved. The effect of programming a field to `'11'` is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

The meaning of the TR6 field is <span class="small">IMPLEMENTATION DEFINED</span>.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, stage 1 Inner Write-Back Cacheable, Outer Write-Back Cacheable memory types have the XS attribute set to 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PRRR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1010'` | `'0010'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T10 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T10 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TRVM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TRVM == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            if TTBCR().EAE == '1' then
                R(t) = DirectReadMAIR0_NS();
            else
                R(t) = DirectReadPRRR_NS();
            end;
        else
            if TTBCR().EAE == '1' then
                R(t) = DirectReadMAIR0();
            else
                R(t) = DirectReadPRRR();
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            if TTBCR().EAE == '1' then
                R(t) = DirectReadMAIR0_NS();
            else
                R(t) = DirectReadPRRR_NS();
            end;
        else
            if TTBCR().EAE == '1' then
                R(t) = DirectReadMAIR0();
            else
                R(t) = DirectReadPRRR();
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if TTBCR().EAE == '1' then
            if SCR().NS == '0' then
                R(t) = DirectReadMAIR0_S();
            else
                R(t) = DirectReadMAIR0_NS();
            end;
        else
            if SCR().NS == '0' then
                R(t) = DirectReadPRRR_S();
            else
                R(t) = DirectReadPRRR_NS();
            end;
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1010'` | `'0010'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T10 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T10 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TVM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TVM == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            if TTBCR().EAE == '1' then
                DirectWriteMAIR0_NS(R(t));
            else
                DirectWritePRRR_NS(R(t));
            end;
        else
            if TTBCR().EAE == '1' then
                DirectWriteMAIR0(R(t));
            else
                DirectWritePRRR(R(t));
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            if TTBCR().EAE == '1' then
                DirectWriteMAIR0_NS(R(t));
            else
                DirectWritePRRR_NS(R(t));
            end;
        else
            if TTBCR().EAE == '1' then
                DirectWriteMAIR0(R(t));
            else
                DirectWritePRRR(R(t));
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' && CP15SDISABLE == HIGH then
            Undefined();
        elsif SCR().NS == '0' && CP15SDISABLE2 == HIGH then
            Undefined();
        else
            if TTBCR().EAE == '1' then
                if SCR().NS == '0' then
                    DirectWriteMAIR0_S(R(t));
                else
                    DirectWriteMAIR0_NS(R(t));
                end;
            else
                if SCR().NS == '0' then
                    DirectWritePRRR_S(R(t));
                else
                    DirectWritePRRR_NS(R(t));
                end;
            end;
        end;
    end;
