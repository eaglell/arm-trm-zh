##### ​D24.11.3
GCSCR_EL3, Guarded Control Stack Control Register (EL3)

##### D24.11.3 GCSCR_EL3, Guarded Control Stack Control Register (EL3)

The GCSCR_EL3 characteristics are:

Purpose  
Controls the Guarded Control Stack at EL3.

<!-- -->

Configuration  
This register is present only when FEAT_GCS is implemented and EL3 is implemented. Otherwise, direct accesses to GCSCR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GCSCR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_gcscr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a598?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a598" />

</div>

<span id="field_aarch64_gcscr_el3_fieldset_0_reserved">Bits \[63:10\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gcscr_el3_fieldset_0_stren">STREn, bit \[9\]</span>  
Execution of the following instructions are trapped:

- GCSSTR.
- GCSSTTR.

| **STREn** | **Meaning**                                                                  |
|-----------|------------------------------------------------------------------------------|
| `'0'`     | Execution of any of the specified instructions at EL3 cause a GCS exception. |
| `'1'`     | This control does not cause any instructions to be trapped.                  |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_gcscr_el3_fieldset_0_pushmen">PUSHMEn, bit \[8\]</span>  
Trap GCSPUSHM instruction.

| **PUSHMEn** | **Meaning**                                                         |
|-------------|---------------------------------------------------------------------|
| `'0'`       | Execution of a GCSPUSHM instruction at EL3 causes a Trap exception. |
| `'1'`       | This control does not cause any instructions to be trapped.         |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_AArch64_GCSCR_EL3_fieldset_0_Reserved">Bit \[7\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gcscr_el3_fieldset_0_exlocken">EXLOCKEN, bit \[6\]</span>  
Exception state lock.

Prevents `MSR` instructions from writing to <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-7-ELR-EL3--Exception-Link-Register--EL3-?lang=en#reg_aarch64_elr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-7-ELR-EL3--Exception-Link-Register--EL3-?lang=en#reg_aarch64_elr_el3">ELR_EL3</a> or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-23-SPSR-EL3--Saved-Program-Status-Register--EL3-?lang=en#reg_aarch64_spsr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-23-SPSR-EL3--Saved-Program-Status-Register--EL3-?lang=en#reg_aarch64_spsr_el3">SPSR_EL3</a>.

| **EXLOCKEN** | **Meaning**                           |
|--------------|---------------------------------------|
| `'0'`        | EL3 exception state locking disabled. |
| `'1'`        | EL3 exception state locking enabled.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_gcscr_el3_fieldset_0_rvchken">RVCHKEN, bit \[5\]</span>  
Return value check enable.

| **RVCHKEN** | **Meaning**                            |
|-------------|----------------------------------------|
| `'0'`       | Return value checking disabled at EL3. |
| `'1'`       | Return value checking enabled at EL3.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[4:1\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gcscr_el3_fieldset_0_pcrsel">PCRSEL, bit \[0\]</span>  
Guarded Control Stack procedure call return enable selection.

| **PCRSEL** | **Meaning**                                       |
|------------|---------------------------------------------------|
| `'0'`      | Guarded Control Stack at EL3 is not PCR Selected. |
| `'1'`      | Guarded Control Stack at EL3 is PCR Selected.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

###### Accessing GCSCR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, GCSCR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0101'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_GCS) && HaveEL(EL3)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGCSCR_EL3();
    end;

###### `MSR GCSCR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0010'` | `'0101'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_GCS) && HaveEL(EL3)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().GCSCR_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteGCSCR_EL3(X{64}(t));
        end;
    end;
