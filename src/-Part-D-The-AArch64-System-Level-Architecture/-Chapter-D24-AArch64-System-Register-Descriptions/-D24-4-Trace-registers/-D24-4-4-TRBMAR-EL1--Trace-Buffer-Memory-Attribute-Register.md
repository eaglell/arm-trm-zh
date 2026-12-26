##### ​D24.4.4
TRBMAR_EL1, Trace Buffer Memory Attribute Register

##### D24.4.4 TRBMAR_EL1, Trace Buffer Memory Attribute Register

The TRBMAR_EL1 characteristics are:

Purpose  
Controls Trace Buffer Unit accesses to memory.

Configures some of the memory attributes of writes performed by the Trace Buffer Unit.

<!-- -->

Configuration  
AArch64 System register TRBMAR_EL1 bits \[63:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-19-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_ext_trbmar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-19-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_ext_trbmar_el1">TRBMAR_EL1[63:0]</a> when FEAT_TRBE_EXT is implemented.

This register is present only when FEAT_TRBE is implemented. Otherwise, direct accesses to TRBMAR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRBMAR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_trbmar_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c3f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c3f" />

</div>

<span id="field_aarch64_trbmar_el1_fieldset_0_reserved">Bits \[63:12\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trbmar_el1_fieldset_0_pas">PAS, bits \[11:10\]</span>  
<span id="field_aarch64_trbmar_el1_fieldset_0_pas_pas">When FEAT_TRBE_EXT is implemented:</span>  
Physical address specifier. Defines the PAS attribute for memory addressed by the buffer in External mode.

| **PAS** | **Meaning** | **Applies when**                |
|---------|-------------|---------------------------------|
| `'00'`  | Secure.     | When FEAT_Secure is implemented |
| `'01'`  | Non-secure. |                                 |
| `'10'`  | Root.       | When FEAT_RME is implemented    |
| `'11'`  | Realm.      | When FEAT_RME is implemented    |

All other values are reserved.

If the Trace Buffer Unit is using external mode and either TRBMAR_EL1.PAS is set to a reserved value, or the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface prohibits invasive debug of the Security state corresponding to the physical address space selected by TRBMAR_EL1.PAS, then when the Trace Buffer Unit receives trace data from the trace unit, it does not write the trace data to memory and generates a trace buffer management event. That is, if any of the following apply:

- `ExternalInvasiveDebugEnabled()` == FALSE.
- TRBMAR_EL1.PAS is `'00'`, and either `ExternalSecureInvasiveDebugEnabled()` == FALSE or Secure state is not implemented.
- TRBMAR_EL1.PAS is `'10'`, and either `ExternalRootInvasiveDebugEnabled()` == FALSE or FEAT_RME is not implemented.
- TRBMAR_EL1.PAS is `'11'`, and either `ExternalRealmInvasiveDebugEnabled()` == FALSE or FEAT_RME is not implemented.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trbmar_el1_fieldset_0_pas_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trbmar_el1_fieldset_0_sh">SH, bits \[9:8\]</span>  
Trace buffer stage 1 shareability domain. Defines the shareability domain for Normal memory used by the trace buffer.

| **SH** | **Meaning**      |
|--------|------------------|
| `'00'` | Non-shareable.   |
| `'10'` | Outer Shareable. |
| `'11'` | Inner Shareable. |

All other values are reserved.

If the trace buffer pointers specify virtual addresses, the memory attributes are defined by the translation tables and this field is ignored.

This field is ignored when TRBMAR_EL1.Attr specifies any of the following memory types:

- Any Device memory type.
- Normal memory, Inner Non-cacheable, Outer Non-cacheable.

All Device and Normal Inner Non-cacheable Outer Non-cacheable memory regions are always treated as Outer Shareable.

The reset behavior of this field is:

- On a Cold reset, when FEAT_TRBE_EXT is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_TRBE_EXT is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trbmar_el1_fieldset_0_attr">Attr, bits \[7:0\]</span>  
Trace buffer stage 1 memory type and attributes. Defines the memory type and, for Normal memory, the cacheability attributes, for memory addressed by the trace buffer.

The encoding of this field is the same as that of a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mair_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mair_elx">MAIR_ELx</a>.Attr\<n\> field, as follows:

| Attr         |                                                                       | Meaning                                                                                                                                                                                                                                     |
|--------------|-----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ‘0000dd00’   |                                                                       | Device memory. See encoding of ‘dd’ for the type of Device memory.                                                                                                                                                                          |
| ‘0000dd01’   |                                                                       | If FEAT_XS is implemented: Device memory with the XS attribute set to 0. See encoding of ‘dd’ for the type of Device memory. Otherwise, <span class="small">UNPREDICTABLE</span>.                                                           |
| ‘0000dd1x’   |                                                                       | <span class="small">UNPREDICTABLE</span>.                                                                                                                                                                                                   |
| ‘ooooiiii’   | where oooo != 0000 and iiii != 0000                                   | Normal memory. See encoding of ‘oooo’ and ‘iiii’ for the type of Normal memory.                                                                                                                                                             |
| `'01000000'` |                                                                       | If FEAT_XS is implemented: Normal Inner Non-cacheable, Outer Non-cacheable memory with the XS attribute set to 0. Otherwise, <span class="small">UNPREDICTABLE</span>.                                                                      |
| `'10100000'` |                                                                       | If FEAT_XS is implemented: Normal Inner Write-through Cacheable, Outer Write-through Cacheable, Read-Allocate, No-Write Allocate, Non-transient memory with the XS attribute set to 0. Otherwise, <span class="small">UNPREDICTABLE</span>. |
| `'11110000'` |                                                                       | If FEAT_MTE2 is implemented: Tagged Normal Inner Write-Back, Outer Write-Back, Read-Allocate, Write-Allocate Non-transient memory. Otherwise, <span class="small">UNPREDICTABLE</span>.                                                     |
| `'xxxx0000'` | where xxxx != 0000 and xxxx != 0100 and xxxx != 1010 and xxxx != 1111 | <span class="small">UNPREDICTABLE</span>.                                                                                                                                                                                                   |

`dd` is encoded as follows:

| ‘dd’   | Meaning               |
|--------|-----------------------|
| `'00'` | Device-nGnRnE memory. |
| `'01'` | Device-nGnRE memory.  |
| `'10'` | Device-nGRE memory.   |
| `'11'` | Device-GRE memory.    |

`oooo` is encoded as follows:

| ‘oooo’   |                | Meaning                                           |
|----------|----------------|---------------------------------------------------|
| `'0000'` |                | See encoding of Attr.                             |
| ‘00RW’   | where RW != 00 | Normal memory, Outer Write-Through Transient.     |
| `'0100'` |                | Normal memory, Outer Non-cacheable.               |
| ‘01RW’   | where RW != 00 | Normal memory, Outer Write-Back Transient.        |
| ‘10RW’   |                | Normal memory, Outer Write-Through Non-transient. |
| ‘11RW’   |                | Normal memory, Outer Write-Back Non-transient.    |

`R` encodes the Outer Read-Allocate policy and `W` encodes the Outer Write-Allocate policy.

`iiii` is encoded as follows:

| ‘iiii’   |                | Meaning                                           |
|----------|----------------|---------------------------------------------------|
| `'0000'` |                | See encoding of Attr.                             |
| ‘00RW’   | where RW != 00 | Normal memory, Inner Write-Through Transient.     |
| `'0100'` |                | Normal memory, Inner Non-cacheable.               |
| ‘01RW’   | where RW != 00 | Normal memory, Inner Write-Back Transient.        |
| ‘10RW’   |                | Normal memory, Inner Write-Through Non-transient. |
| ‘11RW’   |                | Normal memory, Inner Write-Back Non-transient.    |

`R` encodes the Inner Read-Allocate policy and `W` encodes the Inner Write-Allocate policy.

In `oooo` and `iiii`, `R` and `W` are encoded as follows:

| ‘R’ or ‘W’ | Meaning      |
|------------|--------------|
| `'0'`      | No Allocate. |
| `'1'`      | Allocate.    |

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, stage 1 Inner Write-Back Cacheable, Outer Write-Back Cacheable memory types have the XS attribute set to 0.

If the trace buffer pointers specify virtual addresses, the memory attributes are defined by the translation tables and this field is ignored.

The reset behavior of this field is:

- On a Cold reset, when FEAT_TRBE_EXT is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_TRBE_EXT is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRBMAR_EL1

The PE might ignore a write to TRBMAR_EL1 if any of the following apply:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.E is 1, and either FEAT_TRBE_EXT is not implemented or the Trace Buffer Unit is using Self-hosted mode.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.XE is 1, FEAT_TRBE_EXT is implemented, and the Trace Buffer Unit is using External mode.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRBMAR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1011'` | `'100'` |

    if !IsFeatureImplemented(FEAT_TRBE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSTBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRBMAR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2TB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRBMAR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRBMAR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRBMAR_EL1();
        end;
    end;

###### `MSR TRBMAR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1011'` | `'100'` |

    if !IsFeatureImplemented(FEAT_TRBE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSTBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRBMAR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2TB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRBMAR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRBMAR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRBMAR_EL1(X{64}(t));
        end;
    end;
