##### ​C5.2.19
SPSel, Stack Pointer Select

##### C5.2.19 SPSel, Stack Pointer Select

The SPSel characteristics are:

Purpose  
Allows the Stack Pointer to be selected between <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a> and SP_ELx.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to SPSel are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
SPSel is a 64-bit register.

###### Field descriptions

<div id="aarch64_spsel_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f36?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f36" />

</div>

<span id="field_aarch64_spsel_fieldset_0_reserved">Bits \[63:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spsel_fieldset_0_sp">SP, bit \[0\]</span>  
Stack pointer to use. Possible values of this bit are:

<table>
<thead>
<tr class="header">
<th><strong>SP</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Use <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a> at all Exception levels.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Use SP_ELx for Exception level ELx.</p>
<p>When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_nmi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_nmi">FEAT_NMI</a> is implemented and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.SPINTMASK is 1, if execution is at ELx, an IRQ or FIQ interrupt that is targeted to ELx is masked regardless of any indication of Superpriority.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

###### Accessing SPSel

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SPSel`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        X{64}(t) = Zeros{63}::PSTATE.SP;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = Zeros{63}::PSTATE.SP;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = Zeros{63}::PSTATE.SP;
    end;

###### `MSR SPSel, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        PSTATE.SP = X{64}(t)[0];
    elsif PSTATE.EL == EL2 then
        PSTATE.SP = X{64}(t)[0];
    elsif PSTATE.EL == EL3 then
        PSTATE.SP = X{64}(t)[0];
    end;

###### `MSR SPSel, #<imm>`

| **op0** | **op1** | **CRn**  | **op2** |
|---------|---------|----------|---------|
| `'00'`  | `'000'` | `'0100'` | `'101'` |
