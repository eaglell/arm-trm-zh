##### ​G8.2.111
MAIR0, Memory Attribute Indirection Register 0

##### G8.2.111 MAIR0, Memory Attribute Indirection Register 0

The MAIR0 characteristics are:

Purpose  
Along with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1">MAIR1</a>, provides the memory attribute encodings corresponding to the possible AttrIndx values in a Long-descriptor format translation table entry for stage 1 translations.

AttrIndx\[2\] indicates the MAIR register to be used:

- When AttrIndx\[2\] is 0, MAIR0 is used.
- When AttrIndx\[2\] is 1, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1">MAIR1</a> is used.

<!-- -->

Configuration  
This register is banked between MAIR0 and MAIR0_S and MAIR0_NS.

AArch32 System register MAIR0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-128-MAIR-EL1--Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_mair_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-128-MAIR-EL1--Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_mair_el1">MAIR_EL1[31:0]</a> when (EL3 is not implemented or EL3 is using AArch64) and TTBCR.EAE == `'1'`.

AArch32 System register MAIR0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr">PRRR[31:0]</a> when EL3 is not implemented or EL3 is using AArch64.

AArch32 System register MAIR0 bits \[31:0\] (MAIR0_NS) are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr">PRRR[31:0]</a> (PRRR_NS) when EL3 is using AArch32.

AArch32 System register MAIR0 bits \[31:0\] (MAIR0_S) are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr">PRRR[31:0]</a> (PRRR_S) when EL3 is using AArch32.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to MAIR0 are <span class="small">UNDEFINED</span>.

MAIR0 and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr">PRRR</a> are the same register, with a different view depending on the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.EAE:

- When it is set to 0, the register is as described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr">PRRR</a>.
- When it is set to 1, the register is as described in MAIR0.

When EL3 is using AArch32, write access to MAIR0(S) is disabled when the **CP15SDISABLE** signal is asserted HIGH.

<!-- -->

Attributes  
MAIR0 is a 32-bit register.

This register has the following instances:

- MAIR0, when EL3 is not implemented or FEAT_AA64 is implemented.
- MAIR0_S, when FEAT_AA32EL3 is implemented.
- MAIR0_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<span id="fieldset_aarch32_mair0_fieldset_0">When TTBCR.EAE == `'1'`:</span>  
<div id="aarch32_mair0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae44?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae44" />

</div>

<span id="field_aarch32_mair0_fieldset_0_attrn">Attr\<n\>, bits \[8n+7:8n\], for n = 3 to 0</span>  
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

###### Accessing MAIR0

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
