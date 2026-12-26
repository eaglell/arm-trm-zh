##### ​D24.2.232
VTLBIDOS<n>_EL2, Virtual TLBI Domain Outer Shareable
Registers, n = 0 - 3

##### D24.2.232 VTLBIDOS\<n\>\_EL2, Virtual TLBI Domain Outer Shareable Registers, n = 0 - 3

The VTLBIDOS\<n\>\_EL2 characteristics are:

Purpose  
Transform the value of TLBID in TLBI OS operations executed at EL1 before the operation is broadcast.

<!-- -->

Configuration  
This register is present only when FEAT_TLBID is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to VTLBIDOS\<n\>\_EL2 are <span class="small">UNDEFINED</span>.

The number of implemented registers, and the number of TD fields depends on the values of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.{NOS, NVOS} as follows:

| NOS   | NVOS | Outcome                                                   |
|-------|------|-----------------------------------------------------------|
| 0     | 0    | None of VTLBIDOS\<n\>\_EL2 are implemented.               |
| 0     | \> 0 | Prohibited.                                               |
| \> 0  | 0    | 1 TD\<m\> field, in 1 VTLBIDOS\<n\>\_EL2 register.        |
| \<= 8 | 1    | 2 TD\<m\> fields, in 1 VTLBIDOS\<n\>\_EL2 register.       |
| \<= 8 | 2    | 4 TD\<m\> fields, in 1 VTLBIDOS\<n\>\_EL2 register.       |
| \<= 8 | 3    | 8 TD\<m\> fields, in 1 VTLBIDOS\<n\>\_EL2 register.       |
| \<= 8 | 4    | 16 TD\<m\> fields, across 2 VTLBIDOS\<n\>\_EL2 registers. |
| \<= 8 | 5    | 32 TD\<m\> fields, across 4 VTLBIDOS\<n\>\_EL2 registers. |
| \> 8  | 1    | 2 TD\<m\> fields, in 1 VTLBIDOS\<n\>\_EL2 register.       |
| \> 8  | 2    | 4 TD\<m\> fields, in 1 VTLBIDOS\<n\>\_EL2 register.       |
| \> 8  | 3    | 8 TD\<m\> fields, across 2 VTLBIDOS\<n\>\_EL2 registers.  |
| \> 8  | 4    | 16 TD\<m\> fields, across 4 VTLBIDOS\<n\>\_EL2 registers. |

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
VTLBIDOS\<n\>\_EL2 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_vtlbidos_el2_fieldset_0">When UInt(TLBIDIDR_EL1.NOS) \<= 8:</span>  
<div id="aarch64_vtlbidos_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b050?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b050" />

</div>

<span id="field_aarch64_vtlbidos_el2_fieldset_0_tdm">TD\<m\>, bits \[8m+7:8m\], for m = 7 to 0</span>  
Virtual to physical TLBID transformation for Outer shareable TLBIs when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NOS \<= 8.

This 8-bit field indicates which physical TLBI Domain corresponds to the EL1 view of one virtual TLBI Domain for `TLBI *OS` instructions.

For VTLBIDOS\<n\>\_EL2.TD\<m\> this field describes the physical TLBI Domain that corresponds to the EL1 view of domain t, where n is t / 8 and m is t mod 8.

Bits of this field above the size shown in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NOS are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_vtlbidos_el2_fieldset_1">When UInt(TLBIDIDR_EL1.NOS) \>= 9:</span>  
<div id="aarch64_vtlbidos_el2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e46?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e46" />

</div>

<span id="field_aarch64_vtlbidos_el2_fieldset_1_tdm">TD\<m\>, bits \[16m+15:16m\], for m = 3 to 0</span>  
Virtual to physical TLBID transformation for Outer shareable TLBIs when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NOS \> 8.

This 16-bit field indicates which physical TLBI Domain corresponds to the EL1 view of one virtual TLBI Domain for `TLBI *OS` instructions.

For VTLBIDOS\<n\>\_EL2.TD\<m\> this field describes the physical TLBI Domain that corresponds to the EL1 view of domain t, where n is t / 4 and m is t mod 4.

Bits of this field above the size shown in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NOS are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing VTLBIDOS\<n\>\_EL2

The register with index n is accessed using the encoding with index m, when n == m.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, VTLBIDOS<n>_EL2 ; Where n = 0-3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2**       |
|---------|---------|----------|----------|---------------|
| `'11'`  | `'100'` | `'0010'` | `'1001'` | `'0'::n[1:0]` |

    let n:integer = UInt(op2[1:0]);

    if !(IsFeatureImplemented(FEAT_TLBID) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif n >= NUM_VTLBID_REGS then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().VTLBIDEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x540 + (8 * n));
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().VTLBIDEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadVTLBIDOS_EL2(n);
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadVTLBIDOS_EL2(n);
    end;

###### `MSR VTLBIDOS<n>_EL2, <Xt> ; Where n = 0-3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2**       |
|---------|---------|----------|----------|---------------|
| `'11'`  | `'100'` | `'0010'` | `'1001'` | `'0'::n[1:0]` |

    let n:integer = UInt(op2[1:0]);

    if !(IsFeatureImplemented(FEAT_TLBID) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif n >= NUM_VTLBID_REGS then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().VTLBIDEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x540 + (8 * n)) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().VTLBIDEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteVTLBIDOS_EL2(n, X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteVTLBIDOS_EL2(n, X{64}(t));
    end;
