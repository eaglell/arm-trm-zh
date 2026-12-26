##### ​D24.3.30
SDER32_EL3, AArch32 Secure Debug Enable Register

##### D24.3.30 SDER32_EL3, AArch32 Secure Debug Enable Register

The SDER32_EL3 characteristics are:

Purpose  
Allows access to the AArch32 register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-36-SDER--Secure-Debug-Enable-Register?lang=en#reg_aarch32_sder" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-36-SDER--Secure-Debug-Enable-Register?lang=en#reg_aarch32_sder">SDER</a> from AArch64 state only. Its value has no effect on execution in AArch64 state.

<!-- -->

Configuration  
AArch64 System register SDER32_EL3 bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-29-SDER32-EL2--AArch32-Secure-Debug-Enable-Register?lang=en#reg_aarch64_sder32_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-29-SDER32-EL2--AArch32-Secure-Debug-Enable-Register?lang=en#reg_aarch64_sder32_el2">SDER32_EL2[63:0]</a> when EL3 is implemented, EL2 is implemented, and FEAT_SEL2 is implemented.

AArch64 System register SDER32_EL3 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-36-SDER--Secure-Debug-Enable-Register?lang=en#reg_aarch32_sder" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-36-SDER--Secure-Debug-Enable-Register?lang=en#reg_aarch32_sder">SDER[31:0]</a> when EL3 is implemented.

This register is present only when EL3 is implemented, FEAT_AA32EL1 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to SDER32_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SDER32_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_sder32_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f87?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f87" />

</div>

<span id="field_aarch64_sder32_el3_fieldset_0_reserved">Bits \[63:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_sder32_el3_fieldset_0_suniden">SUNIDEN, bit \[1\]</span>  
Secure User Non-Invasive Debug Enable.

| **SUNIDEN** | **Meaning**                                                |
|-------------|------------------------------------------------------------|
| `'0'`       | This bit has no effect on non-invasive debug.              |
| `'1'`       | Non-invasive debug is allowed in Secure EL0 using AArch32. |

When Secure EL1 is using AArch32, the forms of non-invasive debug affected by this control are:

- The PC Sample-based Profiling Extension. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension?lang=en#babjgbhj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension?lang=en#babjgbhj">About the PC Sample-based Profiling Extension</a>.
- When `SelfHostedTraceEnabled()` == FALSE, processor trace.
- Performance Monitors.

When Secure EL1 is using AArch64, this bit has no effect.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_sder32_el3_fieldset_0_suiden">SUIDEN, bit \[0\]</span>  
Secure User Invasive Debug Enable.

| **SUIDEN** | **Meaning**                                                                |
|------------|----------------------------------------------------------------------------|
| `'0'`      | This bit does not affect the generation of debug exceptions at Secure EL0. |
| `'1'`      | If EL1 is using AArch32, debug exceptions from Secure EL0 are enabled.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SDER32_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SDER32_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0001'` | `'001'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSDER32_EL3();
    end;

###### `MSR SDER32_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0001'` | `'001'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteSDER32_EL3(X{64}(t));
    end;
