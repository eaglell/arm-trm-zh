##### ​G8.3.25
DBGVCR, Debug Vector Catch Register

##### G8.3.25 DBGVCR, Debug Vector Catch Register

The DBGVCR characteristics are:

Purpose  
Controls Vector Catch debug events.

<!-- -->

Configuration  
AArch32 System register DBGVCR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-10-DBGVCR32-EL2--Debug-Vector-Catch-Register?lang=en#reg_aarch64_dbgvcr32_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-10-DBGVCR32-EL2--Debug-Vector-Catch-Register?lang=en#reg_aarch64_dbgvcr32_el2">DBGVCR32_EL2[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGVCR are <span class="small">UNDEFINED</span>.

This register is required in all implementations.

<!-- -->

Attributes  
DBGVCR is a 32-bit register.

###### Field descriptions

<span id="fieldset_aarch32_dbgvcr_fieldset_0">When EL3 is implemented and EL3 is using AArch32:</span>  
<div id="aarch32_dbgvcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abeb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abeb" />

</div>

<span id="field_aarch32_dbgvcr_fieldset_0_nsf">NSF, bit \[31\]</span>  
FIQ vector catch enable in Non-secure state.

The exception vector offset is `0x1C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_nsi">NSI, bit \[30\]</span>  
IRQ vector catch enable in Non-secure state.

The exception vector offset is `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_reserved">Bit \[29\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgvcr_fieldset_0_nsd">NSD, bit \[28\]</span>  
Data Abort exception vector catch enable in Non-secure state.

The exception vector offset is `0x10`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_nsp">NSP, bit \[27\]</span>  
Prefetch Abort vector catch enable in Non-secure state.

The exception vector offset is `0x0C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_nss">NSS, bit \[26\]</span>  
Supervisor Call (SVC) vector catch enable in Non-secure state.

The exception vector offset is `0x08`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_nsu">NSU, bit \[25\]</span>  
Undefined Instruction vector catch enable in Non-secure state.

The exception vector offset is `0x04`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_DBGVCR_fieldset_0_Reserved">Bits \[24:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgvcr_fieldset_0_mf">MF, bit \[15\]</span>  
FIQ vector catch enable in Monitor mode.

The exception vector offset is `0x1C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_mi">MI, bit \[14\]</span>  
IRQ vector catch enable in Monitor mode.

The exception vector offset is `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[13\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgvcr_fieldset_0_md">MD, bit \[12\]</span>  
Data Abort exception vector catch enable in Monitor mode.

The exception vector offset is `0x10`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_mp">MP, bit \[11\]</span>  
Prefetch Abort vector catch enable in Monitor mode.

The exception vector offset is `0x0C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_ms">MS, bit \[10\]</span>  
Secure Monitor Call (SMC) vector catch enable in Monitor mode.

The exception vector offset is `0x08`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[9:8\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgvcr_fieldset_0_sf">SF, bit \[7\]</span>  
FIQ vector catch enable in Secure state.

The exception vector offset is `0x1C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_si">SI, bit \[6\]</span>  
IRQ vector catch enable in Secure state.

The exception vector offset is `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[5\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgvcr_fieldset_0_sd">SD, bit \[4\]</span>  
Data Abort exception vector catch enable in Secure state.

The exception vector offset is `0x10`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_sp">SP, bit \[3\]</span>  
Prefetch Abort vector catch enable in Secure state.

The exception vector offset is `0x0C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_ss">SS, bit \[2\]</span>  
Supervisor Call (SVC) vector catch enable in Secure state.

The exception vector offset is `0x08`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_0_su">SU, bit \[1\]</span>  
Undefined Instruction vector catch enable in Secure state.

The exception vector offset is `0x04`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[0\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_dbgvcr_fieldset_1">When EL3 is implemented and EL3 is using AArch64:</span>  
<div id="aarch32_dbgvcr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a27b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a27b" />

</div>

<span id="field_aarch32_dbgvcr_fieldset_1_nsf">NSF, bit \[31\]</span>  
FIQ vector catch enable in Non-secure state.

The exception vector offset is `0x1C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_1_nsi">NSI, bit \[30\]</span>  
IRQ vector catch enable in Non-secure state.

The exception vector offset is `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_1_reserved">Bit \[29\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgvcr_fieldset_1_nsd">NSD, bit \[28\]</span>  
Data Abort exception vector catch enable in Non-secure state.

The exception vector offset is `0x10`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_1_nsp">NSP, bit \[27\]</span>  
Prefetch Abort vector catch enable in Non-secure state.

The exception vector offset is `0x0C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_1_nss">NSS, bit \[26\]</span>  
Supervisor Call (SVC) vector catch enable in Non-secure state.

The exception vector offset is `0x08`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_1_nsu">NSU, bit \[25\]</span>  
Undefined Instruction vector catch enable in Non-secure state.

The exception vector offset is `0x04`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_DBGVCR_fieldset_1_Reserved">Bits \[24:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgvcr_fieldset_1_sf">SF, bit \[7\]</span>  
FIQ vector catch enable in Secure state.

The exception vector offset is `0x1C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_1_si">SI, bit \[6\]</span>  
IRQ vector catch enable in Secure state.

The exception vector offset is `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[5\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgvcr_fieldset_1_sd">SD, bit \[4\]</span>  
Data Abort exception vector catch enable in Secure state.

The exception vector offset is `0x10`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_1_sp">SP, bit \[3\]</span>  
Prefetch Abort vector catch enable in Secure state.

The exception vector offset is `0x0C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_1_ss">SS, bit \[2\]</span>  
Supervisor Call (SVC) vector catch enable in Secure state.

The exception vector offset is `0x08`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_1_su">SU, bit \[1\]</span>  
Undefined Instruction vector catch enable in Secure state.

The exception vector offset is `0x04`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[0\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_dbgvcr_fieldset_2">When EL3 is not implemented:</span>  
<div id="aarch32_dbgvcr_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a369?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a369" />

</div>

<span id="field_aarch32_dbgvcr_fieldset_2_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgvcr_fieldset_2_f">F, bit \[7\]</span>  
FIQ vector catch enable.

The exception vector offset is `0x1C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_2_i">I, bit \[6\]</span>  
IRQ vector catch enable.

The exception vector offset is `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_DBGVCR_fieldset_2_Reserved">Bit \[5\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_dbgvcr_fieldset_2_d">D, bit \[4\]</span>  
Data Abort exception vector catch enable.

The exception vector offset is `0x10`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_2_p">P, bit \[3\]</span>  
Prefetch Abort vector catch enable.

The exception vector offset `0x0C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_2_s">S, bit \[2\]</span>  
Supervisor Call (SVC) vector catch enable.

The exception vector offset is `0x08`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dbgvcr_fieldset_2_u">U, bit \[1\]</span>  
Undefined Instruction vector catch enable.

The exception vector offset is `0x04`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing DBGVCR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0000'` | `'0111'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGVCR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGVCR();
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadDBGVCR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0000'` | `'0111'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            DirectWriteDBGVCR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            DirectWriteDBGVCR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteDBGVCR(R(t));
    end;
