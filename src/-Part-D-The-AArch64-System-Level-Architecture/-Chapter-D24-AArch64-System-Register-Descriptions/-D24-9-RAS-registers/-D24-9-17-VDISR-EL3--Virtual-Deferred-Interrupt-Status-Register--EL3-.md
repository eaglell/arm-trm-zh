##### ​D24.9.17
VDISR_EL3, Virtual Deferred Interrupt Status Register
(EL3)

##### D24.9.17 VDISR_EL3, Virtual Deferred Interrupt Status Register (EL3)

The VDISR_EL3 characteristics are:

Purpose  
Records that a delegated SError exception has been consumed by an `ESB` instruction executed at EL2, EL1, or EL0 when the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.DSE is 1.

An indirect write to VDISR_EL3 made by an `ESB` instruction does not require an explicit synchronization operation for the value written to be observed by a direct read of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-1-DISR-EL1--Deferred-Interrupt-Status-Register?lang=en#reg_aarch64_disr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-1-DISR-EL1--Deferred-Interrupt-Status-Register?lang=en#reg_aarch64_disr_el1">DISR_EL1</a> occurring in program order after the `ESB` instruction.

<!-- -->

Configuration  
This register is present only when FEAT_E3DSE is implemented. Otherwise, direct accesses to VDISR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
VDISR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_vdisr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2d8?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2d8" />

</div>

<span id="field_aarch64_vdisr_el3_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_vdisr_el3_fieldset_0_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers a delegated SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_VDISR_EL3_fieldset_0_Reserved">Bits \[30:25\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_vdisr_el3_fieldset_0_ids">IDS, bit \[24\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-19-VSESR-EL3--Virtual-SError-Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_vsesr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-19-VSESR-EL3--Virtual-SError-Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_vsesr_el3">VSESR_EL3</a>.IDS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vdisr_el3_fieldset_0_iss">ISS, bits \[23:0\]</span>  
The value copied from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-19-VSESR-EL3--Virtual-SError-Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_vsesr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-19-VSESR-EL3--Virtual-SError-Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_vsesr_el3">VSESR_EL3</a>.ISS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing VDISR_EL3

An indirect write to VDISR_EL3 made by an `ESB` instruction does not require an explicit synchronization operation for the value that is written to be observed by a direct read of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-1-DISR-EL1--Deferred-Interrupt-Status-Register?lang=en#reg_aarch64_disr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-9-RAS-registers/-D24-9-1-DISR-EL1--Deferred-Interrupt-Status-Register?lang=en#reg_aarch64_disr_el1">DISR_EL1</a> occurring in program order after the `ESB` instruction.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, VDISR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1100'` | `'0001'` | `'001'` |

    if !IsFeatureImplemented(FEAT_E3DSE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadVDISR_EL3();
    end;

###### `MSR VDISR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1100'` | `'0001'` | `'001'` |

    if !IsFeatureImplemented(FEAT_E3DSE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteVDISR_EL3(X{64}(t));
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
