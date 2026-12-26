##### ​D24.9.16
VDISR_EL2, Virtual Deferred Interrupt Status Register
(EL2)

##### D24.9.16 VDISR_EL2, Virtual Deferred Interrupt Status Register (EL2)

The VDISR_EL2 characteristics are:

Purpose  
Records that a virtual SError exception has been consumed by an `ESB` instruction executed at EL1 or EL0.

An indirect write to VDISR_EL2 made by an `ESB` instruction does not require an explicit synchronization operation for the value written to be observed by a direct read of one of the following registers occurring in program order after the `ESB` instruction:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-1-DISR-EL1--Deferred-Interrupt-Status-Register?lang=en#reg_aarch64_disr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-1-DISR-EL1--Deferred-Interrupt-Status-Register?lang=en#reg_aarch64_disr_el1">DISR_EL1</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-1-DISR--Deferred-Interrupt-Status-Register?lang=en#reg_aarch32_disr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-1-DISR--Deferred-Interrupt-Status-Register?lang=en#reg_aarch32_disr">DISR</a>.

<!-- -->

Configuration  
AArch64 System register VDISR_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-20-VDISR--Virtual-Deferred-Interrupt-Status-Register?lang=en#reg_aarch32_vdisr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-20-VDISR--Virtual-Deferred-Interrupt-Status-Register?lang=en#reg_aarch32_vdisr">VDISR[31:0]</a>.

This register is present only when FEAT_RAS is implemented. Otherwise, direct accesses to VDISR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

<!-- -->

Attributes  
VDISR_EL2 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_vdisr_el2_fieldset_0">When EL1 is using AArch64:</span>  
<div id="aarch64_vdisr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8b4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8b4" />

</div>

<span id="field_aarch64_vdisr_el2_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_0_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers a virtual SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_VDISR_EL2_fieldset_0_Reserved">Bits \[30:25\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_0_ids">IDS, bit \[24\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2">VSESR_EL2</a>.IDS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_vdisr_el2_fieldset_0_iss">ISS, bits \[23:0\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2">VSESR_EL2</a>.ISS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_vdisr_el2_fieldset_1">When EL1 is using AArch32 and VDISR_EL2.LPAE == `'0'`:</span>  
<div id="aarch64_vdisr_el2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a58d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a58d" />

</div>

<span id="field_aarch64_vdisr_el2_fieldset_1_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_1_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers a virtual SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_VDISR_EL2_fieldset_1_Reserved">Bits \[30:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_1_aet">AET, bits \[15:14\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2">VSESR_EL2</a>.AET.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[13\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_1_ext">ExT, bit \[12\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2">VSESR_EL2</a>.ExT.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[11\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_1_fs">FS, bits \[10, 3:0\]</span>  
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

<span id="field_aarch64_vdisr_el2_fieldset_1_lpae">LPAE, bit \[9\]</span>  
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

<span id="fieldset_aarch64_vdisr_el2_fieldset_2">When EL1 is using AArch32 and VDISR_EL2.LPAE == `'1'`:</span>  
<div id="aarch64_vdisr_el2_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a51a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a51a" />

</div>

<span id="field_aarch64_vdisr_el2_fieldset_2_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_2_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers a virtual SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_VDISR_EL2_fieldset_2_Reserved">Bits \[30:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_2_aet">AET, bits \[15:14\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2">VSESR_EL2</a>.AET.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[13\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_2_ext">ExT, bit \[12\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-18-VSESR-EL2--Virtual-SError-Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_vsesr_el2">VSESR_EL2</a>.ExT.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[11:10\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_2_lpae">LPAE, bit \[9\]</span>  
Format.

Set to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.EAE when an `ESB` instruction defers a virtual SError exception.

| **LPAE** | **Meaning**                                         |
|----------|-----------------------------------------------------|
| `'1'`    | Using the Long-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[8:6\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_vdisr_el2_fieldset_2_status">STATUS, bits \[5:0\]</span>  
Fault status code. Set to `'010001'` when an `ESB` instruction defers a virtual SError exception.

| **STATUS** | **Meaning**                    |
|------------|--------------------------------|
| `'010001'` | Asynchronous SError exception. |

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing VDISR_EL2

An indirect write to VDISR_EL2 made by an `ESB` instruction does not require an explicit synchronization operation for the value that is written to be observed by a direct read of one of the following registers occurring in program order after the `ESB` instruction:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-1-DISR-EL1--Deferred-Interrupt-Status-Register?lang=en#reg_aarch64_disr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-1-DISR-EL1--Deferred-Interrupt-Status-Register?lang=en#reg_aarch64_disr_el1">DISR_EL1</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-1-DISR--Deferred-Interrupt-Status-Register?lang=en#reg_aarch32_disr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-1-DISR--Deferred-Interrupt-Status-Register?lang=en#reg_aarch32_disr">DISR</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, VDISR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1100'` | `'0001'` | `'001'` |

    if !IsFeatureImplemented(FEAT_RAS) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x500);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadVDISR_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadVDISR_EL2();
    end;

###### `MSR VDISR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1100'` | `'0001'` | `'001'` |

    if !IsFeatureImplemented(FEAT_RAS) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x500) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteVDISR_EL2{64}(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteVDISR_EL2{64}(X{64}(t));
    end;

###### `MRS <Xt>, DISR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1100'` | `'0001'` | `'001'` |

    if !IsFeatureImplemented(FEAT_RAS) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && (HCR_EL2().AMO == '1' || (IsFeatureImplemented(FEAT_DoubleFault2) && IsHCRXEL2Enabled() && HCRX_EL2().TMEA == '1')) then
            X{64}(t) = DirectReadVDISR_EL2();
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_E3DSE) && EffectiveSCR_EL3_EnDSE() == '1' then
            X{64}(t) = DirectReadVDISR_EL3();
        elsif HaveEL(EL3) && !Halted() && SCR_EL3().EA == '1' then
            X{64}(t) = Zeros{64};
        else
            X{64}(t) = DirectReadDISR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_E3DSE) && EffectiveSCR_EL3_EnDSE() == '1' then
            X{64}(t) = DirectReadVDISR_EL3();
        elsif HaveEL(EL3) && !Halted() && SCR_EL3().EA == '1' then
            X{64}(t) = Zeros{64};
        else
            X{64}(t) = DirectReadDISR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadDISR_EL1();
    end;

###### `MSR DISR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1100'` | `'0001'` | `'001'` |

    if !IsFeatureImplemented(FEAT_RAS) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && (HCR_EL2().AMO == '1' || (IsFeatureImplemented(FEAT_DoubleFault2) && IsHCRXEL2Enabled() && HCRX_EL2().TMEA == '1')) then
            DirectWriteVDISR_EL2{64}(X{64}(t));
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_E3DSE) && EffectiveSCR_EL3_EnDSE() == '1' then
            DirectWriteVDISR_EL3(X{64}(t));
        elsif HaveEL(EL3) && !Halted() && SCR_EL3().EA == '1' then
            return;
        else
            DirectWriteDISR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_E3DSE) && EffectiveSCR_EL3_EnDSE() == '1' then
            DirectWriteVDISR_EL3(X{64}(t));
        elsif HaveEL(EL3) && !Halted() && SCR_EL3().EA == '1' then
            return;
        else
            DirectWriteDISR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteDISR_EL1(X{64}(t));
    end;
