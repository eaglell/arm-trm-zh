##### ​C5.2.1
ALLINT, All Interrupt Mask Bit

##### C5.2.1 ALLINT, All Interrupt Mask Bit

The ALLINT characteristics are:

Purpose  
Allows access to the all interrupt mask bit.

<!-- -->

Configuration  
This register is present only when FEAT_NMI is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to ALLINT are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
ALLINT is a 64-bit register.

###### Field descriptions

<div id="aarch64_allint_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b328?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b328" />

</div>

<span id="field_aarch64_allint_fieldset_0_reserved">Bits \[63:14\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_allint_fieldset_0_allint">ALLINT, bit \[13\]</span>  
All interrupt mask. An interrupt is controlled by PSTATE.ALLINT when all of the following apply:

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.NMI is 1.
- The interrupt is targeted at ELx.
- Execution is at ELx.

| **ALLINT** | **Meaning**                                                                                                                               |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | This control does not cause any interrupts to be masked.                                                                                  |
| `'1'`      | If SCTLR_ELx.NMI is 1 and execution is at ELx, an IRQ or FIQ interrupt that is targeted to ELx, with or without Superpriority, is masked. |

The value of this bit is set to the inverse value in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.SPINTMASK field on taking an exception to ELx.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_ALLINT_fieldset_0_Reserved">Bits \[12:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing ALLINT

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ALLINT`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0011'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_NMI) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        X{64}(t) = Zeros{50}::PSTATE.ALLINT::Zeros{13};
    elsif PSTATE.EL == EL2 then
        X{64}(t) = Zeros{50}::PSTATE.ALLINT::Zeros{13};
    elsif PSTATE.EL == EL3 then
        X{64}(t) = Zeros{50}::PSTATE.ALLINT::Zeros{13};
    end;

###### `MSR ALLINT, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0011'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_NMI) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsHCRXEL2Enabled() && HCRX_EL2().TALLINT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            PSTATE.ALLINT = X{64}(t)[13];
        end;
    elsif PSTATE.EL == EL2 then
        PSTATE.ALLINT = X{64}(t)[13];
    elsif PSTATE.EL == EL3 then
        PSTATE.ALLINT = X{64}(t)[13];
    end;

###### `MSR ALLINT, #<imm>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'00'`  | `'001'` | `'0100'` | `'000x'` | `'000'` |
