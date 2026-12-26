##### ​G8.6.20
VDISR, Virtual Deferred Interrupt Status Register

##### G8.6.20 VDISR, Virtual Deferred Interrupt Status Register

The VDISR characteristics are:

Purpose  
Records that an SError exception has been consumed by an `ESB` instruction.

<!-- -->

Configuration  
AArch32 System register VDISR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-16-VDISR-EL2--Virtual-Deferred-Interrupt-Status-Register--EL2-?lang=en#reg_aarch64_vdisr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-16-VDISR-EL2--Virtual-Deferred-Interrupt-Status-Register--EL2-?lang=en#reg_aarch64_vdisr_el2">VDISR_EL2[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented and FEAT_RAS is implemented. Otherwise, direct accesses to VDISR are <span class="small">UNDEFINED</span>.

If EL2 is not implemented, then VDISR is <span class="small">RES0</span> from Monitor mode when SCR.NS == 1.

<!-- -->

Attributes  
VDISR is a 32-bit register.

###### Field descriptions

<span id="fieldset_aarch32_vdisr_fieldset_0">When TTBCR.EAE == `'0'`:</span>  
<div id="aarch32_vdisr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afe5?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afe5" />

</div>

<span id="field_aarch32_vdisr_fieldset_0_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers a virtual SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_vdisr_fieldset_0_reserved">Bits \[30:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_vdisr_fieldset_0_aet">AET, bits \[15:14\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-19-VDFSR--Virtual-SError-Exception-Syndrome-Register?lang=en#reg_aarch32_vdfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-19-VDFSR--Virtual-SError-Exception-Syndrome-Register?lang=en#reg_aarch32_vdfsr">VDFSR</a>.AET.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_VDISR_fieldset_0_Reserved">Bit \[13\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_vdisr_fieldset_0_ext">ExT, bit \[12\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-19-VDFSR--Virtual-SError-Exception-Syndrome-Register?lang=en#reg_aarch32_vdfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-19-VDFSR--Virtual-SError-Exception-Syndrome-Register?lang=en#reg_aarch32_vdfsr">VDFSR</a>.ExT.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[11\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_vdisr_fieldset_0_fs">FS, bits \[10, 3:0\]</span>  
The FS field is split as follows:

- FS\[4\] is bit\[10\].
- FS\[3:0\] is bits\[3:0\].

Fault status code. Set to `'10110'` when an `ESB` instruction defers a virtual SError exception.

| **FS**    | **Meaning**                    |
|-----------|--------------------------------|
| `'10110'` | Asynchronous SError exception. |

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_vdisr_fieldset_0_lpae">LPAE, bit \[9\]</span>  
Format.

Set to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.EAE when an `ESB` instruction defers a virtual SError exception.

| **LPAE** | **Meaning**                                          |
|----------|------------------------------------------------------|
| `'0'`    | Using the Short-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[8:4\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_vdisr_fieldset_1">When TTBCR.EAE == `'1'`:</span>  
<div id="aarch32_vdisr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b13b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b13b" />

</div>

<span id="field_aarch32_vdisr_fieldset_1_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers a virtual SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_vdisr_fieldset_1_reserved">Bits \[30:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_vdisr_fieldset_1_aet">AET, bits \[15:14\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-19-VDFSR--Virtual-SError-Exception-Syndrome-Register?lang=en#reg_aarch32_vdfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-19-VDFSR--Virtual-SError-Exception-Syndrome-Register?lang=en#reg_aarch32_vdfsr">VDFSR</a>.AET.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_VDISR_fieldset_1_Reserved">Bit \[13\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_vdisr_fieldset_1_ext">ExT, bit \[12\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-19-VDFSR--Virtual-SError-Exception-Syndrome-Register?lang=en#reg_aarch32_vdfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-19-VDFSR--Virtual-SError-Exception-Syndrome-Register?lang=en#reg_aarch32_vdfsr">VDFSR</a>.ExT.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[11:10\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_vdisr_fieldset_1_lpae">LPAE, bit \[9\]</span>  
Format.

Set to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.EAE when an `ESB` instruction defers a virtual SError exception.

| **LPAE** | **Meaning**                                         |
|----------|-----------------------------------------------------|
| `'1'`    | Using the Long-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[8:6\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_vdisr_fieldset_1_status">STATUS, bits \[5:0\]</span>  
Fault status code. Set to `'010001'` when an `ESB` instruction defers a virtual SError exception.

| **STATUS** | **Meaning**                    |
|------------|--------------------------------|
| `'010001'` | Asynchronous SError exception. |

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing VDISR

Direct reads and writes of VDFSR are <span class="small">UNDEFINED</span> if EL3 is implemented and using AArch32 in all Secure privileged modes other than Monitor mode.

An indirect write to VDISR made by an `ESB` instruction does not require an explicit synchronization operation for the value that is written to be observed by a direct read of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-1-DISR--Deferred-Interrupt-Status-Register?lang=en#reg_aarch32_disr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-1-DISR--Deferred-Interrupt-Status-Register?lang=en#reg_aarch32_disr">DISR</a> occurring in program order after the `ESB` instruction.

If EL2 is not implemented, then VDISR is <span class="small">RES0</span> from Monitor mode when <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.NS == 1.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'1100'` | `'0001'` | `'001'`  |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_RAS)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadVDISR();
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            R(t) = DirectReadVDISR();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'1100'` | `'0001'` | `'001'`  |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_RAS)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteVDISR(R(t));
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            DirectWriteVDISR(R(t));
        end;
    end;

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
