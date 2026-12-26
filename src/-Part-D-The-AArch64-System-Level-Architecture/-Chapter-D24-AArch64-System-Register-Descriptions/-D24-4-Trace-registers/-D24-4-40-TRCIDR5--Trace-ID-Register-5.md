##### ​D24.4.40
TRCIDR5, Trace ID Register 5

##### D24.4.40 TRCIDR5, Trace ID Register 5

The TRCIDR5 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
AArch64 System register TRCIDR5 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-38-TRCIDR5--Trace-ID-Register-5?lang=en#reg_ext_trcidr5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-38-TRCIDR5--Trace-ID-Register-5?lang=en#reg_ext_trcidr5">TRCIDR5[31:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCIDR5 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCIDR5 is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcidr5_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b27a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b27a" />

</div>

<span id="field_aarch64_trcidr5_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcidr5_fieldset_0_oe">OE, bit \[31\]</span>  
Indicates support for the ETE Trace Output Enable.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **OE** | **Meaning**                                 |
|--------|---------------------------------------------|
| `'0'`  | ETE Trace Output Enable is not implemented. |
| `'1'`  | ETE Trace Output Enable is implemented.     |

When FEAT_ETEv1p3 is implemented and when any <span class="small">IMPLEMENTATION DEFINED</span> trace output interface is implemented, this field is 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr5_fieldset_0_numcntr">NUMCNTR, bits \[30:28\]</span>  
Indicates the number of Counters that are available for tracing.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMCNTR**    | **Meaning**                         |
|----------------|-------------------------------------|
| `'000'..'100'` | The number of Counters implemented. |

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4">TRCIDR4</a>.NUMRSPAIR == `'0000'` then this field is `'000'`.

The parameter NUM_TRACE_COUNTERS is derived from this value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr5_fieldset_0_numseqstate">NUMSEQSTATE, bits \[27:25\]</span>  
Indicates if the Sequencer is implemented and the number of Sequencer states that are implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMSEQSTATE** | **Meaning**                            |
|-----------------|----------------------------------------|
| `'000'`         | The Sequencer is not implemented.      |
| `'100'`         | Four Sequencer states are implemented. |

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4">TRCIDR4</a>.NUMRSPAIR == `'0000'` then this field is `'000'`.

Access to this field is RO.

<!-- -->

<span id="field_AArch64_TRCIDR5_fieldset_0_Reserved">Bit \[24\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcidr5_fieldset_0_lpoverride">LPOVERRIDE, bit \[23\]</span>  
Indicates support for Low-power Override Mode.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LPOVERRIDE** | **Meaning**                                              |
|----------------|----------------------------------------------------------|
| `'0'`          | The trace unit does not support Low-power Override Mode. |
| `'1'`          | The trace unit supports Low-power Override Mode.         |

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr5_fieldset_0_atbtrig">ATBTRIG, bit \[22\]</span>  
Indicates if the implementation can support ATB triggers.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ATBTRIG** | **Meaning**                                       |
|-------------|---------------------------------------------------|
| `'0'`       | The implementation does not support ATB triggers. |
| `'1'`       | The implementation supports ATB triggers.         |

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4">TRCIDR4</a>.NUMRSPAIR == `'0000'` then this field is 0.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr5_fieldset_0_traceidsize">TRACEIDSIZE, bits \[21:16\]</span>  
Indicates the trace ID width.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRACEIDSIZE** | **Meaning**                                      |
|-----------------|--------------------------------------------------|
| `'000000'`      | The external trace interface is not implemented. |
| `'000111'`      | The implementation supports a 7-bit trace ID.    |

All other values are reserved.

> #### Note
>
> AMBA ATB requires a 7-bit trace ID width.

Access to this field is RO.

<!-- -->

Bits \[15:12\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcidr5_fieldset_0_numextinsel">NUMEXTINSEL, bits \[11:9\]</span>  
Indicates how many External Input Selector resources are implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMEXTINSEL** | **Meaning**                                                  |
|-----------------|--------------------------------------------------------------|
| `'000'..'100'`  | The number of External Input Selector resources implemented. |

All other values are reserved.

The parameter NUM_TRACE_EXTERNAL_INPUT_SELECTOR_RESOURCES is derived from this value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr5_fieldset_0_numextin">NUMEXTIN, bits \[8:0\]</span>  
Indicates how many External Inputs are implemented.

| **NUMEXTIN**  | **Meaning**                  |
|---------------|------------------------------|
| `'111111111'` | Unified PMU event selection. |

All other values are reserved.

Access to this field is RO.

###### Accessing TRCIDR5

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCIDR5`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'1101'` | `'111'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().TTA == '1' then
            AArch64_SystemAccessTrap(EL1, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCID == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCIDR5();
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCIDR5();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCIDR5();
        end;
    end;
