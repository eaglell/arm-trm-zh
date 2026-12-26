##### ​D24.2.40
CSSELR_EL1, Cache Size Selection Register

##### D24.2.40 CSSELR_EL1, Cache Size Selection Register

The CSSELR_EL1 characteristics are:

Purpose  
Selects the current Cache Size ID Register, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-31-CCSIDR-EL1--Current-Cache-Size-ID-Register?lang=en#reg_aarch64_ccsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-31-CCSIDR-EL1--Current-Cache-Size-ID-Register?lang=en#reg_aarch64_ccsidr_el1">CCSIDR_EL1</a>, by specifying the required cache level and the cache type (either instruction or data cache).

<!-- -->

Configuration  
AArch64 System register CSSELR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr">CSSELR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CSSELR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CSSELR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_csselr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8995f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8995f" />

</div>

<span id="field_aarch64_csselr_el1_fieldset_0_reserved">Bits \[63:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_csselr_el1_fieldset_0_tnd">TnD, bit \[4\]</span>  
<span id="field_aarch64_csselr_el1_fieldset_0_tnd_tnd">When FEAT_MTE2 is implemented:</span>  
Allocation Tag not Data bit.

| **TnD** | **Meaning**                         |
|---------|-------------------------------------|
| `'0'`   | Data, Instruction or Unified cache. |
| `'1'`   | Separate Allocation Tag cache.      |

When CSSELR_EL1.InD == 1, this bit is <span class="small">RES0</span>.

If CSSELR_EL1.{TnD, Level, InD} is programmed to a cache level that is not implemented, then the value for this field on a read of CSSELR_EL1 is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_csselr_el1_fieldset_0_tnd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_csselr_el1_fieldset_0_level">Level, bits \[3:1\]</span>  
Cache level of required cache.

| **Level** | **Meaning**    |
|-----------|----------------|
| `'000'`   | Level 1 cache. |
| `'001'`   | Level 2 cache. |
| `'010'`   | Level 3 cache. |
| `'011'`   | Level 4 cache. |
| `'100'`   | Level 5 cache. |
| `'101'`   | Level 6 cache. |
| `'110'`   | Level 7 cache. |

All other values are reserved.

If CSSELR_EL1.{TnD, Level, InD} is programmed to a cache level that is not implemented, then the value for this field on a read of CSSELR_EL1 is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_csselr_el1_fieldset_0_ind">InD, bit \[0\]</span>  
Instruction not Data bit.

| **InD** | **Meaning**            |
|---------|------------------------|
| `'0'`   | Data or unified cache. |
| `'1'`   | Instruction cache.     |

If CSSELR_EL1.{TnD, Level, InD} is programmed to a cache level that is not implemented, then a read of CSSELR_EL1 is <span class="small">CONSTRAINED UNPREDICTABLE</span>, and returns <span class="small">UNKNOWN</span> values for CSSELR_EL1.{Level, InD}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CSSELR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CSSELR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'010'` | `'0000'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID2 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CSSELR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadCSSELR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadCSSELR_EL1();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCSSELR_EL1();
    end;

###### `MSR CSSELR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'010'` | `'0000'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID2 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().CSSELR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            DirectWriteCSSELR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteCSSELR_EL1(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteCSSELR_EL1(X{64}(t));
    end;
