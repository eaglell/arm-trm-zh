##### ​G8.6.1
DISR, Deferred Interrupt Status Register

##### G8.6.1 DISR, Deferred Interrupt Status Register

The DISR characteristics are:

Purpose  
Records that an SError exception has been consumed by an `ESB` instruction.

<!-- -->

Configuration  
AArch32 System register DISR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-1-DISR-EL1--Deferred-Interrupt-Status-Register?lang=en#reg_aarch64_disr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-1-DISR-EL1--Deferred-Interrupt-Status-Register?lang=en#reg_aarch64_disr_el1">DISR_EL1[31:0]</a>.

This register is present only when FEAT_RAS is implemented and FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DISR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DISR is a 32-bit register.

###### Field descriptions

<span id="fieldset_aarch32_disr_fieldset_0">When the ESB instruction is executed at EL2:</span>  
<div id="aarch32_disr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa6a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa6a" />

</div>

<span id="field_aarch32_disr_fieldset_0_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers an asynchronous SError exception. If the implementation does not include any sources of SError exception that can be synchronized by an Error Synchronization Barrier, then this bit is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_disr_fieldset_0_reserved">Bits \[30:12\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_disr_fieldset_0_aet">AET, bits \[11:10\]</span>  
Asynchronous Error Type. See the description of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr">HSR</a>.AET for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_disr_fieldset_0_ea">EA, bit \[9\]</span>  
External abort Type. See the description of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr">HSR</a>.EA for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_DISR_fieldset_0_Reserved">Bits \[8:6\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_disr_fieldset_0_dfsc">DFSC, bits \[5:0\]</span>  
Fault Status Code. See the description of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr">HSR</a>.DFSC for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch32_disr_fieldset_1">When the ESB instruction is executed at EL0 or EL1 and TTBCR.EAE == `'0'`:</span>  
<div id="aarch32_disr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa67?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa67" />

</div>

<span id="field_aarch32_disr_fieldset_1_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers an asynchronous SError exception. If the implementation does not include any sources of SError exception that can be synchronized by an Error Synchronization Barrier, then this bit is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_disr_fieldset_1_reserved">Bits \[30:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_disr_fieldset_1_aet">AET, bits \[15:14\]</span>  
Asynchronous Error Type. See the description of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.AET for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_DISR_fieldset_1_Reserved">Bit \[13\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_disr_fieldset_1_ext">ExT, bit \[12\]</span>  
External abort Type. See the description of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.ExT for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[11\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_disr_fieldset_1_fs">FS, bits \[10, 3:0\]</span>  
The FS field is split as follows:

- FS\[4\] is bit\[10\].
- FS\[3:0\] is bits\[3:0\].

Fault Status Code. See the description of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.FS for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_disr_fieldset_1_lpae">LPAE, bit \[9\]</span>  
Format.

| **LPAE** | **Meaning**                                          |
|----------|------------------------------------------------------|
| `'0'`    | Using the Short-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[8:4\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_disr_fieldset_2">When the ESB instruction is executed at EL0 or EL1 and TTBCR.EAE == `'1'`:</span>  
<div id="aarch32_disr_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a33e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a33e" />

</div>

<span id="field_aarch32_disr_fieldset_2_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers an asynchronous SError exception. If the implementation does not include any sources of SError exception that can be synchronized by an Error Synchronization Barrier, then this bit is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_disr_fieldset_2_reserved">Bits \[30:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_disr_fieldset_2_aet">AET, bits \[15:14\]</span>  
Asynchronous Error Type. See the description of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.AET for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_DISR_fieldset_2_Reserved">Bit \[13\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_disr_fieldset_2_ext">ExT, bit \[12\]</span>  
External abort Type. See the description of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.ExT for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[11:10\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_disr_fieldset_2_lpae">LPAE, bit \[9\]</span>  
Format.

| **LPAE** | **Meaning**                                         |
|----------|-----------------------------------------------------|
| `'1'`    | Using the Long-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[8:6\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_disr_fieldset_2_status">STATUS, bits \[5:0\]</span>  
Fault Status Code. See the description of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.FS for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DISR

An indirect write to DISR made by an `ESB` instruction does not require an explicit synchronization operation for the value that is written to be observed by a direct read of DISR occurring in program order after the `ESB` instruction.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1100'` | `'0001'` | `'001'`  |

    if !(IsFeatureImplemented(FEAT_RAS) && IsFeatureImplemented(FEAT_AA32EL1)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (HCR_EL2().AMO == '1' || (IsFeatureImplemented(FEAT_DoubleFault2) && IsHCRXEL2Enabled() && HCRX_EL2().TMEA == '1')) then
            R(t) = DirectReadVDISR_EL2()[31:0];
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().AMO == '1' then
            R(t) = DirectReadVDISR();
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && !Halted() && SCR_EL3().EA == '1' then
            R(t) = Zeros{32};
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && !Halted() && SCR().EA == '1' then
            R(t) = Zeros{32};
        else
            R(t) = DirectReadDISR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && !Halted() && SCR_EL3().EA == '1' then
            R(t) = Zeros{32};
        elsif HaveEL(EL3) && ELUsingAArch32(EL3) && !Halted() && SCR().EA == '1' then
            R(t) = Zeros{32};
        else
            R(t) = DirectReadDISR();
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadDISR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1100'` | `'0001'` | `'001'`  |

    if !(IsFeatureImplemented(FEAT_RAS) && IsFeatureImplemented(FEAT_AA32EL1)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (HCR_EL2().AMO == '1' || (IsFeatureImplemented(FEAT_DoubleFault2) && IsHCRXEL2Enabled() && HCRX_EL2().TMEA == '1')) then
            DirectWriteVDISR_EL2{32}(R(t));
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().AMO == '1' then
            DirectWriteVDISR(R(t));
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && !Halted() && SCR_EL3().EA == '1' then
            return;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && !Halted() && SCR().EA == '1' then
            return;
        else
            DirectWriteDISR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && !Halted() && SCR_EL3().EA == '1' then
            return;
        elsif HaveEL(EL3) && ELUsingAArch32(EL3) && !Halted() && SCR().EA == '1' then
            return;
        else
            DirectWriteDISR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteDISR(R(t));
    end;
