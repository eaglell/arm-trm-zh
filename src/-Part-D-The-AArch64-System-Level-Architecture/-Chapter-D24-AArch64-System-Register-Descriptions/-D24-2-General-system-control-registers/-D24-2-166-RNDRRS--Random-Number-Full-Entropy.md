##### ​D24.2.166
RNDRRS, Random Number Full Entropy

##### D24.2.166 RNDRRS, Random Number Full Entropy

The RNDRRS characteristics are:

Purpose  
Random Number with fresh full entropy. Returns a 64-bit random number from an approved Random Bit Generator, using either a Non-deterministic Random Bit Generator or one where the Deterministic Random Bit Generator is reseeded, where possible, from an approved entropy source before the return of the random number. See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K12-Random-Number-Generation/-K12-1-Properties-of-the-generated-random-number?lang=en#babbcecg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K12-Random-Number-Generation/-K12-1-Properties-of-the-generated-random-number?lang=en#babbcecg">‘Properties of the generated random number’</a>.

If the hardware returns a genuine random number, PSTATE.NZCV is set to `'0000'`.

If the instruction cannot return a genuine random number in a reasonable period of time, PSTATE.NZCV is set to `'0100'` and the data value returned is 0.

When FEAT_RNG_TRAP is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TRNDR is 1, reads of this register are trapped to EL3.

<!-- -->

Configuration  
This register is present only when (FEAT_RNG is implemented or FEAT_RNG_TRAP is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to RNDRRS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
RNDRRS is a 64-bit register.

###### Field descriptions

<div id="aarch64_rndrrs_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897be?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897be" />

</div>

<span id="field_aarch64_rndrrs_fieldset_0_rndrrs">RNDRRS, bits \[63:0\]</span>  
Random Number with fresh full entropy. Returns a 64-bit random number from an approved Random Bit Generator, using either a Non-deterministic Random Bit Generator or one where the Deterministic Random Bit Generator is reseeded, where possible, from an approved entropy source before the return of the random number. See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K12-Random-Number-Generation/-K12-1-Properties-of-the-generated-random-number?lang=en#babbcecg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K12-Random-Number-Generation/-K12-1-Properties-of-the-generated-random-number?lang=en#babbcecg">‘Properties of the generated random number’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing RNDRRS

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, RNDRRS`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0010'` | `'0100'` | `'001'` |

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
            X{64}(t) = DirectReadRNDRRS();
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
            X{64}(t) = DirectReadRNDRRS();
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
            X{64}(t) = DirectReadRNDRRS();
        end;
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_RNG_TRAP) && SCR_EL3().TRNDR == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif !IsFeatureImplemented(FEAT_RNG) then
            Undefined();
        else
            X{64}(t) = DirectReadRNDRRS();
        end;
    end;
