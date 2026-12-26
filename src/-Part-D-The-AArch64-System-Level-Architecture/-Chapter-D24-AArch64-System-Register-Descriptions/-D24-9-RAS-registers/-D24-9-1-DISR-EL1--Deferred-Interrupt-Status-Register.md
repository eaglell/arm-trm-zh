##### ​D24.9.1
DISR_EL1, Deferred Interrupt Status Register

##### D24.9.1 DISR_EL1, Deferred Interrupt Status Register

The DISR_EL1 characteristics are:

Purpose  
Records that an SError exception has been consumed by an `ESB` instruction.

<!-- -->

Configuration  
AArch64 System register DISR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-1-DISR--Deferred-Interrupt-Status-Register?lang=en#reg_aarch32_disr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-1-DISR--Deferred-Interrupt-Status-Register?lang=en#reg_aarch32_disr">DISR[31:0]</a>.

This register is present only when FEAT_RAS is implemented. Otherwise, direct accesses to DISR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DISR_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_disr_el1_fieldset_0">When DISR_EL1.IDS == `'0'`:</span>  
<div id="aarch64_disr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2b9?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2b9" />

</div>

<span id="field_aarch64_disr_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_disr_el1_fieldset_0_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers an asynchronous SError exception. If the implementation does not include any sources of SError exception that can be synchronized by an Error Synchronization Barrier, then this bit is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_DISR_EL1_fieldset_0_Reserved">Bits \[30:25\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_disr_el1_fieldset_0_ids">IDS, bit \[24\]</span>  
Indicates the deferred SError exception type.

| **IDS** | **Meaning**                                         |
|---------|-----------------------------------------------------|
| `'0'`   | Deferred error uses architecturally-defined format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[23:18\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_disr_el1_fieldset_0_wu">WU, bits \[17:16\]</span>  
<span id="field_aarch64_disr_el1_fieldset_0_wu_wu">When FEAT_RASv2 is implemented:</span>  
Write update. See the description of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.WU for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_disr_el1_fieldset_0_wu_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

Bits \[15:13\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_disr_el1_fieldset_0_aet">AET, bits \[12:10\]</span>  
Asynchronous Error Type. See the description of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.AET for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_disr_el1_fieldset_0_ea">EA, bit \[9\]</span>  
External abort Type. See the description of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.EA for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[8\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_disr_el1_fieldset_0_wnrv">WnRV, bit \[7\]</span>  
<span id="field_aarch64_disr_el1_fieldset_0_wnrv_wnrv">When FEAT_RASv2 is implemented:</span>  
Write-not-Read Valid. See the description of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.WnRV for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_disr_el1_fieldset_0_wnrv_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_disr_el1_fieldset_0_wnr">WnR, bit \[6\]</span>  
<span id="field_aarch64_disr_el1_fieldset_0_wnr_wnr">When FEAT_RASv2 is implemented:</span>  
Write-not-Read. See the description of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.WnR for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_disr_el1_fieldset_0_wnr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_disr_el1_fieldset_0_dfsc">DFSC, bits \[5:0\]</span>  
Fault Status Code. See the description of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.DFSC for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_disr_el1_fieldset_1">When DISR_EL1.IDS == `'1'`:</span>  
<div id="aarch64_disr_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a342?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a342" />

</div>

<span id="field_aarch64_disr_el1_fieldset_1_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_disr_el1_fieldset_1_a">A, bit \[31\]</span>  
Set to 1 when an `ESB` instruction defers an asynchronous SError exception. If the implementation does not include any sources of SError exception that can be synchronized by an Error Synchronization Barrier, then this bit is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_DISR_EL1_fieldset_1_Reserved">Bits \[30:25\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_disr_el1_fieldset_1_ids">IDS, bit \[24\]</span>  
Indicates the deferred SError exception type.

| **IDS** | **Meaning**                                                                   |
|---------|-------------------------------------------------------------------------------|
| `'1'`   | Deferred error uses <span class="small">IMPLEMENTATION DEFINED</span> format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_disr_el1_fieldset_1_iss">ISS, bits \[23:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span> syndrome. See the description of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>\[23:0\] for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DISR_EL1

An indirect write to DISR_EL1 made by an `ESB` instruction does not require an explicit synchronization operation for the value that is written to be observed by a direct read of DISR_EL1 occurring in program order after the `ESB` instruction.

Accesses to this register use the following encodings in the System register encoding space:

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
