##### ​D24.2.165
RNDR, Random Number

##### D24.2.165 RNDR, Random Number

The RNDR characteristics are:

Purpose  
Random Number. Returns a 64-bit random number from an approved Random Bit Generator, where the Deterministic Random Bit Generator within the Random Bit Generator is reseeded from an approved entropy source at an <span class="small">IMPLEMENTATION DEFINED</span> rate. See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K12-Random-Number-Generation/-K12-1-Properties-of-the-generated-random-number?lang=en#babbcecg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K12-Random-Number-Generation/-K12-1-Properties-of-the-generated-random-number?lang=en#babbcecg">‘Properties of the generated random number’</a>.

If the hardware returns a genuine random number, PSTATE.NZCV is set to `'0000'`.

If the instruction cannot return a genuine random number in a reasonable period of time, PSTATE.NZCV is set to `'0100'` and the data value returned is 0.

<!-- -->

Configuration  
This register is present only when (FEAT_RNG is implemented or FEAT_RNG_TRAP is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to RNDR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
RNDR is a 64-bit register.

###### Field descriptions

<div id="aarch64_rndr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a69d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a69d" />

</div>

<span id="field_aarch64_rndr_fieldset_0_rndr">RNDR, bits \[63:0\]</span>  
Random Number. Returns a 64-bit Random Number from an approved Random Bit Generator, where the Deterministic Random Bit Generator within the Random Bit Generator is reseeded from an approved entropy source at an <span class="small">IMPLEMENTATION DEFINED</span> rate. See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K12-Random-Number-Generation/-K12-1-Properties-of-the-generated-random-number?lang=en#babbcecg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K12-Random-Number-Generation/-K12-1-Properties-of-the-generated-random-number?lang=en#babbcecg">‘Properties of the generated random number’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing RNDR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, RNDR`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0010'` | `'0100'` | `'000'` |

    if !((IsFeatureImplemented(FEAT_RNG) || IsFeatureImplemented(FEAT_RNG_TRAP)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_RNG_TRAP) && SCR_EL3().TRNDR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif !IsFeatureImplemented(FEAT_RNG) then
            Undefined();
        else
            X{64}(t) = DirectReadRNDR();
        end;
    elsif PSTATE.EL == EL1 then
        if IsFeatureImplemented(FEAT_RNG_TRAP) && SCR_EL3().TRNDR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif !IsFeatureImplemented(FEAT_RNG) then
            Undefined();
        else
            X{64}(t) = DirectReadRNDR();
        end;
    elsif PSTATE.EL == EL2 then
        if IsFeatureImplemented(FEAT_RNG_TRAP) && SCR_EL3().TRNDR == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif !IsFeatureImplemented(FEAT_RNG) then
            Undefined();
        else
            X{64}(t) = DirectReadRNDR();
        end;
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_RNG_TRAP) && SCR_EL3().TRNDR == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif !IsFeatureImplemented(FEAT_RNG) then
            Undefined();
        else
            X{64}(t) = DirectReadRNDR();
        end;
    end;
