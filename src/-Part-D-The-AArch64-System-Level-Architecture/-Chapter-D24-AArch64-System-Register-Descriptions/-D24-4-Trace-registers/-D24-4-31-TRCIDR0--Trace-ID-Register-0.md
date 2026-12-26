##### ​D24.4.31
TRCIDR0, Trace ID Register 0

##### D24.4.31 TRCIDR0, Trace ID Register 0

The TRCIDR0 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
AArch64 System register TRCIDR0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-29-TRCIDR0--Trace-ID-Register-0?lang=en#reg_ext_trcidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-29-TRCIDR0--Trace-ID-Register-0?lang=en#reg_ext_trcidr0">TRCIDR0[31:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCIDR0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCIDR0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcidr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1b2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1b2" />

</div>

<span id="field_aarch64_trcidr0_fieldset_0_reserved">Bits \[63:30\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_commopt">COMMOPT, bit \[29\]</span>  
Indicates the contents and encodings of Cycle count packets.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **COMMOPT** | **Meaning**    |
|-------------|----------------|
| `'0'`       | Commit mode 0. |
| `'1'`       | Commit mode 1. |

The Commit mode defines the contents and encodings of Cycle Count packets, in particular how Commit elements are indicated by these packets. See the descriptions of these packets for more details.

Accessing this field has the following behavior:

- Access to this field is RAO/WI if all of the following are true:
  - TRCIDR0.TRCCCI == `'1'`.
  - UInt(TRCIDR8.MAXSPEC) == `0x0`.
- When TRCIDR0.TRCCCI == `'0'`, access to this field is RAZ/WI.
- Otherwise, access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_tssize">TSSIZE, bits \[28:24\]</span>  
Indicates that the trace unit implements Global timestamping and the size of the timestamp value.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TSSIZE** | **Meaning**                                                    |
|------------|----------------------------------------------------------------|
| `'00000'`  | Global timestamping not implemented.                           |
| `'01000'`  | Global timestamping implemented with a 64-bit timestamp value. |

All other values are reserved.

When FEAT_ETE is implemented, the only permitted value is `'01000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_tsmark">TSMARK, bit \[23\]</span>  
Indicates whether Timestamp Marker elements are generated.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TSMARK** | **Meaning**                                  |
|------------|----------------------------------------------|
| `'0'`      | Timestamp Marker elements are not generated. |
| `'1'`      | Timestamp Marker elements are generated.     |

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_ite">ITE, bit \[22\]</span>  
Indicates whether Instrumentation Trace is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ITE** | **Meaning**                            |
|---------|----------------------------------------|
| `'0'`   | Instrumentation Trace not implemented. |
| `'1'`   | Instrumentation Trace implemented.     |

This field has the value 1 if FEAT_ITE is implemented.

Access to this field is RO.

<!-- -->

<span id="field_AArch64_TRCIDR0_fieldset_0_Reserved">Bits \[21:18\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcidr0_fieldset_0_trcexdata">TRCEXDATA, bit \[17\]</span>  
<span id="field_aarch64_trcidr0_fieldset_0_trcexdata_trcexdata">When TRCIDR0.TRCDATA != `'00'`:</span>  
Indicates if the trace unit implements tracing of data transfers for exceptions and exception returns. Data tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCEXDATA** | **Meaning**                                                                     |
|---------------|---------------------------------------------------------------------------------|
| `'0'`         | Tracing of data transfers for exceptions and exception returns not implemented. |
| `'1'`         | Tracing of data transfers for exceptions and exception returns implemented.     |

Access to this field is RO.

<span id="field_aarch64_trcidr0_fieldset_0_trcexdata_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_qsupp">QSUPP, bits \[16:15\]</span>  
Indicates that the trace unit implements Q element support.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>QSUPP</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>Q element support is not implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'01'</code></p></td>
<td><p>Q element support is implemented, and only supports Q elements with instruction counts.</p></td>
</tr>
<tr class="odd">
<td><p><code>'10'</code></p></td>
<td><p>Q element support is implemented, and only supports Q elements without instruction counts.</p></td>
</tr>
<tr class="even">
<td><p><code>'11'</code></p></td>
<td><p>Q element support is implemented, and supports:</p>
<ul>
<li>Q elements with instruction counts.</li>
<li>Q elements without instruction counts.</li>
</ul></td>
</tr>
</tbody>
</table>

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_qfilt">QFILT, bit \[14\]</span>  
Indicates if the trace unit implements Q element filtering.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **QFILT** | **Meaning**                             |
|-----------|-----------------------------------------|
| `'0'`     | Q element filtering is not implemented. |
| `'1'`     | Q element filtering is implemented.     |

If TRCIDR0.QSUPP == `'00'` then this field is 0.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_trcidr0_fieldset_0_condtype">CONDTYPE, bits \[13:12\]</span>  
<span id="field_aarch64_trcidr0_fieldset_0_condtype_condtype">When TRCIDR0.TRCCOND == `'1'`:</span>  
Indicates how conditional instructions are traced. Conditional instruction tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CONDTYPE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'00'`       | Conditional instructions are traced with an indication of whether they pass or fail their condition code check.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `'01'`       | Conditional instructions are traced with an indication of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-8-APSR--Application-Program-Status-Register?lang=en#reg_aarch32_apsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-8-APSR--Application-Program-Status-Register?lang=en#reg_aarch32_apsr">APSR</a> condition flags. |

All other values are reserved.

Access to this field is RO.

<span id="field_aarch64_trcidr0_fieldset_0_condtype_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcidr0_fieldset_0_numevent">NUMEVENT, bits \[11:10\]</span>  
<span id="field_aarch64_trcidr0_fieldset_0_numevent_numevent">When TRCIDR4.NUMRSPAIR == `'0000'`:</span>  
Indicates the number of ETEEvents implemented.

| **NUMEVENT** | **Meaning**                          |
|--------------|--------------------------------------|
| `'00'`       | The trace unit supports 0 ETEEvents. |

All other values are reserved.

Access to this field is RO.

<span id="field_AArch64_TRCIDR0_fieldset_0_NUMEVENT_NUMEVENT">When TRCIDR4.NUMRSPAIR != `'0000'`:</span>  
Indicates the number of ETEEvents implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMEVENT** | **Meaning**                          |
|--------------|--------------------------------------|
| `'00'`       | The trace unit supports 1 ETEEvent.  |
| `'01'`       | The trace unit supports 2 ETEEvents. |
| `'10'`       | The trace unit supports 3 ETEEvents. |
| `'11'`       | The trace unit supports 4 ETEEvents. |

Access to this field is RO.

<span id="field_aarch64_trcidr0_fieldset_0_numevent_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_retstack">RETSTACK, bit \[9\]</span>  
Indicates if the trace unit supports the return stack.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **RETSTACK** | **Meaning**                   |
|--------------|-------------------------------|
| `'0'`        | Return stack not implemented. |
| `'1'`        | Return stack implemented.     |

Access to this field is RO.

<!-- -->

Bit \[8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_trccci">TRCCCI, bit \[7\]</span>  
Indicates if the trace unit implements cycle counting.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCCCI** | **Meaning**                     |
|------------|---------------------------------|
| `'0'`      | Cycle counting not implemented. |
| `'1'`      | Cycle counting implemented.     |

When FEAT_ETE is implemented, the only permitted value is 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_trccond">TRCCOND, bit \[6\]</span>  
Indicates if the trace unit implements conditional instruction tracing. Conditional instruction tracing is not implemented in ETE and this field is reserved for other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCCOND** | **Meaning**                                      |
|-------------|--------------------------------------------------|
| `'0'`       | Conditional instruction tracing not implemented. |
| `'1'`       | Conditional instruction tracing implemented.     |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_trcbb">TRCBB, bit \[5\]</span>  
Indicates if the trace unit implements branch broadcasting.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCBB** | **Meaning**                          |
|-----------|--------------------------------------|
| `'0'`     | Branch broadcasting not implemented. |
| `'1'`     | Branch broadcasting implemented.     |

When FEAT_ETE is implemented, the only permitted value is 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_trcdata">TRCDATA, bits \[4:3\]</span>  
Indicates if the trace unit implements data tracing. Data tracing is not implemented in ETE and this field is reserved for other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCDATA** | **Meaning**                   |
|-------------|-------------------------------|
| `'00'`      | Data tracing not implemented. |
| `'11'`      | Data tracing implemented.     |

All other values are reserved.

When FEAT_ETE is implemented, the only permitted value is `'00'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr0_fieldset_0_instp0">INSTP0, bits \[2:1\]</span>  
Indicates if load and store instructions are P0 instructions. Load and store instructions as P0 instructions is not implemented in ETE and this field is reserved for other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **INSTP0** | **Meaning**                                          |
|------------|------------------------------------------------------|
| `'00'`     | Load and store instructions are not P0 instructions. |
| `'11'`     | Load and store instructions are P0 instructions.     |

All other values are reserved.

When FEAT_ETE is implemented, the only permitted value is `'00'`.

Access to this field is RO.

<!-- -->

Bit \[0\]  
Reserved, <span class="small">RES1</span>.

###### Accessing TRCIDR0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCIDR0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'1000'` | `'111'` |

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
            X{64}(t) = DirectReadTRCIDR0();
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
            X{64}(t) = DirectReadTRCIDR0();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCIDR0();
        end;
    end;
