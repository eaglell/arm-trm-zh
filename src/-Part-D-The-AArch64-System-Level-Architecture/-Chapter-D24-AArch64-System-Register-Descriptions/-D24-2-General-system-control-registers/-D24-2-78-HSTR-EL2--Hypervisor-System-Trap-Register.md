##### ​D24.2.78
HSTR_EL2, Hypervisor System Trap Register

##### D24.2.78 HSTR_EL2, Hypervisor System Trap Register

The HSTR_EL2 characteristics are:

Purpose  
Controls trapping to EL2 of EL1 or lower AArch32 accesses to the System register in the coproc == `'1111'` encoding space, by the CRn value used to access the register using MCR or MRC instruction. When the register is accessible using an MCRR or MRRC instruction, this is the CRm value used to access the register.

<!-- -->

Configuration  
AArch64 System register HSTR_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr">HSTR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to HSTR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

<!-- -->

Attributes  
HSTR_EL2 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_hstr_el2_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_hstr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a69e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a69e" />

</div>

<span id="field_aarch64_hstr_el2_fieldset_0_reserved">Bits \[63:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_hstr_el2_fieldset_0_tn">T\<n\>, bit \[n\], for n = 15, 13 to 5, 3 to 0</span>  
The remaining fields control whether EL0 and EL1 accesses, using MCR, MRC, MCRR, and MRRC instructions, to the System registers in the coproc == `'1111'` encoding space, are trapped to EL2 as follows:

- MCR or MRC accesses to these registers that are trapped to EL2 are reported using EC syndrome value `0x03`, unless the access is <span class="small">UNDEFINED</span>.
- MCRR or MRRC accesses to these registers that are trapped to EL2 are reported using EC syndrome value `0x04`, unless the access is <span class="small">UNDEFINED</span>.

<table>
<thead>
<tr class="header">
<th><strong>T&lt;n&gt;</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>This control has no effect on EL0 or EL1 accesses to System registers.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>System registers in the coproc == <code>'1111'</code> encoding space and <code>CRn</code> == &lt;n&gt; or <code>CRm</code> == &lt;n&gt; where T&lt;n&gt; is the name of this field, are trapped as follows:</p>
<ul>
<li><p>An EL1 MCR or MRC access is trapped to EL2.</p></li>
<li><p>An EL0 MCR or MRC access is trapped to EL2, if the access is not <span class="small">UNDEFINED</span> when the value of this field is 0.</p></li>
<li><p>An EL1 MCRR or MRRC access is trapped to EL2.</p></li>
<li><p>An EL0 MCRR or MRRC access is trapped to EL2, if the access is not <span class="small">UNDEFINED</span> when the value of this field is 0.</p></li>
</ul>
<p>It is <span class="small">IMPLEMENTATION DEFINED</span> whether an EL0 access using AArch32 is trapped to EL2, or is <span class="small">UNDEFINED</span>.</p>
<p>If the access is <span class="small">UNDEFINED</span>, and generates an exception that is taken to EL1 or EL2 using AArch64, this is reported with EC syndrome value <code>0x00</code>.</p>
<blockquote>
<h4 id="note">Note</h4>
<p>Arm expects that trapping to EL2 of EL0 accesses to these registers is unusual and used only when the hypervisor must virtualize EL0 operation. Arm recommends that, whenever possible, EL0 accesses to these registers behave as they would if the implementation did not include EL2. This means that, if the architecture does not support the EL0 access, then the register access instruction is treated as <span class="small">UNDEFINED</span> and generates an exception that is taken to EL1.</p>
</blockquote></td>
</tr>
</tbody>
</table>

For example, when HSTR_EL2.T7 is 1, for instructions executed at EL1:

- An MCR or MRC instruction with coproc set to `'1111'` and `<CRn>` set to c7 is trapped to EL2.
- An MCRR or MRRC instruction with coproc set to `'1111'` and `<CRm>` set to c7 is trapped to EL2.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this field behaves as 0 for all purposes other than a direct read of the value of this bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_HSTR_EL2_fieldset_0_Reserved">Bits \[14, 4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_hstr_el2_fieldset_1">Otherwise:</span>  
<div id="aarch64_hstr_el2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89dd5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89dd5" />

</div>

<span id="field_aarch64_hstr_el2_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing HSTR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, HSTR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0001'` | `'0001'` | `'011'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x080);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadHSTR_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadHSTR_EL2();
    end;

###### `MSR HSTR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0001'` | `'0001'` | `'011'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x080) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteHSTR_EL2(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteHSTR_EL2(X{64}(t));
    end;
