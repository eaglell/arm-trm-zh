##### ​C5.2.3
DAIF, Interrupt Mask Bits

##### C5.2.3 DAIF, Interrupt Mask Bits

The DAIF characteristics are:

Purpose  
Allows access to the interrupt mask bits.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DAIF are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
DAIF is a 64-bit register.

###### Field descriptions

<div id="aarch64_daif_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a70a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a70a" />

</div>

<span id="field_aarch64_daif_fieldset_0_reserved">Bits \[63:10\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_daif_fieldset_0_d">D, bit \[9\]</span>  
Process state D mask.

| **D** | **Meaning**                                                                                                  |
|-------|--------------------------------------------------------------------------------------------------------------|
| `'0'` | Watchpoint, Breakpoint, and Software Step exceptions targeted at the current Exception level are not masked. |
| `'1'` | Watchpoint, Breakpoint, and Software Step exceptions targeted at the current Exception level are masked.     |

When the target Exception level of the debug exception is higher than the current Exception level, the exception is not masked by this bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

<!-- -->

<span id="field_aarch64_daif_fieldset_0_a">A, bit \[8\]</span>  
SError exception mask bit.

| **A** | **Meaning**           |
|-------|-----------------------|
| `'0'` | Exception not masked. |
| `'1'` | Exception masked.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

<!-- -->

<span id="field_aarch64_daif_fieldset_0_i">I, bit \[7\]</span>  
IRQ mask bit.

| **I** | **Meaning**           |
|-------|-----------------------|
| `'0'` | Exception not masked. |
| `'1'` | Exception masked.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

<!-- -->

<span id="field_aarch64_daif_fieldset_0_f">F, bit \[6\]</span>  
FIQ mask bit.

| **F** | **Meaning**           |
|-------|-----------------------|
| `'0'` | Exception not masked. |
| `'1'` | Exception masked.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

<!-- -->

<span id="field_AArch64_DAIF_fieldset_0_Reserved">Bits \[5:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing DAIF

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, DAIF`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0010'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && SCTLR_EL1().UMA == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EffectivelyAtEL0InHost() then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = Zeros{54}::PSTATE.[D,A,I,F]::Zeros{6};
        end;
    elsif PSTATE.EL == EL1 then
        X{64}(t) = Zeros{54}::PSTATE.[D,A,I,F]::Zeros{6};
    elsif PSTATE.EL == EL2 then
        X{64}(t) = Zeros{54}::PSTATE.[D,A,I,F]::Zeros{6};
    elsif PSTATE.EL == EL3 then
        X{64}(t) = Zeros{54}::PSTATE.[D,A,I,F]::Zeros{6};
    end;

###### `MSR DAIF, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0010'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && SCTLR_EL1().UMA == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EffectivelyAtEL0InHost() then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            PSTATE.[D,A,I,F] = X{64}(t)[9:6];
        end;
    elsif PSTATE.EL == EL1 then
        PSTATE.[D,A,I,F] = X{64}(t)[9:6];
    elsif PSTATE.EL == EL2 then
        PSTATE.[D,A,I,F] = X{64}(t)[9:6];
    elsif PSTATE.EL == EL3 then
        PSTATE.[D,A,I,F] = X{64}(t)[9:6];
    end;

###### `MSR DAIFSet, #<imm>`

| **op0** | **op1** | **CRn**  | **op2** |
|---------|---------|----------|---------|
| `'00'`  | `'011'` | `'0100'` | `'110'` |

###### `MSR DAIFClr, #<imm>`

| **op0** | **op1** | **CRn**  | **op2** |
|---------|---------|----------|---------|
| `'00'`  | `'011'` | `'0100'` | `'111'` |
