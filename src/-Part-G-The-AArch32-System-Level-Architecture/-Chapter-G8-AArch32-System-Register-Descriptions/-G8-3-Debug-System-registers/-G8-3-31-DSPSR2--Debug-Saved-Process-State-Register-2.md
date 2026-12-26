##### ​G8.3.31
DSPSR2, Debug Saved Process State Register 2

##### G8.3.31 DSPSR2, Debug Saved Process State Register 2

The DSPSR2 characteristics are:

Purpose  
Holds the saved process state for Debug state. On entering Debug state, PSTATE information is written to this register. On exiting Debug state, values are copied from this register to PSTATE.

<!-- -->

Configuration  
AArch32 System register DSPSR2 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0">DSPSR_EL0[63:32]</a> when FEAT_Debugv8p9 is implemented.

This register is present only when FEAT_Debugv8p9 is implemented and FEAT_AA32 is implemented. Otherwise, direct accesses to DSPSR2 are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
DSPSR2 is a 32-bit register.

###### Field descriptions

<div id="aarch32_dspsr2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d58?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d58" />

</div>

<span id="field_aarch32_dspsr2_fieldset_0_reserved">Bits \[31:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_dspsr2_fieldset_0_uinj">UINJ, bit \[4\]</span>  
<span id="field_aarch32_dspsr2_fieldset_0_uinj_uinj">When FEAT_UINJ is implemented:</span>  
Inject Undefined Instruction exception. Set to the value of PSTATE.UINJ on entering Debug state, and copied to PSTATE.UINJ on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dspsr2_fieldset_0_uinj_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch32_DSPSR2_fieldset_0_Reserved">Bits \[3:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing DSPSR2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'011'`  | `'0100'` | `'0101'` | `'010'`  |

    if !(IsFeatureImplemented(FEAT_Debugv8p9) && IsFeatureImplemented(FEAT_AA32)) then
        Undefined();
    elsif !Halted() then
        Undefined();
    else
        R(t) = DirectReadDSPSR2();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'011'`  | `'0100'` | `'0101'` | `'010'`  |

    if !(IsFeatureImplemented(FEAT_Debugv8p9) && IsFeatureImplemented(FEAT_AA32)) then
        Undefined();
    elsif !Halted() then
        Undefined();
    else
        DirectWriteDSPSR2(R(t));
    end;
